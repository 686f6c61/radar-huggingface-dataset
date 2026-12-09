# chaoliangUNSW/MacJev-322M-4K-Laya

## Resumen

MacJev-322M-4K-Laya es un modelo de decisión compacto de 321,9 millones de parámetros, afinado por Chaoliang Yan (chaoliangUNSW) a partir del checkpoint base `convaiinnovations/laya`. No es un modelo generativo conversacional: recibe un estado observado y una pregunta con un conjunto de respuestas candidatas, y devuelve en una única pasada forward no autorregresiva una probabilidad calibrada para cada candidato. Está diseñado para agentes locales en macOS, donde el modelo clasifica, enruta llamadas a herramientas y verifica el estado de una tarea sin salir de la máquina.

La relevancia del modelo reside en su especialización: frente al checkpoint Laya del que parte, mejora la precisión en comprobaciones de sí/no sobre entradas de 2K–4K tokens del 31,0 % al 89,1 %, y reduce el error de calibración en entradas largas de 0,253 a 0,032. Con 4.096 tokens de ventana de entrada (1.024 reservados a la pregunta y las opciones) y licencia Apache 2.0, cubre un nicho poco atendido: la toma de decisiones fiable y con umbrales ajustables dentro de un agente que corre en local.

El autor lo mantiene como archivo histórico: la model card indica que se trata de una versión anterior basada en Laya (2026-09-23), que no usó salidas de Jev y que solo funciona con el runtime incluido en el propio repositorio; las versiones recomendadas actualmente son 2B v4 y 0.8B v3. El modelo soporta inglés y chino, y se distribuye en FP32 para PyTorch (CPU, MPS, CUDA), MLX FP32 para Apple silicon y GGUF F16 para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Laya), cabeza de decisión con scoring de candidatos en una pasada no autorregresiva |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrada total; 1.024 tokens para pregunta y opciones |
| Tipos de cuantizacion | FP32 (PyTorch y MLX); F16 (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch FP32), MLX FP32, GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint multilingüe Laya y se afina como modelo de decisión: en lugar de generar tokens, puntúa simultáneamente todos los candidatos de una pregunta en una sola pasada forward. La interfaz expone tres tipos de pregunta: Choice (elección entre opciones), Score (ordenación de opciones con puntuaciones) y Noul (comprobaciones de sí/no). Las opciones se definen en tiempo de petición, por lo que no hay que reentrenar ninguna cabeza clasificadora. Cada tipo de pregunta tiene su propia temperatura de calibración, ajustada sobre 6.000 decisiones de calibración independientes, de modo que la confianza declarada se corresponde con la precisión real.

El entrenamiento se apoya en 20.000 decisiones de macOS construidas a partir de trayectorias verificadas sobre archivos, Chrome, Word, Excel y PowerPoint, incluyendo casos de recuperación de errores, junto con decisiones de lenguaje general, tipadas y de reglas. La model card indica que las mejoras en entradas largas y en benchmarks públicos se replican en las tres semillas entrenadas de forma independiente, y que la release publicada es la semilla elegida a priori sobre datos de desarrollo. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Clasificación de texto y decisión de elección múltiple con probabilidades calibradas por candidato.
- Enrutamiento de llamadas a herramientas (tool routing) en agentes locales, seleccionando la herramienta o acción adecuada entre un conjunto definido en la petición.
- Comprobaciones de estado de tarea con preguntas de sí/no sobre observaciones largas (hasta 4.096 tokens).
- Ordenación de candidatos mediante el modo Score, útil para priorizar acciones.
- Procesamiento de entradas largas sin truncamiento silencioso: si la entrada supera el presupuesto, devuelve un error en lugar de recortar candidatos o evidencia.
- Multilingüe limitado a inglés y chino.
- No genera texto libre, no ejecuta acciones y no realiza llamadas a API: solo devuelve decisiones.
- Soporte de ejecución en CPU, Apple silicon (MPS) y CUDA mediante PyTorch, en Apple silicon mediante MLX y en llama.cpp mediante GGUF.

## Casos de uso

- Enrutamiento de herramientas en agentes de escritorio: el agente recoge el estado de la aplicación y las herramientas disponibles, y MacJev devuelve la probabilidad de cada herramienta candidata en una sola pasada, lo que permite elegir la acción con un umbral de confianza predefinido.
- Verificación de estado de tareas en automatizaciones de macOS: tras ejecutar un paso, el agente formula una pregunta de sí/no sobre si la tarea se completó correctamente, apoyándose en la calibración del modelo para decidir si continuar o reintentar.
- Automatización de ofimática: decisiones sobre archivos, Word, Excel y PowerPoint, un dominio presente explícitamente en los datos de entrenamiento, para seleccionar la siguiente operación sobre un documento.
- Clasificación de tickets o correos en local: con 4.096 tokens de contexto y probabilidades calibradas, se pueden etiquetar entradas largas sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Filtro de confirmación en pipelines de agentes: el modelo actúa como comprobador previo antes de una acción sensible, devolviendo una probabilidad que el orquestador compara con un umbral, manteniendo el ejecutor y la confirmación en el propio agente.
- Evaluación de recuperación en sistemas RAG: el modo Score permite ordenar fragmentos o respuestas candidatas según su adecuación a una pregunta, con puntuaciones comparables dentro de la misma petición.
- Procesamiento de texto en chino e inglés en el mismo flujo: clasificación bilingüe para aplicaciones que atienden a usuarios de ambos idiomas sin depender de un servicio en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre conjuntos de test reservados y con el mismo presupuesto de 4.096 tokens que el checkpoint Laya de partida:

| Tarea | Laya multilingüe | MacJev |
|---|---:|---:|
| Comprobaciones sí/no en entradas de 2K–4K tokens | 31,0 % | 89,1 % |
| Decisiones de reglas en entradas de 2K–4K tokens | 23,7 % | 44,7 % |
| Decisiones de reglas en entradas largas, todas las longitudes | 23,2 % | 39,7 % |
| Decisiones tipadas | 35,2 % | 42,2 % |
| Error de calibración en entradas largas (menor es mejor) | 0,253 | 0,032 |

Además, la model card reporta que, sobre 11.600 decisiones públicas de decisiones tipadas, Emotion y AG News, la precisión sube 1,5 puntos, con un intervalo de confianza del 95 % de 1,1 a 1,8. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 1,3 GB para los pesos (321,9 M de parámetros); en GGUF F16, alrededor de 0,65 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre para FP32; A100, H100 o RTX 4090 no son necesarias y quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU; también funciona en CPU.
- Apple silicon: soporte nativo vía MPS con PyTorch y vía MLX FP32 sin necesidad de PyTorch.
- Opciones de despliegue: runtime propio del repositorio (PyTorch), runtime MLX en el repositorio MLX, y llama.cpp `llama-server` (incluido el que viene con LM Studio) con el GGUF F16.
- Latencia y throughput: no disponibles en la información proporcionada; al ser una pasada forward única sin generación autorregresiva, la latencia esperada es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MacJev-322M-4K-Laya | 321,9 M | 4.096 tokens | Modelo de decisión (clasificación y scoring) | Apache 2.0 | Hugging Face, formatos PyTorch, MLX y GGUF |
| convaiinnovations/laya (base) | no disponible | 4.096 tokens (presupuesto equivalente) | Modelo multilingüe de base | no disponible | Hugging Face |
| JevStyle 0.8B v3 | 0,8 B (aproximado) | no disponible | Modelo de decisión de texto | no disponible | Paquete `jev-style`, pesos descargables |
| JevStyle 2B v4 | 2 B (aproximado) | 8.192 tokens (API alojada) | Modelo de decisión de texto e imágenes | no disponible | Paquete `jev-style`, API alojada |

La comparación con modelos de decisión alternativos de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una versión archivada: la model card recomienda las releases 2B v4 y 0.8B v3, y advierte de que el paquete `jev-style` no carga este modelo, solo el runtime incluido en el repositorio.
- No es un modelo conversacional ni generativo: no produce texto libre, no razona en varios pasos por sí mismo y no ejecuta acciones; el agente que lo integra debe aportar el ejecutor y la confirmación.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Entradas por encima de 4.096 tokens provocan un error; no hay truncamiento automático, lo que exige gestionar el presupuesto de contexto en el cliente.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades pueden ser poco fiables fuera de la distribución de entrenamiento (decisiones de macOS, lenguaje general, decisiones tipadas y de reglas); la calibración se ajustó sobre dominios concretos.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre trayectorias de macOS y datos públicos de Emotion y AG News, puede heredar sesgos de esos conjuntos.
- Licencia Apache 2.0, que permite uso comercial, pero la model card no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados.
- El autor declara no tener afiliación ni respaldo de TypeSafe; la procedencia del entrenamiento es específica de cada release.
- No se publican cifras de latencia ni throughput, lo que dificulta planificar despliegues con requisitos estrictos de tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaoliangUNSW/MacJev-322M-4K-Laya
- Versión MLX: https://huggingface.co/chaoliangUNSW/MacJev-322M-4K-Laya-MLX
- Versión GGUF: https://huggingface.co/chaoliangUNSW/MacJev-322M-4K-Laya-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Página de modelos JevStyle: https://jevstyle.com/models/
- Guía de instalación local: https://jevstyle.com/guides/run-locally/
- Guía de clasificación de texto en Python: https://jevstyle.com/guides/local-text-classification/
- Guía de enrutamiento local y Apple silicon: https://jevstyle.com/guides/local-decision-models/
- Casos de uso de decisiones visuales: https://jevstyle.com/use-cases/local-vision-decisions/
- Benchmark de enrutamiento bancario: https://jevstyle.com/benchmarks/banking-routing/
- Estado del servicio alojado: https://jevstyle.com/api/#service-status
- Health check de la API: https://api.jevstyle.com/healthz
