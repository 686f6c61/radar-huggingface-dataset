# FlameF0X/Nano-RestoreNet

## Resumen

Nano-RestoreNet es un modelo de restauracion de imagen de tipo image-to-image desarrollado por FlameF0X y publicado en Hugging Face. Implementa una arquitectura inspirada en Restormer (transformer con atencion por canales y convoluciones depthwise) con un mecanismo de embedding de tarea que permite usar un unico conjunto de pesos para tres tareas distintas: eliminacion de ruido (denoise), superresolucion (upscale) y mejora general (enhance). Con solo 10.858.435 parametros, es un modelo extremadamente compacto orientado a entornos con recursos limitados.

El modelo resuelve el problema de restaurar imagenes degradadas devolviendo una imagen RGB en el rango [0, 1]. Su principal interes reside en la relacion calidad/tamano: en la tarea de denoise mejora el PSNR de 20,69 a 28,46 respecto a la linea base, con un coste computacional minimo. La incorporacion de un task embedding mediante modulacion FiLM permite seleccionar el comportamiento sin duplicar pesos.

Es relevante ahora por su licencia Apache 2.0, su formato safetensors y su facilidad de despliegue incluso en CPU. No obstante, los resultados son mixtos: en upscale y enhance el modelo apenas mejora o incluso empeora metricas como LPIPS frente a la linea base, por lo que conviene evaluarlo con cuidado antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Restormer (MDTA + GDFN) con embedding de tarea y modulacion FiLM |
| Parametros totales | 10.858.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite conversion a otros formatos via PyTorch) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de Restormer: un stem convolucional que proyecta la imagen de entrada a 64 canales, seguido de un encoder con dos etapas de downsampling mediante PixelUnshuffle, un bottleneck y un decoder simetrico con conexiones residuales (skip connections) y PixelShuffle para el upsampling. Cada bloque transformer combina Multi-Dconv Head Transposed Attention (MDTA), que calcula la atencion sobre la dimension de canales en lugar de la espacial para reducir coste, y Gated-Dconv Feed-Forward Network (GDFN). La salida es una conexion residual sobre la imagen de entrada.

La innovacion principal es el task embedding: una capa de embedding de 64 dimensiones cuya salida se proyecta mediante una capa lineal a cuatro modulaciones por bloque (escala y sesgo para la atencion y para la FFN), aplicadas como FiLM. Esto permite que un unico modelo conmute entre denoise, upscale y enhance segun un indice de tarea. La inicializacion de la capa FiLM a cero hace que el modelo arranque como una red residual pura. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (referenciado como FlameF0X/nano-banana-pro-gen-zh-en) ni si se empleo RLHF o DPO, algo por otra parte no habitual en restauracion de imagen.

## Capacidades

- Eliminacion de ruido (denoise): restaura imagenes con ruido, con mejora sustancial de PSNR y SSIM frente a la linea base.
- Superresolucion (upscale): reescalado de imagenes, aunque con resultados cercanos o ligeramente inferiores a la linea base en las metricas publicadas.
- Mejora general (enhance): ajuste de calidad visual con mejoras marginales en PSNR y SSIM.
- Entrada y salida en RGB normalizado en el rango [0, 1].
- Seleccion de tarea mediante un indice entero (0 = denoise, 1 = upscale, 2 = enhance).
- Inferencia en CPU y GPU (con soporte de AMP en CUDA).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Limpieza de fotografias con ruido de sensor: usar la tarea denoise para procesar lotes de imagenes de camaras o moviles con ISO alto, donde el modelo ofrece la mayor mejora documentada (PSNR 28,46 frente a 20,69 de la linea base).
- Preprocesado en pipelines de vision por computador: aplicar denoise antes de alimentar un detector o clasificador, reduciendo el ruido de entrada con un modelo de solo 10,8 M de parametros que cabe en cualquier GPU consumer.
- Restauracion de escaneos y documentos: emplear enhance para mejorar el contraste y la nitidez de digitalizaciones antes de OCR, aunque conviene validar la ganancia real por la mejora marginal en metricas.
- Prototipado rapido en entornos con recursos limitados: desplegar el modelo en CPU o en GPUs de gama baja para experimentar con restauracion de imagen sin infraestructura dedicada.
- Aumento de calidad en catalogos de imagenes: procesar miniaturas o imagenes de producto con la tarea upscale, verificando previamente que la perdida de LPIPS (0,2270 frente a 0,1985 de la linea base) es aceptable para el caso.
- Investigacion y docencia: usar el codigo autocontenido de la model card como base para experimentar con arquitecturas Restormer y modulacion FiLM en tareas multi-dominio.
- Integracion en aplicaciones de edicion fotografica ligera: ofrecer botones de "quitar ruido" o "mejorar" en apps de escritorio o web con backend PyTorch, gracias al reducido tamano del checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card (PSNR y SSIM mas altos es mejor; LPIPS mas bajo es mejor):

| Tarea | Metodo | PSNR | SSIM | LPIPS |
|---|---|---|---|---|
| denoise | baseline | 20,69 | 0,4472 | 0,4006 |
| denoise | modelo | 28,46 | 0,8144 | 0,1353 |
| upscale | baseline | 28,18 | 0,8609 | 0,1985 |
| upscale | modelo | 27,77 | 0,8193 | 0,2270 |
| enhance | baseline | 26,05 | 0,7697 | 0,2820 |
| enhance | modelo | 26,46 | 0,7821 | 0,3105 |

No se han publicado resultados comparativos con otros modelos de restauracion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (10,8 M de parametros, aproximadamente 43 MB de pesos); el consumo real dependera de la resolucion de la imagen de entrada.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU para imagenes de resolucion moderada.
- Opciones de despliegue: PyTorch nativo (codigo incluido en la model card), exportacion a TorchScript u ONNX no documentada pero factible; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Licencia | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|
| Nano-RestoreNet | 10,8 M | denoise, upscale, enhance | Apache 2.0 | imagenes RGB [0,1] | Hugging Face |
| Restormer (original) | ~26 M | denoise, desblur, derain, etc. | codigo disponible en repositorio oficial | imagenes RGB | GitHub / pesos publicos |
| SwinIR | ~11-12 M (variante ligera) | superresolucion, denoise | Apache 2.0 | imagenes RGB | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativos directos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- En upscale el modelo empeora las metricas frente a la linea base (PSNR 27,77 frente a 28,18; LPIPS 0,2270 frente a 0,1985), por lo que no es recomendable para superresolucion sin validacion previa.
- En enhance la mejora es marginal y el LPIPS empeora (0,3105 frente a 0,2820), lo que sugiere posibles artefactos perceptuales.
- Riesgo de artefactos y alucinacion visual: como todo modelo generativo de imagen, puede inventar texturas o detalles no presentes en la imagen original.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de su comportamiento en dominios especificos (medico, satelital, etc.).
- El autor referencia una nueva version (FlameF0X/Nano-RestoreNet-2); esta ficha corresponde a la version original.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre la calidad del resultado.
- No se especifican limitaciones de resolucion de entrada; conviene probar con imagenes grandes por el coste de atencion en los bloques transformer.

## Enlaces

- Hugging Face: https://huggingface.co/FlameF0X/Nano-RestoreNet
- Nueva version del modelo: https://huggingface.co/FlameF0X/Nano-RestoreNet-2
- Dataset referenciado: https://huggingface.co/datasets/FlameF0X/nano-banana-pro-gen-zh-en
