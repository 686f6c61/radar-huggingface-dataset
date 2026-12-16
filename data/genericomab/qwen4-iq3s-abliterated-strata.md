# genericomab/qwen4-iq3s-abliterated-strata

## Resumen

`genericomab/qwen4-iq3s-abliterated-strata` es un repositorio de pesos GGUF derivado de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) de 35.037.607.040 parámetros totales, en su variante abliterated y cuantizada con GSQ-RCO en formato IQ3_S. Lo publica el usuario `genericomab` y no es un modelo nuevo: es el GGUF de SC117 (`SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF`) reorganizado en el layout que el motor Strata genera en su primera carga, con el objetivo de eliminar ese paso de preparación.

Su relevancia es operativa, no de calidad: en entornos que arrancan con disco vacío en cada sesión, como Google Colab, el autor reporta una reducción del arranque en frío de 235 s a 154 s en una NVIDIA L4 (24 GB de VRAM, 53 GB de RAM) con Strata 0.2.32. El repositorio ocupa 18,5 GB e incluye el tronco de 40 capas, la capa de borrador MTP para decodificación especulativa, un perfil de uso de expertos y el pack de tensores no-expertos, pero no incluye la tabla n-gram (PLE) obligatoria ni el proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa MTP para decodificación especulativa |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO); tensores no-expertos parcialmente en BF16; tabla n-gram en Q8_0 (no incluida); proyector de visión en BF16 (no incluido) |
| Idiomas soportados | en, zh, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout preparado para Strata, no drop-in para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre él se aplicó una cuantización GSQ-RCO (métodos descritos en arXiv:2604.18556 y arXiv:2605.00649) en IQ3_S, seguida de una abliteration realizada por SC117 que reduce los rechazos del modelo original. El repositorio de `genericomab` no entrena ni recuantiza nada: reorganiza los tensores en el layout que Strata espera, dividiendo tensores fusionados según su formato interno y separando el tronco de 40 capas, la capa MTP de borrador y el perfil de expertos.

La innovación técnica destacable es la decodificación especulativa mediante la capa MTP (`prepared/mtp-rt-blk40/`, 0,52 GB) y el uso de un perfil de uso de expertos (`expert-profile-40x256.bin`, 82 KB) para llenar la caché de GPU. El modelo depende de una tabla n-gram (PLE) externa de 21,76 GB (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`, de ISTA-DASLab) sin la cual no funciona, y de un proyector de visión BF16 de 0,9 GB para entrada de imágenes.

## Capacidades

- Generación de texto conversacional en inglés, chino y español.
- Razonamiento y matemáticas heredados de Qwen4-35B-A3B (sin evaluaciones publicadas en esta copia).
- Capacidad multimodal de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (no incluido en el repo; debe descargarse aparte).
- Decodificación especulativa con capa MTP, con throughput reportado de 102-135 tok/s en generación y 2.300-2.500 tok/s en lectura de prompts de 13-15K tokens sobre una L4.
- Modo conversacional multi-turno con contexto largo (el autor reporta prompts de 13-15K tokens procesados).
- Comportamiento abliterated: menor tasa de rechazo que el Qwen4 original.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Ejecución en Google Colab con disco efímero: el repositorio está pensado para `colab-qwen4-strata`, que lo descarga por defecto y evita la preparación de 169 s, reduciendo el arranque en frío a 154 s en una L4.
- Prototipado rápido de asistentes conversacionales en entornos sin GPU dedicada: con 24 GB de VRAM en una L4 y la cuantización IQ3_S, permite cargar un MoE de 35B en hardware de consumo profesional.
- Evaluación de decodificación especulativa con MTP: la capa de borrador incluida permite medir ganancias de throughput (102-135 tok/s reportados) frente a generación autoregresiva estándar.
- Investigación sobre modelos abliterated: útil para estudiar tasas de rechazo reducidas y comportamiento en dominios sensibles, con la advertencia de revisar manualmente las respuestas.
- Procesamiento de prompts largos: los 2.300-2.500 tok/s de lectura de prompts de 13-15K tokens lo hacen adecuado para tareas de resumen o análisis de documentos extensos en sesiones de Colab.
- Inferencia multimodal con el proyector de visión externo: añadiendo `mmproj-Qwen4-35B-A3B-BF16.gguf` se habilita entrada de imágenes para tareas de descripción o extracción de información visual.
- Integración en pipelines Strata sobre máquinas con disco persistente: aunque no es el caso de uso principal, el layout preparado evita la reorganización de tensores en cada despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se corrieron benchmarks de calidad sobre esta copia, solo unas pocas preguntas de comprobación, y remite a las model cards originales para evaluaciones.

| Metrica | Original GGUF | Este repo |
|---|---|---|
| Descarga de archivos | 64 s | 72 s |
| Preparación del modelo | 169 s | 84 s |
| Tiempo hasta primera respuesta | 235 s | 154 s |

Mediciones del autor en una NVIDIA L4 (24 GB VRAM, 53 GB RAM) con Strata 0.2.32, una ejecución de cada uno; la velocidad de red altera estos números.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 18,5 GB en disco (16,13 GB de tronco, 0,52 GB de MTP, 1,88 GB de pack); con la tabla n-gram Q8_0 obligatoria de 21,76 GB, el conjunto completo supera los 40 GB de almacenamiento.
- GPU probada: NVIDIA L4 (24 GB VRAM, 53 GB RAM) en Google Colab, con Strata 0.2.32.
- Cabe en GPU de consumo de 24 GB si se gestiona la tabla n-gram en RAM/almacenamiento según el diseño de Strata; no se proporcionan datos para GPUs de menos VRAM.
- Opciones de despliegue: exclusivamente Strata 0.2.32 (engine 0.1.81) con el script `colab-qwen4-strata`; no es un reemplazo directo para llama.cpp, LM Studio ni instalaciones estándar de Strata.
- Latencia y throughput reportados: 102-135 tok/s en generación y 2.300-2.500 tok/s en lectura de prompts de 13-15K tokens, en una L4 con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genericomab/qwen4-iq3s-abliterated-strata | 35B totales / 3B activos | No disponible | Sin benchmarks de calidad; arranque 154 s en L4 | Apache 2.0 | Hugging Face, layout Strata |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Sin datos en la información | Apache 2.0 | Hugging Face, GGUF estándar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Sin datos en la información | Apache 2.0 | Hugging Face, GGUF estándar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Sin datos en la información | Apache 2.0 | Hugging Face, modelo base |

## Limitaciones y advertencias

- Atado a una configuración concreta: creado con Strata 0.2.32 (engine 0.1.81) y solo probado en una L4; otra versión puede requerir un layout distinto.
- Strata sigue comprobando el shard original comparando tamaño y primeros/últimos MiB con el sello; el sello de este repo se hizo con 32 bytes de padding (16.613.949.760 bytes), por lo que el GGUF sin modificar no coincide y Strata volvería a preparar el modelo. Los scripts de `colab-qwen4-strata` gestionan esto.
- No incluye la tabla n-gram (PLE) obligatoria de 21,76 GB: el modelo no funciona sin ella.
- No incluye el proyector de visión BF16 de 0,9 GB, necesario para entrada de imágenes.
- Sin benchmarks de calidad sobre esta copia, solo unas pocas preguntas de comprobación.
- Modelo abliterated: rechaza menos peticiones que el Qwen4 original; la responsabilidad de uso recae en el usuario y conviene revisar las respuestas importantes.
- No es un reemplazo directo para llama.cpp, LM Studio ni Strata estándar.
- Repositorio no oficial, sin afiliación con Qwen, ISTA-DASLab, SC117 ni el proyecto Strata.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genericomab/qwen4-iq3s-abliterated-strata
- Modelo base abliterated (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantización GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
- Scripts de Colab: https://github.com/PrivacyPolicy404/colab-qwen4-strata
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
