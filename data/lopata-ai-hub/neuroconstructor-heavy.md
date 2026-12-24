# LOPATA-AI-Hub/neuroconstructor-heavy

## Resumen

LOPATA Neuroconstructor · Heavy es un paquete multimodal experimental y especializado que resuelve una tarea muy concreta: seleccionar una de cuatro celdas de una pantalla dispuesta en cuadricula 2x2 a partir de una instruccion breve y dos grabaciones de audio. Lo desarrolla LOPATA-AI-Hub (PiTrolKun) y se distribuye como un fichero fusionado de 26,3 GB que integra tanto los componentes base atribuidos como las conexiones aprendidas por el autor.

El sistema combina diez modelos fuente: Qwen3-ASR-1.7B para reconocimiento de voz, Qwen3-VL-8B-Instruct para extraccion de caracteristicas visuales, Florence-2 y OmniParser para vision, PP-OCRv5 y PaddleOCR-VL para OCR, y paraphrase-multilingual-MiniLM-L12-v2 como encoder de texto. Sobre esa pila, el autor entrena una capa de conexiones que fusiona las senales en una decision de posicion (0 = arriba a la izquierda).

Su relevancia es acotada pero interesante como prueba de concepto de "neuroconstructor": un pipeline local y offline que compone modelos fundacionales heterogeneos y aprende solo el enrutado entre ellos. El propio autor reporta 15/32 en ejecucion independiente y 18/32 tras entrenar las conexiones, con latencia media de 3,61 s a 2,52 s en un i9-13900KF con RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal fusionado (ASR + VLM + OCR + encoder de texto con capa de conexiones aprendidas) |
| Parametros totales | No disponible (paquete de 26.282.819.523 bytes; suma de componentes fuente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Component-specific (licencia "other"; ver ATTRIBUTION.md) |
| Formato de pesos | Paquete propietario `.lopatanet` (formato de paquete 2, exportado desde LOPATA 0.9.4-dev) |

## Arquitectura y entrenamiento

No es un transformer unico, sino un grafo de componentes. La entrada consta de una imagen de pantalla con cuatro iconos en cuadricula 2x2, una instruccion textual corta que indica si se elige el primer o el segundo de dos WAV PCM mono, y los dos ficheros de audio. El modulo de habla es Qwen3-ASR-1.7B; la extraccion visual corre a cargo de Qwen3-VL-8B-Instruct, con apoyo de Florence-2-base / Florence-2-base-ft, OmniParser-v2.0, PP-OCRv5_mobile_det, en_PP-OCRv5_mobile_rec, eslav_PP-OCRv5_mobile_rec y PaddleOCR-VL; el texto se codifica con paraphrase-multilingual-MiniLM-L12-v2. La salida es una posicion de celda.

El entrenamiento se limita a las conexiones entre componentes: 64 ejemplos de entrenamiento, 24 de validacion y 32 comandos reservados (held-out). Se ejecutaron seis ciclos y se exporto el ciclo 1 por su rendimiento en validacion. El autor menciona una configuracion hibrida de transcripcion como diagnostico separado. El paquete se ejecuta offline una vez instaladas las dependencias locales con `lopata-neuro` 1.2.0. El trafico medido entre nodos del grafo es de 2.144 bytes por tarea, contador que excluye la subida de la imagen fuente, el subproceso de OCR y la sobrecarga del driver.

## Capacidades

- Seleccion de celda en cuadricula 2x2 a partir de instruccion textual y dos audios.
- Reconocimiento de voz en ruso e ingles mediante Qwen3-ASR-1.7B.
- Extraccion de caracteristicas visuales y comprension de pantallas con Qwen3-VL-8B-Instruct.
- OCR multilingue (incluido eslavo) con la familia PP-OCRv5 y PaddleOCR-VL.
- Deteccion de elementos de interfaz con OmniParser-v2.0.
- Descripcion y grounding visual con Florence-2.
- Codificacion semantica de texto multilingue con MiniLM-L12-v2.
- Ejecucion completamente offline tras instalar dependencias.
- No se documenta tool calling, modo thinking, agentes multi-paso ni generacion de texto libre.

## Casos de uso

- Automatizacion de interfaces por voz: el paquete recibe una pantalla con cuatro opciones y una orden hablada ("elige el segundo") y devuelve la celda, util en kioscos o paneles accesibles donde el usuario no toca la pantalla.
- Pruebas de concepto de "neuroconstructor": sirve como ejemplo reproducible de como componer modelos fundacionales y entrenar solo el enrutado, con 64 ejemplos y seis ciclos documentados.
- Investigacion sobre fusion multimodal: el grafo ASR + VLM + OCR permite estudiar como se combinan modalidades en una decision discreta y medir el trafico entre nodos (2.144 bytes/tarea).
- Asistencia a personas con movilidad reducida: una instruccion de voz y dos grabaciones de referencia seleccionan una opcion en pantalla, con inferencia local y sin enviar audio a la nube.
- Evaluacion de pipelines OCR en ruso y eslavo: los componentes PP-OCRv5 y PaddleOCR-VL pueden aprovecharse por separado para extraer texto de capturas.
- Docencia y divulgacion: el Space de estudio con audio y comparativa de respuestas sirve para explicar arquitecturas multimodales en clase.
- Prototipado de seleccion visual guiada por audio en entornos sin conectividad, dado que el runtime funciona offline.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| Tareas reservadas (32) | 15/32 | Ejecucion independiente |
| Tareas reservadas (32) | 18/32 | Tras entrenar las conexiones |
| Conjunto adicional 1 | 24/48 | Segun model card |
| Conjunto adicional 2 | 37/64 | Segun model card |
| Latencia media | 3,61 s -> 2,52 s | i9-13900KF + RTX 4090, modelos cargados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El autor reporta ejecucion en un PC con Intel i9-13900KF y NVIDIA RTX 4090; el paquete pesa 26,3 GB, por lo que se necesita espacio en disco equivalente mas margen para dependencias.
- VRAM estimada: no disponible de forma explicita; por los componentes (Qwen3-VL-8B-Instruct y Qwen3-ASR-1.7B) cabe esperar del orden de 16-24 GB en precision nativa, aunque el autor no publica la cifra.
- GPU recomendadas: RTX 4090 (probada); no se documentan pruebas en A100, H100 ni GPUs consumer inferiores.
- Opciones de despliegue: runtime `lopata-neuro` 1.2.0 (wheel probado y release de codigo fuente en el Space de estudio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3,61 s por tarea antes de entrenar conexiones y 2,52 s despues, con modelos cargados. Throughput no disponible.

## Comparativa con modelos similares

No disponible. El paquete resuelve una tarea sintetica muy especifica (seleccion de celda en cuadricula 2x2 con audio) y no se han identificado alternativas publicadas directamente comparables. Como referencia de componentes, Qwen3-VL-8B-Instruct y Qwen3-ASR-1.7B son los bloques dominantes, pero no hay comparativa publicada frente a otros pipelines equivalentes.

## Limitaciones y advertencias

- Alcance muy restringido: una unica tarea sintetica de seleccion de icono, con 64 ejemplos de entrenamiento, 24 de validacion y 32 reservados; no generaliza a otras tareas sin reentrenar.
- Rendimiento modesto: 18/32 en tareas reservadas (56,25 %) y 24/48 / 37/64 en conjuntos adicionales; no es apto para produccion sin validacion adicional.
- Idiomas limitados a ruso e ingles; el OCR eslavo amplia cobertura pero no se detalla.
- Licencia "other" component-specific: cada componente fuente conserva sus terminos; es imprescindible revisar ATTRIBUTION.md antes de uso comercial.
- Riesgo de alucinacion y errores de ASR/OCR no cuantificado; el autor no publica tasas de fallo por modalidad.
- Dependencia de un runtime propietario (`lopata-neuro`) y de un formato de paquete propio (`.lopatanet`), lo que dificulta la integracion con stacks estandar.
- Sin datos de cuantizacion, contexto ni parametros totales; el paquete de 26,3 GB implica requisitos de disco y memoria elevados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validacion externa practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-heavy
- Paquete descargable: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-heavy/resolve/main/LOPATA-heavy-6.lopatanet?download=true
- Space de estudio: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study
- Instrucciones de ejecucion: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study/blob/main/RUN.md
- Estudio y ajustes: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study/blob/main/STUDY.md
- Atribucion y terminos: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-heavy/blob/main/ATTRIBUTION.md
- GitHub: https://github.com/PiTrolKun/LOPATA
- Perfil del autor: https://github.com/PiTrolKun
- YouTube: https://youtube.com/@lopata_ai_hub
- VK: https://vk.ru/lopata_ai_localhub
- Telegram: https://t.me/LOPATA_AI_Hub
