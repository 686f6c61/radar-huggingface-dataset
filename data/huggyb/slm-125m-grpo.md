# Huggyb/slm-125m-grpo

## Resumen

`Huggyb/slm-125m-grpo` es un modelo de lenguaje de 125 millones de parametros de tipo Llama, entrenado desde cero por el autor Huggyb y ajustado mediante GRPO (Group Relative Policy Optimization) sobre el checkpoint `Huggyb/slm-125m-dpo`. Se trata de un experimento de investigacion de bajo coste cuyo objetivo es medir hasta que punto el refuerzo con recompensa mejora el razonamiento aritmetico elemental en un modelo pequeno, concretamente sumas de un digito planteadas con la instruccion "What is a + b? Answer with only the number.".

El resultado es un caso de estudio sobre generalizacion frente a memorizacion: la precision en el formato entrenado sube del 6,0 % al 92,0 %, pero con una redaccion nueva apenas alcanza el 8,5 % y en sumas de dos digitos, nunca vistas en entrenamiento, llega al 1,5 %. El autor lo describe explicitamente como la linea base "plain GRPO" de su serie de experimentos, no como un modelo listo para produccion.

Su interes actual es metodologico: documenta con detalle el proceso de RL (300 pasos, 16 problemas por paso, 16 muestras por problema, lr 2e-6, coeficiente KL 0,04, clip 0,2) y publica los logs, lo que permite reproducir y comparar variantes. La licencia Apache-2.0 y el formato de pesos PyTorch propio (no compatible con `transformers`) condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (RoPE, atencion y bloques propios del proyecto), entrenado desde cero |
| Parametros totales | 125 M (segun el identificador del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en `grpo.pt`, 571 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (diccionario con `model` y `config`), no `safetensors` ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 125 M de parametros con arquitectura de estilo Llama implementada en el repositorio `slm-from-scratch` (modulos `model.py`, `attention.py`, `block.py`, `rope.py`). No es un modelo de la familia `transformers`: los checkpoints son ficheros `.pt` que contienen el `state_dict` y los argumentos del constructor `GPT`, y requieren clonar el repositorio del autor para cargar el tokenizador BPE (`tokenizer/fineweb_32k.json`, vocabulario de 32 000 tokens).

El pipeline de entrenamiento tiene tres fases documentadas. El preentrenamiento usa FineWeb-Edu (ODC-By 1.0); el SFT y el replay de chat usan smol-smoltalk (Apache-2.0); y el DPO se realiza sobre UltraFeedback binarized (MIT), ademas de datos sinteticos de suma, tool calling, deletreo y conteo de letras generados por los scripts del proyecto. Sobre el checkpoint DPO se aplica GRPO con 300 pasos, 16 problemas por paso y 16 muestras por problema, lr 2e-6, coeficiente KL 0,04 y clip 0,2, con recompensa 1 si el ultimo numero de la respuesta es correcto. El coste de alineamiento medido es minimo: la perdida de validacion SFT pasa de 1,4016 a 1,4046.

## Capacidades

- Generacion de texto en ingles con fluidez basica, heredada del preentrenamiento en FineWeb-Edu.
- Aritmetica de un digito unicamente en el formato de prompt entrenado ("What is a + b? Answer with only the number."), con 92,0 % de acierto.
- Aritmetica de dos digitos muy limitada (1,5 % de acierto) y generalizacion practicamente nula a redacciones alternativas del mismo problema (8,5 %).
- Conteo de letras y deletreo en palabras inglesas de un solo token, segun la model card.
- Tool calling y datos sinteticos de llamadas a herramientas presentes en el entrenamiento, aunque el autor no reporta metricas de esta capacidad.
- Seguimiento de instrucciones solo laxo, segun las limitaciones declaradas.
- No dispone de modo de razonamiento explicito ni de etiquetas think; no hay soporte de vision ni audio.

## Casos de uso

- Estudio de generalizacion en RL: reproducir la curva de recompensa y el KL de los logs `log_grpo.csv` para analizar como un modelo de 125 M memoriza 100 problemas de suma en lugar de aprender la operacion. Es el uso principal declarado por el autor.
- Linea base de comparacion en investigacion: usar este checkpoint como referencia "plain GRPO" frente a las variantes de `slm-125m-experiments` (`03_GRPO/`) y `slm-125m-grid`, con las mismas semillas y configuracion.
- Docencia sobre post-entrenamiento: ilustrar de forma reproducible el pipeline preentrenamiento, SFT, DPO y GRPO con un modelo que cabe en una GPU de consumo y cuyo codigo completo es publico.
- Generacion de texto exploratoria en ingles: producir continuaciones de texto para pruebas de infraestructura o para validar el pipeline de carga con `GPT(**ckpt["config"])` antes de escalar a modelos mayores.
- Evaluacion del coste de alineamiento: medir el impacto de GRPO sobre la perdida de validacion SFT (1,4016 frente a 1,4046) en experimentos controlados de ajuste fino.
- Pruebas de integracion de tokenizadores BPE propios: validar el flujo `bpe.Tokenizer` y el script `post-training/01_SFT/chat.py` en entornos de investigacion sin depender de `transformers`.

## Benchmarks y rendimiento

| Metrica | Antes (slm-125m-dpo) | Despues (slm-125m-grpo) |
|---|---|---|
| Sumas de 1 digito, prompt entrenado | 6,0 % | 92,0 % |
| Sumas de 1 digito, redaccion nueva | 5,2 % | 8,5 % |
| Sumas de 2 digitos (nunca entrenadas) | 0,5 % | 1,5 % |
| Perdida de validacion SFT (coste de alineamiento) | 1,4016 | 1,4046 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6-1 GB en precision completa (fp32) para 125 M de parametros; el fichero `grpo.pt` ocupa 571 MB. En fp16/bf16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe con holgura en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo y tambien en CPU, dado el tamano del modelo.
- Opciones de despliegue: no hay soporte de vLLM, TGI, llama.cpp ni Ollama, ya que los pesos no estan en formato `transformers` ni GGUF. La unica ruta es cargar el `.pt` con el codigo de `slm-from-scratch` (`GPT(**ckpt["config"])` y `load_state_dict`) y usar `post-training/01_SFT/chat.py` para conversar.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huggyb/slm-125m-grpo | 125 M | No disponible | 92,0 % en sumas de 1 digito con el prompt entrenado; 8,5 % con redaccion nueva | Apache-2.0 | Pesos `.pt` en Hugging Face, codigo en GitHub |
| Huggyb/slm-125m-dpo | 125 M | No disponible | 6,0 % en el mismo prompt entrenado; 5,2 % con redaccion nueva | Apache-2.0 | Pesos `.pt` en Hugging Face |
| SmolLM-135M | 135 M | No disponible en la informacion proporcionada | No disponible | Apache-2.0 | Pesos en `transformers` y GGUF |
| Qwen2.5-0.5B | 500 M | No disponible en la informacion proporcionada | No disponible | Apache-2.0 | Pesos en `transformers` y GGUF |

La comparativa con SmolLM-135M y Qwen2.5-0.5B se incluye por categoria de tamano; no se dispone de datos de benchmarks de este modelo frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Memorizacion frente a generalizacion: el modelo aprende el formato y los 100 problemas entrenados, no la suma; el autor lo advierte de forma explicita.
- Alucinacion: la model card indica que estos modelos pequenos inventan hechos y siguen instrucciones solo de forma laxa.
- Seguridad: no hay ajuste de seguridad mas alla de una epoca de DPO sobre UltraFeedback.
- Habilidades estrechas: la aritmetica y el conteo de letras solo funcionan en los formatos de prompt entrenados (sumas de dos digitos, palabras inglesas de un token) y poco mas alla.
- Uso en produccion: el autor recomienda no usarlo en ninguna tarea donde una respuesta incorrecta tenga consecuencias.
- Idioma: solo ingles; no hay capacidades multilingues documentadas.
- Licencia de datos: los pesos son Apache-2.0, pero deben respetarse las licencias de los datasets (FineWeb-Edu ODC-By 1.0, smol-smoltalk Apache-2.0, UltraFeedback binarized MIT).
- Carga insegura: el ejemplo oficial usa `torch.load(..., weights_only=False)`, que ejecuta el loader de pickle de Python; solo deben cargarse ficheros de fuentes de confianza.
- Integracion: al no ser un modelo `transformers`, no funciona con las herramientas estandar de despliegue sin adaptar el codigo.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huggyb/slm-125m-grpo
- Checkpoint base DPO: https://huggingface.co/Huggyb/slm-125m-dpo
- Experimentos con semillas 2 y 3: https://huggingface.co/Huggyb/slm-125m-experiments
- Rejilla de experimentos: https://huggingface.co/Huggyb/slm-125m-grid
- Repositorio de codigo: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
