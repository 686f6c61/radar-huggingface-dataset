# DimQ1/mage-flow-edit-turbo-onnx

## Resumen

Mage-Flow-Edit-Turbo ONNX es una conversión a ONNX de la familia de modelos generativos de imagen Mage-Flow, publicada por el usuario DimQ1 y orientada a equipos con pocos recursos. El modelo combina generación de imagen a partir de texto (text-to-image) y edición de imágenes por ejemplo (image-editing / image-to-image), y está diseñado para operar en cuatro pasos de muestreo. El paquete ocupa 7,7 GB en disco y se ejecuta mediante ONNX Runtime, con soporte de WebGPU según las etiquetas del repositorio.

La conversión no es oficial: el propio autor indica que se trata de copias convertidas del proyecto upstream Comfy-Org/Mage-Flow. Según la model card, los autores de Mage-Flow declaran que esos modelos se publican solo con fines de investigación y no están destinados a despliegue en productos o servicios. El repositorio se distribuye bajo una licencia combinada MIT (Mage-Flow) y Apache-2.0 (componentes derivados de Qwen3-VL).

La relevancia práctica del modelo radica en el consumo de memoria: según el autor, en una GPU y alimentando los pesos bloque a bloque se puede generar una imagen de 1024x1024 con 1 GB de VRAM (1,9 GB si se aporta una imagen de ejemplo), y en CPU de portátil una imagen de 512x512 tarda unos 30 segundos. No se dispone de datos sobre el número exacto de parámetros ni sobre el contexto del componente de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline compuesto por módulos ONNX: lector de texto, codificador de imagen, modelo de difusión denotado por `draw.onnx` y decoder) |
| Parámetros totales | No disponible; el peso combinado de los ficheros ronda los 7,7 GB en disco |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el módulo `text.onnx` recibe ids con longitud L y estados `seen` 4xLx2560; se recortan 34 tokens en descripción simple y 64 con ejemplos) |
| Tipos de cuantización | Pesos en 8 bits; el conversor descarta una tabla de ~10 MB que sustituye los layers de step number; todos los productos se reescalan por potencias de dos y se acumulan en float32 |
| Idiomas soportados | No disponible |
| Licencia | MIT y Apache-2.0 (MIT para Mage-Flow, Apache-2.0 para Qwen3-VL); licencia combinada en el campo `license` |
| Formato de pesos | ONNX (cabeceras `.onnx` más `.onnx.data`), `tokenizer.json`, tamaño total del repo 7,7 GB |
| Pipeline declarado | image-to-image (también soporta text-to-image) |

## Arquitectura y entrenamiento

El paquete se compone de cinco módulos ONNX que se ejecutan en secuencia: `look.onnx` extrae representaciones de la imagen de entrada (`image` 1x3xHxW en [-1, 1] con lados múltiplos de 32 y el lado mayor hasta 384) y devuelve `seen` 4xMx2560 (imagen y tres niveles de detalle). `text.onnx` fusing texto y estados del visual genera `words` 1xLx2560. `encoder.onnx` extrae celdas 1xNx128 del latente visual y `draw.onnx` produce la dirección del muestreo (1xNx128) por cada paso. Finalmente `decoder.onnx` decodifica latentes 1x128xhxw a imagen 1x3x16hx16w. El control del nivel de ruido se hace con un índice `level` sobre una tabla fija de seis filas: cuatro pasos usan las filas 0, 1, 3 y 5; tres pasos usan 0, 2 y 4; dos pasos usan 0 y 3.

Según indica la model card, para mantener la fidelidad numérica frente a una ejecución en float32 se eliminan los layers que transforman el número de paso en shifts y scales (alrededor de un tercio de los pesos) sustituyéndolos por una tabla de unos 10 MB, y se reescalan por potencias de dos los productos internos para que no desborden en float16. El autor reporta una similitud coseno de 0,9992 y 0,9999 en un paso frente al código original en float32, y de 0,9998 en el lector de texto para descripciones (0,999 con imagen). No hay información sobre el dataset de entrenamiento ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de imagen a partir de texto en formato 512x512 y 1024x1024, con 2, 3 o 4 pasos de muestreo.
- Edición de imagen condicionada por ejemplo (image-to-image): aporta una o varias imágenes de referencia del tamaño del lienzo.
- Ejecución en CPU, con soporte adicional de WebGPU vía ONNX Runtime según las etiquetas del repositorio.
- Inferencia con pesos bloque a bloque para limitar la VRAM necesaria (≈1 GB para 1024x1024 y ≈1,9 GB con imagen de ejemplo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código, audio o visión más allá de los módulos de visión del propio pipeline.
- Multi-idioma no disponible (no se especifican idiomas soportados).

## Casos de uso

- Aplicación de escritorio para generación de imágenes en local: el paquete está pensado para que una app descargue los ONNX bajo demanda y dibuje en el ordenador del usuario; encaja en un flujo sin nube y con requisitos de VRAM bajos.
- Edición fotográfica ligera en equipos domésticos: usar la entrada de imagen y los cuatro pasos de muestreo para modificar contenido de una foto preservando composición, dentro de los límites de resolución indicados (lados múltiplos de 32 y lado mayor ≤ 384 en `look.onnx`).
- Prototipado de herramientas de diseño para portátiles con CPU: la referencia de ~30 s para 512x512 en una CPU de portátil permite integrar el modelo en un editor de prototipos y validar casos de uso antes de pasar a un despliegue GPU.
- Integración en pipelines ONNX Runtime con backend WebGPU: gracias a las etiquetas `onnxruntime` y `webgpu`, el modelo se puede cargar en aplicaciones web/navegador o apps nativas con ese runtime.
- Experimentación académica con edición por ejemplo: la licencia es de investigación y la model card recuerda la restricción del upstream, por lo que encaja en prototipos y estudios sobre edición few-shot sin destino comercial.
- Benchmark de conversión ONNX de modelos de difusión: el repositorio documenta el proceso de cuantización a 8 bits y la sustitución de los layers de step, útil como referencia para replicar conversiones similares en otros modelos de dominio público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta magnitudes de similitud coseno frente al código original en float32 (0,9992 y 0,9999 en un paso, 0,9998 y 0,999 en el lector de texto) y cifras orientativas de coste: 30 s para 512x512 en CPU de portátil y 1–1,9 GB de VRAM para 1024x1024 en GPU.

## Requisitos de hardware

- VRAM estimada: ~1 GB para 1024x1024 y ~1,9 GB con imagen de ejemplo, según el autor, cuando se alimentan los pesos bloque a bloque en GPU.
- GPU recomendadas: no se enumeran modelos concretos; el criterio indicado es la cantidad de VRAM, por lo que tarjetas de gama baja/móvil con 2–4 GB podrían ejecutar el pipeline, y también A100/H100 para inferencia en producción con todos los pesos cargados en memoria.
- Cabida en GPU consumer: sí, según la model card, siempre que se gestionen los bloques y se respeten las restricciones de VRAM (las cifras indicadas son inferiores a las de la mayoría de GPU de portátil actuales, pero no se especifica el modelo exacto).
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU); el autor menciona una aplicación de escritorio que descarga los ficheros. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no son runtimes para pipelines de imagen-onnx.
- Latencia y throughput: ~30 s para una imagen 512x512 en CPU de portátil; no hay datos de throughput ni de latencia en GPU.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se describen modelos alternativos con los que comparar (mismo tamaño, misma tarea o misma licencia). La única referencia cercana es el upstream Comfy-Org/Mage-Flow, del que este paquete es una cuantización a ONNX, y los componentes derivados de Qwen3-VL citados en la licencia, sin datos comparativos de rendimiento.

## Limitaciones y advertencias

- Uso restringido: la model card recuerda que los autores de Mage-Flow declaran que los modelos se publican solo con fines de investigación y no están destinados a despliegue en productos o servicios. Revisar `NOTICE.md` antes de cualquier uso comercial.
- Conversión no oficial: la publicación no es un lanzamiento del proyecto upstream y el autor no ofrece garantías de mantenimiento ni de actualización.
- Ausencia de salvaguardas: el pipeline original incluía comprobación de política de contenido y una marca de agua invisible en el ruido inicial; la model card indica que ninguno de los dos se incluye en estos pesos.
- Resolución y tamaños limitados: `look.onnx` exige lados múltiplos de 32 y un lado mayor de 384 como máximo; el decoder escala ×16, por lo que no se puede usar libremente cualquier tamaño.
- Esquemas de muestreo fijos: solo se admiten 2, 3 o 4 pasos con las filas indicadas de la tabla `level`; otros horarios de ruido no están soportados.
- Idiomas y contexto: el campo de idiomas es "no disponible"; el componente de texto trunca/recorta 34 o 64 tokens del preámbulo y no se documentan longitudes máximas de prompt.
- Plasticidad de cuantización: el autor señala que con 4 bits en el lector de texto las imágenes pierden lo solicitado; hay que respetar el formato 8 bits publicado.
- Sesgos y alucinaciones: no hay informe de sesgos ni de tasas de error; en un modelo de difusión, el riesgo se manifiesta como artefactos, atributos incorrectos o composiciones inventadas, y no se aportan métricas al respecto.
- Compatibilidad de runtimes: está pensado para ONNX Runtime y WebGPU; no hay información sobre otros motores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DimQ1/mage-flow-edit-turbo-onnx
- Licencia (nota combinada MIT + Apache-2.0): https://huggingface.co/DimQ1/mage-flow-edit-turbo-onnx/blob/main/NOTICE.md
- Modelo base: https://huggingface.co/Comfy-Org/Mage-Flow
