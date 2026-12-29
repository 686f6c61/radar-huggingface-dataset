# latentport/LPTune-Qwen4-35b-Efficient

## Resumen

LPTune-Qwen4-35b-Efficient es un adaptador de edición en tiempo de inferencia (no un ajuste fino de pesos) desarrollado por LatentPort para el modelo Qwen4-35B-A3B. Su objetivo es reducir el número de tokens de salida y el tiempo de ejecución de agentes de programación sin modificar los pesos del modelo base: tras muestrear el primer token, aplica un ajuste aprendido sobre la memoria recurrente en 30 capas Gated DeltaNet antes de continuar la generación.

La propuesta es relevante ahora porque el coste de los agentes de código basados en modelos Qwen4-35B-A3B crece con la longitud de las respuestas (razonamiento, tool calling y trazas multi-paso). Según la model card, el adaptador consigue un 37,0% menos de tokens de salida y un 42,1% menos de tiempo en 100 evaluaciones emparejadas sobre 28 issues de GitHub, sin cambios en los pesos, con una función de edición de mediana 0,255 ms en una NVIDIA L40S.

Se distribuye como repositorio de 0,1 GB en formato safetensors, con licencia Apache 2.0 y soporte de despliegue mediante el runtime `lptune` sobre llama.cpp, vLLM y Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre arquitectura recurrente híbrida Qwen4-35B-A3B (30 capas Gated DeltaNet según la model card) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con cualquier cuantización soportada por el backend; evaluación realizada sobre Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador opera sobre el modelo base Qwen/Qwen4-35B-A3B mediante una edición única de la memoria recurrente. El flujo descrito en la model card es: Qwen4 procesa el prompt y muestrea el primer token de salida con normalidad; justo antes de procesar ese token, LPTune actualiza la memoria recurrente en 30 capas Gated DeltaNet; a partir de ahí el modelo genera el resto de la respuesta con sus pesos originales y sin más llamadas al adaptador. El KV cache de atención y el historial de convolución no se modifican.

Los detalles de entrenamiento del adaptador (número de ejemplos, composición del dataset, técnicas de ajuste, RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que la misma variante del adaptador para Qwen4-35B-A3B opera con los niveles de esfuerzo Off, Low, High y XHigh, y que la intensidad de la edición es configurable (`--lptune-strength`, por defecto 1.0, con 0 para no alterar el estado).

## Capacidades

- Generación de código y resolución de issues de GitHub: evaluación sobre 28 issues distintos con pruebas automáticas.
- Agentes de programación multi-paso: gestión de reasoning effort (Off, Low, High, XHigh) y secuencias de tool calling.
- Function calling y tool calling: las evaluaciones registran las llamadas a herramientas y su integración en el flujo del agente.
- Reducción de tokens de salida: ajuste de la memoria recurrente tras el primer token para acortar trazas de razonamiento y tool calls.
- Compatibilidad con cuantizaciones y formatos de peso: el adaptador actúa sobre la memoria viva, no sobre los pesos, y funciona independientemente del formato de cuantización del modelo base.
- Prompt caching: activado por defecto en llama.cpp, vLLM y Basalt (LPTune 1.3.0), reutilizando prefijos exactos del prompt.
- Integración con clientes compatibles con OpenAI: servidor en `http://127.0.0.1:8000/v1` con nombre de modelo `qwen4`.
- Capacidades específicas del modelo base (multilingüe, visión, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código autónomos en CI/CD: desplegar `lptune serve qwen4` o `lptune serve vllm` para que un agente resuelva issues de GitHub con pruebas automáticas; la reducción del 37,0% de tokens de salida abarata las ejecuciones repetidas por issue y por nivel de esfuerzo.
- Integración en editores y asistentes de código: conectar OpenCode mediante `lptune serve qwen4 --opencode` y aprovechar la API compatible con OpenAI en `127.0.0.1:8000/v1` sin cambiar el cliente.
- Ejecución local en una sola GPU: usar un GGUF propio con `lptune serve qwen4 -m /path/to/model.gguf` sobre llama.cpp en un equipo con NVIDIA L40S u otra GPU con memoria para modelo, contexto y espacio de trabajo.
- Servidores vLLM en producción: emplear `lptune serve vllm -m org/model` para servir Qwen4-35B-A3B con prompt caching activado por defecto y reducir el tiempo total de las trazas de agente (42,1% menos tiempo medido en la evaluación).
- Reducción de coste por token en APIs de agente: en flujos con tarificación por token de salida, el ajuste de memoria reduce los tokens generados por éxito de 19.642 a 12.172 en la evaluación combinada, lo que baja el coste de tareas de razonamiento y tool calling.
- Ajuste fino del comportamiento por caso: usar `--lptune-strength 0.5` o valores intermedios para moderar la edición cuando se requiere un equilibrio entre ahorro de tokens y conservación del comportamiento nativo.
- Evaluación reproducible de agentes: ejecutar los mismos issues con LPTune y sin él usando `evaluation.csv` como referencia para medir tokens por éxito y latencias en el hardware propio.

## Benchmarks y rendimiento

Evaluación completa declarada en la model card: 100 evaluaciones emparejadas en 28 issues distintos de GitHub, con Qwen4-35B-A3B Q4_K_M en llama.cpp sobre una NVIDIA L40S, intensidad 1.0 y un intento por issue y nivel de esfuerzo. Una prueba se considera superada si las pruebas automáticas del issue pasan.

| Thinking | Sistema | Aprobadas | Tasa de éxito | Tokens totales | Tokens por éxito | Tool calls | Tiempo total | Ahorro de tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Off | Native | 8/16 | 50,0% | 57.857 | 7.232 | 132 | 37m 40s | — |
| Off | LPTune | 9/16 | 56,3% | 38.139 | 4.238 | 119 | 11m 10s | 34,1% |
| Low | Native | 18/28 | 64,3% | 152.239 | 8.458 | 106 | 28m 17s | — |
| Low | LPTune | 18/28 | 64,3% | 55.144 | 3.064 | 76 | 11m 07s | 63,8% |
| High | Native | 19/28 | 67,9% | 315.187 | 16.589 | 99 | 53m 46s | — |
| High | LPTune | 18/28 | 64,3% | 192.248 | 10.680 | 97 | 33m 56s | 39,0% |
| XHigh | Native | 18/28 | 64,3% | 712.185 | 39.566 | 149 | 2h 03m 11s | — |
| XHigh | LPTune | 19/28 | 67,9% | 493.489 | 25.973 | 130 | 1h 24m 32s | 30,7% |
| Todos | Native | 63/100 | 63,0% | 1.237.468 | 19.642 | 486 | 4h 02m 53s | — |
| Todos | LPTune | 64/100 | 64,0% | 779.020 | 12.172 | 422 | 2h 20m 45s | 37,0% |

Medición del coste del adaptador: la función de edición se ejecutó con una mediana de 0,255 ms en 423 llamadas registradas en los dos paneles de programación más grandes sobre NVIDIA L40S, excluyendo el procesamiento del prompt y la generación.

## Requisitos de hardware

- VRAM para el modelo base: no disponible en la información proporcionada; los requisitos deben calcularse a partir de Qwen4-35B-A3B y la cuantización elegida (la evaluación usó Q4_K_M).
- VRAM del adaptador: el repositorio ocupa 0,1 GB; el peso del adaptador en memoria no se detalla.
- GPU evaluada: NVIDIA L40S (llama.cpp, Qwen4-35B-A3B Q4_K_M, edit median 0,255 ms).
- GPU soportada para Basalt: una NVIDIA SM120; el primer arranque puede compilar el motor fijado localmente.
- Requisitos generales: Python 3.11+ y una GPU NVIDIA con memoria suficiente para el modelo, el contexto y el espacio de trabajo.
- Cabe en GPU de consumo: no disponible; la model card no confirma tamaños de VRAM para GPUs de consumo.
- Opciones de despliegue: llama.cpp (con flags `--lptune`), vLLM (`lptune serve vllm`), Basalt (`lptune serve basalt`) y el runtime propio `lptune serve qwen4`.
- Prompt caching: activado por defecto en llama.cpp, vLLM y Basalt con LPTune 1.3.0, siempre que el servidor permanezca activo y se envíe la conversación completa en cada turno.
- Latencia y throughput: tiempo total agregado 4h 02m 53s (Native) frente a 2h 20m 45s (LPTune); latencia por token y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (modelo base) | Modelo | No disponible | No disponible | 63/100 superadas en la misma evaluación | No disponible | Hugging Face, referencia del adaptador |
| LPTune-Qwen4-35b-Efficient | Adaptador | No disponible (repo de 0,1 GB) | No disponible | 64/100 superadas; 37,0% menos tokens de salida | Apache 2.0 | Hugging Face, 302 descargas y 25 likes en el momento de la consulta |
| Alternativas de modelos o adaptadores para eficiencia en inferencia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible se limita a la ejecución nativa frente a la ejecución con LPTune sobre el mismo modelo base y la misma cuantización; no hay datos publicados en la información proporcionada frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sinificar info de seguridad o sesgos: no disponible en la información proporcionada; cabe esperar los sesgos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no evaluado en la información proporcionada; el adaptador no evita errores de razonamiento, solo reduce tokens de salida.
- Cambios por nivel de esfuerzo: en High, LPTune obtuvo 18/28 frente a 19/28 del nativo, aunque con un 39,0% menos de tokens y menos tiempo; la calidad no es monotónicamente mejor en todos los niveles.
- Dependencia de backends concretos: requiere el runtime `lptune` y versiones actuales de las integraciones de llama.cpp/vLLM/Basalt; tras actualizar LPTune hay que reconstruir los motores instalados manualmente.
- Prompt caching: un prefijo de prompt cambiado, un prompt corto o un checkpoint expulsado pueden forzar un prefill completo.
- Compatibilidad del modelo base: solo está indicado para la arquitectura recurrente de Qwen4-35B (y variantes/ cuantizaciones de Qwen4-35B); no se declara soporte para otras familias.
- Soporte de idiomas y de contexto: no documentado; no se debe asumir comportamiento multilingüe sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propios términos que deben comprobarse por separado.
- Hardware: la evaluación se realizó solo en NVIDIA L40S y el soporte Basalt se cita para NVIDIA SM120; no hay datos de rendimiento en otras GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del proyecto: https://latentport.com/lptune
- Página de LatentPort: https://latentport.com
- Contacto: mailto:simon@latentport.com
- Runtime (release lptune-v1.3.0): https://github.com/LatentPort/latentport/releases/tag/lptune-v1.3.0
- Guía de instalación (rama lptune-v1.3.0): https://github.com/LatentPort/latentport/blob/lptune-v1.3.0/docs/lptune/README.md
- Guía de instalación (rama main): https://github.com/LatentPort/latentport/blob/main/docs/lptune/README.md
- Integración Basalt: https://github.com/LatentPort/latentport/tree/lptune-v1.3.0/integrations/basalt
- Datos de evaluación: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/blob/main/evaluation.csv
- Banner del adaptador: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/resolve/main/lptune-banner.png
