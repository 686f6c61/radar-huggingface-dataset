# foliokestrel/folio-orient-bengali

## Resumen

Folio Orient Bengali es un clasificador de imagen de muy pequeno tamano (108.180 parametros, 432 kB en formato ONNX) desarrollado por foliokestrel que estima el giro horario necesario para enderezar una pagina impresa en bengali escaneada. Resuelve un problema concreto dentro de pipelines de digitalizacion de documentos historicos: determinar la orientacion correcta de cada pagina antes de pasarla a un motor de OCR, evitando que el reconocimiento de texto se ejecute sobre imagenes giradas 90, 180 o 270 grados.

El modelo es una especializacion del modelo base foliokestrel/folio-orient, reentrenada o adaptada para el alfabeto y la tipografia bengali. Funciona localmente en CPU o en navegador mediante ONNX Runtime y WebAssembly, sin dependencia de servicios externos. Su enfoque es deliberadamente conservador: cuando las evidencias de los parches de texto son debiles, devuelve la pagina sin girar y la marca para revision humana (`needs_review`), en lugar de arriesgar una orientacion incorrecta.

Su relevancia practica radica en la relacion entre coste y beneficio: con un modelo de menos de medio megabyte se obtiene una clasificacion de orientacion en unos 136 ms por pagina en un solo nucleo de CPU, con una tasa de acierto del 100% sobre las vistas aceptadas en el conjunto de evaluacion de 32 paginas de la British Library. Es una pieza de infraestructura mas que un modelo generativo, pensada para integrarse en herramientas de preprocesado documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imagen; grafo ONNX, detalles de capas no publicados) |
| Parametros totales | 108.180 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | Bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), con `config.json` que registra el digest SHA-256 y las formas de entrada y salida del grafo |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagen que opera sobre parches de texto de la pagina escaneada y agrega sus predicciones para estimar el giro horario necesario (0, 90, 180 o 270 grados). La model card no detalla la arquitectura interna de la red (numero de capas, tipo de bloques convolucionales o transformer), solo que se distribuye como grafo ONNX con formas de entrada y salida documentadas en `config.json`. El proceso de decision calcula una probabilidad media sobre los parches y aplica un umbral de 0,70: por encima de ese valor acepta el giro propuesto; por debajo, devuelve la pagina sin girar con `needs_review` activado. El autor advierte explicitamente que ese umbral no tiene interpretacion probabilistica calibrada.

El entrenamiento utilizo palabras, frases cortas, numerales y fragmentos de texto bengali renderizados por computadora, segun indica la seccion de entrenamiento y alcance de la model card (el texto proporcionado se interrumpe en ese punto). No se documentan el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste fino con datos reales de escaneos. La evaluacion se realizo sobre conjuntos externos: 32 paginas reservadas de la British Library y un test separado de la Digital Library of India con 188 vistas en bengali o escritura mixta.

## Capacidades

- Estimacion de orientacion de pagina: predice el giro horario (0, 90, 180 o 270 grados) necesario para que una pagina bengali escaneada quede legible.
- Clasificacion por parches de texto con agregacion de evidencia y umbral de confianza configurable (0,70 por defecto sobre la probabilidad media de los parches).
- Mecanismo de derivacion a revision: cuando la evidencia es debil, no gira la pagina y marca `needs_review`, permitiendo intervencion humana.
- Ejecucion local en CPU mediante ONNX Runtime, sin GPU ni servicios externos.
- Ejecucion en navegador mediante WebAssembly, con lectura, ajuste manual del giro y guardado en PNG sin perdida.
- Procesamiento por lotes: carga unica del modelo y paso de imagenes Pillow a la misma instancia.
- Revision de PDFs: herramienta que propone un giro por pagina fisica y genera una hoja de decisiones editable.
- Deteccion de tablas y mapas girados en escaneos largos, con ranking de candidatos.
- Integracion opcional con Tesseract OSD como segunda opinion en las paginas derivadas, y transcripcion con datos entrenados de bengali.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de orientacion.

## Casos de uso

- Digitalizacion masiva de libros bengalies: el modelo se inserta como paso previo al OCR para normalizar la orientacion de cada pagina escaneada; su coste de 136 ms por pagina en un nucleo de CPU lo hace viable sobre lotes de miles de imagenes sin infraestructura GPU.
- Preprocesado en pipelines de OCR con Tesseract: combinado con `--osd-fallback`, solo consulta OSD cuando el modelo pequeno deriva la pagina, reduciendo el coste total; en la evaluacion, la politica consulto OSD en 33 de 128 vistas y acepto 109 giros sin errores observados.
- Revision asistida de PDFs de libros: la herramienta de PDF propone un giro por pagina fisica y genera una hoja de decisiones editable, adecuada para bibliotecarios que revisan digitalizaciones antes de publicarlas.
- Correccion manual en navegador: el lector web permite cargar un escaneo local, inspeccionar la propuesta, ajustar el giro y exportar un PNG sin perdida, todo procesado en el dispositivo; util para investigadores que trabajan con material sensible que no debe salir de su equipo.
- Localizacion de tablas y mapas girados: la herramienta de ranking senala paginas candidatas a contener tablas o mapas en orientacion incorrecta dentro de escaneos largos; en el ejemplo de ocho paginas, tres tablas giradas aparecian entre las cuatro primeras sugerencias.
- Mejora de la tasa de reconocimiento en colecciones historicas: enderezar la pagina antes del OCR reduce el error de caracteres; en 17 transcripciones reservadas, el CER paso del 56,39% con la imagen tal cual al 31,86% solo con el especialista y al 28,81% con el fallback o con OSD.
- Control de calidad en proyectos de patrimonio digital: el flag `needs_review` permite separar automaticamente las paginas dudosas (por ejemplo, titulos de dos lineas muy dispersos) para inspeccion manual, sin bloquear el resto del lote.

## Benchmarks y rendimiento

| Conjunto | Metrica | Folio Orient Bengali | Tesseract OSD |
|---|---|---|---|
| British Library, 32 paginas reservadas (128 vistas) | Aciertos antes del umbral | 127/128 | No disponible |
| British Library, 32 paginas reservadas | Vistas aceptadas al umbral 0,70 | 95, todas correctas | 107, todas correctas |
| British Library, 32 paginas reservadas | Tiempo mediano por pagina (1 nucleo CPU) | 136 ms | 476 ms (instancia reutilizada) |
| Digital Library of India (188 vistas bn/mixtas) | Vistas aceptadas | 181, con 1 giro erroneo | 155, todas correctas |
| British Library, navegador Chromium (128 vistas) | Vistas aceptadas al umbral 0,70 | 102, todas correctas | No aplica |
| Politica con fallback OSD (128 vistas) | Consultas a OSD / giros aceptados | 33 consultas / 109 aceptados, 0 errores observados | No aplica |
| 17 transcripciones reservadas | CER con imagen tal cual | 56,39% | No disponible |
| 17 transcripciones reservadas | CER solo con el especialista | 31,86% | No disponible |
| 17 transcripciones reservadas | CER con fallback o solo OSD | 28,81% | 28,81% |

El autor advierte que los resultados del fallback son retrospectivos: la politica se diseno despues de ver ambos paneles de evaluacion.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- Tamano en disco: aproximadamente 432 kB para `model.onnx`; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna sirve; el tiempo mediano es de 136 ms por pagina en un solo nucleo.
- Cabe en cualquier GPU consumer, pero no aporta ventaja: el cuello de botella es la carga de imagen y el preprocesado, no el calculo de la red.
- Opciones de despliegue: ONNX Runtime en Python (recomendado Python 3.10+), WebAssembly en navegador servido con `python -m http.server`, y uso por lotes cargando el modelo una sola vez y reutilizando la instancia.
- Latencia: 136 ms por pagina en CPU con Folio frente a 476 ms con una instancia reutilizada de Tesseract OSD, en las mismas condiciones de imagen ya decodificada.
- Dependencias opcionales: `tesserocr==2.9.2` y datos entrenados `osd.traineddata` y `ben.traineddata` de `tessdata_fast` para el fallback y la transcripcion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Enfoque | Licencia |
|---|---|---|---|---|---|
| Folio Orient Bengali | Clasificador ONNX de orientacion | 108.180 | Bengali | Especialista con umbral y derivacion a revision | Apache 2.0 |
| Folio Orient (base) | Clasificador ONNX de orientacion | No disponible | No disponible | Modelo base del que deriva esta version | No disponible |
| Tesseract OSD | Detector de orientacion y escritura | No disponible (motor OCR) | Multiples | Integrado en el motor OCR; requiere instancia de Tesseract | Apache 2.0 |

La comparacion con Tesseract OSD es la mas directa porque el propio autor la incluye: OSD acepta mas vistas (107 frente a 95 en British Library; 155 frente a 181 en DLI, aunque con un error en Folio) y es mas lento por pagina (476 ms frente a 136 ms). La ventaja de Folio es el coste computacional y la posibilidad de ejecutarse en navegador; la de OSD, su madurez y cobertura multilingue. No se dispone de datos de otros especialistas de orientacion para bengali en la informacion proporcionada.

## Limitaciones y advertencias

- El umbral de 0,70 sobre la probabilidad media de los parches no tiene interpretacion probabilistica calibrada; no debe usarse como medida de confianza absoluta.
- En titulos dispersos o paginas con poco texto, el modelo puede aceptar una orientacion incorrecta: el autor documenta un titulo de dos lineas girado aceptado con 0,7879 de acuerdo y recomienda inspeccionar titulos dispersos incluso cuando el modelo acepta.
- En el test de Digital Library of India acepto 181 de 188 vistas con un giro erroneo, lo que indica que la tasa de error no es cero en colecciones fuera de la distribucion de entrenamiento.
- El entrenamiento se baso en texto bengali renderizado por computadora; el comportamiento sobre tipografias historicas, ruido de escaneo o escritura mixta puede degradarse.
- Solo cubre bengali; no se documenta soporte para otras escrituras.
- El resampling del canvas del navegador puede alterar la puntuacion cerca del umbral; en Chromium acepto 102 de 128 vistas, frente a 95 en Python.
- La politica de fallback con OSD se diseno tras observar los resultados de evaluacion, por lo que sus cifras son retrospectivas y podrian no generalizar.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los datos de Tesseract y de las imagenes de ejemplo si se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-orient-bengali
- Modelo base: https://huggingface.co/foliokestrel/folio-orient
- Evaluacion, predicciones y tiempos: `evaluation/README.md` (dentro del repositorio)
- Resultados en Digital Library of India y ejemplo de fallo: `evaluation/dli/README.md`
- Predicciones del navegador: `evaluation/browser/confirmation.json`
- Comprobaciones del runtime del navegador: `evaluation/browser/runtime.json`
- Resultados del fallback: `evaluation/confirmation/fallback.json`
- Guia de revision de PDFs: `PDF.md`
- Buscador de tablas y ejemplo: `tables/README.md`
- Tesseract `tessdata_fast`: https://github.com/tesseract-ocr/tessdata_fast
