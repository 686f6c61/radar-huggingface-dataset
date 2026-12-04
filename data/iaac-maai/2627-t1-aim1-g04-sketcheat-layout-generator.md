# iaac-maai/2627-t1-aim1-g04-sketcheat-layout-generator

## Resumen

Sketcheat layout model (LayoutCVAE v2) es un modelo generativo condicional desarrollado por el equipo 4 del curso AI Methods I del máster MaAI del IAAC (Institute for Advanced Architecture of Catalonia) durante el hackathon 2026/27. Resuelve un problema concreto de diseño arquitectónico asistido: dado el contorno de una vivienda, su superficie, el número de dormitorios y la presencia o ausencia de balcón, genera una zonificación de estancias en forma de mapas de píxeles. Es la pieza central del proyecto Sketcheat, una aplicación web que convierte bocetos de plantas en propuestas de distribución.

Técnicamente es un autoencoder variacional condicional (CVAE) exportado a ONNX (opset 17) y ejecutado con onnxruntime. El decoder recibe un vector latente de 32 dimensiones, la silueta de la vivienda rasterizada a 128 × 128 píxeles y un vector de condicionamiento de 7 dimensiones. Produce ocho mapas de 128 × 128 píxeles, uno por canal: salón, dormitorio, baño, cocina, balcón, muro, puerta y ventana.

Su relevancia es doble. Por un lado, demuestra un flujo completo de generación condicionada de plantas con un modelo pequeño (9,3 MB en ONNX) que cabe en cualquier servidor modesto. Por otro, documenta con honestidad sus límites: menos de la mitad de las imágenes crudas tienen el número correcto de dormitorios, por lo que el sistema depende de un postprocesado basado en reglas para producir planos utilizables. El modelo se entrenó sobre el dataset ResPlan (17.000 planos residenciales, 15.832 tras limpieza) y se publica con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional condicional (CVAE) con condicionamiento FiLM en cada bloque del decoder |
| Parametros totales | no disponible (el decoder ONNX ocupa 9,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija de 128 × 128 píxeles) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 como ONNX) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de habitaciones son fijas en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), ejecutable con onnxruntime |
| Dimension latente | 32 |
| Entrada | `z` (n × 32), `s` (n × 1 × 128 × 128), `c` (n × 7) |
| Salida | `maps` (n × 8 × 128 × 128), valores en [0, 1] |

## Arquitectura y entrenamiento

El modelo es un CVAE con un encoder que solo se usa durante el entrenamiento y un decoder que es lo que se distribuye. El encoder ve los mapas de habitaciones reales, la silueta y el vector de condicionamiento; el decoder ve el vector latente `z`, la silueta a varias resoluciones (de 8 a 128 píxeles) y el brief. La innovación de la versión 2 respecto a la v1 es que el condicionamiento llega a cada bloque del decoder mediante FiLM (Feature-wise Linear Modulation), es decir, una escala y un desplazamiento aprendidos por canal. El vector de condicionamiento `c` combina un one-hot de dormitorios (1, 2, 3, 4, 5+), un indicador binario de balcón y el área normalizada como (log(área en m²) − 4,8303) / 0,3944.

El entrenamiento usó el dataset ResPlan (CC BY 4.0): 17.000 planos residenciales, reducidos a 15.832 tras eliminar outliers sin cocina, con más de 300 m² o con menos de 30 m². La partición es por plano: 12.682 de entrenamiento, 1.580 de validación y 1.570 de test. La augmentación consistió en volteos aleatorios. La función de pérdida combina entropía cruzada binaria y Dice sobre los ocho mapas, más un término KL con β = 0,008 y free bits de 0,1. Se entrenó en GPU de Colab durante 51 épocas, con la mejor validación en la época 36. La exportación a ONNX se hizo con el script `02_server/publish.py` del repositorio.

## Capacidades

- Generación de zonificación de plantas: produce ocho mapas de probabilidad por píxel (salón, dormitorio, baño, cocina, balcón, muro, puerta, ventana) a partir de un contorno y un brief.
- Generación estocástica: cada conjunto de 32 números aleatorios de una normal estándar produce una distribución distinta, lo que permite muestrear múltiples opciones para la misma solicitud.
- Condicionamiento explícito: respeta el número de dormitorios (one-hot de 1 a 5+), la presencia de balcón y la superficie en metros cuadrados.
- Preprocesado integrado en la configuración: rotación automática a vertical si el contorno es más alto que ancho, escalado con margen del 5 % y eje y hacia abajo.
- Integración con postprocesado por reglas: el repositorio incluye `layout_core.py` y `service.py` para enderezar estancias, añadir muros, puertas y ventanas, descartar layouts inválidos y exportar a DXF.
- Salida directamente consumible: los mapas permiten derivar la habitación de cada píxel con un argmax sobre los cinco primeros canales.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural. Es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Generación de propuestas de distribución en estudios de arquitectura: el modelo produce varias zonificaciones para un contorno y un programa dados, que el arquitecto usa como punto de partida para iterar. Es adecuado porque genera opciones en milisegundos y permite muestrear decenas de alternativas con distintas semillas.
- Herramientas de diseño participativo: en talleres con clientes no técnicos, la aplicación Sketcheat permite introducir superficie, dormitorios y balcón y ver propuestas visuales inmediatas, lo que facilita la conversación sobre el programa funcional.
- Prototipado rápido en fases tempranas: con un contorno trazado a mano y un brief, el modelo ofrece una primera zonificación que se puede exportar a DXF y refinar en CAD, reduciendo el tiempo de las primeras iteraciones.
- Docencia de métodos de IA en arquitectura: el repositorio incluye notebooks de entrenamiento, evaluación y test, lo que lo convierte en un caso de estudio completo de CVAE condicionado con FiLM para estudiantes de máster.
- Investigación sobre generación condicionada de plantas: el modelo sirve como línea base reproducible sobre ResPlan para comparar arquitecturas, funciones de pérdida o estrategias de condicionamiento.
- Backend de aplicaciones web ligeras: al ocupar 9,3 MB en ONNX y ejecutarse con onnxruntime, se puede desplegar en un servidor pequeño (el proyecto lo hace en Render) sin GPU dedicada, lo que abarata el coste de servir la funcionalidad.
- Generación de datasets sintéticos de zonificación: las salidas se pueden usar para aumentar datos de entrenamiento de otros modelos de segmentación de plantas, siempre que se filtren con las reglas de validez incluidas.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la versión 2 con la versión 1 sobre las mismas solicitudes de validación, y evalúan la versión 2 sobre 300 contornos del split de test con las reglas de la aplicación.

| Metrica | v1 | v2 (este modelo) |
|---|---|---|
| Imagenes crudas con el numero correcto de dormitorios | 35 % | 46 % |
| Imagenes utilizables de 30 tras aplicar las reglas | 7,8 | 9,25 |
| Solicitudes con 5 opciones | 85 % | 92,5 % |

| Metrica sobre 300 contornos de test | Resultado |
|---|---|
| Solicitudes que obtienen cinco opciones | 91 % |
| Solicitudes que obtienen al menos una opcion | 98,7 % |
| Imagenes dibujadas que pasan las reglas | 21 % |

No se han publicado resultados en benchmarks estandar de visión por computador (mIoU, FID, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El decoder ONNX pesa 9,3 MB y las activaciones para un lote de 5 mapas de 128 × 128 son mínimas.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) acelera la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer y también en CPU: el despliegue de referencia del proyecto corre en Render sin GPU dedicada.
- Opciones de despliegue: onnxruntime (Python, C++, JavaScript, etc.), con posibilidad de servir mediante FastAPI o Flask. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo y la resolución de salida, la inferencia por lote de 5 mapas debería completarse en decenas de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sketcheat LayoutCVAE v2 | CVAE condicionado con FiLM, mapas de 8 canales | no disponible (9,3 MB ONNX) | 128 × 128 px | MIT | Hugging Face, ONNX |
| House-GAN / House-GAN++ | GAN relacional para plantas | no disponible en la informacion | grafos de estancias | codigo de investigacion | repositorios academicos |
| LayoutGAN / LayoutTransformer | Generacion de layouts como conjuntos de cajas | no disponible en la informacion | secuencias de elementos | codigo de investigacion | repositorios academicos |

No se dispone de datos de benchmarks comparativos directos entre estos modelos y Sketcheat en la información proporcionada, por lo que la comparación se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Las viviendas de cuatro o más dormitorios son raras en los datos de entrenamiento (616 con 4, 192 con 5+) y fallan con más frecuencia: solo el 75 % de las solicitudes de 4 dormitorios y una de cada tres de 5 dormitorios obtienen cinco opciones.
- En crudo, menos de la mitad de las imágenes generadas tienen el número correcto de dormitorios (46 %). Es imprescindible usar el modelo junto con reglas que validen el resultado y muestrear varias imágenes por solicitud.
- El modelo se ha probado sobre contornos trazados a partir de ResPlan, no sobre fotografías de bocetos reales hechos a mano, por lo que su generalización a entradas del mundo real no está validada.
- Los layouts siguen las convenciones del dataset ResPlan y no necesariamente la normativa de edificación ni las costumbres culturales de otros países.
- La puntuación que la aplicación usa para ordenar las opciones de una misma solicitud no se ha comparado con el criterio de arquitectos, por lo que no debe interpretarse como una medida de calidad profesional.
- El modelo no procesa texto ni lenguaje natural: las etiquetas de habitaciones son fijas y en inglés. No hay soporte multilingüe.
- Riesgo de alucinación en el sentido de generar distribuciones plausibles pero inviables (por ejemplo, baños sin acceso o cocinas sin ventilación); el postprocesado por reglas mitiga parte del problema, pero no lo elimina.
- La licencia MIT permite uso comercial, pero el dataset ResPlan subyacente tiene licencia CC BY 4.0, lo que conviene verificar si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g04-sketcheat-layout-generator
- Aplicación Sketcheat: https://sketcheat-team4.pages.dev
- Servidor de layouts: https://team4-layout-server.onrender.com
- Repositorio de código: https://github.com/iaac-maai/hackathon-team4-resplan
- Dataset ResPlan: https://github.com/dariabasha/ResPlan
- Notebook de entrenamiento v2: https://github.com/iaac-maai/hackathon-team4-resplan/tree/main/01_autoencoder/notebook
- Notebook de evaluación sobre test: https://github.com/iaac-maai/hackathon-team4-resplan/blob/main/01_autoencoder/notebook/09_test_outlines.ipynb
- Pipeline del proyecto: https://github.com/iaac-maai/hackathon-team4-resplan/blob/main/PIPELINE.md
- Script de exportación a ONNX: https://github.com/iaac-maai/hackathon-team4-resplan/blob/main/02_server/publish.py
