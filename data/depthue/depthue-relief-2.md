# depthue/depthue-relief-2

## Resumen

Depthue Relief 2 es un modelo de estimación de profundidad orientado a la generación de bajorrelieves y mapas de altura, desarrollado por Depthue. Se trata de un ajuste fino de Depthue Relief 1, que a su vez deriva de la arquitectura Depth Anything V2 Small (24,8 millones de parámetros). El modelo convierte una fotografía de una persona, mascota o estatua en un bajorrelieve directamente tallable: comprime la profundidad para que el sujeto no sobresalga como un globo, conserva el detalle fino y deja el fondo plano, todo en una sola pasada sin necesidad de recortar el sujeto previamente.

La relevancia del modelo radica en que resuelve un problema práctico en flujos de grabado láser y mecanizado CNC: un mapa de profundidad convencional no es un relieve. Si se talla tal cual, la nariz se convierte en un acantilado y la figura emerge de la pared. Los esculpidores comprimen la profundidad y conservan las pendientes pequeñas, pero aplicar esa compresión después de un modelo de profundidad estándar aplana también el fondo salvo que alguien recorte el sujeto antes. Relief 2 aprende a producir directamente el relieve comprimido, con el fondo plano.

El modelo se distribuye en formato ONNX (fp32, fp16 y 8 bits) para ejecutarse en el navegador con Transformers.js, y también en safetensors para Python con la librería `transformers`. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 Small (red de estimación de profundidad monocular basada en transformer) |
| Parámetros totales | 24.785.089 (24,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | fp32, fp16 (WebGPU) y 8 bits (WASM) en formato ONNX |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (fp32, fp16, 8 bits) |

## Arquitectura y entrenamiento

Depthue Relief 2 reutiliza la red de Depth Anything V2 Small, con 24,8 millones de parámetros, y ha sido entrenado adicionalmente por Depthue a partir de Depthue Relief 1. El objetivo de entrenamiento es un bajorrelieve de dominio de gradiente (gradient-domain bas-relief), nivelado y con el fondo a cero, derivado de la profundidad real de cada render. El modelo aprende así a comprimir la profundidad del sujeto y a identificar dónde termina este para mantener el fondo plano sin recorte previo.

Los datos de entrenamiento son exclusivamente renders: no se utilizó ninguna subida de clientes. Cada modelo 3D empleado está acreditado en el archivo `CREDITS.md` del repositorio. La evaluación se realizó sobre 600 imágenes de test renderizadas a partir de modelos 3D excluidos del entrenamiento, 300 de ellas correspondientes a cabezas, bustos y animales. El modelo se distribuye con archivos ONNX en fp32 y fp16 para WebGPU y un archivo de 8 bits para WASM, además de los pesos en safetensors.

## Capacidades

- Estimación de profundidad monocular orientada a la generación de bajorrelieves y mapas de altura.
- Compresión automática de la profundidad del sujeto para evitar que sobresalga en exceso, conservando las pendientes finas.
- Fondo plano automático sin necesidad de un paso de recorte (cut-out) del sujeto.
- Conservación del detalle fino (rizos, párpados, crestas de pelaje) en el relieve generado.
- Soporte de sujetos de tipo retrato humano, mascotas y estatuas o bustos.
- Capacidad de procesar monedas y placas, donde el objetivo es el propio relieve nivelado.
- Ejecución en navegador mediante Transformers.js con WebGPU (fp16) o WASM (8 bits).
- Ejecución en Python con `transformers` (`AutoModelForDepthEstimation`).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de texto o audio, al ser un modelo puramente de visión.

## Casos de uso

- Grabado láser de retratos y mascotas: el modelo genera directamente un mapa de altura con el fondo plano y el sujeto comprimido, listo para convertir en trayectorias de grabado sin recorte manual previo.
- Mecanizado CNC de bajorrelieves: la salida sirve como mapa de altura para fresado en 3D de bustos, estatuas o retratos, con la profundidad ya comprimida a una escala tallable.
- Generación de relieves para impresión 3D: el mapa de altura puede convertirse en una malla STL (la herramienta de Depthue ofrece exportación STL) para fabricar placas con relieve.
- Herramientas web en el navegador: al ejecutarse con Transformers.js sobre WebGPU o WASM, permite ofrecer generación de relieves en el cliente sin subir la foto a un servidor.
- Procesamiento de bustos y estatuas de museo: el modelo produce relieves limpios de esculturas y bustos de mármol con fondo plano, útil para catálogos o reproducciones.
- Monedas y placas conmemorativas: el modelo mantiene los sujetos de tipo moneda (correlación 0,95) y placa (0,94), adecuado para digitalizar o reproducir relieves ya existentes.
- Integración en pipelines de diseño personalizado: al ser un modelo de 24,8 M de parámetros y licencia Apache 2.0, puede incrustarse en flujos de producción de placas personalizadas para clientes.

## Benchmarks y rendimiento

Evaluación sobre 600 imágenes de test renderizadas con modelos 3D excluidos del entrenamiento (300 de cabezas, bustos y animales). Todas las métodos a 770 px; cada método se ajusta al objetivo por escala y desplazamiento antes de puntuar.

| Método (todos a 770 px) | Cabezas y animales: forma | Cabezas y animales: detalle fino | Cabezas y animales: relieve falso en el fondo | Objetos: forma |
|---|---:|---:|---:|---:|
| Depth Anything V2 Small + compresión sobre toda la foto | 0,64 | 0,40 | 0,304 | 0,66 |
| Depthue Relief 1 + compresión sobre toda la foto | 0,66 | 0,43 | 0,302 | 0,65 |
| Depth Anything V2 Small + compresión dentro de un recorte perfecto (máscara real) | 0,86 | 0,52 | 0,016 | 0,86 |
| Depthue Relief 1 + compresión dentro de un recorte perfecto (máscara real) | 0,89 | 0,53 | 0,014 | 0,88 |
| **Depthue Relief 2**, salida propia | 0,87 | 0,58 | 0,015 | 0,86 |

- **Forma**: correlación entre el relieve del método y el objetivo sobre el sujeto (1 es perfecto).
- **Detalle fino**: la misma correlación tras restar un desenfoque de 3 px (rizos, párpados, crestas de pelaje).
- **Relieve falso en el fondo**: cuánto se aleja el fondo de estar plano, como proporción de la altura media del sujeto (menor es mejor).
- En monedas, Relief 2 obtiene 0,95 frente a 0,93 de Relief 1; en placas, 0,94 frente a 0,93.
- El archivo `benchmark.json` del repositorio contiene todos los números por familia.

Advertencia del autor: las imágenes de test provienen del mismo renderizador que las de entrenamiento, por lo que la tabla demuestra que el entrenamiento funcionó, no cómo rinde el modelo sobre fotos reales. En fotos reales, juzgado a ojo, bustos, estatuas y personas salen limpios con fondo plano; el pelaje sale demasiado suave porque los animales 3D de entrenamiento tienen el pelo pintado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (24,8 M de parámetros). En fp32 los pesos ocupan aproximadamente 100 MB; en fp16, unos 50 MB; en 8 bits, unos 25 MB, más el coste de activaciones de la imagen de entrada (770 px).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta de navegador (fp16); en servidor, GPU de gama baja o incluso CPU son suficientes dada la escala del modelo.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3080, RTX 3060 e incluso GPUs integradas con WebGPU.
- Opciones de despliegue: Transformers.js en navegador (WebGPU con fp16, WASM con 8 bits), Python con `transformers` (`AutoModelForDepthEstimation`), y la herramienta web de Depthue con vista previa 3D y exportación STL.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (forma, cabezas y animales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depthue Relief 2 | 24,8 M | no aplica (visión) | 0,87 (fondo 0,015) | Apache 2.0 | Hugging Face, ONNX y safetensors |
| Depthue Relief 1 | no disponible | no aplica (visión) | 0,66 con compresión posterior; 0,89 con recorte perfecto | Apache 2.0 | Hugging Face |
| Depth Anything V2 Small | 24,8 M | no aplica (visión) | 0,64 con compresión posterior; 0,86 con recorte perfecto | Apache 2.0 | Hugging Face |

La ventaja de Relief 2 frente a los otros dos es que alcanza el rango de forma de un método con recorte perfecto (0,86-0,89) sin necesitar máscara, con más detalle fino (0,58 frente a 0,52-0,53) y con el fondo plano (0,015 frente a 0,30 cuando no hay recorte).

## Limitaciones y advertencias

- Los benchmarks provienen de renders del mismo renderizador que el entrenamiento; no garantizan el rendimiento sobre fotos reales.
- En fotos reales, el pelaje y el cabello salen demasiado suaves, porque los animales 3D de entrenamiento tienen el pelo pintado. El autor propone añadir detalle fino de Depth Anything V2 Small con un peso de 0,025 a 0,05 del rango del relieve; por encima de 0,08 empieza a parecer una foto en relieve.
- El modelo está especializado en bajorrelieves de retratos, mascotas, estatuas, monedas y placas; no es un modelo de profundidad generalista.
- No dispone de componente lingüístico ni multilingüe; no aplica el soporte de idiomas.
- Riesgo de alucinación en el sentido de inventar detalle de profundidad en zonas ambiguas de la imagen; no hay datos específicos sobre sesgos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- Para fotos no cuadradas debe pasarse la forma propia de la imagen con el lado largo a 770 px y múltiplos de 14.
- El modelo se distribuye con 71 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco adoptado.

## Enlaces

- Hugging Face: https://huggingface.co/depthue/depthue-relief-1
- Modelo base: https://huggingface.co/depthue/depthue-relief-1
- Herramienta web (modo "Portrait", vista previa 3D y exportación STL): https://depthue.com/tools/depth-map-generator/
- Sitio del autor: https://depthue.com
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Repositorio del modelo: https://huggingface.co/depthue/depthue-relief-2
