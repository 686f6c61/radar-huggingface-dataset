# NasserHossam/sketch-to-real-pix2pix

## Resumen

sketch-to-real-pix2pix es un conjunto de generadores U-Net entrenados dentro de un GAN condicional (Pix2Pix) para la traduccion de bocetos a imagenes fotorrealistas. Lo publica el usuario NasserHossam como un paquete de tres modelos exportados a ONNX, pensados para ejecutarse en el navegador. Cada generador se entreno a 128 x 128 px sobre 5.000 pares por conjunto de datos y se ha exportado con pesos en float16 y computo en float32.

El modelo resuelve una tarea image-to-image acotada: dado un boceto de entrada (lineas oscuras sobre fondo blanco, normalizado a [-1, 1]) produce una imagen de salida en el mismo rango. Se distribuyen tres variantes segun el dominio de entrenamiento: calzado (Edges2Shoes), bolsos (Edges2Handbags) y una variante experimental para dibujo a mano alzada (Sketchy).

Su relevancia es practica y de nicho: al ser un artefacto ONNX ligero (0,3 GB de repositorio) con licencia MIT, resulta util como componente de demostracion o de prototipado en aplicaciones web que necesiten convertir trazos en imagenes sin depender de infraestructura GPU. No es un modelo de proposito general ni compite con generadores de difusion modernos; su valor esta en la simplicidad, el tamano reducido y la ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net generadora dentro de un GAN condicional (Pix2Pix) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija 128 x 128 px) |
| Tipos de cuantizacion | pesos almacenados en float16, computo en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de imagen); no disponible en la model card |
| Licencia | MIT |
| Formato de pesos | ONNX (float16 en almacenamiento, float32 en computo); pesos PyTorch disponibles en el repositorio de GitHub |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de Pix2Pix: un generador U-Net que transforma la imagen de entrada en la de salida y un discriminador condicional que evalua la coherencia entre ambas durante el entrenamiento. La model card indica que los generadores se entrenaron a 128 x 128 px con 5.000 pares por conjunto de datos. No se especifica el numero de epochs, la composicion exacta de los datasets ni si se aplicaron tecnicas adicionales como aumento de datos o regularizacion.

La innovacion tecnica destacable es la exportacion a ONNX optimizada para ejecucion en navegador: los pesos se guardan en float16 para reducir el tamano del artefacto, mientras que el computo se realiza en float32 para preservar la estabilidad numerica. El repositorio incluye las tres variantes (shoes.onnx, handbags.onnx y sketchy.onnx), cada una entrenada sobre un dominio distinto. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un GAN de imagen de este tipo.

## Capacidades

- Traduccion de bocetos a imagen fotorrealista en dominios concretos: calzado, bolsos y dibujo a mano alzada (esta ultima experimental).
- Entrada y salida de imagen con forma fija [1, 3, 128, 128] en float32, normalizada al rango [-1, 1].
- Ejecucion en navegador mediante ONNX Runtime Web, sin necesidad de backend GPU dedicado.
- Inferencia local y offline una vez descargado el artefacto ONNX.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto: es exclusivamente un modelo de imagen.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Demostracion interactiva en web: integrar el modelo en una pagina con ONNX Runtime Web para que el usuario dibuje un boceto de un zapato o un bolso y vea el resultado generado en tiempo real, sin servidor.
- Prototipado de herramientas de diseno: usar la variante de calzado o bolsos como base para explorar variaciones rapidas de concepto a partir de trazos simples en fases tempranas de diseno de producto.
- Educacion y divulgacion: mostrar en un taller o articulo como funciona un GAN condicional Pix2Pix ejecutando el modelo en el navegador con un artefacto pequeno y de licencia permisiva.
- Pruebas de concepto de pipelines image-to-image: servir como baseline ligero para comparar con modelos de difusion en tareas de boceto a imagen dentro de un entorno controlado de 128 x 128 px.
- Generacion de assets de baja resolucion: producir imagenes pequenas de calzado o bolsos para maquetas, placeholders o prototipos de interfaz donde no se requiere alta fidelidad.
- Investigacion sobre dominios limitados: la variante Sketchy, aunque experimental, permite estudiar el comportamiento del modelo con dibujo a mano alzada y comparar su degradacion frente a las variantes de dominio controlado.

## Benchmarks y rendimiento

La model card publica metricas de validacion por variante (L1, PSNR y SSIM). No se ofrecen comparaciones con otros modelos.

| Variante | Entrenado en | Val L1 (menor mejor) | PSNR (mayor mejor) | SSIM (mayor mejor) |
|---|---|---|---|---|
| shoes.onnx | Edges2Shoes | 0,083 | 15,0 dB | 0,733 |
| handbags.onnx | Edges2Handbags | 0,112 | 13,5 dB | 0,627 |
| sketchy.onnx | Sketchy (a mano alzada, experimental) | 0,239 | 10,8 dB | 0,204 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo esperable al tratarse de un modelo de imagen y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo opera a 128 x 128 px y el repositorio completo ocupa 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs integradas. Cualquier GPU consumer (por ejemplo, GTX 1050 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, y tambien en navegador mediante WebGPU o WebAssembly.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), ejecucion nativa en Python con onnxruntime, o conversion a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la resolucion de 128 x 128 px, se espera una latencia de milisegundos por imagen en hardware moderno, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia cualitativa, se puede contrastar con otras familias de la misma categoria:

| Modelo | Tipo | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| sketch-to-real-pix2pix | GAN condicional (Pix2Pix) | 128 x 128 px | MIT | ONNX en Hugging Face, pesos PyTorch en GitHub |
| Pix2Pix original (Isola et al.) | GAN condicional | 256 x 256 px tipico | BSD (referencia) | Codigo y pesos de referencia |
| Modelos de difusion image-to-image | Difusion | 512 px o superior | variable | Multiples repositorios |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: cada variante solo genera imagenes del dominio con el que se entreno (calzado o bolsos); fuera de ese dominio la calidad cae drasticamente.
- Resolucion fija de 128 x 128 px: no admite entradas de mayor tamano ni escalado nativo.
- La variante Sketchy es experimental y sus metricas son notablemente peores (SSIM 0,204, PSNR 10,8 dB), por lo que no es apta para produccion.
- Riesgo de artefactos y alucinacion visual: al ser un GAN pequeno, puede generar detalles inconsistentes o poco realistas, especialmente con bocetos ambiguos.
- Sin documentacion sobre sesgos: no se detalla la composicion de los datasets de entrenamiento ni posibles sesgos de representacion.
- Sin garantias de calidad en produccion: las metricas publicadas son de validacion sobre los propios datasets y no se han contrastado con evaluaciones independientes.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene revisar los terminos de los datasets originales (Edges2Shoes, Edges2Handbags, Sketchy) si se reutilizan los pesos.
- Ausencia de mantenimiento documentado: 0 descargas y 0 likes en el momento de la consulta, sin historial de actualizaciones mas alla de la creacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NasserHossam/sketch-to-real-pix2pix
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/NasserHossam/sketch-to-real-pix2pix
- Repositorio de codigo, entrenamiento y pesos PyTorch: https://github.com/NasserHossam/Sketch-to-Real-Image-Translation-cGAN
