# infosave/SAM3-cmf

## Resumen

SAM3-cmf es un empaquetado cuantizado en formato CMF del modelo Segment Anything Model 3 (SAM3) de Meta, publicado por el usuario infosave. Se trata de un modelo de segmentación de imágenes y vídeo basado en prompts (texto, cajas y puntos) que combina un codificador de texto CLIP, un tronco ViT con atención en ventana, un detector estilo DETR con 200 queries, un codificador de geometría, un decodificador de máscaras y un rastreador de vídeo con banco de memoria.

La relevancia de esta variante reside en su formato: un único archivo `sam3-q8_2f.cmf` de 1,96 GB que integra todas las secciones del modelo, la configuración del proveedor y el tokenizador BPE, pensado para ejecutarse de forma nativa en el runtime en Rust `cortiq`. La cuantización es mixta (q8_2f para proyecciones 2-D, f16 para convoluciones y f32 para normalizaciones, tablas de geometría y torre de texto), lo que reduce el peso frente al export original de `facebook/sam3` manteniendo paridad funcional con la referencia de Hugging Face según el autor.

El modelo está orientado a desarrolladores que quieran segmentar imágenes y rastrear objetos en vídeo desde Rust con soporte de GPU vía CUDA o Vulkan, sin depender del stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con atención en ventana + cuello FPN estilo SAM2 + torre de texto CLIP + detector estilo DETR (200 queries) + codificador de geometría + decodificador de máscaras + rastreador de vídeo con banco de memoria |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (proyecciones 2-D), f16 (convoluciones), f32 (normalizaciones, tablas de geometría y torre de texto) |
| Idiomas soportados | en, ru, zh |
| Licencia | sam-license (license: other) |
| Formato de pesos | CMF (archivo único `sam3-q8_2f.cmf`, 1.962.174.217 bytes / 1,96 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/sam3`: un tronco ViT con atención en ventana que procesa la imagen, un cuello FPN de estilo SAM2 para combinar características multi-escala, una torre de texto CLIP con tokenizador BPE para codificar prompts textuales, un detector DETR con 200 queries, un codificador de geometría que acepta cajas y puntos, un decodificador de máscaras y un rastreador de vídeo completo con banco de memoria. El archivo CMF incrusta todas estas secciones junto con la configuración del proveedor.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación destacable de esta variante es el empaquetado en un solo archivo con cuantización mixta por tipo de capa y la validación de paridad: 6/6 etapas coinciden con la referencia de `transformers` en CPU, el rastreador de vídeo alcanza coseno >= 0,9999 frente a la referencia HF en un fixture de 3 fotogramas, y en una prueba end-to-end sobre un vídeo sintético de 8 fotogramas el objeto se detecta en todos los fotogramas con caja a <=1 px del ground truth, un identificador de pista estable e IoU de máscara de 1,000 por fotograma.

## Capacidades

- Segmentación de imágenes con prompts de texto ("red square", etc.).
- Segmentación con prompts geométricos: cajas y puntos (codificador de geometría).
- Segmentación de instancias con 200 queries del detector estilo DETR.
- Rastreo de objetos en vídeo mediante banco de memoria con identificador de pista estable entre fotogramas.
- Entrada de vídeo en directorio de fotogramas PNG o en archivos mp4, mkv, webm, mov y avi (extracción de fotogramas con `ffmpeg`).
- Salida de superposiciones PNG con máscara e identificador de pista, más JSON con cajas, puntuaciones y estabilidad de identificadores.
- Prompts multilingües en inglés, ruso y chino a través de la torre de texto CLIP.
- Ejecución nativa en Rust con backend CPU, CUDA y Vulkan.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso: el modelo es exclusivamente de visión.

## Casos de uso

- Segmentación interactiva de imágenes en herramientas de edición: el usuario escribe un prompt textual como "red square" y el modelo devuelve la máscara y las cajas con puntuación, integrable en una interfaz de edición fotográfica escrita en Rust.
- Rastreo de objetos en vídeo de vigilancia: el rastreador con banco de memoria mantiene un identificador de pista estable entre fotogramas, adecuado para seguir vehículos o personas en clips mp4 sin pipeline Python.
- Anotación automática de datasets: generar máscaras de instancias y cajas para conjuntos de imágenes de entrenamiento usando prompts de texto o de punto, acelerando el etiquetado manual.
- Análisis de vídeo industrial: detección y seguimiento de piezas o defectos en cadenas de producción a partir de directorios de fotogramas PNG, con salida JSON de cajas y puntuaciones por fotograma.
- Procesamiento en el borde con CPU: el backend CPU permite ejecutar la segmentación en máquinas sin GPU (46,2 s por imagen de 1008×1008 en el hardware de referencia), útil para entornos sin aceleración.
- Integración en servicios Rust de alto rendimiento: al ser un archivo CMF único con runtime `cortiq`, se puede desplegar como binario nativo sin dependencias de Python ni de PyTorch.
- Segmentación guiada por caja o punto en aplicaciones médicas o de inspección: el codificador de geometría permite delimitar una región de interés y obtener la máscara de instancia correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica mediciones de latencia en RTX A5000 (24 GB) con Xeon Gold 6342 (96 hilos), `cortiq` 0.8.86 y un prompt de texto:

| Backend | Imagen 1008×1008 | Vídeo, por fotograma |
|---|---:|---:|
| CUDA (`CMF_GPU=cuda`) | 3,7 s | 3,5 s |
| Vulkan | 15,5 s | 18,6 s |
| CPU | 46,2 s | 68,0 s |

En CUDA se ejecutan en GPU la torre de texto, el tronco ViT, el cuello, el detector, el decodificador de máscaras y la atención del rastreador. En Vulkan solo el tronco ViT y la self-attention del detector van a GPU; el resto en CPU. Las máscaras coinciden píxel a píxel con la ruta CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 1,96 GB, por lo que la VRAM mínima debe ser algo superior a esa cifra más las activaciones.
- GPU recomendadas: RTX A5000 (24 GB) es la única con mediciones publicadas; no se indican requisitos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de 1,96 GB sugiere que podría caber en GPUs de consumo con 8 GB o más, pero no hay datos que lo verifiquen.
- Opciones de despliegue: runtime `cortiq` (v0.8.34 o superior; rutas GPU desde v0.8.86). Backends CPU, CUDA (requiere compilar con `cargo install cortiq-cli --features cuda`, driver NVIDIA y bibliotecas CUDA 12.x) y Vulkan. `CMF_GPU=0` fuerza CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,7 s por imagen y 3,5 s por fotograma de vídeo en CUDA sobre RTX A5000; 46,2 s y 68,0 s en CPU. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SAM3-cmf (infosave) | Segmentación con prompts + rastreo de vídeo | no disponible | no disponible | Paridad 6/6 con HF; latencias publicadas en A5000 | sam-license | Hugging Face, formato CMF para `cortiq` |
| facebook/sam3 | Segmentación con prompts + rastreo de vídeo | no disponible | no disponible | Referencia oficial de Meta | sam-license | Hugging Face, pesos originales |
| SAM2 | Segmentación de imágenes y vídeo | no disponible | no disponible | no disponible en esta ficha | licencia de Meta (no verificada aquí) | Hugging Face / GitHub de Meta |

La comparativa se limita al modelo base y a su predecesor de la familia SAM, ya que no se dispone de datos de otros modelos de segmentación comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el comportamiento de `facebook/sam3`, los sesgos del modelo base son aplicables.
- Riesgo de alucinación: en segmentación, el equivalente es la generación de máscaras para objetos no presentes o la fragmentación de instancias; no hay evaluación publicada sobre este aspecto.
- Limitaciones de contexto o idioma: los prompts textuales solo se han validado en inglés, ruso y chino; no se indica soporte para castellano.
- Restricciones de licencia: la licencia `sam-license` es de tipo "other" y no se detallan en la ficha las condiciones de uso comercial; es necesario consultar el archivo `LICENSE` del repositorio antes de un despliegue en producción.
- Caveat de producción: el modelo solo funciona con el runtime `cortiq` (v0.8.34+ para CPU, v0.8.86+ para GPU), lo que limita la portabilidad frente a formatos estándar como safetensors o GGUF.
- La cuantización q8_2f introduce una pérdida de precisión no cuantificada en benchmarks; el autor solo reporta paridad de máscaras con la ruta CPU, no con el modelo original en GPU.
- El repositorio tiene 20 descargas y 1 like, por lo que la validación por la comunidad es muy limitada.
- No se dispone de información sobre el número de parámetros ni sobre el contexto máximo, lo que dificulta estimar requisitos de memoria en escenarios de alta resolución.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/SAM3-cmf
- Modelo base: https://huggingface.co/facebook/sam3
- Repositorio del runtime CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
