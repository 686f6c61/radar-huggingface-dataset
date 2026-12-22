# imranjan/LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF

## Resumen

LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF es una cuantizacion GGUF de terceros del modelo LiquidAI/LFM2.5-8B-A1B, un transformer de mezcla de expertos (MoE) desarrollado por Liquid AI. La variante la publica el usuario imranjan y su objetivo es reducir el peso de los tensores de expertos enrutados para que el modelo pueda ejecutarse en telefonos Android de gama baja con 6 GB de RAM mediante streaming de expertos desde almacenamiento flash.

El modelo base tiene 8.467.856.832 parametros totales, de los cuales aproximadamente 1.500 millones se activan por token, y un contexto de 32.768 tokens. Esta version concreta aplica cuantizacion mixta (Q3_K para las proyecciones gate y up de los expertos, Q4_K para down, Q6_K para el embedding y Q4_0 para el resto) y ocupa 4.158.389.600 bytes (3,87 GiB).

Su relevancia radica en que demuestra una via practica para inferencia MoE on-device: en un Redmi Note 10S (Helio G95, 6 GB LPDDR4X, UFS 2.2) decodifica entre 1,5 y 1,6 veces mas rapido que el Q4_0 oficial, con una perdida de perplejidad no medible en ingles, hindi y hinglish segun las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | ~1.500 millones por token |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF Q3_K / Q4_K / Q6_K / Q4_0 (archivo unico Q3K.gguf) |
| Idiomas soportados | Ingles (en) e hindi (hi); hinglish evaluado experimentalmente |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 4.158.389.600 bytes (3,87 GiB) |
| Modelo base | LiquidAI/LFM2.5-8B-A1B (relacion: quantized) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B es un transformer de mezcla de expertos con 8,3B de pesos totales y unos 1,5B activos por token. Esta version no ha sido entrenada ni afinada: es unicamente una recuantizacion del GGUF Q8_0 oficial mediante `llama-quantize` con `--allow-requantize` y reasignacion selectiva de tipos por tensor. Las capas densas (atencion, convolucion y router) permanecen en Q4_0, que el autor indica como el formato mas rapido en nucleos ARM sin i8mm; solo los tensores de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps` a Q3_K y `ffn_down_exps` a Q4_K) y el embedding (Q6_K) cambian de formato.

No se empleo matriz de importancia: el autor reporta que las matrices de importancia calculadas sobre el modelo Q4_0 empeoraban la perplejidad en ingles e hindi entre un 5 y un 8 %, mientras que esta version sin matriz no mostro perdida medible. Tampoco se usaron formatos IQ porque en Cortex-A76 decodificaban entre 2 y 3 veces mas lento que Q3_K. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, ni sobre RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Razonamiento y respuesta a preguntas de nivel escolar (evaluado con preguntas de opcion multiple).
- Generacion de codigo (probado con prompt de codigo en el benchmark de velocidad).
- Modo de razonamiento ("thinking") presente en el modelo base, desactivado en las pruebas del autor.
- Capacidad multilingue limitada a ingles e hindi; el modelo base no lista hindi entre sus idiomas oficiales, por lo que el rendimiento en hindi es emergente y no garantizado.
- Procesamiento de hinglish (hindi romanizado), aunque el autor observa que en ese caso el modelo tiende a responder en ingles.
- Compatible con llama.cpp y con el motor BigMoeOnEdge para streaming de expertos desde flash en Android.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales offline en telefonos Android de gama baja: el modelo cabe en 6 GB de RAM con streaming de expertos desde flash, permitiendo respuestas locales sin conexion a red mediante BigMoeOnEdge o llama.cpp.
- Traduccion y generacion de contenido en hindi e ingles: el autor valida calidad comparable al Q4_0 oficial en hindi (perplejidad -0,9 % frente a Q4_0, intervalo que incluye cero), lo que lo hace util para aplicaciones bilingues en el mercado indio.
- Autocompletado y generacion de codigo en entornos de desarrollo moviles o embebidos: el modelo genera codigo a 1,67 tok/s en el dispositivo de prueba, suficiente para sugerencias cortas en editores ligeros.
- Educacion y tutoria en dispositivos sin conectividad: las pruebas de opcion multiple de nivel escolar muestran 8/8 en ingles y 14/20 en hindi, adecuado para cuestionarios y explicaciones sencillas.
- Prototipado de aplicaciones MoE on-device: sirve como referencia para desarrolladores que quieran medir el impacto de reducir bits en expertos enrutados frente a cuantizaciones uniformes.
- Investigacion sobre cuantizacion selectiva de MoE: el archivo documenta una receta reproducible con `llama-quantize` y comparativas de perplejidad con intervalos bootstrap, util como linea base experimental.
- Chat de bajo consumo en Raspberry Pi o dispositivos ARM similares: al mantener las capas densas en Q4_0 y reducir los expertos, el modelo es viable en hardware ARM sin i8mm donde otras cuantizaciones decodifican mas lento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias de velocidad y calidad:

| Metrica | Q4_0 oficial | Este archivo | Diferencia |
|---|---|---|---|
| Tokens/s, prompt ingles (fridge) | 1,00 | 1,53 | 1,5x |
| Tokens/s, prompt ingles (story) | 1,05 | 1,71 | 1,6x |
| Tokens/s, prompt codigo | 1,02 | 1,67 | 1,6x |
| Tokens/s, prompt hindi | 1,41 | 2,31 | 1,6x |
| Tokens/s, prompt hinglish | 1,39 | 1,58 | 1,1x |
| Tasa de acierto de cache (ingles) | 72-73 % | 79-81 % | +6 a +9 puntos |
| Tiempo al primer token (ingles) | 45-50 s | 30-32 s | -30 a -36 % |

Perplejidad en texto no visto (chunks de 512 tokens, cambio frente a Q4_0 oficial, intervalo bootstrap del 90 %):

| Idioma | Cambio frente a Q4_0 |
|---|---|
| Ingles (WikiText-2 test) | +1,3 % [-2,2, +4,9] |
| Hindi (Wikipedia) | -0,9 % [-2,7, +1,0] |
| Hinglish (CMU Hinglish DoG test) | +2,1 % [-1,7, +5,6] |

Prueba de opcion multiple (40 preguntas escolares, 4 rotaciones de opciones, puntuadas por probabilidad de cada letra):

| Idioma | Preguntas | Q4_0 | Este archivo |
|---|---|---|---|
| Ingles | 8 | 8 | 8 |
| Hindi | 20 | 14 | 14 |
| Hinglish | 12 | 9 | 6 |
| Total | 40 | 31 | 28 |

El autor advierte que estas pruebas son pequenas y realizadas en un solo telefono; deben interpretarse como ausencia de perdida visible, no como una puntuacion de benchmark.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 3,87 GiB; con cache de expertos de 1500 MiB en RAM el consumo total ronda los 6 GB en el dispositivo de prueba.
- GPU recomendadas: no hay datos para GPU de escritorio en la informacion proporcionada; el modelo esta optimizado para CPU ARM (Cortex-A76 / A55).
- Cabe en GPU consumer: no disponible; el objetivo declarado es ejecucion en telefono Android con 6 GB de RAM.
- Dispositivo de referencia: Redmi Note 10S (MediaTek Helio G95, 2x Cortex-A76 + 6x A55, 6 GB LPDDR4X, UFS 2.2, Android 12).
- Opciones de despliegue: llama.cpp (formato GGUF estandar) y BigMoeOnEdge v0.38.0 (`bmoe-cli`) para streaming de expertos desde flash.
- Latencia y throughput estimados: 1,53-1,71 tok/s en ingles y 2,31 tok/s en hindi con 2 hilos en los nucleos A76, greedy y thinking desactivado; entre 30 y 32 s hasta el primer token. El autor reporta 1,8-2,5 tok/s en condiciones de lectura flash mas rapida (213-415 MB/s medidos, con variacion de hasta 2x entre ejecuciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el dispositivo de prueba | Licencia |
|---|---|---|---|---|
| LFM2.5-8B-A1B Q4_0 oficial (LiquidAI) | 8,3B totales, ~1,5B activos | 32.768 | 1,00-1,41 tok/s | lfm1.0 |
| Este archivo (LowBitExperts Q3K) | 8,3B totales, ~1,5B activos | 32.768 | 1,53-2,31 tok/s | lfm1.0 |
| Variantes con matriz de importancia (no publicadas) | 8,3B totales | 32.768 | no disponible | no disponible |

Frente al Q4_0 oficial, esta version es un 14 % mas pequena y entre 1,5 y 1,6 veces mas rapida en el telefono de prueba, con perplejidad estadisticamente indistinguible en ingles, hindi y hinglish. No se dispone de comparativas con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta entrenado ni calibrado en hindi; el modelo base no lista hindi entre sus idiomas oficiales, por lo que la calidad en hindi es emergente y puede degradarse en dominios especializados.
- En hinglish la perdida de calidad es la mas visible: 6/12 aciertos frente a 9/12 del Q4_0 oficial, y el modelo tiende a responder en ingles en lugar de devanagari.
- El hindi consume unos 2,6 tokens por palabra frente a 1,3-1,4 en ingles, por lo que la velocidad por palabra es menor de lo que sugieren los tokens/s.
- Riesgo de alucinacion: no hay evaluaciones especificas en la informacion disponible; el modelo base es un LLM de 8,3B con conocimiento limitado.
- La velocidad depende fuertemente de la lectura aleatoria del almacenamiento flash, que varia hasta 2x entre ejecuciones en el dispositivo probado.
- Licencia lfm1.0: es necesario revisar los terminos de la licencia de Liquid AI antes de cualquier uso comercial; el autor no esta afiliado ni respaldado por Liquid AI.
- Las pruebas de calidad se hicieron con 40 preguntas y en un solo telefono; no constituyen una evaluacion robusta.
- No se usaron formatos IQ; en hardware ARM sin i8mm pueden existir alternativas mas rapidas no exploradas.
- No hay informacion disponible sobre soporte de tool calling, agentes o multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imranjan/LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia lfm1.0: no disponible como URL directa en la informacion proporcionada (referenciada como LICENSE en el repositorio)
- BigMoeOnEdge v0.38.0: no disponible como URL en la informacion proporcionada
- llama.cpp: no disponible como URL en la informacion proporcionada
