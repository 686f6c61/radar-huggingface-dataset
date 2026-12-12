# neavo/lama-large-fp32-unified-webgpu

## Resumen

LaMa-large-fp32-unified-webgpu es una reexportación a ONNX del modelo de reparación de imágenes (inpainting) AnimeMangaInpainting, orientada específicamente al relleno de regiones en viñetas de manga y cómics. Lo publica el usuario neavo en Hugging Face y deriva de los pesos originales de dreMaz/AnimeMangaInpainting, a su vez basado en la arquitectura LaMa (Large Mask Inpainting) de resolución completa. No se ha reentrenado ni cuantizado: el autor ha reescrito el grafo de cómputo para optimizar las operaciones de Fourier y las manipulaciones de formas repetidas, priorizando la velocidad de carga e inferencia en CPU.

El resultado es un único fichero ONNX de 204,5 MB (aproximadamente 0,2 GB de repositorio) que unifica la ejecución en CPU y en WebGPU con solo dos entradas, `image` y `mask`, y una salida, `inpainted`. Esto lo hace directamente utilizable desde JavaScript con `onnxruntime-node` o en el navegador mediante WebGPU, sin necesidad de conversiones adicionales ni de dependencias de PyTorch.

Su relevancia actual radica en que cubre un nicho muy concreto del ecosistema de herramientas de traducción y limpieza de manga (tipo BallonsTranslator): eliminar texto de los bocadillos antes de reinsertar la traducción. La licencia MIT y la ausencia de cuantización (FP32 íntegro) facilitan su integración en pipelines de producción con requisitos de fidelidad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (Large Mask Inpainting), red convolucional con operaciones en el dominio de la frecuencia (FFC) |
| Parametros totales | no disponible (fichero ONNX de 204,5 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | ninguno; exportación FP32 sin cuantizar |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`lama-large-fp32-unified-webgpu.onnx`, FP32) |

## Arquitectura y entrenamiento

El modelo subyacente es LaMa, una red de inpainting de resolución completa que combina convoluciones tradicionales con bloques de convolución en el dominio de Fourier (Fast Fourier Convolutions), lo que le permite propagar información de contexto a larga distancia dentro de la imagen y reconstruir máscaras grandes de forma coherente. La exportación a ONNX conserva la topología original, pero el autor ha optimizado las operaciones de Fourier y las manipulaciones de formas repetidas para mejorar la velocidad de carga e inferencia en CPU.

No se ha realizado reentrenamiento ni ajuste fino: los pesos provienen íntegramente de dreMaz/AnimeMangaInpainting, cuyo entrenamiento original se orientó a ilustración de anime y manga. La exportación se validó contra la implementación de referencia en PyTorch (procedente de BallonsTranslator) en 30 escenarios sobre CPU y WebGPU, con un error máximo por canal de aproximadamente 0,0342/255, es decir, una discrepancia numérica prácticamente despreciable. El autor advierte que no se garantiza una coincidencia bit a bit en hardware distinto.

## Capacidades

- Inpainting de imágenes RGB con máscara binaria: rellena las regiones marcadas con 1 en la máscara y conserva intactos los píxeles fuera de ella.
- Soporte de tamaños dinámicos: se ha verificado el funcionamiento con dimensiones entre 64 y 1024 píxeles, incluidas formas rectangulares horizontales y verticales.
- Entrada y salida en un único grafo ONNX con dos entradas (`image`, `mask`) y una salida (`inpainted`), sin estados internos ni pasos múltiples.
- Ejecución unificada en CPU y WebGPU desde el mismo fichero, con retorno automático a CPU para cálculos auxiliares de coeficientes y formas en modo WebGPU.
- Especialización en ilustración de manga y anime, lo que incluye líneas de trama, sombreados y texturas de semitonos.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es estrictamente un modelo de visión para una tarea única.

## Casos de uso

- Limpieza de bocadillos en traducción de manga: se detecta el texto del globo, se genera una máscara y el modelo rellena la región con el fondo coherente (trama, degradados o líneas) antes de reinsertar la traducción. Su especialización en manga lo hace más adecuado que modelos genéricos de inpainting para este dominio.
- Restauración de páginas escaneadas: eliminación de sellos de agua, anotaciones o manchas sobre ilustraciones, aprovechando que solo se modifican los píxeles dentro de la máscara y el resto de la página queda intacto.
- Herramientas de edición en navegador: al ejecutarse con WebGPU y `onnxruntime-node`/`onnxruntime-web`, puede integrarse en un editor web de cómics que permita al usuario pintar una máscara y ver el resultado sin enviar la imagen a un servidor.
- Preprocesado en pipelines de OCR y traducción automática: eliminar el texto original de las viñetas antes de aplicar OCR o de componer el texto traducido, reduciendo la contaminación visual en el resultado final.
- Limpieza de fondos en ilustraciones para impresión o merchandising: relleno de zonas no deseadas (logotipos, marcas de censura) manteniendo la textura de trama característica del medio.
- Integración en scripts de procesamiento por lotes (Node.js): gracias a la API de `onnxruntime-node`, se puede automatizar el inpainting de cientos de páginas en un servidor sin GPU, ya que la ejecución en CPU está soportada de forma nativa.
- Prototipado e investigación en restauración de imágenes: al ser un ONNX FP32 sin cuantizar con error verificado frente a PyTorch, sirve como referencia reproducible para comparar implementaciones de LaMa en distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la validación numérica frente a la implementación de referencia en PyTorch: error máximo por canal de aproximadamente 0,0342/255 en 30 escenarios sobre CPU y WebGPU. No se ofrecen cifras de latencia, throughput ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 204,5 MB en FP32, por lo que el peso de los parámetros es de ese orden y el consumo adicional depende de la resolución de entrada (hasta 1024 píxeles verificados).
- GPU recomendadas: no se especifican. Al ejecutarse vía WebGPU, es compatible con las GPU que expongan dicho backend en el navegador o en Node.js; para CPU no se requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios cientos de MB de memoria libre, dado el tamaño del modelo, aunque el fabricante no publica requisitos mínimos.
- Opciones de despliegue: `onnxruntime-node` (versión recomendada 1.31.1) y `onnxruntime-web` con WebGPU; también puede ejecutarse con otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neavo/lama-large-fp32-unified-webgpu | no disponible (ONNX FP32, 204,5 MB) | no aplica | Inpainting de manga/anime | MIT | Hugging Face, ONNX |
| dreMaz/AnimeMangaInpainting | no disponible | no aplica | Inpainting de manga/anime | MIT (según model card original) | Hugging Face, PyTorch |
| LaMa (modelo original de referencia) | no disponible | no aplica | Inpainting general | no disponible en la información | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ilustración de manga y anime; su comportamiento en fotografías reales o imágenes médicas no está validado y probablemente sea inferior al de modelos de inpainting de propósito general.
- No se garantiza una coincidencia bit a bit con la implementación en PyTorch en hardware distinto al usado en la validación; el error máximo observado fue de aproximadamente 0,0342/255, pero puede variar.
- Requiere que las dimensiones se rellenen a múltiplos de 64 y recortar después la salida al tamaño original; un uso incorrecto de esta lógica produce desalineaciones.
- Solo modifica los píxeles dentro de la máscara; si la máscara está mal definida, el resultado conservará artefactos del texto o elemento original.
- No soporta texto, audio ni tool calling: cualquier caso de uso fuera del inpainting de imágenes queda fuera de su alcance.
- Licencia MIT, que permite uso comercial, pero el autor remite a la model card original para los términos de los pesos base; conviene verificar la cadena de licencias antes de un despliegue comercial.
- Riesgo de alucinación visual: en regiones grandes o con patrones complejos puede generar texturas plausibles pero incorrectas respecto al original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neavo/lama-large-fp32-unified-webgpu
- Modelo base: https://huggingface.co/dreMaz/AnimeMangaInpainting
- Implementación de referencia (BallonsTranslator): https://github.com/dmMaze/BallonsTranslator
