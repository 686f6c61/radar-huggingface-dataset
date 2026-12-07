# infosave/Qwen4-35B-A3B-3D-HTML-cmf

## Resumen

Qwen4-35B-A3B-3D-HTML-cmf es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario infosave. Su especialidad es generar escenas 3D y pequenos juegos en un unico archivo HTML autocontenido: maquetacion, estilos y codigo three.js con librerias cargadas via CDN. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 256 expertos por capa, de los cuales 8 se activan por token, distribuidos en 40 capas.

La particularidad tecnica del ajuste es que no se reentrenan los pesos del modelo ni el enrutador de expertos: se aplica un "skill" de 22 MB equivalente a 5,26 millones de multiplicadores, uno por cada neurona de cada experto en las 40 capas, insertados directamente en los pesos mediante el metodo DTG-MA de la herramienta cortiq. El resultado es un modelo que conserva el conocimiento del base y anade una capacidad especifica de generacion de paginas 3D interactivas.

Es relevante ahora porque demuestra una via de especializacion de modelos MoE de gran tamano con un coste de almacenamiento minimo (22 MB sobre un repo de 89,4 GB) y porque ofrece pesos ya cuantizados en formato propietario CMF (q4tp y q8_2f) listos para inferencia con el runtime cortiq, con velocidades medidas de 157 y 117 tokens por segundo en una RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos por capa, 8 activos por token, 40 capas |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (entrenado con registros de hasta 32 768 tokens) |
| Tipos de cuantizacion | q4tp (31,4 GB) y q8_2f (56,5 GB) en formato CMF |
| Idiomas soportados | ru, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propietario del runtime cortiq); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 256 expertos por capa, de los cuales 8 se activan por token, en 40 capas. El ajuste no modifica los pesos del base ni el enrutador: el skill se materializa como 5,26 millones de multiplicadores (22 MB) insertados en las neuronas de los expertos mediante el metodo DTG-MA implementado en cortiq. El entrenamiento del skill se realizo sobre registros completos de hasta 32 768 tokens en una unica GPU RTX PRO 6000 de 96 GB, con un system prompt especifico (distribuido como `system_prompt.txt`) y sin modo de razonamiento.

Los datos de entrenamiento son pares de prompt y pagina HTML con three.js, tomados de fuentes de las que tambien se extrajeron los 16 prompts de evaluacion (aunque ninguna de esas 16 entradas participo en el entrenamiento). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal es el bajo coste del ajuste: un skill de 22 MB sobre un modelo de 35B, con mejora medible en perplejidad y en tasa de paginas funcionales, sin reentrenar el modelo completo.

## Capacidades

- Generacion de paginas HTML autocontenidas con maquetacion, estilos y codigo three.js para escenas 3D y juegos pequenos.
- Carga de librerias externas via CDN dentro del HTML generado.
- Generacion de interfaces con pantalla de inicio, panel de ajustes y etiquetas, siguiendo el estilo de los datos de entrenamiento.
- Interaccion basica con raton y teclado en las escenas generadas (rotacion de camara, movimiento), aunque la interactividad no se verifica en la evaluacion publicada.
- Generacion de codigo JavaScript para logica de juego, animacion y motion design.
- Capacidades multilingues limitadas a ruso, ingles y chino (los prompts de ejemplo estan en ruso).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; el modelo se usa explicitamente con `--no-think`.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Prototipado rapido de escenas 3D: a partir de una descripcion textual en ruso, ingles o chino, el modelo produce un archivo HTML unico con three.js listo para abrir en el navegador, util para validar ideas visuales sin escribir codigo.
- Generacion de minijuegos para demos y presentaciones: el modelo ha producido paginas funcionales de tipo Hill Climb Racing o laberinto con robot, adecuadas para material promocional o pruebas de concepto.
- Visualizaciones interactivas para documentacion tecnica: escenas como un mundo submarino o un arbol de neon pueden incrustarse en paginas de producto o tutoriales.
- Educacion y ensenanza de graficos 3D: el HTML generado sirve como ejemplo didactico de integracion de three.js, animacion y eventos de raton en un solo archivo.
- Pruebas de concepto de videojuegos con mecanicas fisicas simples: el modelo genero una demo de destruccion voxel (Teardown) funcional, util para evaluar mecanicas antes de invertir en desarrollo.
- Generacion de contenido creativo para portfolios: piezas de motion design y escenas artisticas (pelicano con Tesla voladora, tienda nocturna bajo la lluvia) que un disenador puede retocar a mano.
- Evaluacion de tecnicas de especializacion de MoE: el propio modelo sirve como caso de estudio de ajuste de bajo coste con el metodo DTG-MA de cortiq.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 16 prompts retenidos (no vistos en entrenamiento), con Chromium sin GPU (SwiftShader), captura a los 8 segundos en ventana de 1280x800, seed 7, maximo 16 000 tokens, sin modo think:

| Metrica | Base | Con skill |
|---|---|---|
| Paginas funcionales (sin errores JS y con imagen visible) | 7 de 16 | 9 de 16 |
| Paginas corregidas respecto al base | - | 5 |
| Paginas empeoradas respecto al base | - | 3 |

Metricas de perplejidad sobre 16 registros retenidos de hasta 32 768 tokens (288 mil tokens de respuesta):

| Archivo | Tamano | Perplejidad (base → skill) | Tokens correctos (base → skill) |
|---|---:|---:|---:|
| `qwen4-35b-a3b-3d-html-q4tp.cmf` | 31,4 GB | 1,574 → 1,537 | 85,63 % → 85,95 % |
| `qwen4-35b-a3b-3d-html-q8_2f.cmf` | 56,5 GB | 1,562 → 1,526 | 85,81 % → 86,11 % |

Rendimiento medido en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), CUDA, cortiq 0.9.35, un proceso, respuestas de 9 342 a 13 426 tokens:

| Archivo | Decodificacion | Primer token | Pico de memoria GPU |
|---|---:|---:|---:|
| `q4tp` | 157 tok/s | 3,2-13,4 s | 21,3 GiB |
| `q8_2f` | 117 tok/s | 3,2-13,4 s | 36,5 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,3 GiB de pico con `q4tp`; 36,5 GiB de pico con `q8_2f` (medidos en RTX PRO 6000).
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) es el banco de pruebas documentado; por memoria, `q4tp` cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y `q8_2f` requiere 48 GB o mas (A6000, A100 80 GB, H100).
- Cabe en GPU consumer: `q4tp` si, en tarjetas de 24 GB o mas; `q8_2f` no en la mayoria de consumer de 24 GB.
- Opciones de despliegue: exclusivamente el runtime cortiq (CLI `cortiq-cli`), con soporte CUDA, CPU, Vulkan y Apple Metal. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos estan en formato CMF propietario.
- Throughput y latencia: 157 tok/s (`q4tp`) y 117 tok/s (`q8_2f`) en RTX PRO 6000; primer token entre 3,2 y 13,4 s; respuestas tipicas de 9 000 a 13 400 tokens, por lo que se recomienda fijar `-n` en 16 000 o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3D-HTML-cmf | 35B totales / 3B activos (MoE) | no disponible | HTML + three.js 3D | Apache 2.0 | CMF (cortiq) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | Proposito general | Apache 2.0 | safetensors (presumiblemente) |
| Alternativas de generacion de codigo HTML/3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es contra el modelo base Qwen4-35B-A3B, sobre el que el skill mejora la tasa de paginas funcionales (7 a 9 de 16) y reduce la perplejidad en ambos archivos cuantizados. No se dispone de datos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El skill empeoro 3 de las 16 paginas de evaluacion respecto al base y dejo sin terminar varias (por ejemplo, "Noche de tienda bajo la lluvia" no cupo en 16 000 tokens, y "Bola de nieve" y "Televisor con Tom y Jerry" quedaron incompletas en ambos modelos).
- La evaluacion solo comprueba ausencia de errores JavaScript y presencia de imagen a los 8 segundos; la interactividad real (teclado, raton) no se verifica.
- El modelo se entreno y evaluo sin modo de razonamiento; usarlo con thinking activado puede degradar la calidad de salida.
- Idiomas limitados a ruso, ingles y chino; no se documenta soporte de castellano.
- Requiere el system prompt especifico (`system_prompt.txt`) para reproducir los resultados; sin el, el comportamiento puede diferir.
- Los pesos solo estan en formato CMF y solo se ejecutan con cortiq, lo que limita la portabilidad frente a safetensors o GGUF.
- Riesgo de alucinacion en APIs de three.js y en la logica de juego: varias paginas generadas contienen errores de orden de declaracion o de script.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que conviene verificar antes de desplegar en produccion.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion externa practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio cortiq (metodo DTG-MA): https://github.com/infosave2007/cmf
- Releases de cortiq (Linux, macOS, Windows): https://github.com/infosave2007/cmf/releases
- Paginas de ejemplo: carpeta `examples/` del repositorio del modelo
- System prompt: `system_prompt.txt` en el repositorio del modelo
