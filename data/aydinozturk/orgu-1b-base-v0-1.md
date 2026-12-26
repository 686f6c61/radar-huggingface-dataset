# aydinozturk/Orgu-1B-Base-v0.1

## Resumen

Örgü-1B Base v0.1 es un modelo de lenguaje causal de 1.082.083.328 parametros entrenado desde cero por Aydin Öztürk para modelar lengua turca (etiqueta de idioma `tr`). No parte de pesos preentrenados de Llama ni de la familia Bilge: la arquitectura replica el esquema `LlamaForCausalLM` con atención agrupada por cabezas (GQA), codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y activación SwiGLU, pero la inicializacion y el entrenamiento son propios.

El modelo ha procesado 8,70 mil millones de tokens en dos etapas: primero 6,70 mil millones con predominio de los conjuntos BILGEM (Wikipedia turca, web sintetica, matematicas sinteticas y relatos sinteticos) y despues 2,00 mil millones con mayor peso de texto web turco natural (Cosmos, FineWeb2-HQ y Mogan). Emplea un tokenizador propio, Örgü-88K v2, con un vocabulario de 88.000 entradas, y una ventana de contexto de 2.048 tokens.

Es relevante porque documenta con detalle el proceso completo (codigo de entrenamiento, curvas de perdida, evaluacion por dominio y comparativa entre etapas) de un modelo turco de escala 1B entrenado con recursos limitados. No incluye ajuste por instrucciones ni entrenamiento de uso de herramientas, por lo que su utilidad es la de un modelo base para continuacion de texto y punto de partida para ajustes posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `LlamaForCausalLM` (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 1.082.083.328 |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en BF16; no se documentan GGUF ni cuantizaciones INT4/INT8) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT para codigo y pesos; `models/lemmas.json` bajo CC BY-SA 4.0 |
| Formato de pesos | Safetensors (BF16, 2.164.187.624 bytes); repositorio de 2,2 GB |

## Arquitectura y entrenamiento

El modelo tiene 20 capas ocultas, `hidden_size` 2048, `intermediate_size` 5632, 32 cabezas de atencion y 8 cabezas de clave/valor (GQA con ratio 4:1), con `tie_word_embeddings` activado y vocabulario de 88.000 tokens. Los identificadores especiales son `bos_token_id` 87997, `eos_token_id` 87998 y `pad_token_id` 87999. El optimizador es AdamW con betas (0,9, 0,95) y decaimiento de peso 0,1, con 131.072 tokens por paso.

El entrenamiento se dividio en dos fases. La etapa 1 se extendio 51.142 pasos (6.703.284.224 tokens) con tasa de aprendizaje maxima de 3e-4 y decaimiento coseno, usando principalmente Wiki-Tr-Plus, Synthetic-Web, Synthetic-Math y Synthetic-Stories de BILGEM. La etapa 2 continuo desde el mismo modelo durante 15.259 pasos (2.000.027.648 tokens) con tasa de aprendizaje de 3e-5 a 0 y decaimiento lineal, aumentando la proporcion de Cosmos Turkish Corpus v1.0, FineWeb2-HQ y Mogan Turkish Web. En total, 8.703.311.872 tokens. No hubo RLHF, DPO ni ajuste por instrucciones.

La innovacion tecnica destacable es el tokenizador Örgü-88K v2, que requiere el archivo `orgu.py` y el directorio `models/` del repositorio en lugar de `AutoTokenizer`; usa segmentacion con `pyahocorasick` en la ruta de Apple Silicon via MLX.

## Capacidades

- Generacion de texto autoregresiva en turco por continuacion de prefijo ("text-generation").
- Modelado de lengua y puntuacion de hipotesis por probabilidad (util para seleccionar entre oraciones candidatas).
- Coherencia gramatical parcial: en las pruebas de comparacion acierta 64/64 en posesivos y sufijos de caso, y 56/60 en concordancia de persona a larga distancia.
- Capacidad limitada de resolver preguntas factuales simples: 46/48 en el test de capitales, con riesgo de inventar el razonamiento intermedio.
- No implementa `tool calling` / `function calling`.
- No dispone de modo de razonamiento explicito, vision, audio ni capacidades multimodales.
- No es un modelo ajustado por instrucciones: no sigue instrucciones de chat de forma fiable.

## Casos de uso

- Completar texto turco en entornos de escritura asistida: dado un prefijo, el modelo genera hasta la ventana de 2.048 tokens; su naturaleza de modelo base lo hace adecuado para autocompletado de prosa y no para preguntas y respuestas.
- Puntuacion de candidatos en traduccion automatica: el modelo permite comparar la probabilidad de dos oraciones turcas y elegir la mas plausible, tarea medida por los tests de concordancia del model card.
- Filtrado de calidad de corpus turcos: calcular el BPB de documentos candidatos para detectar texto anómalo antes de incorporarlo a un dataset de entrenamiento, uso directamente derivado de la evaluacion del autor por dominio.
- Base para un ajuste supervisado posterior (SFT): un modelo de 1B en BF16 que cabe en alrededor de 2,2 GB de VRAM de pesos permite ajustes de instrucciones o de dominio especifico (legal, sanitario, atencion al cliente) partiendo de esta base turca.
- Prototipado de investigacion sobre tokenizacion: al estar documentado el Örgü-88K v2 junto a su estudio comparativo, sirve para reproducir y analizar el efecto del tokenizador en lenguas aglutinantes como el turco.
- Generacion de relatos y texto sintetico turco para aumentar datasets: aunque con riesgo de repeticion, la etapa 1 empleo conjuntos sinteticos de relatos y web, lo que indica la clase de tarea para la que se ha entrenado el modelo.
- Evaluacion comparativa de modelos pequeños: su documentacion publica de etapas y perdidas en `training.json` facilita comparar frente a Örgü-405M Base u otras alternativas turcas.

## Benchmarks y rendimiento

El autor publica BPB (bits per byte, menor es mejor) en cinco dominios turcos no vistos durante el entrenamiento:

| Dominio | Fin etapa 1 | v0.1 | Cambio |
|---|---:|---:|---:|
| Wikipedia | 1,1161 | 1,0847 | -2,8 % |
| Noticias (CNN) | 0,8572 | 0,8123 | -5,2 % |
| BOUN | 1,3676 | 1,3638 | -0,3 % |
| IMST | 1,4979 | 1,5169 | +1,3 % |
| Subtitulos (OPUS) | 1,6562 | 1,7046 | +2,9 % |
| Promedio | 1,2990 | 1,2965 | -0,2 % |

Para referencia, Örgü-405M Base obtuvo 1,5574 en la misma medicion. En las validaciones separadas de las fuentes de entrenamiento, la perdida bajo entre un 2,3 % y un 3,7 %; el BPB de validacion de BILGEM subio de 1,9640 a 2,1164 (nats/token). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

Pruebas de comparacion por pares (226 pares en turco, aciertos sobre el total):

| Test | Fin etapa 1 | v0.1 |
|---|---:|---:|
| Concordancia de persona | 46/60 | 42/60 |
| Concordancia de persona a larga distancia | 34/60 | 56/60 |
| Concordancia de persona en plural | 51/60 | 46/60 |
| Posesivos | 64/64 | 64/64 |
| Sufijo de caso | 64/64 | 64/64 |
| Color, primera persona | 17/48 | 23/48 |
| Color, segunda persona | 35/48 | 23/48 |
| Capitales | 45/48 | 46/48 |

El propio autor advierte que estas pruebas son pequenas y hechas a mano, y no miden capacidad general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,2 GB solo para los pesos en BF16, aislando solo inferencia; con buffers de atencion y estado de la cache KV para 2.048 tokens el consumo practico se mantiene en el rango de 3 a 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el model card solo confirma ejecucion en CPU y CUDA sin especificar modelo de GPU.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, aunque el autor no publica mediciones concretas.
- Opciones de despliegue: `transformers 4.57.3` en CPU o CUDA con el script `generate.py`; MLX 0.32.5 con `pyahocorasick 2.3.1` en Apple Silicon mediante `local.py`; servidor vLLM desde el repositorio `orgu-llm` con la variable `ORGU_MODEL=aydinozturk/Orgu-1B-Base-v0.1`, si bien el autor indica que vLLM no se ha probado para esta version. `AutoTokenizer` estandar no soporta el tokenizador.
- Latencia y throughput: no disponible. En el ejemplo de generacion con CPU se muestran 48 tokens con `seed=73`, `temperature=0.7` y `top_k=40`, sin tiempo medido.
- Restriccion operativa: la suma `BOS + prompt + max_tokens` no puede superar 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Örgü-1B Base v0.1 | 1.082.083.328 | 2.048 | MIT (pesos y codigo) | Hugging Face, safetensors BF16 | BPB promedio 1,2965 en cinco dominios turcos |
| Örgü-405M Base v0.1 | no disponible con precision en la informacion | no disponible | MIT (mismo autor) | Hugging Face | BPB 1,5574 en la misma medicion |
| Alternativas turcas de escala 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks comparables frente a otros modelos turcos de 1B (por ejemplo, de las familias Bilge o Cosmos); el unico punto de comparacion documentado por el autor es Örgü-405M Base.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el autor documenta que el modelo puede inventar informacion, confundir personas y repetir fragmentos textuales de los datos de entrenamiento; incluso en una pregunta factual con la ciudad correcta puede generar continuacion erronea.
- No es un modelo de chat: no existe ajuste por instrucciones ni entrenamiento de uso de herramientas, por lo que no debe usarse como asistente conversacional sin ajuste previo.
- Contexto corto: 2.048 tokens, lo que descarta tareas de documentos largos o conversaciones extensas.
- Limitaciones linguisticas: entrenado solo en turco, sin capacidades documentadas en otros idiomas.
- Regresion tras la etapa 2 en lengua conversacional y frases cortas: IMST +1,3 % y subtitulos OPUS +2,9 % de BPB, y caida en concordancia de persona (42/60) y persona plural (46/60). Las pruebas de color, con informacion de dos personas en contexto, son especialmente debiles en ambos modelos.
- Sesgos y seguridad: no se ha completado la evaluacion de sesgos ni de contenido peligroso, segun el propio model card.
- Licencias: el codigo y los pesos estan bajo MIT, pero `models/lemmas.json` esta bajo CC BY-SA 4.0, con implicaciones copyleft para el derivado; los terminos de terceros de los datasets usados se recogen en `NOTICE.md` y deben revisarse para uso comercial.
- Integracion: requiere los archivos `orgu.py` y `models/` del repositorio en lugar de `AutoTokenizer`, y la totalidad de `generate.py`, `local.py` y scripts asociados deberian revisarse antes de ejecutarlos.
- No usar las salidas para decisiones automaticas sin verificacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinozturk/Orgu-1B-Base-v0.1
- Modelo Örgü-405M Base: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1
- Codigo de entrenamiento (pretrain): https://github.com/aydinozturk/turkce-tokenizer/tree/main/lm/pretrain
- Repositorio de uso y servidor vLLM: https://github.com/aydinozturk/orgu-llm
- Estudio del tokenizador v2: https://github.com/aydinozturk/turkce-tokenizer/tree/main/v2
- Aviso de derechos de terceros (NOTICE.md) y curvas de perdida (training.json) y licencia CC BY-SA 4.0 de `models/lemmas.json`: referenciados dentro del repositorio del modelo, con rutas relativas `NOTICE.md`, `training.json` y `licenses/CC-BY-SA-4.0.txt`
