# ememdev/emem-satellite-split-v1

## Resumen

emem-satellite-split-v1 es un modelo de clasificación de imágenes satelitales Sentinel-2 desarrollado por ememdev que responde ocho preguntas binarias sobre cobertura del suelo: si cada tipo de cubierta ocupa al menos el 5 % de la imagen. El modelo se construye sobre el codificador facebook/dinov2-small como adaptador y emplea una arquitectura de inferencia dividida (split inference): la imagen permanece en el dispositivo y solo se transmiten 64 números por tesela (4.096 bytes en total) a la mitad que produce la respuesta.

La propuesta técnica es relevante porque demuestra que es posible obtener clasificación de cobertura del suelo con privacidad de datos mediante representaciones comprimidas de 8 bits, en lugar de enviar imágenes completas a un servidor. El modelo está etiquetado como preview y fue evaluado una sola vez sobre 267 ubicaciones no vistas, con los pesos congelados antes del test.

La entrada debe ser una imagen Sentinel-2 en color verdadero, de 8 bits, 510 x 510 píxeles a 10 m por píxel. La imagen se divide en 8 x 8 teselas de 64 píxeles que se amplían a 224 píxeles, DINOv2-small genera 768 dimensiones por tesela y una matriz fija reduce a 64 valores almacenados en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-small (ViT) como codificador con adaptador y tres redes pequeñas sobre la rejilla de teselas |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; el codificador DINOv2-small se distribuye aparte, 88 MB ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 510 x 510 píxeles) |
| Tipos de cuantizacion | Representación intermedia de 64 valores por tesela en 8 bits; el codificador debe usarse en float32 (ONNX) o float16 (GPU). No se recomienda int8 para el codificador |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (27 tensores); codificador ONNX float32 externo |

## Arquitectura y entrenamiento

El modelo sigue un esquema de inferencia dividida en dos mitades. La primera mitad, que se ejecuta en el dispositivo, corta la imagen Sentinel-2 de 510 x 510 píxeles en una rejilla de 8 x 8 teselas de 64 píxeles, amplía cada tesela a 224 píxeles y la pasa por DINOv2-small para obtener 768 dimensiones por tesela. Una matriz fija proyecta esas 768 dimensiones a 64 valores cuantizados en 8 bits, que constituyen el único dato transmitido (4.096 bytes en total). La segunda mitad, que recibe esos 64 números por tesela, aplica tres redes pequeñas sobre la rejilla y promedia sus salidas para producir la respuesta final.

El entrenamiento de la cabeza se realizó con aprendizaje supervisado ordinario sobre 833 ubicaciones adicionales del mismo conjunto de etiquetas, garantizando que ninguna ubicación de test comparta un cuadrado de 100 km con una de entrenamiento. Las etiquetas verdaderas proceden de cobertura del suelo anotada por personas para fechas entre 2017 y 2019. No se menciona RLHF ni DPO, al tratarse de un modelo de clasificación y no de generación de texto. El codificador DINOv2-small no se entrena en este paquete: se usa con los pesos originales de facebook/dinov2-small (sha256 `ae1e99fc...` en float16 para GPU; `83141175...` en ONNX float32 para el script).

## Capacidades

- Clasificación binaria de cobertura del suelo: responde ocho preguntas sí/no sobre si cada tipo de cubierta ocupa al menos el 5 % de la imagen (agua, construido, cultivos, árboles, suelo desnudo, matorral, hierba y vegetación inundada).
- Inferencia dividida con privacidad de datos: la imagen no sale del dispositivo; solo se transmiten 64 valores en 8 bits por tesela.
- Detección de incertidumbre: devuelve "no estoy seguro" cuando la puntuación cae entre 0,35 y 0,65.
- Rechazo de entradas fuera de distribución: rechaza imágenes que no se parecen a las de entrenamiento (rechazó 6 de las 267 ubicaciones de test).
- Procesamiento por teselas: divide la imagen en 64 teselas y agrega las predicciones mediante el promedio de tres redes pequeñas.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés en etiquetas y documentación.
- Sin capacidades de visión general: está especializado en imágenes Sentinel-2 en color verdadero de 510 x 510 píxeles a 10 m por píxel.

## Casos de uso

- Monitorización agrícola a escala regional: el modelo puede indicar si una parcela contiene al menos un 5 % de cultivos, árboles o suelo desnudo a partir de imágenes Sentinel-2, lo que permite filtrar teselas candidatas antes de un análisis más costoso.
- Detección de agua superficial: con una precisión del 95,9 % en la clase agua, es adecuado para alertas tempranas de inundaciones o seguimiento de masas de agua en cuadrículas de 510 x 510 píxeles.
- Cartografía de zonas construidas: la clase construido alcanza un 95,5 % de acierto, útil para actualizar inventarios de urbanización a partir de imágenes de 10 m por píxel.
- Procesamiento en el borde con privacidad: al transmitir solo 4.096 bytes por imagen, encaja en escenarios donde las imágenes satelitales son sensibles y no pueden salir del dispositivo o de la organización.
- Filtrado previo en pipelines de teledetección: como primera etapa que descarta teselas sin cobertura de interés (por ejemplo, sin árboles ni cultivos), reduce el volumen de datos que llega a modelos más pesados.
- Validación de calidad de productos Sentinel-2: el mecanismo de rechazo de entradas fuera de distribución permite detectar imágenes con nubes, nieve u otras condiciones no vistas durante el entrenamiento antes de procesarlas.
- Investigación en inferencia dividida: sirve como referencia reproducible para estudiar el compromiso entre compresión de representaciones (64 valores en 8 bits) y precisión de clasificación en modelos de visión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precisión media (8 clases, 267 ubicaciones no vistas) | 88,1 % (rango del 95 %: 86,8 a 89,5) |
| Línea base: responder siempre la clase más común | 73,3 % |
| Mismo codificador sobre la imagen completa reducida a 224 píxeles | 85,3 % |

Desglose por clase (precisión, rango del 95 %, clase más común, aciertos):

| Clase | Ubicaciones | Precisión (95 %) | Clase más común | Encuentra | Acierta al decir sí | ¿Puede nombrarse? |
|---|---|---|---|---|---|---|
| Agua | 52 | 95,9 % (93,3 a 98,1) | 80,5 % | 41 de 52 | 41 de 41 | sí, regla estricta |
| Construido | 36 | 95,5 % (92,9 a 97,8) | 86,5 % | 26 de 36 | 26 de 28 | sí, regla estricta |
| Cultivos | 88 | 91,4 % (88,0 a 94,5) | 67,0 % | 72 de 88 | 72 de 79 | sí, regla estricta |
| Árboles | 116 | 83,5 % (79,1 a 88,0) | 56,6 % | 92 de 116 | 92 de 112 | sí, solo barra de preview del 75 % |
| Suelo desnudo | 57 | 84,3 % (80,0 a 88,7) | 78,7 % | 24 de 57 | 24 de 33 | débil: falla 6 de 10; el script dice "no puedo saber" |
| Matorral | 121 | 75,3 % (69,9 a 80,4) | 54,7 % | 87 de 121 | 87 de 119 | no |
| Hierba | 39 | 87,6 % (83,3 a 91,5) | 85,4 % | 10 de 39 | 10 de 14 | no, no supera la clase más común |
| Vegetación inundada | 26 | 91,4 % (88,1 a 94,6) | 90,3 % | 5 de 26 | 5 de 7 | no, no supera la clase más común |

Reglas declaradas por el autor: la regla estricta exige al menos un 85 % de acierto, mejora clara sobre la clase más común y precisión equilibrada de al menos un 80 %. La regla de preview exige que el extremo inferior del rango sea al menos del 75 % y que supere claramente la clase más común; se fijó la noche anterior al test con las puntuaciones de desarrollo conocidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el codificador DINOv2-small en ONNX float32 ocupa 88 MB y en float16 aproximadamente la mitad, por lo que la memoria necesaria es pequeña.
- GPU recomendadas: no se especifican; el autor usó una GPU genérica con el codificador en float16. Cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para el codificador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (RTX 3060 o superior), aunque el autor no publica mediciones.
- Opciones de despliegue: script propio `satellite_split.py` con ONNX Runtime (float32) para CPU; en GPU se puede usar el codificador DINOv2-small en float16. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no medidos en un dispositivo real, según el autor. Se ejecutaron 37 de las 267 ubicaciones en CPU con el script, pero sin cifras de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem-satellite-split-v1 | no disponible (codificador DINOv2-small externo, 88 MB ONNX) | 510 x 510 píxeles, Sentinel-2 color verdadero | 88,1 % de precisión media en 8 clases binarias | apache-2.0 | Hugging Face |
| facebook/dinov2-small | no disponible en la información | 224 x 224 píxeles (entrada estándar de ViT) | 85,3 % en la misma tarea cuando se aplica a la imagen completa reducida a 224 píxeles (dato del autor) | no disponible en la información | Hugging Face |
| Línea base de clase mayoritaria | no aplica | no aplica | 73,3 % en la misma tarea | no aplica | no aplica |

No se han identificado en la información proporcionada otros modelos comparables de clasificación de cobertura del suelo con inferencia dividida.

## Limitaciones y advertencias

- Un solo tamaño y un solo sensor: solo se probó con imágenes Sentinel-2 en color verdadero de 510 x 510 píxeles a 10 m por píxel. El modelo no puede identificar qué sensor generó la imagen.
- La respuesta es "al menos el 5 % de la imagen, sí o no": no es un mapa ni una estimación de área.
- Cobertura de evaluación limitada: se registraron 400 ubicaciones y se puntuaron 267; 72 tenían demasiadas pocas etiquetas o demasiadas nubes, 60 no tenían imagen completa y 1 falló la descarga.
- Las etiquetas verdaderas son cobertura del suelo anotada por personas para fechas entre 2017 y 2019.
- No se probaron específicamente nubes, nieve ni otras estaciones del año.
- Tiempo y memoria no medidos en un dispositivo real.
- Los números transmitidos describen la imagen: si la imagen es privada, deben cifrarse; el script no lo hace.
- No comparar el 88,1 % con puntuaciones de modelos que asignan un único tipo de cobertura por tesela: es una pregunta distinta.
- El modelo es un preview: se probó una sola vez, con los pesos fijados antes del test. La precisión de 88,1 % no se recalculó con el script para las 230 ubicaciones restantes.
- No usar una versión int8 del codificador: sus números difieren demasiado según el autor.
- Clases no fiables: matorral, hierba y vegetación inundada no superan el criterio para ser nombradas; suelo desnudo es débil y el script responde "no puedo saber".
- Licencia apache-2.0: permite uso comercial, pero el codificador base facebook/dinov2-small se distribuye por separado y su licencia debe verificarse en su propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ememdev/emem-satellite-split-v1
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos de resultados completos: no disponible (la model card menciona un data set `eme...` cuyo nombre completo no aparece en la información proporcionada)
- Paper, blog, repositorio y demos: no disponibles en la información proporcionada
