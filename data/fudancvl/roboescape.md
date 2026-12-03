# FudanCVL/RoboEscape

## Resumen

RoboEscape es un banco de pruebas (benchmark) para agentes robotizados de horizonte largo, no un modelo de lenguaje. Lo desarrolla un equipo conjunto de la Universidad de Fudan, la Universidad de Tsinghua y Meituan (autoria principal de Kaining Ying y Henghui Ding como autor de correspondencia). Resuelve un problema concreto: la falta de entornos verificables y reproducibles donde medir si un modelo fundacional es capaz de pilotar un manipulador movil a traves de habitaciones y mecanismos encadenados usando herramientas de bajo nivel.

El benchmark genera "escape rooms" (habitaciones de escape) componiendo mecanismos reutilizables en escenarios multi-sala. Un nivel solo se admite si un solucionador simbolico lo planifica y un controlador de referencia logra escapar de el dentro de Isaac Sim, lo que garantiza que cada tarea es resoluble fisicamente. Sobre esa base se evalua a modelos fundacionales que controlan el robot mediante llamadas a herramientas de bajo nivel.

El repositorio publicado (35 GB) contiene los 100 niveles verificados en cinco niveles de dificultad y las 560 tentativas de evaluacion puntuadas del articulo, ademas de la libreria de texturas CC0 empleada en las escenas. Es relevante ahora porque ofrece datos de episodios completos (transcripciones, llamadas a herramientas, observaciones de camara y propriocepcion) para reproducir y auditar resultados de agentes embodied en tareas de horizonte largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un benchmark, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo evaluado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (niveles y episodios); texturas CC0 de ambientCG y Poly Haven |
| Formato de pesos | no disponible; los datos se distribuyen en YAML (niveles), JSONL/JSON (episodios) y TAR (observaciones y workspace) |

## Arquitectura y entrenamiento

RoboEscape no entrena ningun modelo. Su "arquitectura" es un pipeline de generacion y validacion de entornos: los niveles se construyen combinando mecanismos reutilizables (atomos) en salas y puertas con objetos, pistas y marcas; cada nivel pasa por un solucionador simbolico que lo planifica y por un controlador de referencia que lo escapa en Isaac Sim antes de ser admitido. Esto produce tareas con solucion verificada fisicamente, lo que elimina el riesgo de niveles irresolubles.

La evaluacion se realiza con modelos fundacionales que actuan como agentes: reciben observaciones (imagenes de camara izquierda, derecha y de muneca, mas propriocepcion) y emiten llamadas a herramientas de robot y comandos en un shell aislado. Los modelos evaluados en el articulo son GPT-6.2 Sol, GPT-6.2 Astra, DeepSeek-V4.1-Flash, LongCat-2.5 y Claude Opus 5.5, ejecutados a traves de distintos arneses (Codex, Claude Code, Antigravity). El razonamiento se almacena tal como lo devuelve el proveedor: texto original cuando esta disponible y resumen en caso contrario (Claude y Gemini dan resumenes; el razonamiento de GPT va cifrado, por lo que se conserva el resumen de Codex).

## Capacidades

- Evaluacion de agentes embodied en tareas de horizonte largo con multiples salas y mecanismos encadenados.
- Verificacion simbolica del estado final: el veredicto `solved` se calcula leyendo el estado fisico simulado, no la salida textual del modelo.
- Registro completo de cada tentativa: llamadas a herramientas de robot con argumentos y resultado, contactos por paso de control, comandos de shell y su salida, y transcripciones de turnos y razonamiento.
- Captura de observaciones multimodales: imagenes de tres camaras y propriocepcion devueltas por cada llamada.
- Clasificacion por dificultad en cinco niveles (Basic, Easy, Medium, Hard, Pro), con 20 niveles por nivel y 100 en total.
- Soporte de comparacion entre arneses y proveedores de API distintos, con metadatos de protocolo registrados.
- No es un modelo generativo: no produce texto, codigo ni respuestas por si mismo; su valor es la infraestructura de evaluacion.

## Casos de uso

- Evaluacion de modelos fundacionales como agentes roboticos: usar los 100 niveles para medir la tasa de escape de un modelo candidato con un arnes concreto, aprovechando que cada nivel esta verificado como resoluble.
- Reproduccion de resultados publicados: `scripts.analyze data` recalcula la tabla principal del articulo a partir de las 560 tentativas, lo que permite auditar las cifras sin reejecutar la simulacion.
- Investigacion en planificacion de horizonte largo: analizar las transcripciones y los `actions.jsonl` para estudiar donde fallan los agentes (numero de llamadas, motivos de terminacion, contactos anomalos).
- Desarrollo de arneses de agente: comparar el comportamiento de Codex, Claude Code y Antigravity sobre las mismas tareas y presupuestos de herramientas.
- Estudio de uso de shell y escritura de notas: los `workspace.tar` recogen los ficheros de texto que el modelo escribe en su sandbox, util para analizar estrategias de memoria externa.
- Formacion y docencia en robotica embodied: entornos multi-sala con mecanismos reutilizables como material didactico para practicar control de manipulador movil.
- Benchmarking de robustez multimodal: las imagenes de tres camaras y la propriocepcion permiten evaluar como afecta la percepcion a la toma de decisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye las 560 tentativas puntuadas del articulo, distribuida asi:

| Conjunto | Modelos | Tentativas |
|---|---|---:|
| Basic | 11 modelos | 220 |
| Easy, Medium, Hard, Pro | GPT-6.2 Sol, GPT-6.2 Astra, DeepSeek-V4.1-Flash, LongCat-2.5 | 320 |
| Easy | Claude Opus 5.5 | 20 |

Los resultados numericos por modelo y nivel deben consultarse en el PDF del articulo enlazado en el repositorio.

## Requisitos de hardware

- El benchmark se ejecuta en Isaac Sim, que requiere GPU NVIDIA con soporte de RTX (no se especifican modelos concretos en la informacion disponible).
- El repositorio de datos ocupa 35 GB; la descarga parcial con `--include "levels/*"` reduce el volumen a solo los niveles.
- Para reejecutar los niveles hace falta ademas el codigo del repositorio de GitHub y un entorno Isaac Sim funcional.
- Para el analisis offline de las tentativas (`scripts.analyze data`) no se requiere GPU; basta con Python y los ficheros descargados.
- VRAM estimada, GPU recomendadas, latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros benchmarks de agentes roboticos con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo: no debe tratarse como tal en pipelines de inferencia; es un conjunto de datos y un arnes de evaluacion.
- Los modelos se ejecutaron con arneses y proveedores de API distintos, por lo que las comparaciones entre modelos deben hacerse con cautela, tal como advierte el propio articulo.
- El razonamiento no siempre esta disponible en texto original: Claude y Gemini devuelven resumenes y el de GPT va cifrado, lo que limita el analisis de la cadena de pensamiento.
- No se incluyen los videos de los episodios, las imagenes derivadas por los modelos en su shell ni los logs del servidor.
- Las rutas locales, endpoints de API y proxies se sustituyen por marcadores (`<host-path>`, `<api-relay>`, `<proxy>`), y las imagenes en base64 de los flujos se reemplazan por punteros a `observations.tar`.
- Las salidas de los modelos en los episodios estan sujetas ademas a los terminos de los proveedores correspondientes.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero las texturas derivadas de ambientCG y Poly Haven son CC0 y conviene verificar su procedencia si se redistribuyen.
- Al ser un benchmark sintetico en Isaac Sim, los resultados no garantizan transferencia directa a robots fisicos.

## Enlaces

- Hugging Face: https://huggingface.co/FudanCVL/RoboEscape
- Pagina del proyecto: https://fudancvl.github.io/robotics/roboescape/
- Articulo (PDF): https://github.com/FudanCVL/RoboEscape/blob/main/RoboEscape.pdf
- Codigo: https://github.com/FudanCVL/RoboEscape
- ambientCG (texturas CC0): https://ambientcg.com
- Poly Haven (texturas CC0): https://polyhaven.com
