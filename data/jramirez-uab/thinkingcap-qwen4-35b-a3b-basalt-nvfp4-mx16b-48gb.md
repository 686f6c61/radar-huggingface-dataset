# JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB es un pack de cuantización experimental publicado por el usuario JRamirez-UAB sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, un ajuste fino Apache-2.0 de Qwen/Qwen4-35B-A3B. El pack está pensado para ejecutarse con Basalt, un motor de inferencia exclusivo para GPUs Blackwell, y su objetivo declarado es servir un agente local de administración de sistemas Linux (opencode con tool calling) en castellano para un departamento de TI universitario.

La particularidad técnica del pack es una receta de cuantización mixta: los expertos enrutados usan NVFP4, salvo los de las capas 16-31, que se guardan en MXFP8 tras redondear una sola vez desde BF16 (la ablación del autor mostró que esas capas concentran la mayor parte del error de cuantización). Las proyecciones densas y la cabeza van en INT8, la hiperconexión en fp8 y el drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) está embebido para decodificación especulativa MTP 8. El pack ocupa 26,9 GiB y no incluye la tabla n-gram PLE, que vive fuera y se sirve mediante service-ple o `ple_file`.

El resultado declarado es un KLD de 0,0594 frente al modelo BF16 sobre 417 conversaciones retenidas (204.170 tokens de respuesta, top-256) y un ratio de perplejidad de 1,034×. Con esas cifras, una única GPU Blackwell de 48 GB (clase RTX 5000) mantiene los expertos residentes y sirve sesiones de 524.288 tokens con visión y MTP 8. El autor advierte que el pack es experimental y que su servicio en producción migró posteriormente al pack NVFP4 plano sobre Basalt 0.7.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (hereda la de Qwen4-35B-A3B), con hiperconexión fp8 y drafter DFlash2 embebido |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 524.288 tokens por sesión |
| Tipos de cuantizacion | Expertos NVFP4; capas 16-31 de expertos en MXFP8; proyecciones densas y cabeza en INT8; hiperconexión fp8; KV cache int8 |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Pack propietario `.basalt` (28.904.408.350 bytes; 26,9 GiB), sin tabla n-gram incluida |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B activos, según la nomenclatura A3B del nombre. Sobre esa base, el pack introduce una cuantización selectiva por capas: los expertos enrutados se almacenan en NVFP4, excepto los de las capas 16-31, que se redondean una sola vez desde BF16 a MXFP8 porque la ablación del autor indica que concentran el mayor error de cuantización. Las proyecciones densas y la cabeza de salida van en INT8 y la hiperconexión en fp8. El drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) está embebido en el pack para decodificación especulativa con MTP 8.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor sí indica que sus trazas de calibración incluyen conversaciones reales de sysadmin y agente en castellano, y que el ajuste fino ThinkingCap reduce un 29 % los tokens de salida frente al modelo base manteniendo la misma plantilla de chat. La tabla n-gram PLE (41 GB en BF16) no forma parte del pack: se sirve externamente mediante service-ple o mediante `ple_file` de Basalt, con un parche (`basalt-073-ple.diff`) que añade la tabla externa, la ruta de visión con tabla externa y un `convert.py` sin tabla.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de hasta 524.288 tokens por sesión.
- Tool calling y function calling, orientado a agentes de administración de sistemas (opencode).
- Razonamiento multi-paso para tareas de agente (planificación, ejecución de comandos, iteración).
- Capacidades de visión (pipeline image-text-to-text, visión dinámica).
- Decodificación especulativa MTP 8 mediante el drafter DFlash2 embebido.
- Soporte multilingüe limitado a castellano e inglés.
- Modo de pensamiento heredado del ajuste ThinkingCap, con reducción del 29 % de tokens de salida según los benchmarks del autor del fine-tune.
- Integración con la tabla n-gram PLE externa compartida entre packs Qwen4 en la misma máquina.

## Casos de uso

- Agente local de administración de sistemas Linux: el caso de uso declarado por el autor; el modelo se integra con opencode mediante tool calling para ejecutar comandos, leer logs y diagnosticar incidencias en un departamento de TI universitario, con sesiones largas gracias a los 524.288 tokens de contexto.
- Automatización de tareas de sysadmin en castellano: la calibración incluye trazas reales de sysadmin en español, lo que reduce el sesgo de cuantización en ese dominio frente a recetas genéricas.
- Asistencia técnica con capturas de pantalla: la ruta de visión dinámica permite adjuntar imágenes de terminales, paneles de monitorización o interfaces de error y razonar sobre ellas en la misma conversación.
- Despliegue en una única GPU de 48 GB: al mantener los expertos residentes en 26,9 GiB, permite servir hasta 8 sesiones concurrentes con KV int8 en una RTX 5000 Blackwell, sin infraestructura multi-GPU.
- Análisis de documentos largos y conversaciones extensas: la ventana de 524.288 tokens sirve para revisar manuales, configuraciones o hilos de incidencia completos sin truncar.
- Evaluación de recetas de cuantización: el pack y sus parches permiten reproducir la ablación por capas (MXFP8 en 16-31 frente a NVFP4 plano) y medir KLD contra BF16 en dominios propios.
- Prototipado de agentes con decodificación especulativa: el drafter DFlash2 embebido y MTP 8 permiten medir latencia y throughput en Basalt antes de pasar a producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio frente a BF16 (top-256, 417 conversaciones, 204.170 tokens) | 0,059447 ± 0,003215 |
| KLD mediana | 0,0003 |
| KLD p90 | 0,138 |
| KLD p99 | 0,98 |
| Posiciones que conservan el mismo token top-1 | 94,1 % |
| Ratio de perplejidad frente al base | 1,034× |
| Ablación: todo MXFP8 (36 GiB) | KLD 0,0459 |
| Ablación: capas 16-31 en MXFP8 (26,9 GiB, este pack) | KLD 0,0594 |
| Ablación: capas 24-31 en MXFP8 (30 GiB) | KLD 0,0557 |
| Ablación: capas 16-23 en MXFP8 | KLD 0,0638 |
| Ablación: NVFP4 en todas las capas | KLD 0,0733 |
| KLD con Basalt 0.7.3 (parche recomendado) | 0,0595 |
| Throughput de prefill (RTX PRO 6000 Server 96 GB a 300 W, Basalt 0.7.2) | aproximadamente 22k tok/s |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este pack.

## Requisitos de hardware

- VRAM estimada: 26,9 GiB de pack más KV cache int8 para 524.288 tokens por sesión; el autor indica que no cabe en GPUs de menos de 48 GB.
- GPU recomendadas: NVIDIA RTX 5000 Blackwell de 48 GB (configuración de producción) y NVIDIA RTX PRO 6000 Blackwell Server de 96 GB a 300 W (banco de pruebas).
- Cabe en GPU de consumo de clase profesional Blackwell de 48 GB; no cabe en GPUs de consumo de 24 GB o menos.
- Solo funciona en GPUs Blackwell; el motor Basalt no soporta otras generaciones.
- Opciones de despliegue: Basalt 0.7.2 con el parche `basalt-ple.diff` o Basalt 0.7.3 con el parche recomendado `basalt-073-ple.diff`; la tabla PLE se sirve con service-ple o `ple_file`.
- Latencia y throughput: prefill de aproximadamente 22k tok/s en RTX PRO 6000 Server a 300 W con Basalt 0.7.2; el autor no publica cifras de decodificación ni de latencia por token en producción.
- Almacenamiento: el pack ocupa 28.904.408.350 bytes y la tabla PLE externa 41 GB adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD frente a BF16 | Tamano del pack | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (NVFP4 + MXFP8 capas 16-31) | 35B totales / ~3B activos | 524.288 | 0,0594 | 26,9 GiB | Apache-2.0 | Hugging Face, 60 descargas |
| ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-48GB | 35B totales / ~3B activos | 524.288 | 0,0733 | no disponible | Apache-2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB | 35B totales / ~3B activos | 524.288 | 0,0580 | 20,8 GiB | Apache-2.0 | Hugging Face |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | referencia | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Pack experimental y no oficial: no es un lanzamiento de Qwen, BottleCap AI ni RadixArk; el autor lo etiqueta explícitamente como EXPERIMENTAL.
- Solo funciona en GPUs Blackwell y con el motor Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere la tabla PLE externa de 41 GB (repo complementario) y los parches de Basalt; sin ellos el pack no funciona correctamente.
- El autor reporta que Basalt 0.7.2 abortó 3 veces en 21 horas con este pack en producción, motivo por el que migró al pack NVFP4 plano sobre 0.7.3.
- Los números de calidad (KLD, PPL) se midieron sobre conversaciones de sysadmin en castellano; el rendimiento en otros dominios o idiomas puede diferir.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de fidelidad factual en la información disponible.
- Idiomas soportados limitados a castellano e inglés; no se declaran capacidades en otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y el estado experimental desaconseja producción sin validación propia.
- La información disponible no incluye sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de la tabla PLE: https://huggingface.co/datasets/JRamirez-UAB/Qwen4-35B-A3B-PLE-BF16
- Pack alternativo EXL3 4.0 bpw: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB
- Pack alternativo NVFP4 plano: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-48GB
- Motor Basalt: https://github.com/jesdga95/basalt
