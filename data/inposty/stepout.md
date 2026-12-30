# Inposty/stepout

## Resumen

Stepout 0.1 es un modelo de segmentación de personas y eliminación de fondo (matting) distribuido en formato ONNX por el usuario Inposty. Con un único archivo de 245 KB, el modelo separa personas de primer plano en imágenes y vídeos generando una máscara de primer plano con valores continuos entre 0 y 1. Está pensado para ejecutarse íntegramente en CPU, sin GPU, lo que lo hace adecuado para aplicaciones en dispositivos con recursos limitados.

El modelo se entrenó desde cero empleando únicamente datos sintéticos: personajes 3D generados con assets de MakeHuman/MPFB y fondos de Poly Haven, sin imágenes de personas reales ni pesos de terceros. Esta decisión de diseño evita problemas de privacidad y de licencias, pero limita la generalización a personas reales, tal y como reconoce el propio autor.

Se trata de una versión temprana (0.1). El autor compara el modelo con el selfie segmentation de MediaPipe y concluye explícitamente que no puede afirmar que Stepout 0.1 sea mejor en general: gana en algunos indicadores (especialmente en pelo en movimiento) y pierde en otros (ropa oscura, fondos oscuros). Es relevante ahora por su tamaño extremadamente reducido, su licencia Apache 2.0 y su capacidad de procesar vídeo con seguimiento temporal, aunque su madurez es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de segmentación; no se detalla la arquitectura interna) |
| Parámetros totales | no disponible (peso del archivo ONNX: 245 KB) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen `[1, 3, H, W]` con H y W múltiplos de 32) |
| Tipos de cuantización | no disponible (se distribuye un único archivo `stepout.onnx`; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 (modelo y código) |
| Formato de pesos | ONNX (archivo único `stepout.onnx`) |

## Arquitectura y entrenamiento

No se proporciona detalle de la arquitectura interna en la model card. El modelo se distribuye como un único grafo ONNX con dos tensores: entrada `picture` de forma `[1, 3, H, W]` en RGB con valores entre 0 y 1, y salida `mask` de forma `[1, 1, H, W]` con valores entre 0 (fondo) y 1 (persona). H y W deben ser múltiplos de 32. El entrenamiento se realizó con imágenes pequeñas de aproximadamente 256x160 a 224x192, y el modelo rinde mejor a resoluciones de 384x224, 320x288, 288x320 o 224x384.

El entrenamiento partió de cero, sin pesos ni máscaras de modelos de terceros y sin imágenes de personas reales. Los datos proceden de personajes 3D inventados con assets de MakeHuman/MPFB (CC0) y fondos y objetos de Poly Haven (CC0); dos de los modelos de pelo son obra de Elvaerwyn y punkduck. No se menciona el uso de RLHF/dpo ni de técnicas de ajuste por preferencias, algo coherente con una tarea de segmentación. El requisito de usar una instancia de `Stepout` por vídeo, que reutiliza la zona donde estaba la persona en el fotograma anterior, indica que el modelo incorpora algún mecanismo interno de seguimiento temporal para mejorar la coherencia entre fotogramas, aunque su implementación no se detalla.

## Capacidades

- Segmentación de primer plano de personas en imágenes RGB de 8 bits.
- Matting con máscara de valores continuos (0 a 1), no binaria, que permite composición con transparencia suave.
- Eliminación de fondo en imágenes: genera una imagen con fondo transparente.
- Eliminación de fondo en vídeo: procesa un `clip.mp4` y produce un vídeo con fondo transparente (requiere `ffmpeg`; el audio no se copia).
- Seguimiento temporal entre fotogramas: al reutilizar una instancia por vídeo, el modelo consulta la zona de la persona en el fotograma anterior, lo que mejora sensiblemente la calidad.
- Conservación notable de pelo en movimiento (frente a MediaPipe, el indicador "flying hair kept" pasa de 0,1 % a 46,9 % en el conjunto de prueba con clips de NASA).
- Ejecución en CPU mediante `onnxruntime`, sin necesidad de GPU.
- No soporta tool calling, agentes, texto ni capacidades multilingües: es un modelo estrictamente de visión.

## Casos de uso

- Eliminación de fondo en fotografías para tiendas en línea: el modelo genera una máscara continua que permite recortar personas de catálogo y componerlas sobre fondos de producto; su tamaño de 245 KB permite ejecutarlo en el propio dispositivo antes de subir la imagen.
- Videoconferencia y edición de vídeo: procesar un `clip.mp4` para generar un `.webm` con fondo transparente, útil para insertar presentadores sobre fondos virtuales o en ediciones con `ffmpeg`, aprovechando el seguimiento temporal por instancia.
- Prototipado rápido y aplicaciones de móvil o web: al ejecutarse en CPU (unos 4,5 ms por fotograma a 384x224 en un Apple M1 Max con 2 hilos), puede integrarse en aplicaciones de navegador o dispositivos sin GPU.
- Investigación en segmentación con datos sintéticos: sirve como referencia para estudiar la brecha simulación-a-realidad al haberse entrenado solo con personajes 3D de MakeHuman y fondos de Poly Haven.
- Creación de contenido con fondos transparentes sin retoque: el flujo `stepout.py person.jpg person.png` permite obtener recortes sin edición manual, adecuado para avatares o piezas gráficas.
- Generación de datos de entrenamiento para otros modelos: la máscara continua producida puede reutilizarse como pseudoetiqueta para entrenar segmentadores binarios en pipelines de visión por computador.
- Eliminación de fondo por lotes en servidores: un único archivo ONNX de 245 KB puede desplegarse con `onnxruntime` en contenedores ligeros sin dependencias pesadas de CUDA.

## Benchmarks y rendimiento

El autor publica una comparación frente al selfie segmentation de MediaPipe (orientación horizontal), un modelo de tamaño comparable. Los valores son porcentajes: menor es mejor, salvo en la última fila.

Conjunto A: 12 fotogramas de 4 clips de NASA, contornos dibujados a mano (el autor advierte que no es un conjunto neutral porque se consultaron mientras se trabajaba):

| Métrica | MediaPipe | Stepout 0.1 |
|---|---|---|
| Partes de la persona perdidas | 5,0 | 2,6 |
| Fondo restante | 2,3 | 1,6 |
| Pelo perdido | 27,8 | 17,6 |
| Fondo restante junto al pelo | 9,0 | 4,1 |
| Ropa oscura perdida | 2,4 | 0,8 |
| Fondo restante junto a ropa oscura | 5,2 | 2,2 |
| Pelo en movimiento conservado (mayor es mejor) | 0,1 | 46,9 |

El autor matiza que buena parte de esta ventaja se debe a un clip en el que MediaPipe pierde una cara, y que comparación por clip, Stepout es peor en 10 de 28 comparaciones.

Conjunto B: 3 fotogramas de una escena de calle nunca usada en el desarrollo, evaluados una sola vez justo antes de publicar:

| Métrica | MediaPipe | Stepout 0.1 |
|---|---|---|
| Partes de la persona perdidas | 7,3 | 6,4 |
| Fondo restante | 2,2 | 4,6 |
| Pelo perdido | 1,1 | 1,5 |
| Fondo restante junto al pelo | 8,8 | 6,3 |
| Ropa oscura perdida | 0,8 | 6,2 |
| Fondo restante junto a ropa oscura | 4,0 | 6,3 |

Conclusión del autor: no se afirma que Stepout 0.1 sea mejor que MediaPipe en general.

Velocidad: aproximadamente 4,5 ms por fotograma a 384x224 en un Apple M1 Max, solo CPU y 2 hilos. MediaPipe es más rápido, con 1,9 ms en la misma máquina.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecutarse en CPU con `onnxruntime`. No se proporcionan requisitos de memoria.
- GPU: no se recomienda ni se detalla ninguna GPU concreta.
- CPU: funciona en un Apple M1 Max con 2 hilos a 4,5 ms por fotograma a 384x224; no se publican datos para otras CPU.
- Despliegue: `onnxruntime` (Python), `opencv-python` y `numpy`; para vídeo se requiere además `ffmpeg`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión ONNX.
- Latencia/throughput: ~4,5 ms por inferencia a 384x224 en M1 Max (2 hilos, CPU). No se publican cifras de throughput en vídeo completo.
- Resoluciones recomendadas: 384x224, 320x288, 288x320 o 224x384; H y W múltiplos de 32.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto / entrada | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stepout 0.1 | archivo ONNX de 245 KB; número de parámetros no disponible | imagen `[1,3,H,W]`, H y W múltiplos de 32; entrenado en 256x160–224x192 | Mejor en pelo en movimiento (46,9 vs 0,1) y pelo perdido; peor en ropa oscura y fondos oscuros según el conjunto B | Apache 2.0 | Hugging Face `Inposty/stepout` |
| MediaPipe selfie segmentation (Google) | modelo de tamaño comparable según el autor; número de parámetros no disponible | imagen; orientación horizontal | Más rápido (1,9 ms vs 4,5 ms en M1 Max); mejor en ropa oscura en el conjunto B (0,8 vs 6,2) | no disponible en la información proporcionada | disponible (Google MediaPipe) |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos para comparar con otros modelos de matting o segmentación de personas más allá de MediaPipe.

## Limitaciones y advertencias

- Versión temprana (0.1): el autor advierte explícitamente de que el modelo falla claramente en algunos clips y recomienda leer los resultados antes de construir sobre él.
- El autor no afirma que Stepout 0.1 sea mejor que MediaPipe en general; en 10 de 28 comparaciones por clip fue peor.
- Pelo oscuro y ropa oscura en entornos oscuros pueden presentar huecos en la máscara.
- El pelo fino en movimiento se conserva solo parcialmente y puede quedar una neblina gris junto a él.
- Objetos situados justo al lado de la persona pueden permanecer en la imagen.
- El modelo está diseñado para personas; no se ha probado con animales ni objetos.
- Se ha probado con muy pocas personas reales; no se ha medido si funciona igual de bien con distintos tonos de piel, edades, tipos de ropa o cubrecabezas.
- Riesgo de sesgo por entrenamiento exclusivamente sintético (MakeHuman/MPFB y Poly Haven), lo que puede no reflejar la distribución de personas y escenas reales.
- No se dispone de métricas de alucinación en el sentido habitual (es un modelo de segmentación); el riesgo principal es una máscara incorrecta, no texto inventado.
- El procesamiento de vídeo no copia el audio.
- La licencia Apache 2.0 permite uso comercial, pero los activos de entrenamiento tienen sus propias condiciones: MakeHuman/MPFB y Poly Haven son CC0; la escena de *Tears of Steel* es CC BY 3.0 de Blender Foundation (solo usada en pruebas); los clips de NASA se usaron en pruebas y ni NASA ni Blender Foundation tienen relación con el modelo.
- El conjunto de prueba principal (clips de NASA) no es neutral y el autor lo advierte.

## Enlaces

- Hugging Face: https://huggingface.co/Inposty/stepout
- MakeHuman / MPFB (assets de entrenamiento): https://static.makehumancommunity.org/
- Poly Haven (fondos y objetos de entrenamiento): https://polyhaven.com/license
- Tears of Steel (escena de prueba, Blender Foundation): https://mango.blender.org/
