# figureestudio/background-remover

## Resumen

`figureestudio/background-remover` es un paquete de modelos ONNX para eliminación de fondos (segmentación de primer plano) pensado para ejecutarse íntegramente en el navegador del usuario mediante `onnxruntime-web` y WebGPU. No es un modelo entrenado desde cero por Figuree Studio: se trata de copias sin modificar de pesos derivados de BiRefNet lite (`ZhengPeng7/BiRefNet_lite`), redistribuidas junto con el runtime WASM necesario para la aplicación web de Figuree Studio.

El repositorio agrupa tres variantes de pesos: una versión a resolución 1024 en fp16 y dos versiones a 512 (fp16 y fp32), lo que permite elegir entre calidad de máscara y coste computacional o de memoria en el cliente. El objetivo es ofrecer un recorte de fondo de calidad sin enviar imágenes a un servidor, lo que resulta relevante por privacidad, coste de infraestructura y latencia.

La ficha se basa únicamente en los metadatos de Hugging Face y en la model card del autor; no se han publicado datos de entrenamiento, benchmarks ni especificaciones detalladas de arquitectura en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet lite (red de segmentación binaria de alta resolución; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 en los pesos ONNX publicados |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`birefnet-lite-1024-fp16.onnx`, `birefnet-lite-512-fp16.onnx`, `birefnet-lite-512-fp32.onnx`) más `ort-1.31.1.asyncify.wasm` |

## Arquitectura y entrenamiento

El modelo subyacente es BiRefNet (Bilateral Reference Network), una arquitectura de segmentación de imagen de alta resolución desarrollada por Zheng Peng et al. y publicada bajo licencia MIT. La variante utilizada aquí es `BiRefNet_lite`, una versión reducida del modelo completo orientada a inferencia ligera. La información disponible no detalla el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de refinamiento posteriores.

Los artefactos publicados son conversiones a ONNX de pesos ya existentes: la variante 1024 fp16 proviene de `jiabins0303/birefnet-lite-1024-webgpu` (revisión `1ad01ce`) y las variantes 512 provienen de `studioludens/birefnet-lite-512` (revisión `962e679`). El paquete incluye el binario WASM de `onnxruntime-web` 1.31.1, lo que confirma que el diseño apunta a ejecución en navegador con aceleración WebGPU y fallback a CPU.

## Capacidades

- Segmentación de primer plano y generación de máscara binaria para eliminación de fondo en imágenes.
- Inferencia local en el navegador mediante `onnxruntime-web` con backend WebGPU.
- Dos resoluciones de entrada soportadas: 512 y 1024 píxeles, con variantes fp16 y fp32.
- Ejecución sin envío de imágenes a servidor (procesamiento en el cliente).
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es un modelo exclusivamente de visión.
- No se documentan modos especiales (thinking, audio, vídeo) en la información disponible.

## Casos de uso

- Eliminación de fondo en herramientas web de edición de imagen: el modelo se carga en el navegador y genera la máscara del sujeto sin subir la imagen a un servidor, lo que reduce coste de backend y mejora la privacidad del usuario.
- Generación de avatares y fotos de perfil: la variante 512 fp16 es adecuada para recortes rápidos en dispositivos de gama media, mientras que la 1024 fp16 se reserva para mayor fidelidad en el borde.
- Preparación de imágenes para catálogos de producto: permite aislar el objeto sobre fondo transparente antes de componerlo en plantillas o fichas de e-commerce.
- Integración en pipelines de diseño gráfico en el cliente: al ejecutarse vía WebGPU, puede combinarse con lienzos HTML o WebGL para aplicar el recorte en tiempo real dentro de un editor.
- Procesamiento por lotes en aplicaciones de escritorio basadas en web (PWA): el paquete ONNX puede reutilizarse fuera del navegador con `onnxruntime` nativo para recortar colecciones de imágenes sin depender de servicios externos.
- Prototipado de segmentación en investigación: sirve como línea base ligera de BiRefNet para comparar calidad de máscara entre resoluciones 512 y 1024 antes de escalar al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 0,4 GB, lo que da una cota superior del espacio en disco de los pesos; el consumo en inferencia depende de la resolución (512 o 1024) y de la precisión (fp16 o fp32).
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas modernas o dedicadas de gama media y alta); no se especifican modelos concretos en la documentación.
- Compatibilidad con GPU de consumo: sí, el diseño WebGPU y las variantes fp16 apuntan a funcionar en equipos de consumo; no se detallan modelos mínimos.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM) en navegador; también puede ejecutarse con `onnxruntime` nativo en Python, C++ o servidores ONNX Runtime fuera del navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| `figureestudio/background-remover` | ONNX (BiRefNet lite) | 512 y 1024 | MIT | Hugging Face, ejecución en navegador |
| `ZhengPeng7/BiRefNet_lite` | Pesos originales BiRefNet lite | no disponible | MIT | Hugging Face |
| `ZhengPeng7/BiRefNet` | BiRefNet completo | no disponible | MIT | Hugging Face |
| `briaai/RMBG-1.4` | Segmentación de fondo | no disponible | Licencia no comercial en algunas versiones | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un paquete de redistribución: los pesos no han sido entrenados ni modificados por Figuree Studio, por lo que cualquier limitación de BiRefNet lite aplica igualmente aquí.
- No se documentan sesgos, dominios de entrenamiento ni comportamiento en imágenes fuera de distribución (ilustraciones, imágenes médicas, fondos complejos).
- Riesgo de máscaras imperfectas en bordes finos (pelo, transparencias, objetos con poco contraste) no cuantificado en la información disponible.
- La licencia MIT cubre los pesos de BiRefNet y el runtime WASM de Microsoft; el usuario debe conservar los avisos de licencia correspondientes (`LICENSE-BiRefNet.txt` y la licencia de `onnxruntime-web`).
- La ejecución en navegador depende de la disponibilidad de WebGPU; sin ella, el rendimiento caerá al backend WASM en CPU.
- No hay métricas publicadas de latencia ni de calidad (IoU, F-score) en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/figureestudio/background-remover
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Repositorio BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Pesos 1024 fp16 de origen: https://huggingface.co/jiabins0303/birefnet-lite-1024-webgpu
- Pesos 512 de origen: https://huggingface.co/studioludens/birefnet-lite-512
- Runtime `onnxruntime-web` 1.31.1: https://www.npmjs.com/package/onnxruntime-web/v/1.31.1
