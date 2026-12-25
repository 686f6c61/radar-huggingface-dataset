# DeepBeepMeep/Loxi-Edit

## Resumen

Loxi-Edit es un modelo de edición de vídeo (*video-to-video*) que permite sustituir a un intérprete presente en un vídeo por el sujeto de una imagen de referencia. Desarrollado originalmente por Soul-AILab, esta versión concreta (`DeepBeepMeep/Loxi-Edit`) es un empaquetado de los pesos para el ecosistema WanGP (Wan2GP), la interfaz y runtime de generación de vídeo creados por DeepBeepMeep.

El modelo se apoya en la arquitectura Wan (familia de modelos de vídeo con DiT y VAE compartido con Wan 2.1) y se publica en tres variantes de precisión —BF16/INT8 ConvRot, y una versión Q4 para W4A4 ConvRot, NVFP4 o W4A8— pensadas para adaptarse a la VRAM disponible en distintas GPU. El repositorio ocupa 13,5 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque ofrece una vía práctica de ejecutar edición de vídeo por sustitución de personajes en GPUs de consumo mediante cuantización selectiva de las proyecciones de los bloques transformer, algo poco común en modelos de vídeo de esta categoría. No se dispone de información sobre idiomas, número de parámetros o contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wan (transformer de difusión para vídeo) con VAE compartido con Wan 2.1; el nombre de la variante indica 1.3B |
| Parametros totales | 1,3B (según la denominación de la variante "Loxi-Edit 1.3B"; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 ConvRot, W4A4 ConvRot, NVFP4, W4A8 |
| Idiomas soportados | no disponible (modelo de vídeo; no aplica como en LLM) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Loxi-Edit se construye sobre la arquitectura Wan de generación de vídeo, con un transformer de difusión (DiT) que procesa tokens de vídeo y un VAE de vídeo compartido con Wan 2.1. El modelo original de Soul-AILab realiza edición de vídeo condicionada por una imagen de referencia: reemplaza al intérprete del vídeo de entrada manteniendo el resto de la escena. Los archivos BF16 de este repositorio son copias renombradas de los pesos originales del transformer de Soul-AILab, y el contexto de reemplazo (`replace.npz`) es idéntico al original.

El empaquetado de DeepBeepMeep añade checkpoints cuantizados de las proyecciones de los bloques transformer para WanGP. La variante W4A4 ConvRot emplea rotación y escalas ajustadas (*fitted scales*) para reducir el error de cuantización. El flujo de inferencia requiere un par emparejado de pesos de alto ruido y bajo ruido, más el archivo de condicionamiento fijo `loxi_edit/replace.npz`. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Edición de vídeo *video-to-video*: sustitución del intérprete de un vídeo por el sujeto de una imagen de referencia.
- Condicionamiento por imagen de referencia y por contexto fijo de reemplazo (`replace.npz`).
- Ejecución en precisión completa (BF16) o cuantizada (INT8, W4A4, NVFP4, W4A8) según GPU y ajustes de rendimiento de WanGP.
- Integración nativa con el runtime WanGP (Wan2GP).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Sustitución de personajes en material audiovisual: reemplazar a un actor o presentador por otro sujeto a partir de una foto de referencia, útil en prototipado de casting y doblaje visual.
- Publicidad y marketing: adaptar un anuncio existente para mostrar a un embajador de marca distinto sin regrabar la escena.
- Contenido para redes sociales: personalizar clips con la imagen del creador o de un avatar manteniendo el fondo y el movimiento original.
- Edición en pipelines de postproducción: integrar el modelo en WanGP para procesar lotes de clips con distintos reemplazos de forma automatizada.
- Pruebas de vestuario o caracterización: generar variantes de un mismo vídeo con distintos sujetos de referencia antes de una producción real.
- Investigación en edición de vídeo: usar el modelo como referencia reproducible (licencia Apache 2.0, pesos safetensors) para experimentos de *video editing* condicionado por imagen.
- Despliegue en equipos con VRAM limitada: emplear la variante Q4 (W4A4/NVFP4/W4A8) para inferencia en GPUs de consumo donde BF16 no cabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 13,5 GB e incluye varias variantes; en BF16 un modelo de 1,3B requiere aproximadamente 2,6 GB solo en pesos, más el VAE y las activaciones de vídeo (no cuantificadas en la documentación).
- GPU recomendadas: no indicadas. La existencia de variantes NVFP4 y W4A4 sugiere soporte para GPUs con unidades de cuantización de 4 bits (por ejemplo, generaciones recientes de NVIDIA), pero no se confirma.
- GPU de consumo: la variante Q4 está pensada para reducir el consumo de VRAM y hacer viable la inferencia en GPUs con menos memoria; no se especifica cuáles.
- Opciones de despliegue: WanGP (Wan2GP). Instalación manual: colocar un par emparejado de pesos de alto/bajo ruido en la raíz de checkpoints y mantener `loxi_edit/replace.npz` en esa ruta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vídeo de este tipo, salvo confirmación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loxi-Edit (DeepBeepMeep/WanGP) | 1,3B (variante) | no disponible | video-to-video (edición por reemplazo) | Apache 2.0 | Hugging Face |
| Soul-AILab/Loxi-Edit (original) | no disponible | no disponible | video-to-video | Apache 2.0 (según este repo) | Hugging Face / GitHub |
| Wan 2.1 (modelo base de arquitectura) | no disponible | no disponible | generación de vídeo | no disponible en la información | no disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo, calidad de la sustitución ni artefactos en escenarios concretos (movimiento rápido, oclusiones, múltiples personas).
- Riesgo de alucinación visual y de inconsistencias temporales inherente a los modelos de difusión de vídeo; no cuantificado.
- La cuantización W4A4/NVFP4/W4A8 puede degradar la fidelidad respecto a BF16; no se publican métricas de esa degradación.
- El modelo está empaquetado específicamente para WanGP; fuera de ese runtime puede requerir adaptar la carga de pesos y el archivo `replace.npz`.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; no se indican restricciones adicionales, pero conviene revisar el `LICENSE` del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- No se documentan idiomas ni soporte multilingüe (no aplica a la tarea de vídeo, pero se indica como dato ausente).
- El VAE de vídeo es compartido con Wan 2.1, por lo que las dependencias y compatibilidad con ese ecosistema deben tenerse en cuenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DeepBeepMeep/Loxi-Edit
- Repositorio original Soul-AILab/Loxi-Edit (GitHub): https://github.com/Soul-AILab/Loxi-Edit
- Pesos originales del transformer (Hugging Face): https://huggingface.co/Soul-AILab/Loxi-Edit/tree/e1b108f9da487a4a7cc8cf5b11abf4964e7c7825
- Contexto de reemplazo (`replace.npz`): https://github.com/Soul-AILab/Loxi-Edit/blob/94e91ee5edc5d67ac985325dc48250caa17b8c24/replace.npz
- WanGP / Wan2GP (DeepBeepMeep): https://github.com/deepbeepmeep/Wan2GP
