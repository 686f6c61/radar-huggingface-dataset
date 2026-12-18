# ai-journey-india/kolam-kala-vae

## Resumen

Kolam Kala VAE es un modelo generativo de tipo VAE convolucional desarrollado por Raj y Bhavesh Patil dentro del proyecto educativo ai-journey. Genera imágenes de kolams (diseños geométricos tradicionales de Tamil Nadu) de 64 x 64 píxeles a partir de un vector latente de 32 números aleatorios con distribución normal estándar. La arquitectura reduce la imagen mediante cuatro capas convolucionales hasta un espacio latente de 32 dimensiones y la reconstruye con cuatro convoluciones transpuestas.

El modelo se presenta como la línea base de un proyecto mayor (Kolam Kala) que compara un VAE con un DCGAN para generar arte generativo. Es relevante como ejemplo didáctico de arquitectura VAE y como caso de estudio de evaluación de modelos generativos frente a reglas formales de un dominio concreto. Con 1.776.065 parámetros totales (824.257 en el decodificador), su huella es mínima y puede entrenarse en una GPU de portátil.

No está pensado para uso comercial ni para sustituir el arte real: el propio autor indica que el modelo aprendió de kolams generados por reglas programáticas, no de kolams dibujados por artistas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE convolucional (4 convoluciones + 4 convoluciones transpuestas) |
| Parámetros totales | 1.776.065 (metadatos Hub: 1.777.473) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible; el ONNX almacena pesos en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder + decoder), ONNX (solo decoder, 1.7 MB) |

## Arquitectura y entrenamiento

El modelo es un VAE convolucional con cuatro capas convolucionales de reducción hasta un mapa de 4 x 4, un espacio latente de 32 dimensiones y cuatro convoluciones transpuestas para reconstruir la imagen de 64 x 64 píxeles. La salida es una imagen en escala de grises con valores entre 0 (fondo) y 1 (harina de arroz). El decodificador por sí solo tiene 824.257 parámetros y es lo único necesario para generar muestras.

El entrenamiento se realizó sobre 18.000 kolams generados por un programa propio (más 1.000 de validación y 1.000 de test), con rejillas de 7 x 7 puntos en tres formas, simetría de cuarto de giro y sin duplicados ni siquiera tras rotaciones o reflexiones. Se usó una única RTX 3050 Ti de portátil (4 GB), precisión fp16, batch de 256, optimizador AdamW con one-cycle learning rate (pico de 2e-3), 40 épocas y aproximadamente un minuto de entrenamiento. La función de pérdida combina entropía cruzada binaria por píxel más divergencia KL, cuyo peso completo se activa tras diez épocas.

## Capacidades

- Generación incondicional de imágenes de kolams de 64 x 64 píxeles en escala de grises.
- Muestreo desde un vector latente de 32 dimensiones con distribución normal estándar.
- Generación por lotes (el ejemplo de la model card produce 4 imágenes simultáneas).
- Inferencia en navegador mediante el export ONNX del decodificador con pesos en 16 bits.
- No dispone de capacidades de texto, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Generación de patrones decorativos para proyectos educativos: el modelo produce kolams en 64 x 64 a partir de ruido, útil para demostrar cómo funciona un VAE en un curso o taller.
- Comparación de arquitecturas generativas: sirve como línea base frente al DCGAN del mismo proyecto para evaluar validez, diversidad y memorización.
- Prototipado de arte generativo en navegador: el ONNX del decodificador (1.7 MB) permite integrar generación de kolams en una web sin backend pesado.
- Estudio de evaluación formal de modelos generativos: el conjunto de reglas del generador (simetría de cuarto de giro, bucles cerrados, puntos en rejilla) sirve como banco de pruebas para medir validez estructural.
- Generación de datasets sintéticos de patrones geométricos: puede usarse para aumentar datos en tareas de clasificación o detección de simetrías en imágenes pequeñas.
- Demostración de entrenamiento en hardware modesto: el modelo se entrenó en una GPU de 4 GB en aproximadamente un minuto, lo que lo convierte en un ejemplo reproducible para docencia.

## Benchmarks y rendimiento

Evaluación sobre 1.000 muestras aleatorias frente a las reglas del generador:

| Métrica | Kolams reales de test | VAE | DCGAN |
|---|---|---|---|
| Válido (sigue todas las reglas) | 100% | 60,7% | 14,0% |
| · Igual tras cuarto de giro | 100% | 79,3% | 15,2% |
| · Bucles cerrados, sin cabos sueltos | 100% | 76,3% | 94,4% |
| · Puntos en la rejilla | 100% | 79,5% | 95,1% |
| Diversidad: válidos y distintos (de 1.000) | 1.000 | 607 | 25 |
| · Distancia media entre dos dibujos | 15,8 | 14,5 | 10,0 |
| Memorización: válidos presentes en entrenamiento (azar: 8,1%) | 0% | 6,1% | 37,1% |
| · Distancia al kolam de entrenamiento más cercano (frescos: 4,7) | 4,7 | 5,4 | 4,9 |
| Válidos, distintos y nuevos (de 1.000; frescos: 918) | 1.000 | 570 | 20 |
| KID x 1000 (menor es mejor) | 0,0 | 4,6 | 188,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo completo ocupa 7,1 MB en safetensors y el decodificador ONNX 1,7 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB; el entrenamiento se realizó en una RTX 3050 Ti de portátil.
- Cabe en cualquier GPU de consumo actual e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch (safetensors), ONNX Runtime (navegador o servidor), integración directa en Python mediante el repositorio del proyecto.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo de 40 épocas tardó aproximadamente un minuto en una RTX 3050 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolam Kala VAE | 1.776.065 (824.257 en decoder) | 64 x 64 px, latente de 32 | 60,7% válidos, KID 4,6 | MIT | Hugging Face + ONNX |
| Kolam Kala DCGAN | No disponible | 64 x 64 px | 14,0% válidos, KID 188,1 | MIT (según proyecto) | Hugging Face |
| VAEs genéricos de imágenes pequeñas | Variable | Variable | No disponible | Variable | Variable |

## Limitaciones y advertencias

- 39 de cada 100 muestras incumplen alguna regla del generador; los fallos más frecuentes son esquinas a medio dibujar o cruces inconsistentes.
- Solo genera un tipo de kolam: rejilla de 7 x 7 puntos, líneas en bucle (sikku) y simetría de cuarto de giro. No cubre otras rejillas, formas libres, flores, aves ni lámparas.
- "Válido" significa que cumple las reglas del generador, no que sea bello ni que un artista lo considere un buen kolam; ningún artista ha evaluado las imágenes.
- Resolución fija de 64 x 64 píxeles; la demo amplía la imagen con suavizado de bordes.
- Riesgo de memorización: el 6,1% de las muestras válidas aparecen en el conjunto de entrenamiento (frente a un 8,1% esperado por azar).
- No debe presentarse el resultado como kolam hecho a mano ni como obra de un artista.
- Licencia MIT: permite uso comercial, pero el autor restringe explícitamente el uso a aprendizaje y experimentación con patrones.

## Enlaces

- Hugging Face: https://huggingface.co/ai-journey-india/kolam-kala-vae
- Modelo DCGAN del mismo proyecto: https://huggingface.co/ai-journey-india/kolam-kala-dcgan
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/kolam-kala
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/03-kolam-kala
- Generador de kolams: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/src/kolam_gen.py
- Notebook de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/notebooks/03_evaluation.ipynb
