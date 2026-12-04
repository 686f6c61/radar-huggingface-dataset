# alenMangattu/screenparser-rfdetr-medium

## Resumen

ScreenParser RF-DETR Medium es un modelo de deteccion de objetos especializado en el analisis de capturas de pantalla de paginas web. Detecta los elementos de interfaz de usuario (botones, enlaces, campos de texto, casillas de verificacion, encabezados, imagenes, menus y un largo etcetera) devolviendo para cada uno una caja delimitadora, una clase y una puntuacion de confianza. Lo desarrolla el usuario de Hugging Face alenMangattu sobre la base del detector RF-DETR de Roboflow, afinando mediante LoRA la columna vertebral DINOv2.

El modelo resuelve un problema concreto en el ambito de la comprension de pantallas: la localizacion estructurada de elementos de interfaz en imagenes de paginas web, un paso previo necesario para tareas de automatizacion de navegadores, extraccion de informacion o agentes que operan sobre interfaces graficas. No genera texto: se limita a localizar y clasificar elementos, por lo que debe combinarse con OCR para leer las etiquetas.

Es relevante por su especializacion y su licencia permisiva (Apache-2.0), y por estar entrenado sobre el conjunto ScreenParse, un corpus de 94.000 capturas de pantalla con supervision completa de analisis de pantalla. Con 34 millones de parametros y entrenamiento a 1024 px, es un modelo ligero orientado a produccion que prioriza la deteccion de los elementos de formulario y pagina mas frecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de deteccion) con columna vertebral DINOv2 y ajuste fino LoRA |
| Parametros totales | 34 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (independiente del idioma de la pagina; clases de UI) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint `.pth` (libreria rfdetr) |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR, un detector de objetos construido sobre un transformer con columna vertebral DINOv2. En este caso se aplica un ajuste fino mediante LoRA sobre dicha columna vertebral, entrenando a una resolucion de 1024 px. La salida son cajas delimitadoras en pixeles de la captura, una clase entre las 53 clases de interfaz de usuario definidas por ScreenParse (disponibles en `class_names` del checkpoint) y una puntuacion de confianza.

El entrenamiento parte de los pesos COCO de RF-DETR y utiliza el conjunto ScreenParse (CC-BY-4.0, Gurbuz et al., 2026), compuesto por 94.000 capturas de pantalla. El proceso consta de dos fases: 5 epocas sobre esas 94.000 capturas y despues 2 epocas adicionales sobre 47.000 capturas no vistas previamente, con una tasa de aprendizaje mas baja. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de elementos de interfaz en capturas de pantalla de paginas web: devuelve caja, clase y confianza para cada elemento.
- Clasificacion en 53 clases de UI de ScreenParse (botones, enlaces, campos de texto, casillas, botones de radio, encabezados, imagenes, menus, logos, etc.).
- Localizacion precisa de los elementos de formulario y pagina mas comunes, con mejor rendimiento en radio buttons, campos de texto, casillas, encabezados, logos, imagenes, texto y botones.
- Entrada flexible: ruta de archivo, imagen PIL o array numpy RGB; las cajas se devuelven en pixeles de la captura original.
- Ejecucion en GPU (CUDA o Apple MPS) cuando esta disponible, con soporte de CPU (mas lento).
- No realiza OCR ni genera texto: no lee las etiquetas de los elementos; debe combinarse con un motor OCR.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso por si mismo.

## Casos de uso

- Automatizacion de navegadores y testing de interfaces: el modelo localiza botones, campos y enlaces en una captura para que un script de automatizacion (por ejemplo, Playwright o Selenium) pueda hacer clic o rellenar formularios con coordenadas precisas.
- Agentes que operan sobre interfaces graficas: sirve como modulo de percepcion que convierte una captura en una lista estructurada de elementos interactivos, sobre la que un agente de nivel superior decide acciones.
- Extraccion de estructura de paginas web: a partir de una captura se obtiene un inventario de elementos (encabezados, imagenes, menus, formularios) util para catalogacion, auditoria de accesibilidad o analisis de maquetacion.
- Rellenado automatico de formularios: la deteccion fiable de campos de texto (AP50-95 de 0.70) y casillas (0.68) permite identificar los controles de entrada y dirigir la escritura o el marcado.
- Monitorizacion de cambios en paginas: comparar las detecciones entre capturas sucesivas para detectar aparicion o desaparicion de elementos de interfaz.
- Preprocesado para pipelines de OCR: el modelo delimita las regiones de texto (AP50-95 de 0.42 en la clase Text), lo que permite recortar y enviar solo esas zonas a un motor OCR, reduciendo coste y ruido.
- Analisis de capturas en lote para investigacion sobre interfaces: al ser ligero (34M) y con licencia Apache-2.0, se puede desplegar a escala para etiquetar o estudiar grandes colecciones de capturas.

## Benchmarks y rendimiento

Resultados sobre 2.982 capturas de prueba de sitios web nunca vistos en entrenamiento (promedios sobre las 53 clases, muchas de ellas raras):

| Metrica | Valor |
|---|---|
| mAP50 | 0.265 |
| mAP50-95 | 0.206 |
| Precision | 0.30 |
| Recall | 0.27 |
| F1 | 0.26 |

Rendimiento por clase (AP50-95) en los elementos comunes:

| Clase | AP50-95 |
|---|---|
| Radio button | 0.78 |
| Text input | 0.70 |
| Checkbox | 0.68 |
| Heading | 0.55 |
| Logo | 0.53 |
| Image | 0.51 |
| Text | 0.42 |
| Button | 0.40 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 34 millones de parametros el modelo es muy ligero y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con CUDA (por ejemplo, RTX 3060, RTX 4090, A100, H100) o Apple MPS; el modelo usa GPU si esta disponible.
- Cabe en GPU de consumo: si, dado su tamano reducido (34M parametros, repo de 0.1 GB).
- Opciones de despliegue: libreria `rfdetr` (con `huggingface_hub` para descargar el checkpoint); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de deteccion de elementos de interfaz de usuario, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio RF-DETR (Roboflow, Apache-2.0) es el modelo base sobre el que se construye este ajuste; este checkpoint anade la especializacion en las 53 clases de UI de ScreenParse frente a las clases genericas de COCO del RF-DETR original.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| ScreenParser RF-DETR Medium | 34M | no aplica | Apache-2.0 | 53 clases de UI web |
| RF-DETR (base) | no disponible | no aplica | Apache-2.0 | Deteccion generica (COCO) |
| Alternativas de deteccion de UI | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre paginas web renderizadas: el rendimiento puede degradarse en aplicaciones de escritorio nativas o moviles.
- Debil en elementos raros (desplegables, tablas, pestanas, selectores de fecha) y en editores de texto enriquecido, que a menudo no reconoce como campos de entrada.
- Solo devuelve cajas y clases, sin texto: requiere un OCR externo para leer las etiquetas.
- El rendimiento global es modesto (mAP50 de 0.265, F1 de 0.26) porque promedia 53 clases con muchas raras; conviene ajustar el umbral a ~0.3, ya que con el valor por defecto de RF-DETR (0.5) solo se muestran los elementos mas seguros.
- Riesgo de falsos positivos y negativos en clases poco representadas; validar sobre el dominio concreto antes de produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0, que permite uso comercial; el conjunto de datos ScreenParse es CC-BY-4.0 y exige atribucion.
- Caveat para produccion: al ser un modelo de deteccion, los errores de localizacion o clasificacion se propagan directamente a los sistemas que dependan de sus cajas (automatizacion, agentes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alenMangattu/screenparser-rfdetr-medium
- Conjunto de datos ScreenParse: https://huggingface.co/datasets/docling-project/screenparse
- Repositorio RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Paper ScreenParse (ICML 2026): arXiv:2602.14276 (https://arxiv.org/abs/2602.14276)
