# felipedpm/Jeveration-GGUF

## Resumen

Jeveration-GGUF es la conversión al formato GGUF del modelo Jeveration, un sistema de generación de imágenes desarrollado por Yuhe Liu, Qi Li, Shihua Zhang y Xinchao Wang. El repositorio, mantenido por felipedpm, no entrena ni ajusta nada: únicamente convierte los pesos originales para que puedan ejecutarse con ggml en CPU, incluidos teléfonos Android, a través de la aplicación Edge Jevification. El modelo base es linlinlinlinsdada/Jeveration, publicado bajo licencia Apache-2.0.

La propuesta técnica de Jeveration es poco convencional: genera una imagen completa de 512 × 512 en un único pase hacia delante, tratándola como una sola decisión. Para ello combina un backbone congelado Qwen3.5-4B con una LoRA de rango 256, que lee el prompt y 128 tokens de decisión; después, una cabeza selecciona 128 códigos TA-TiTok y un decodificador ViT construye la imagen. El mismo checkpoint también realiza predicción densa sobre fotografías (profundidad, normales de superficie y segmentación) en un solo pase.

El interés de esta ficha radica en que demuestra una vía de despliegue de generación de imágenes en el borde (edge), sin GPU, usando el ecosistema llama.cpp/ggml. El repositorio ocupa 1,6 GB y suma 852 descargas. Conviene señalar que este repositorio contiene solo las cabezas, la LoRA y los decodificadores; el backbone Qwen3.5-4B debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone transformer Qwen3.5-4B congelado + LoRA (rango 256) + cabeza de decisión + decodificador TA-TiTok (ViT) + torre de texto CLIP ViT-L/14-336 |
| Parametros totales | 19.990.272 (pesos safetensors del repo; el backbone Qwen3.5-4B se distribuye aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (LoRA y matrices grandes de jev-heads.gguf, 91 % de sus bytes); F16/F32 para el resto de tensores |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml); el backbone se usa en GGUF Q4_K_M y el proyector visual en Q8_0 |

## Arquitectura y entrenamiento

Jeveration no sigue el esquema de difusión iterativa habitual. Su diseño parte de un backbone Qwen3.5-4B congelado al que se le aplica una LoRA de rango 256. El modelo lee el prompt junto con 128 tokens de decisión y, en un único pase, una cabeza de predicción selecciona 128 códigos del tokenizador TA-TiTok (codebook de 128 entradas, VQ de 1D). Un decodificador ViT transforma esos códigos en una imagen de 512 × 512. Adicionalmente, una rama densa con 432 consultas espaciales produce mapas de profundidad, normales de superficie y segmentación a partir de una fotografía.

Esta conversión GGUF no introduce entrenamiento ni ajuste fino: renombra tensores y los almacena en GGUF, cuantizando a Q8_0 la LoRA y las matrices grandes de las cabezas. La rama fuente se extrae de source_decoder512.pt y las cabezas densas de jeveration.pt. El texto se codifica con la torre CLIP ViT-L/14-336 de OpenAI. La conversión se realiza con tools/jev_convert.py, que lee los ficheros originales mediante peticiones HTTP range y nunca ejecuta código pickle. El motor de inferencia (native/lumenjev) está escrito en C++ sobre ggml y es específico de la aplicación Edge Jevification.

## Capacidades

- Generación de texto a imagen: produce imágenes completas de 512 × 512 en un solo pase hacia delante.
- Edición de imagen a imagen: la rama fuente (jev-source.gguf) permite modificar fotografías existentes.
- Predicción densa sobre fotos: profundidad, normales de superficie y segmentación en un único pase.
- Conversión de profundidad a imagen a partir de una fotografía corriente.
- Generación de GIF animados dentro de la aplicación Edge Jevification.
- Ejecución en CPU, incluidos dispositivos Android, gracias al backend ggml.
- Control de reproducibilidad mediante semilla (parámetro --seed).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de ilustraciones en dispositivos móviles: la aplicación Edge Jevification descarga los ficheros GGUF y ejecuta el pipeline completo en el teléfono, sin conexión a servidores de inferencia, gracias a que el modelo cabe en 1,6 GB y corre sobre CPU.
- Prototipado rápido de prompts visuales: con jev_cli en un PC se puede generar una imagen por prompt y semilla en un solo pase, lo que facilita iterar sobre descripciones sin esperar bucles de difusión.
- Edición fotográfica asistida: la rama fuente permite transformar una foto de entrada (por ejemplo, cambiar la escena manteniendo la estructura) usando el mismo checkpoint.
- Extracción de mapas de profundidad para efectos 3D: las cabezas densas generan profundidad y normales de superficie a partir de una foto, útiles para post-procesado, parallax o realidad aumentada.
- Segmentación automática de imágenes: la rama densa produce máscaras de segmentación en un pase, aprovechables en pipelines de etiquetado o recorte.
- Generación de GIF animados: la aplicación usa las cabezas densas y la conversión profundidad-a-imagen para crear animaciones a partir de una sola fotografía.
- Investigación sobre modelos de una sola pasada ("system one"): el repositorio sirve como referencia reproducible para estudiar generación de imágenes sin difusión iterativa en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el diseño apunta a ejecución en CPU. Los ficheros del repo suman aproximadamente 1,6 GB, a los que hay que añadir el backbone Qwen3.5-4B en Q4_K_M y el proyector visual Q8_0.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y Android. Cualquier GPU compatible con llama.cpp podría usarse, pero no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de los ficheros, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp (formato de adaptador LoRA estándar para jev-lora.gguf), motor propietario native/lumenjev (C++ sobre ggml) para las cabezas, y la aplicación Edge Jevification en Android. No se menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration-GGUF | 19,99 M (sin backbone) + Qwen3.5-4B | no disponible | Generación de imagen en un solo pase sobre ggml | Apache-2.0 | Hugging Face |
| Modelos de difusión tipo Stable Diffusion | Cientos de millones a miles de millones | no aplica | Difusión iterativa (múltiples pasos) | Varía (a menudo licencias restrictivas) | Amplia |
| TA-TiTok (tokenizador base) | no disponible | no disponible | Tokenizador VQ de 1D para imágenes | Apache-2.0 | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre Jeveration y alternativas de difusión en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el backbone: sin descargar Qwen3.5-4B-GGUF y, para edición y cabezas densas, el proyector visual, el modelo no funciona.
- Las cabezas (jev-heads.gguf, jev-source.gguf, jev-dense.gguf) usan una arquitectura propia (jeveration) y solo funcionan con el motor native/lumenjev; no son compatibles con llama.cpp genérico.
- Solo se declara soporte de inglés (en); el rendimiento en otros idiomas no está documentado.
- Resolución de salida fija de 512 × 512; no se documentan otras resoluciones.
- Riesgo de alucinación visual y de artefactos no cuantificado: no hay benchmarks publicados.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de CLIP y Qwen3.5-4B puede heredar los de estos componentes.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda citar el trabajo original y verificar las licencias del backbone y del codebook TA-TiTok.
- El repositorio no está afiliado ni respaldado por los autores originales.
- La fecha de creación del repositorio (2026-12-02) y las referencias a Qwen3.5-4B deben tratarse con cautela si se integran en producción sin verificación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/felipedpm/Jeveration-GGUF
- Modelo base: https://huggingface.co/linlinlinlinsdada/Jeveration
- Paper de Jeveration: https://arxiv.org/abs/2611.24738
- Código de Jeveration: https://github.com/Carol-lyh/Jeveration
- Página del proyecto: https://carol-lyh.github.io/Jeveration/
- Aplicación Edge Jevification: https://github.com/felipe-dpmedeiros/edge-jevification
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Backbone GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Proyector visual GGUF: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Codebook TA-TiTok: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- Paper de TA-TiTok: https://arxiv.org/abs/2501.07730
- Repositorio 1d-tokenizer: https://github.com/bytedance/1d-tokenizer
- Torre CLIP ViT-L/14-336: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Paper de CLIP: https://arxiv.org/abs/2103.00020
