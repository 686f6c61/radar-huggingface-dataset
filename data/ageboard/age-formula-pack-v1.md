# ageboard/age-formula-pack-v1

## Resumen

AGE Board Formula Pack v1 es un paquete de modelos ONNX derivado de OleehyO/TexTeller_en, orientado al reconocimiento en local de formulas matematicas manuscritas y su transcripcion a LaTeX. Lo publica el proyecto AGE Board para su aplicacion Smart Formula Pen, de modo que la entrada es una imagen y la salida es codigo LaTeX. No se trata de un modelo nuevo: el autor original de la arquitectura y los pesos es el equipo de TexTeller, y AGE Board solo realiza la conversion de formato y la cuantizacion (sin reentrenamiento).

Su relevancia es practica: el repositorio ocupa unos 0,3 GB y los pesos se almacenan en enteros de 8 bits con cuantizacion dinamica por canal, lo que permite ejecutar el reconocimiento de formulas en un dispositivo Android sin conexion y con un consumo de memoria reducido. El modelo se ha dividido en tres grafos ONNX (encoder, prep y step) para hacer una decodificacion paso a paso dentro de la aplicacion.

Al tratarse de un paquete derivado de un modelo especializado (no de un modelo generativo de proposito general), la ficha se centra en la tarea concreta de vision-lenguaje para formulas manuscritas y en sus condiciones de despliegue en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; procede de TexTeller_en (modelo imagen-a-texto tipo encoder-decoder) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la entrada es una imagen de formula; la salida es una secuencia LaTeX) |
| Tipos de cuantizacion | 8 bits, cuantizacion dinamica por canal sobre ONNX |
| Idiomas soportados | No disponible en la ficha; el modelo base es TexTeller_en (orientado al vocabulario LaTeX en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX: encoder.onnx, prep.onnx, step.onnx; vocabulario en vocab.json |

## Arquitectura y entrenamiento

El paquete no aporta un entrenamiento propio: hereda los pesos de OleehyO/TexTeller_en (licencia Apache-2.0) y aplica unicamente una conversion a ONNX y una cuantizacion de 8 bits con esquema dinamico por canal. El grafo se divide en tres piezas: `encoder.onnx` procesa la imagen de la formula, `prep.onnx` prepara las entradas para cada paso de decodificacion y `step.onnx` ejecuta un paso autoregresivo del decodificador, lo que permite una generacion paso a paso controlada desde la aplicacion anfitriona. El vocabulario de tokens se distribuye en `vocab.json`, copiado del tokenizador de TexTeller.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO, ya que el autor no los reporta para este paquete derivado. La innovacion tecnica relevante es el propio empaquetado: la cuantizacion a 8 bits por canal y la separacion en tres grafos reducen el peso total a unos 0,3 GB y facilitan la inferencia incremental en Android. El autor reporta una verificacion sobre 200 formulas escolares manuscritas publicas: coincidencia de salida con el modelo original entre el 91 % y el 94 % de los casos, con la misma precision dentro de unos pocos puntos porcentuales.

## Capacidades

- Reconocimiento de formulas matematicas manuscritas a partir de una imagen.
- Generacion de codigo LaTeX correspondiente a la formula reconocida.
- Decodificacion incremental por pasos mediante los grafos ONNX separados.
- Ejecucion en local y sin conexion en dispositivos Android.
- Inferencia con pesos cuantizados a 8 bits (cuantizacion dinamica por canal).
- Generacion de texto libre, razonamiento de proposito general, codigo de programacion, tool calling, agentes, vision general y audio: no disponibles; el modelo esta especializado en formulas.
- Capacidades multilingues: no disponibles declaradas; el modelo base es la variante `_en`.

## Casos de uso

- Digitalizacion de apuntes de matematicas en papel: el usuario fotografia una formula del cuaderno y la aplicacion obtiene el LaTeX para insertarlo en un editor. Es adecuado porque la salida es directamente LaTeX y el paquete corre en el dispositivo, sin enviar la imagen a un servidor.
- Preparacion de ejercicios y examenes: un profesor fotografia formulas manuscritas de un enunciado y las recupera escritas en LaTeX para reutilizarlas en documentos nuevos. El limite de 0,3 GB y la cuantizacion permiten usarlo en una tablet sin GPU dedicada.
- Herramienta de accesibilidad para estudiantes con dificultades motoras: el reconocimiento de formulas a partir de trazos o de una foto reduce la necesidad de teclear expresiones LaTeX complejas; la app de origen, Smart Formula Pen, ya plantea este flujo.
- Banco de problemas matematicos de investigacion educativa: se procesan cientos de formulas manuscritas de alumnos para obtener su version LaTeX y analizar errores. El autor documenta un control sobre 200 formulas escolares, lo que da una referencia de comportamiento en ese dominio.
- Integracion en aplicaciones note-taking o de pizarra digital: los tres grafos ONNX permiten montar un lector de formulas incremental dentro de una aplicación que ya use ONNX Runtime en Android.
- Digitalizacion de formulas impresas o manuscritas en hojas de calculo y documentos de laboratorio: se convierte cada formula a LaTeX para su trazabilidad en un repositorio de documentos cientificos, siempre que la entrada sea una imagen recortada de la formula.
- Prototipado de pipelines de OCR matematico en dispositivos de bajo consumo: sirve como componente ligero para validar un flujo completo en Android o en una Raspberry Pi con ONNX Runtime antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato reportado por el autor es una comprobacion de fidelidad sobre 200 formulas escolares manuscritas publicas: coincidencia de salida con el modelo original en el 91-94 % de los casos y precision equivalente dentro de unos pocos puntos porcentuales. No se comparan metricas tipo MMLU, HumanEval, GSM8K ni una metrica especifica de reconocimiento de formulas en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB, lo que fija una cota superior razonable para el uso de disco y de memoria de los pesos cuantizados a 8 bits.
- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 8 bits cabe previsiblemente en el rango de cientos de megas de memoria. Debe medirse en el dispositivo concreto.
- GPU recomendadas: no disponibles; el paquete esta pensado para ejecucion en Android con ONNX Runtime, no para GPU de servidor.
- ¿Cabe en GPU de consumo? Si se ejecuta en PC, los pesos de 8 bits son compatibles con GPUs de gama baja y con CPU; el autor no documenta requisitos de GPU.
- Opciones de despliegue: ONNX Runtime (en Android y en escritorio); no se declaran exportaciones a GGUF, llama.cpp, Ollama, vLLM ni TGI, que ademas no son el objetivo de este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ageboard/age-formula-pack-v1 | no disponible | no disponible | reconocimiento de formulas manuscritas a LaTeX, ONNX 8 bits | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| OleehyO/TexTeller_en (modelo base) | no disponible | no disponible | reconocimiento de formulas manuscritas a LaTeX | apache-2.0 | Hugging Face |
| Otros lectores de formulas manuscritas | no disponibles | no disponibles | OCR matematico | no disponibles | no disponibles |

## Limitaciones y advertencias

- El modelo esta especializado: no debe esperarse un comportamiento de proposito general (generacion libre, codigo, tool calling, agentes).
- La informacion sobre idiomas es escasa: el modelo base es la variante `_en` y no se declara soporte multilingue del paquete.
- Existe un riesgo de error de reconocimiento en formulas con notacion ambigua, tachones o caligrafia irreconocible; el autor solo documenta una tasa de acierto del 91-94 % sobre formulas escolares manuscritas y no sobre formulas avanzadas.
- No se han publicado benchmarks estandar que permitan comparar el rendimiento con otros sistemas de reconocimiento de formulas.
- No se declara el intervalo de contexto ni el numero de parametros, lo que dificulta estimar costes de inferencia en dispositivos muy limitados.
- Licencia Apache-2.0: uso comercial permitido, con obligaciones de atribucion a los autores de TexTeller; debe conservarse `LICENSE-TexTeller.txt` y la referencia al modelo base.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de mantenimiento.
- El pipeline de Hugging Face aparece como no disponible; no se debe asumir compatibilidad directa con el pipeline de `transformers` en el Hub sin convertir los grafos ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ageboard/age-formula-pack-v1
- Modelo base (TexTeller): https://huggingface.co/OleehyO/TexTeller_en
