# chMoGia/chess-commentary-flan-t5-base

## Resumen

chess-commentary-flan-t5-base es un ajuste fino de google/flan-t5-base desarrollado por chMoGia como proyecto de curso de PLN (2026). El modelo resuelve un problema de generacion de lenguaje natural a partir de datos estructurados (data-to-text): recibe una serializacion textual de una posicion de ajedrez, el movimiento jugado y el analisis de Stockfish (clasificacion del movimiento, perdida en centipeones, evaluacion, mejor jugada, respuesta y una linea corta del motor) y produce un comentario breve en estilo humano sobre ese movimiento.

Se trata de un modelo encoder-decoder de arquitectura T5 con 247.577.856 parametros totales, derivado directamente de Flan-T5-base, por lo que hereda su tokenizador SentencePiece y su ventana de contexto de 512 tokens. Su relevancia es acotada pero clara: demuestra que un modelo de ~250 millones de parametros puede generar comentarios de ajedrez anclados al motor con una tasa de afirmaciones falsas verificables del 7,9%, inferior al 11,4% de los comentarios humanos de referencia en el conjunto de test.

El modelo esta entrenado unicamente en ingles, se distribuye con licencia Apache 2.0 y esta pensado como pieza de un pipeline de narracion automatica de partidas, no como sustituto del analisis del motor. Es un artefacto de investigacion educativa con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajuste fino de google/flan-t5-base |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Flan-T5-base usa 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de google/flan-t5-base, un transformer encoder-decoder denso con atencion multi-cabeza estandar y posiciones relativas T5. No incorpora innovaciones arquitectonicas propias: la totalidad de los 247,6 millones de parametros corresponde a la arquitectura original de Flan-T5-base, ya instruida previamente por Google sobre una mezcla de tareas de PLN.

El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 3e-5 y tamano de lote 16, sobre comentarios de movimientos en estilo foro. Se selecciono el checkpoint con la menor perdida de validacion. La entrada se construye con la funcion `build_source` del fichero `src/inputs.py` del repositorio, e incluye caracteristicas del motor y etiquetas de conceptos. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; dado el tamano y la naturaleza del proyecto, es probable que el ajuste sea puramente supervisado, pero este extremo no se confirma.

## Capacidades

- Generacion de texto condicionada a datos estructurados: convierte un registro de posicion, movimiento y analisis de Stockfish en un comentario breve en ingles.
- Descripcion de calidad de jugada: distingue y verbaliza clases de movimiento (error, imprecision, jugada brillante, etc.) a partir de la perdida en centipeones y la evaluacion.
- Notacion ajedrecistica: genera referencias a casillas y piezas en notacion algebraica, con una tasa de error verificable del 7,9% en test.
- Integracion con motor: el pipeline de la demo construye la entrada a partir de un FEN y un movimiento usando Stockfish, por lo que el modelo puede encadenarse a un analisis en tiempo real.
- Generacion de una sola pasada: decodificacion voraz (greedy) en la evaluacion publicada; no se documenta muestreo, beam search ni decodificacion especulativa.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explicito.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue: no; solo ingles.

## Casos de uso

- Narracion automatica de partidas en directo: el modelo recibe cada jugada junto con la salida de Stockfish y genera un comentario de una o dos frases, lo que permite producir una retransmision textual continua sin intervencion humana. Es adecuado porque su entrada esta disenada exactamente para ese flujo y la latencia de un modelo de 250 millones de parametros es baja.
- Etiquetado y enriquecimiento de bases de datos de partidas: procesar un archivo PGN con analisis de motor y anadir un campo de comentario por jugada para busquedas o interfaces de exploracion.
- Generacion de material didactico para principiantes: convertir los errores detectados por el motor en explicaciones legibles, siempre que el texto se presente junto al veredicto del motor y no como consejo autonomo.
- Evaluacion de sistemas data-to-text: servir como linea base reproducible para investigacion sobre fidelidad factual en generacion condicionada a datos, gracias a su tasa de afirmaciones falsas medida (7,9%).
- Prototipado de asistentes de analisis en aplicaciones de ajedrez: integrar el modelo en una app movil o web que ya disponga de Stockfish y necesite texto explicativo sin coste de API.
- Filtrado y resumen de momentos clave: generar comentarios solo para jugadas cuya perdida en centipeones supere un umbral, produciendo un resumen de los puntos de inflexion de una partida.
- Investigacion educativa en PLN: reproduccion del pipeline completo (construccion de entradas, ajuste fino, analisis de errores) a partir del codigo publicado en el repositorio.

## Benchmarks y rendimiento

| Metrica | chess-commentary-flan-t5-base | Comentarios humanos de referencia |
|---|---|---|
| Tasa de afirmaciones falsas sobre calidad de jugada y notacion (12.561 comentarios, decodificacion voraz) | 7,9% | 11,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la tasa de afirmaciones falsas verificables descrita en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (247,6 millones de parametros) mas overhead de activaciones y cache; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16: alrededor de 0,5 GB de pesos, ejecutable en GPUs integradas y en CPU con latencia aceptable para generacion de frases cortas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada; tambien funciona en T4, L4 y en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con PyTorch, Text Generation Inference (TGI), vLLM (soporte de encoder-decoder limitado segun version), y exportacion a ONNX. No se documentan pesos GGUF ni integracion con Ollama o llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles de forma medida; por el tamano del modelo se espera decodificacion de decenas de milisegundos por comentario en GPU y de orden de cientos de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-commentary-flan-t5-base | 247,6 M | no disponible (base T5: 512) | Data-to-text de comentario de ajedrez anclado a Stockfish | Apache 2.0 | Hugging Face |
| google/flan-t5-base | 247,6 M | 512 | Modelo instruido generico multilingue | Apache 2.0 | Hugging Face |
| google/flan-t5-large | 783 M | 512 | Modelo instruido generico, mayor capacidad | Apache 2.0 | Hugging Face |
| Modelos LLM genericos (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | 1.000-1.500 M | 8k-32k | Generacion libre, requieren prompting para el mismo formato | Licencias permisivas variables | Hugging Face |

La comparativa con modelos especificos de comentario de ajedrez no esta disponible en la informacion proporcionada. Frente a un LLM generico, la ventaja de este ajuste es el formato de entrada fijo y la fidelidad medida frente al motor; la desventaja es la ausencia de capacidades generales y el ingles como unico idioma.

## Limitaciones y advertencias

- Los comentarios son a menudo repetitivos o no capturan el punto real del movimiento; la tasa de afirmaciones falsas del 7,9% no mide este problema, y el analisis de errores del informe del autor detalla las tasas correspondientes.
- Riesgo de alucinacion en notacion y evaluacion: aunque menor que en comentarios humanos, el 7,9% de afirmaciones verificables son falsas, por lo que el texto no debe publicarse sin contraste con el motor.
- No debe usarse como consejo de ajedrez autonomo: la model card indica explicitamente que los comentarios no sustituyen el veredicto de Stockfish.
- Limitacion idiomatica: solo genera en ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Ventana de contexto limitada por la arquitectura base (512 tokens); posiciones con lineas de motor muy largas pueden truncarse.
- Modelo de 247,6 millones de parametros: capacidad de razonamiento y de vocabulario limitada frente a LLM de mayor tamano.
- Sesgos: no se documentan analisis de sesgos; al entrenarse sobre comentarios de foro, puede heredar estilos y sesgos de esa fuente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo se presenta como proyecto de curso sin mantenimiento declarado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chMoGia/chess-commentary-flan-t5-base
- Modelo base: https://huggingface.co/google/flan-t5-base
- Repositorio de codigo, pipeline de datos e informe: https://github.com/CharlesMontluc/chess-commentary-nlp2026
- Demo (Space): https://huggingface.co/spaces/chMoGia/chess-commentary
