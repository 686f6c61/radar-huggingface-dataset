# agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF

## Resumen

Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF es una cuantización GGUF del modelo huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated, que a su vez es una versión "abliterated" (sin la dirección de rechazo en los pesos) del Qwen3.8-Flash-Next. El trabajo de abliteración es de huihui-ai; el repositorio lo publica agentionai, que se limita a codificar los pesos con su formato propietario de cuantización trellis (tipos TQK6/TQK7, TQ2_T y TQP5-7 según el tamaño). Se trata de un modelo experimental de la familia Qwen, con arquitectura híbrida de atención y atención lineal, y pipeline image-text-to-text (capacidades multimodales).

El dato de parámetros reales en safetensors es de 125.743.653.760 (aproximadamente 125,7 mil millones), lo que lo sitúa como un modelo de gran tamaño tipo MoE (los archivos se describen con expertos enrutados y compartidos). El repositorio ocupa 536,7 GB y ofrece tres clases de archivo (Gyro-S, Gyro-M, Gyro-L) pensadas para GPUs de 32 GB, 48 GB y 64 GB de memoria unificada respectivamente, con contexto de hasta 64k tokens. La licencia declarada es qwen-community-1.0, con la etiqueta `license: other`.

Su relevancia actual radica en que permite ejecutar un modelo de ~125B con capacidades multimodales y contexto largo en una sola GPU de 32 GB (Gyro-S usa 28,8 GiB a 64k de contexto), gracias a un esquema de cuantización agresivo. El coste es una divergencia KL notable frente al modelo original (0,397 en Gyro-S, 0,295 en Gyro-M, 0,164 en Gyro-L) y la necesidad de runtimes específicos: llama.cpp upstream todavía no carga estos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y atención lineal (según descripción de tensores: salidas de atención, atención lineal y proyecciones down de expertos compartidos y enrutados); MoE con expertos compartidos y enrutados |
| Parametros totales | 125.743.653.760 (~125,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64k tokens (configuración de referencia de los archivos) |
| Tipos de cuantizacion | Trellis: TQK6/TQK7 (Gyro-S), TQ2_T (Gyro-M), TQP5-7 (Gyro-L); sufijos de archivo TQ1_0, TQ2_0, TQ3_0 como clase de tamaño |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (con MTP draft y proyector de visión mmproj-F16 opcionales) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que combina capas de atención estándar y de atención lineal, e incluye un proyector de visión (mmproj) para entrada image-text-to-text. La abliteración de huihui-ai modifica únicamente los tensores que escriben en el residual stream: en Gyro-S y Gyro-M (v1) son 144 de 1.224 tensores (salidas de atención y atención lineal, y proyecciones down de expertos compartidos y enrutados); en Gyro-L (v2) son 96 tensores (salidas de atención y atención lineal, y proyecciones down de los expertos compartidos), con los expertos enrutados idénticos a los del modelo Gyro original. El resto de tensores es byte-idéntico a los archivos Gyro.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable es el esquema de cuantización trellis propietario de agentionai, que permite comprimir un modelo de ~125B a 28,8 GiB para 64k de contexto, junto con soporte de decodificación especulativa mediante un draft MTP (mtp-Qwen3.8-Flash-Next-draft.gguf) y capacidades multimodales vía proyector de visión.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Procesamiento image-text-to-text: entrada de imágenes junto con texto mediante el proyector mmproj-F16.
- Razonamiento y generación de código (el modelo card menciona que la abliteración "cuesta poco en texto técnico y código", medido por KL divergence).
- Decodificación especulativa con draft MTP para acelerar la inferencia.
- Contexto largo de hasta 64k tokens.
- Modelo "uncensored": la abliteración elimina la mayor parte de los rechazos del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (el ecosistema agentionai incluye un agente de código llamado Marshall, pero no se detalla su integración con este modelo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local con GPU de 32 GB: el archivo Gyro-S cabe en 28,8 GiB a 64k de contexto, lo que permite ejecutar un modelo de ~125B para autocompletado, refactorización y explicación de código sin depender de la nube.
- Análisis de documentos técnicos largos: con 64k tokens de contexto se pueden procesar manuales, informes o bases de código extensas en una sola pasada, manteniendo coherencia entre secciones.
- Procesamiento de imágenes con texto (image-text-to-text): descripción de capturas, extracción de información de diagramas o lectura de documentación escaneada usando el proyector mmproj-F16 junto con el modelo.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve para estudiar el efecto de eliminar la dirección de rechazo en los pesos, comparando su comportamiento con el modelo original.
- Despliegue en estaciones de trabajo con memoria unificada (Strix Halo, 64 GB): el archivo Gyro-L (50,21 GiB de pesos) permite mayor calidad (KLD 0,164) en hardware sin GPUs discretas de gran VRAM.
- Generación de contenido sin restricciones de rechazo en entornos controlados: útil para pruebas de robustez, red teaming o generación de texto creativo donde los filtros del modelo base interfieren.
- Servicio de inferencia local con API compatible con endpoints: el contenedor de agentionai expone un servidor en http://localhost:8080 que las aplicaciones pueden consumir como backend conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de divergencia KL frente al modelo original y de memoria:

| Archivo | Memoria GPU (64k contexto) | KLD vs modelo original |
|---|---:|---:|
| Gyro-S-abliterated-TQ1_0.gguf | 28,8 GiB | 0,397 |
| Gyro-M-abliterated-TQ2_0.gguf | ~37 GiB | 0,295 |
| Gyro-L-abliterated-TQ3_0.gguf | 50,21 GiB (pesos) | 0,164 |

## Requisitos de hardware

- VRAM estimada: 28,8 GiB para Gyro-S a 64k de contexto; ~37 GiB para Gyro-M; 50,21 GiB de pesos para Gyro-L.
- GPUs recomendadas: tarjetas de 32 GB (Gyro-S), 48 GB o 2×24 GB (Gyro-M), y máquinas con 64 GB de memoria unificada tipo Strix Halo (Gyro-L).
- Cabe en GPU consumer de gama alta: una GPU de 32 GB ejecuta Gyro-S; una de 24 GB no cubre los requisitos indicados para ninguno de los archivos.
- Opciones de despliegue: Strata 0.2.0 o superior (NVIDIA, AMD RX 7000 / RX 9000 / R9700), halo-box/strix-llama.cpp master (AMD Strix Halo; CPU, Vulkan, HIP) y agentionai/llama.cpp (CPU, Vulkan, CUDA). Gyro-L requiere los tipos pair-trellis: agentionai/llama.cpp o la rama agentionai-group/strata `main`. llama.cpp upstream no puede cargar estos archivos todavía. Hay contenedor Docker con agentionai/llama.cpp (Vulkan; CUDA compilado manualmente).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria para 64k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gyro-abliterated (este) | ~125,7B | 64k | 28,8 GiB (S) / ~37 GiB (M) / 50,21 GiB (L) | qwen-community-1.0 | GGUF en HF; requiere runtimes específicos |
| agentionai/Qwen3.8-Flash-Next-Gyro-GGUF (sin abliterar) | ~125,7B | 64k | misma clase de tamaños | qwen-community-1.0 | GGUF en HF; mismos runtimes |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated (original) | ~125,7B | no disponible | no disponible | no disponible | safetensors en HF |

Las alternativas comparables en la información disponible son las versiones sin cuantizar o sin abliterar del mismo modelo base; no se proporcionan datos de otros modelos de la misma categoría para comparar rendimiento.

## Limitaciones y advertencias

- La abliteración elimina la mayor parte de los rechazos del modelo: puede generar contenido dañino, ofensivo o inseguro sin filtros, y no debe desplegarse en producción orientada al público sin moderación externa.
- Divergencia KL significativa frente al modelo original (0,397 en Gyro-S), lo que implica degradación de calidad respecto al modelo sin cuantizar, especialmente en el archivo más comprimido.
- llama.cpp upstream no carga estos archivos; el despliegue queda atado a runtimes específicos (Strata, strix-llama.cpp, agentionai/llama.cpp), lo que reduce la portabilidad y el soporte de la comunidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en la información disponible; el modelo base es de tipo conversacional y la cuantización agresiva puede aumentar los errores.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin evaluación previa.
- Restricciones de licencia: la licencia qwen-community-1.0 (etiqueta `license: other`) puede imponer condiciones al uso comercial; debe revisarse el texto completo antes de desplegar.
- Modelo marcado como experimental: los autores no garantizan estabilidad ni soporte a largo plazo.
- El repositorio ocupa 536,7 GB, lo que exige planificación de almacenamiento y ancho de banda para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Modelo base v2 GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Gyro card (guía completa): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Web de agentionai: https://www.agention.ai/
- Agente de código Marshall: https://marshall.agention.ai
- Runtime Strata: https://github.com/Niko1221/Strata
- Runtime strix-llama.cpp: https://github.com/halo-box/strix-llama.cpp
- llama.cpp de agentionai: https://gitlab.com/agentionai-group/llama.cpp
- Rama Strata de agentionai: https://gitlab.com/agentionai-group/strata/-/tree/main
