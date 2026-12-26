# latentport/LPTune-Qwen4-35b-Efficient

## Resumen

LPTune-Qwen4-35b-Efficient es un adaptador publicado por latentport el 23 de diciembre de 2026 que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura Qwen4-35B, un MoE de 35.000 millones de parámetros con aproximadamente 3.000 millones activos segun la nomenclatura A3B). No modifica los pesos del modelo: tras la generación del primer token, realiza un único ajuste aprendido sobre la memoria recurrente de las 30 capas Gated DeltaNet, lo que reduce el número de tokens de salida y el tiempo total de la tarea. Su relevancia radica en que es una pieza de infraestructura ligera (0,1 GB de repositorio) publicada bajo Apache 2.0, compatible con llama.cpp, vLLM y el motor Basalt de la compañía, e integrable con clientes OpenAI-compatible.

El adaptador está orientado a agentes de código y razonamiento: llama a herramientas, ejecuta tareas multi-paso y mantiene el esfuerzo de razonamiento configurable por el usuario (Off, Low, High y XHigh). La propia documentación del autor afirma que no requiere cambiar los pesos del modelo, por lo que funciona con las distintas cuantizaciones GGUF o de otro formato que el backend sea capaz de cargar. Aunque el repositorio se anuncia con etiquetas como code-generation, tool-calling y reasoning, no se publican datos sobre los idiomas soportados ni sobre contexto máximo en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sobre Qwen4-35B-A3B; el ajuste se aplica en la memoria recurrente de 30 capas Gated DeltaNet del modelo base |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado y no se infiere de su tamaño) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Compatible con cualquier formato/GGUF que el backend pueda cargar; en evaluaciones se usó Q4_K_M |
| Idiomas soportados | No disponible (el repositorio declara idiomas no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador); el modelo base se distribuye como Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador LPTune se construye sobre el modelo base Qwen/Qwen4-35B-A3B, del que hereda la arquitectura del transformer híbrido con atención recurrente mediante Gated DeltaNet. El funcionamiento descrito es el siguiente: Qwen4 procesa el prompt y muestrea el primer token; justo antes de procesar ese token, LPTune aplica una actualización aprendida a la memoria recurrente en las 30 capas Gated DeltaNet. La edición deja intactos la caché KV de atención y el historial de convolución, y el modelo continúa la generación con sus pesos originales sin más llamadas al adaptador. En una NVIDIA L40S, la función de edición tardó una mediana de 0,255 ms en 423 llamadas registradas en los dos paneles de código más grandes, medida que excluye el procesamiento del prompt y la generación.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procedimientos de RLHF o DPO. Se desconoce también si el adaptador se entrenó con datos propios o mediante ajuste de la memoria recurrente sobre trayectorias de evaluación. El modelo base Qwen4-35B-A3B se hace referencia externamente en el README, pero no ahonda en su arquitectura interna ni en sus hiperparámetros (numero de capas, dimensión de estado recurrente, etc.).

## Capacidades

- Generación de código y resolución de tareas de programación: la métrica principal del adaptador es pasar los tests automatizados de issues de GitHub.
- Soporte de tool calling y llamadas a herramientas, con reducción del número de llamadas (422 con LPTune frente a 486 sin él en el cómputo agregado).
- Razonamiento agéntico multi-paso, con niveles de esfuerzo de razonamiento configurables (Off, Low, High y XHigh).
- Ahorro de tokens de salida: 37,0 % menos en total agregado y 63,8 % en esfuerzo Low, según la evaluación publicada.
- Compatibilidad con motores de inferencia como llama.cpp, vLLM, Basalt y clientes OpenAI-compatible.
- Caching de prompt activado por defecto en llama.cpp, vLLM y Basalt con LPTune 1.3.0, reutilizando prefijos exactos de tokens entre cuantizaciones y formatos compatibles.
- Ajuste de intensidad: strength por defecto 1.0, configurable (por ejemplo `--lptune-strength 0.5`), con 0 para dejar el estado sin cambios.
- Capacidades multilingües y de visión: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automatizada de issues en CI/CD: el adaptador está evaluado contra 28 issues distintas de GitHub con tests automáticos; el servidor se conectaría al flujo de PR para reducir tokens consumidos por el agente y el tiempo de espera del desarrollador.
- Agente de código dentro de OpenCode: LPTune dispone de un modo `lptune serve qwen4 --opencode` que levanta un servidor compatible con OpenAI en `http://127.0.0.1:8000/v1` y nombre de modelo `qwen4`, pensado para clientes de edición de código.
- Inferencia local en una estación de trabajo con una GPU NVIDIA: la integración con llama.cpp permite cargar GGUF por ruta y usarlo como backend de un asistente de programación sin exponer datos a un servicio externo.
- Servicio multi-cliente con vLLM: el comando `lptune serve vllm` reutiliza vLLM como servidor, apto para entornos con varias peticiones concurrentes y con el ahorro de tokens como principal beneficio de coste.
- Reducción de costes en APIs de razonamiento de alto esfuerzo: en el nivel XHigh la evaluación reporta un ahorro del 30,7 % de tokens manteniendo 19/28 casos superados; los equipos con presupuesto de tokens ajustado pueden fijar el esfuerzo en High o XHigh y aplicar LPTune para amortiguar el gasto.
- Prototipado de agentes con Basalt y SM120: la integración con Basalt en una GPU NVIDIA SM120 permite desplegar el agente en un entorno de desarrollo con un único GPU y construir el motor fijo en la primera ejecución.
- Investigación sobre decodificación con estados recurrentes: el adaptador permite comparar comportamiento nativo frente a ajuste de estado en tareas de código con comando reproducible y fichero `evaluation.csv` para validar las métricas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a 100 evaluaciones emparejadas de 28 issues distintas de GitHub, con Qwen4-35B-A3B Q4_K_M en llama.cpp sobre una NVIDIA L40S y strength 1.0. Se marcan solo las métricas publicadas; los valores por celda son los que aparecen en la tabla del autor.

| Esfuerzo | Variante | Pasadas | Tasa de éxito | Tokens totales | Tokens por éxito | Llamadas a herramienta | Tiempo total | Ahorro de tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Off | Native | 8/16 | 50,0 % | 57.857 | 7.232 | 132 | 37m 40s | — |
| Off | LPTune | 9/16 | 56,3 % | 38.139 | 4.238 | 119 | 11m 10s | 34,1 % |
| Low | Native | 18/28 | 64,3 % | 152.239 | 8.458 | 106 | 28m 17s | — |
| Low | LPTune | 18/28 | 64,3 % | 55.144 | 3.064 | 76 | 11m 07s | 63,8 % |
| High | Native | 19/28 | 67,9 % | 315.187 | 16.589 | 99 | 53m 46s | — |
| High | LPTune | 18/28 | 64,3 % | 192.248 | 10.680 | 97 | 33m 56s | 39,0 % |
| XHigh | Native | 18/28 | 64,3 % | 712.185 | 39.566 | 149 | 2h 03m 11s | — |
| XHigh | LPTune | 19/28 | 67,9 % | 493.489 | 25.973 | 130 | 1h 24m 32s | 30,7 % |
| Todos | Native | 63/100 | 63,0 % | 1.237.468 | 19.642 | 486 | 4h 02m 53s | — |
| Todos | LPTune | 64/100 | 64,0 % | 779.020 | 12.172 | 422 | 2h 20m 45s | 37,0 % |

Cada sistema tuvo un intento por issue y esfuerzo; un caso se considera superado cuando pasan sus tests automáticos. Los totales incluyen razonamiento y llamadas a herramienta en todos los intentos, incluidos los fallidos. Los ahorros comparan el mismo esfuerzo. Tokens por éxito divide los tokens de salida totales por las pasadas. El tiempo incluye procesamiento de prompt, generación y ejecución de herramientas; el texto de la model card queda truncado en esa frase.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no publica el tamaño de pesos ni la VRAM necesaria. La evaluación se realizó con Qwen4-35B-A3B Q4_K_M en llama.cpp sobre una NVIDIA L40S, por lo que con esa cuantización concreta el modelo base cabe en una GPU profesional de 48 GB.
- GPU recomendadas: NVIDIA L40S (usada en las evaluaciones), una GPU NVIDIA SM120 para Basalt, y en general cualquier GPU NVIDIA con espacio para el modelo, el contexto y el espacio de trabajo según la guía de instalación.
- GPU de consumo: no confirmado; la documentación no detalla si cabe en tarjetas como RTX 4090. La inclusión de la cuantización Q4_K_M en las evaluaciones sugiere que un usuario con suficiente VRAM podría desplegarlo con llama.cpp, pero el documento no lo afirma.
- Opciones de despliegue: llama.cpp (`lptune serve qwen4 -m /path/to/model.gguf`), vLLM (`lptune serve vllm`), Basalt (`lptune serve basalt`), OpenCode (`lptune serve qwen4 --opencode`) y cualquier backend que cargue la arquitectura recurrente Qwen4-35B.
- Requisitos de entorno: Python 3.11 o superior y una GPU NVIDIA.
- Latencia y throughput: la edición LPTune por sí sola tiene una mediana de 0,255 ms en NVIDIA L40S; en la evaluación global el tiempo total bajó de 4h 02m 53s a 2h 20m 45s (42,1 % menos) para el mismo conjunto de 100 casos.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información proporcionada más allá del propio modelo base Qwen4-35B-A3B. La comparativa natural es la del modelo base sin adaptador (Native) frente a LPTune, cuyos datos figuran en la tabla de benchmarks.

| Modelo | Base | Licencia | Adaptador | Ahorro de tokens (agregado) | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Native) | — | No disponible | No | — | Referencia sin LPTune en la evaluación del autor |
| LPTune-Qwen4-35b-Efficient | Qwen4-35B-A3B | Apache 2.0 | Sí (pesos sin cambios) | 37,0 % menos tokens, 42,1 % menos tiempo | Conjunto de 100 casos, 28 issues, llama.cpp Q4_K_M, L40S |

## Limitaciones y advertencias

- Los pesos base no se modifican; la calidad debe medirse frente al modelo nativo, y en la evaluación publicada LPTune supera al nativo por un margen de un solo caso (64/100 frente a 63/100), y en el esfuerzo High queda por detrás (18/28 frente a 19/28).
- La evaluación la publica el propio autor con datos de un conjunto de 28 issues; no se dispone de una validación independiente ni de resultados en MMLU, HumanEval o GSM8K.
- El recuento de parámetros no está verificado y el repositorio no debe usarse para inferir tamaño de pesos o VRAM.
- No se han declarado idiomas soportados ni longitud de contexto; conviene asumir las limitaciones del modelo base y verificar ambos extremos en producción.
- La edición de LPTune depende de la arquitectura recurrente Qwen4-35B (30 capas Gated DeltaNet); otros modelos o modelos Qwen4 sin esa arquitectura no son compatibles.
- El caching de prompt puede requerir un prefill completo si cambia el prefijo, el prompt es corto o se ha desalojado el punto de control.
- La instalación requiere Python 3.11 o superior y una GPU NVIDIA; con Basalt, el motor puede compilarse localmente en la primera ejecución.
- Licencia Apache 2.0 en el adaptador; es necesario revisar por separado la licencia del modelo base Qwen4-35B-A3B antes de uso comercial en producción.
- El riesgo de alucinación no se cuantifica en la documentación; se recomienda mantener validación humana y tests automatizados en el caso de uso agéntico.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de LPTune: https://latentport.com/lptune
- Sitio corporativo: https://latentport.com
- Runtime (release lptune-v1.3.0): https://github.com/LatentPort/latentport/releases/tag/lptune-v1.3.0
- Guía de instalación: https://github.com/LatentPort/latentport/blob/lptune-v1.3.0/docs/lptune/README.md
- Guía de instalación (rama principal): https://github.com/LatentPort/latentport/blob/main/docs/lptune/README.md
- Integración con Basalt: https://github.com/LatentPort/latentport/tree/lptune-v1.3.0/integrations/basalt
- Datos de evaluación: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/blob/main/evaluation.csv
- Contacto: simon@latentport.com
