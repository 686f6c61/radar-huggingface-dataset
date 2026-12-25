# bysq/InkSnap

## Resumen

InkSnap 0.6.2 es un par de modelos ONNX pequenos (703.141 bytes cada uno) desarrollados por el usuario bysq para refinamiento de fronteras en relleno plano interactivo sobre dibujos de linea. Reciben como entrada un recorte de line-art y una seleccion binaria aproximada, y predicen una puntuacion por pixel (logits) que delimita la region a rellenar. No generan dibujos nuevos ni predicen colores.

El proyecto separa dos tareas: `refine.onnx` aplica una correccion generica de contornos y `hair.onnx` esta especializado en puntas de pelo y huecos estrechos, combinando resultados multiescala con el modelo generico. Ambos modelos son ligeros y estan pensados para ejecutarse en el navegador mediante ONNX Runtime Web (opset 17), con una canalizacion completa de instalacion verificada por SHA-256.

Su relevancia radica en que resuelve un problema practico de las herramientas de coloreado por regiones (bucket fill): cuando el usuario hace una seleccion manual imprecisa sobre line-art, el modelo ajusta esa seleccion a las fronteras reales de la linea. El entrenamiento se base en un subconjunto CC BY del Anita Dataset (449 fotogramas, 3743 pares de recortes), sin datos de trazos humanos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador ligero con conexiones de salto (skip connections), formato ONNX opset 17 |
| Parametros totales | No disponible (peso de cada fichero ONNX: 703.141 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija por imagen: tensor `[1,2,H,W]`, H y W multiplos de 8) |
| Tipos de cuantizacion | No disponible (pesos ONNX en float32 para la entrada; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de vision, no depende de idioma) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17): `refine.onnx` y `hair.onnx` |

## Arquitectura y entrenamiento

InkSnap emplea una red de codificador y decodificador ligera con conexiones de salto que trabaja sobre un tensor de entrada de dos canales `[1,2,H,W]`: el primer canal contiene la intensidad de linea (gris invertido multiplicado por la transparencia, en rango 0 a 1) y el segundo la region preseleccionada, con valor 1 en el interior. La salida es un tensor `mask` de `[1,1,H,W]` con logits; en el modo generico se aplica un umbral en 0. La entrada se rellena hasta multiplos de 8 en alto y ancho.

El modelo generico `refine.onnx` se entreno durante 3.200 pasos y el especializado `hair.onnx` durante 6.200 pasos. El entrenamiento introduce perturbaciones en la seleccion gruesa para simular errores de mano al dibujar, sin recopilar trazos humanos reales. Los datos provienen de un subconjunto del Anita Dataset (con licencia CC BY) al que se aplicaron extraccion de fotogramas, recorte de piezas y extraccion de mascaras: 449 fotogramas y 3.743 pares de recortes. El modelo de pelo incorpora ademas huecos de pelo sinteticos. Las validaciones y test usan los conjuntos Sierra Dragon (Pepe Sanchez) y Trapeze Artist (Jordi Porras), excluidos del entrenamiento.

## Capacidades

- Segmentacion interactiva de regiones sobre dibujos de linea: refina una seleccion binaria aproximada hasta los contornos reales.
- Prediccion por pixel de logits de frontera (`refine.onnx` y `hair.onnx`).
- Modo especializado para puntas de pelo y huecos estrechos, con combinacion multiescala y fusion con el modelo generico.
- Procesamiento local en navegador via ONNX Runtime Web (ejecucion en el dispositivo).
- Entrada de imagen por recorte con dimensiones variables (multiplos de 8).
- No genera imagenes nuevas, no predice colores y no realiza generacion de texto ni razonamiento simbolico.

## Casos de uso

- Herramientas de coloreado (bucket fill) en aplicaciones de dibujo: el modelo corrige automaticamente una seleccion manual imprecisa; el recorte de la seleccion y la intensidad de linea forman el tensor `[1,2,H,W]` y los logits delimitan la region a rellenar.
- Integracion en editores web de line-art: la inferencia ONNX se ejecuta en el navegador (worker) sin enviar la imagen a un servidor, reduciendo latencia y coste de servidor.
- Refinamiento de selecciones por region en plataformas de animacion o storyboard: permite que el usuario seleccione con un trazo rudo y obtenga un contorno limpio antes de aplicar el relleno.
- Segmentacion asistida de pelo en personajes 2D: `hair.onnx` con multiescala y fusion del modelo generico resuelve puntas y huecos donde la seleccion simple falla.
- Mejora de la consistencia en flujos de recoloreado: aplicar `refine.onnx` sobre cada seleccion binaria evita derrames de color en huecos de la linea.
- Base para investigacion y experimentacion en segmentacion interactiva ligera: modelos minúsculos (703 KB) reentrenables con datos propios, utiles para validar pipelines de ONNX Runtime y para prototipado sin GPU.
- Filtrado preliminar de regiones en pipelines de vision por computador en el borde: usar los logits como mascara suave previa antes de un procesamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el peso de cada modelo es de 703 KB y la memoria dominante es la de los tensores de entrada/salida `[1,2,H,W]` y `[1,1,H,W]`.
- Ejecucion en CPU es viable: la model card incluye un ejemplo explicito con `onnxruntime` y `CPUExecutionProvider`.
- GPU recomendadas: ninguna en concreto; al ser modelos ligeros no requieren GPU dedicada. Cualquier CPU moderna sirve para recortes de pocos cientos de pixeles.
- Cabe en GPU de consumo y en hardware movil y navegador (via ONNX Runtime Web en el worker del cliente).
- Opciones de despliegue: ONNX Runtime (Python/C++) y ONNX Runtime Web en navegador (el proyecto original incluye `scripts/models.cjs` para instalar los ficheros con verificacion SHA-256). No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de texto.
- Latencia y throughput: no disponibles. El calculo se limita a un recorrido codificador-decodificador sobre un tensor de dos canales en el recorte seleccionado.

## Comparativa con modelos similares

No disponible: no hay informacion sobre modelos comparables de la misma categoria en la informacion proporcionada, y no hay benchmarks publicados. Como referencia structural, los modelos de segmentacion interactiva tipo SAM trabajan a mucha mayor escala y enmascaras de proposito general, pero no se dispone de datos de rendimiento comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de falsos ajustes ("误吸附"): lineas cruzadas complejas, huecos, varios bloques independientes o fondos oscuros pueden provocar que la mascara se adhiera a contornos incorrectos; la model card recomienda revisar el contorno antes de confirmar.
- No genera dibujos ni predice colores; mal usado como generador producira resultados incoherentes.
- El modo `hair` requiere el flujo de inferencia completo (confianza local, tres escalas y postprocesado); aplicar un umbral directo sobre un solo modelo no reproduce el comportamiento de la aplicacion.
- Entrenamiento sin trazos humanos reales: los datos son simulados (perturbaciones en la seleccion gruesa) sobre un subconjunto de 449 fotogramas y 3.743 pares de recortes, por lo que la cobertura de estilos es acotada.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion ("InkSnap 0.6.2 · bysq-2006"), conservar el enlace de licencia e indicar las modificaciones.
- Los datos de entrenamiento provienen de terceros con sus propias licencias CC BY (Big Bad Fox, Dance, Explosion, Hero, LMA test, Pirate); la distribucion de los materiales de entrenamiento debe remitirse a la lista de licencias por obra del Anita Dataset.
- No hay informacion sobre idiomas, sesgos de datos o rendimiento medido; no hay benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-25; a la fecha de la ficha no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bysq/InkSnap
- Codigo fuente, scripts de entrenamiento y version web: https://github.com/bysq-2006/InkSnap
- Flujo de inferencia completo (worker): https://github.com/bysq-2006/InkSnap/blob/main/site/worker.js
- Dataset de origen (Anita Dataset): https://github.com/zhenglinpan/AnitaDataset
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
