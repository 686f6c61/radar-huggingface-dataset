# Meridian-MRM/Zedev-V2

## Resumen

Zedev-V2 es un modelo de lenguaje causal de tipo base, desarrollado por Meridian-MRM, que emplea una arquitectura Loop Transformer: una variante de transformer en la que un nucleo de capas fisicas se reutiliza varias veces mediante pasadas recurrentes, aumentando la profundidad efectiva sin incrementar el numero de parametros. Con 82,14 millones de parametros y una ventana de contexto de 2048 tokens, se situa en la categoria de modelos pequenos orientados a generacion de texto en ingles.

El modelo se ha entrenado desde cero sobre 45.090 millones de tokens procedentes de los corpus DCLM-Edu y FineWeb-Edu, ambos centrados en contenido educativo filtrado. No es un modelo ajustado por instrucciones ni conversacional: se distribuye como base model, por lo que su uso previsto es el de punto de partida para fine-tuning o para experimentacion con arquitecturas recurrentes de bajo coste computacional.

Su relevancia actual reside en dos factores. Por un lado, la licencia Apache 2.0 y su reducido tamano permiten desplegarlo o reentrenarlo en hardware muy modesto. Por otro, la implementacion de puertas de bucle (loop gates) por token en las pasadas 2 y 3 del nucleo constituye una innovacion poco frecuente en modelos de esta escala, que puede interesar a investigadores que estudien eficiencia parametrica y profundidad adaptativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer causal (2 capas prelude + 6 capas core x 3 bucles + 2 capas coda = 10 capas fisicas / 22 efectivas) |
| Parametros totales | 82.139.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no declarada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Especificaciones adicionales declaradas por el autor: hidden size de 896, atencion MQA con ratio 4:1 (4 cabezas de query y 1 de clave/valor, `head_dim` 128), tamano intermedio de 1536 con SwiGLU, RMSNorm con epsilon 1e-5 y QK-Norm por cabeza, RoPE con theta 20000.0, vocabulario de 32768 tokens y embeddings atados (`lm_head` == `embed_tokens`).

## Arquitectura y entrenamiento

Zedev-V2 es un transformer causal con atencion multi-query (4:1) al que se le aplica un esquema de bucle: un preludio de 2 capas, un nucleo de 6 capas que se ejecuta 3 veces y una coda de 2 capas. Esto da 10 capas fisicas pero 22 efectivas, de modo que el modelo obtiene profundidad de representacion adicional reutilizando los mismos pesos. La innovacion clave son las loop gates: puertas residuales sigmoidales por token (`gw`, `gb`) aplicadas en las pasadas 2 y 3 del nucleo, lo que permite al modelo modular dinamicamente cuanto de la senal recurrente incorpora cada token. La normalizacion combina RMSNorm con QK-Norm por cabeza, y el vocabulario reserva los identificadores 0, 1 y 2 para `<|begin_of_text|>`, `<|end_of_text|>` y `<|pad|>`.

El entrenamiento se realizo sobre 45.090 millones de tokens de DCLM-Edu y FineWeb-Edu, dos datasets de web filtrada con criterios educativos. La model card no documenta fases de RLHF, DPO ni SFT, ni detalla la composicion exacta del dataset ni la mezcla entre ambas fuentes. Tampoco se especifica la infraestructura de entrenamiento ni si se aplicaron tecnicas como decodificacion especulativa; el modelo es estrictamente un base model preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, con decodificacion por muestreo (temperatura, top-p) o greedy.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple, segun los resultados declarados en ARC, OpenBookQA y BoolQ.
- Conocimiento cientifico elemental, reflejado en el 76,80% de accuracy en SciQ.
- Modelado de lenguaje puro: util como base para evaluar perplejidad y como punto de partida de fine-tuning.
- No dispone de soporte nativo de tool calling ni function calling.
- No incorpora modo de razonamiento explicito, vision, audio ni capacidades multimodales.
- No es un modelo conversacional ni ajustado por instrucciones; no sigue instrucciones de forma fiable sin fine-tuning posterior.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Fine-tuning para clasificacion de texto: con 82M de parametros y contexto de 2048 tokens, se puede ajustar en una unica GPU de consumo para tareas como deteccion de spam, analisis de sentimiento o etiquetado de resenas, partiendo de un modelo ya preentrenado en 45B tokens.
- Investigacion sobre arquitecturas recurrentes: las loop gates y el esquema prelude/core/coda lo convierten en una plataforma barata para estudiar profundidad adaptativa, reutilizacion de pesos y sus efectos en perplejidad.
- Generacion de texto creativo controlada: con prompts como el ejemplo de la model card (relato breve), el modelo produce continuaciones coherentes en ingles; adecuado para prototipos de escritura asistida donde el coste por inferencia es critico.
- Destilacion y modelos de referencia: su tamano permite usarlo como alumno o como profesor ligero en pipelines de destilacion sobre corpus educativos, dado que fue entrenado con DCLM-Edu y FineWeb-Edu.
- Despliegue en dispositivos con recursos limitados: al ocupar aproximadamente 0,3 GB en fp16, cabe en CPU, GPUs integradas y placas como Raspberry Pi o Jetson, habilitando demos offline de generacion de texto.
- Evaluacion comparativa de tecnicas de entrenamiento: sirve como baseline reproducible (Apache 2.0, datos publicos) para medir el impacto de cambios en tokenizacion, RoPE o normalizacion en modelos por debajo de 100M de parametros.
- Generacion de datos sinteticos a pequena escala: puede producir textos de dominio educativo en ingles para aumentar datasets de entrenamiento de modelos mayores, siempre con revision humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, obtenidos con `lm-evaluation-harness` en configuracion 0-shot y no verificados de forma independiente:

| Benchmark | Metrica | Zedev-V2 (82M) |
|---|---|---|
| ARC-Challenge | acc_norm | 24,83% |
| ARC-Challenge | acc | 23,29% |
| ARC-Easy | acc | 52,69% |
| ARC-Easy | acc_norm | 46,34% |
| BoolQ | acc | 59,69% |
| OpenBookQA | acc_norm | 30,40% |
| OpenBookQA | acc | 19,40% |
| SciQ | acc | 76,80% |
| SciQ | acc_norm | 66,90% |
| WikiText-2 | word_perplexity | 30,78 |
| WikiText-2 | byte_perplexity | 1,8981 |
| WikiText-2 | bits_per_byte | 0,9245 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingues en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,17 GB para los pesos (82M parametros x 2 bytes), mas el overhead de activaciones y cache KV, que en la practica situa el consumo total por debajo de 1 GB.
- En cuantizacion de 8 bits o 4 bits el modelo ocuparia del orden de 80 MB o 40 MB respectivamente, aunque el autor no publica checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 lo ejecutarian muy por debajo de su capacidad. Tambien es viable en GPUs integradas y en CPU.
- Cabe holgadamente en GPUs de consumo: GTX 1650, RTX 3060, RTX 4060, e incluso en hardware embebido tipo Jetson Nano o Raspberry Pi 5 para inferencia en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada por el autor). Al tratarse de codigo personalizado, la conversion a GGUF para llama.cpp u Ollama, o el soporte en vLLM y TGI, requeriria trabajo adicional de portabilidad no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zedev-V2 | 82,14M | 2048 | Apache 2.0 | Loop Transformer con 22 capas efectivas; solo ingles |
| GPT-2 small | 124M | 1024 | MIT | Transformer clasico, sin bucle; referencia historica de la categoria |
| Pythia-70M | 70M | 2048 | Apache 2.0 | Transformer denso entrenado sobre The Pile; suite de checkpoints intermedios |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Entrenado sobre FineWeb-Edu y cosmopedia; incluye version instruct |

No se dispone de resultados de benchmarks de estos modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion numerica directa. La principal diferencia cualitativa de Zedev-V2 frente a las alternativas es su arquitectura de bucle con puertas por token, ausente en los transformers densos convencionales de tamano similar.

## Limitaciones y advertencias

- Es un base model sin ajuste por instrucciones: no mantiene conversaciones ni sigue ordenes de forma fiable; requiere fine-tuning para tareas instructivas.
- Solo soporta ingles; su rendimiento en castellano u otros idiomas sera previsiblemente muy deficiente.
- Ventana de contexto de 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinacion y de generar afirmaciones factualmente incorrectas, especialmente en tareas de conocimiento abierto; los benchmarks declarados (ARC-Challenge 24,83%, OpenBookQA 30,40%) estan proximos al azar en tareas de razonamiento.
- Sesgos inhererentes a los corpus web filtrados (DCLM-Edu, FineWeb-Edu): posibles sesgos de genero, culturales y de representacion, no evaluados por el autor.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de garantias y de evaluaciones de seguridad hace recomendable una validacion propia antes de cualquier despliegue real.
- El modelo tiene solo 23 descargas y ningun "like" en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian-MRM/Zedev-V2
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Herramienta de evaluacion lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
