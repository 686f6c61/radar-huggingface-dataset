# FrugalSDCPP/Wan2.2-14B-INT8-INT4

## Resumen
Wan2.2-14B-INT8-INT4 es una reempaquetado cuantizado de los modelos Wan 2.2 de generación de vídeo de 14B parámetros (Wan-AI), publicado por FrugalSDCPP en formato compatible con `stable-diffusion.cpp`. Incluye variantes INT8 e INT4 de los dos flujos del modelo (image-to-video y text-to-video), permitiendo generar vídeos cortos de 2 a 3 segundos en GPUs de consumo con 8 GB de VRAM, algo inviable con los pesos fp16 originales (28,58 GB por fichero). La relevancia actual reside en que democratiza el acceso a un modelo de difusión de vídeo de última generación en hardware asequible, con cuantizaciones derivadas directamente de los pesos fp16 originales y no de copias fp8 previamente comprimidas. La arquitectura subyacente es de difusión con dos etapas de ruido (high noise / low noise) y codificador de texto umT5-XXL; el contexto y los idiomas no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video con dos etapas (high noise / low noise), modelo base Wan 2.2 14B |
| Parametros totales | 14B (por etapa; el modelo base se compone de dos mitades) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, INT4 (y mixta, segun FrugalSDCPP) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout `comfy_quant` de ComfyUI) |
| Pipeline | image-to-video / text-to-video |
| Tamano INT8 (par de ficheros) | 29,07 GB |
| Tamano INT4 (par de ficheros) | 15,02 GB |
| Dependencias | umT5-XXL fp8 (6,74 GB), VAE Wan 2.1 (0,25 GB), LoRAs de velocidad lightx2v (1,23 GB cada uno) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Wan 2.2 14B, un modelo de difusión para vídeo con separación en dos mitades de ruido: una etapa "high noise" que define el movimiento y la composición inicial, y una etapa "low noise" que refina el detalle. Cada mitad se cuantiza de forma independiente, de modo que el usuario debe cargar un fichero de cada tipo (high y low noise) para disponer de un pipeline funcional. Las cuantizaciones se generaron a partir de los pesos fp16 publicados por Comfy-Org (que a su vez repackage los fp32 originales de Wan-AI), no de copias ya comprimidas, según indica la model card.

No se detalla el entrenamiento original en la información disponible (tokens, composición del dataset, uso de RLHF/DPO). Tampoco se documentan innovaciones de inferencia más allá del propio esquema de dos etapas y el uso de LoRAs de velocidad (lightx2v de 4 pasos) que reducen el número de pasos de muestreo a 8 con CFG 1.

## Capacidades
- Generación de vídeo a partir de una imagen (image-to-video).
- Generación de vídeo a partir de texto (text-to-video).
- Salida de vídeo sin audio (para audio, la model card recomienda LTX).
- Compatible con LoRAs de velocidad lightx2v para muestreo en 4+4 o 3+5 pasos.
- Ejecución en `stable-diffusion.cpp` mediante la interfaz FrugalSDCPP.
- No se indican capacidades de tool calling, agentes, visión más allá del propio pipeline I2V ni multilingüismo explícito (no disponible).

## Casos de uso
- Prototipado de vídeo generativo en equipos con GPU de consumo: con 8 GB de VRAM y la variante INT4 se pueden generar clips de 2 segundos a 640x640, lo que permite iterar ideas visuales sin GPU de servidor.
- Animación de retratos o personajes (image-to-video): a partir de una foto se generan gestos y movimientos cortos (por ejemplo, un pescador que sonríe y gira la cabeza) usando la pareja INT8 y la configuración 4+4 pasos.
- Creación de contenido para redes sociales: clips de 2 a 3 segundos en 832x480 o 640x640 que se integran en flujos de edición más amplios.
- Pruebas de concepto de text-to-video: la variante INT4 del pipeline T2V permite explorar escenas a partir de texto con un consumo de memoria mucho menor que la versión fp16.
- Investigación sobre cuantización de modelos de difusión de vídeo: sirve como referencia reproducible para comparar INT8 frente a INT4 en términos de calidad, memoria y tiempo (por ejemplo, 233 s desde SSD frente a 825 s desde HDD para 73 frames).
- Integración en herramientas de escritorio (Windows/Linux) mediante FrugalSDCPP, cargando los ficheros en `models/diffusion_models`, `models/text_encoders`, `models/vae` y `models/loras`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye tiempos de inferencia medidos en una GeForce RTX 5060 de 8 GB con Core i3-12100F, 64 GB de RAM, Debian 13 y CUDA, con las LoRAs de velocidad y 8 pasos (incluyendo carga):

| Tarea | INT8 | INT4 |
|---|---|---|
| Imagen a vídeo, 640x640, 49 frames (2 s) | 146 s | 162 s |
| Imagen a vídeo, 640x640, 73 frames (3 s) | 243 s | no disponible |
| Texto a vídeo, 640x640, 49 frames (2 s) | 166 s | 145 s |
| Texto a vídeo, 832x480, 73 frames (3 s) | 202 s | no disponible |

## Requisitos de hardware
- VRAM: la model card indica que las variantes están pensadas para GPUs de 8 GB (ejemplo validado en GeForce RTX 5060 de 8 GB).
- RAM: hasta 48 GB para INT8 con 73 frames y hasta 28 GB para INT4 con 49 frames; entorno de pruebas con 64 GB de RAM.
- Almacenamiento: es necesario SSD (233 s desde SSD frente a 825 s desde disco duro para un vídeo de 73 frames). El tamaño total del repo indicado es 0,0 GB, coherente con que los ficheros aún se estaban subiendo en el momento de la consulta.
- Modelos auxiliares: umT5-XXL fp8 (6,74 GB), VAE Wan 2.1 (0,25 GB) y dos LoRAs lightx2v (1,23 GB cada uno).
- Opciones de despliegue: FrugalSDCPP versión 0.4.0 o superior (Windows y Linux), sobre `stable-diffusion.cpp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de vídeo).
- Latencia y throughput: según los tiempos anteriores, entre 145 s y 243 s por clip de 2 a 3 segundos en una RTX 5060. No se dispone de mediciones en A100, H100 u otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-14B-INT8-INT4 (este) | 14B por etapa (cuantizado) | no disponible | Tiempos en RTX 5060 citados arriba | Apache-2.0 | Hugging Face, ficheros en subida |
| Wan 2.2 14B original (Wan-AI) | 14B fp16 | no disponible | No disponible | Apache-2.0 | Hugging Face oficial |
| Wan 2.2 I2V 14B repackage (Comfy-Org) | 14B fp16 (28,58 GB por fichero) | no disponible | No disponible | Apache-2.0 | Hugging Face |
| LTX (mencionado para vídeo con audio) | no disponible | no disponible | No disponible | no disponible | Hugging Face (FrugalSDCPP) |

## Limitaciones y advertencias
- Es una reempaquetado no oficial: no está respaldada por los autores originales del modelo.
- En el momento de la consulta los ficheros aún se estaban subiendo; algunos pueden no estar disponibles todavía.
- La variante INT4 produce escenas distintas de INT8 en text-to-video con la misma semilla (aunque en image-to-video el movimiento coincide).
- El vídeo generado no incluye audio.
- No se han validado los ficheros más allá de FrugalSDCPP; el layout `comfy_quant` puede no ser compatible con otras herramientas sin conversión.
- La licencia Apache-2.0 se aplica tal cual, sin garantías; consultar `NOTICE` para los cambios respecto al original.
- Riesgo de alucinación y sesgos del modelo base: no documentados específicamente en la información disponible.
- No se especifican idiomas soportados ni longitud de contexto (no disponibles).
- El rendimiento depende críticamente del uso de las LoRAs de velocidad correctas; sin ellas, los 8 pasos no producen el comportamiento esperado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Wan2.2-14B-INT8-INT4
- Modelo base image-to-video: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base text-to-video: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repackaging fp16 de Comfy-Org: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/diffusion_models
- LoRAs de velocidad (Comfy-Org): https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/loras
- VAE Wan 2.1: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/vae
- Codificador de texto umT5-XXL: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/tree/main/split_files/text_encoders
- Herramienta FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
