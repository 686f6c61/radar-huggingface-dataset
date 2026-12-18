# kocahmet1/kalfa-214m-tr

## Resumen

Kalfa-214M es un modelo de lenguaje en turco de 213,6 millones de parámetros desarrollado por el usuario kocahmet1, entrenado desde cero en PyTorch puro sobre 6,5 mil millones de tokens limpios en turco. Se trata de un transformer decoder-only con arquitectura moderna (RMSNorm, RoPE, GQA y SwiGLU) que ha pasado por un pipeline completo de post-entrenamiento: SFT, LoRA, DPO y GRPO/RLVR, sin emplear las abstracciones de `transformers`, `trl` o `peft`.

Su relevancia radica en dos factores: por un lado, es un ejemplo reproducible de entrenamiento completo (pre-entrenamiento y alineamiento) para un idioma con menos recursos que el inglés, con todos los checkpoints intermedios publicados en el repositorio; por otro, su tamaño de 214M y contexto de 1024 tokens lo hacen viable para experimentación en hardware modesto y para tareas de generación de texto en turco donde no se requiere un modelo de gran escala.

La licencia Apache-2.0 facilita su uso comercial y su integración en proyectos derivados, siempre que se respeten las atribuciones de los datasets de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (RMSNorm + RoPE + GQA + SwiGLU) |
| Parametros totales | 213.589.376 (~214M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en bf16; exportacion ONNX mencionada en tags) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (bf16); ONNX mencionado en tags; tokenizer en `tokenizer.json` |

Detalles adicionales de arquitectura: 22 capas, `emb_dim = 896`, `hidden_dim = 2432`, 14 cabezas de consulta y 2 cabezas KV (`head_dim = 64`). Tokenizer BPE a nivel de byte con 32.768 tokens, separacion de digitos individuales y 16 tokens especiales de chat/razonamiento.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), atencion con query grouping (GQA, 14 cabezas de consulta frente a 2 de clave/valor) y activacion SwiGLU en las capas feed-forward. El contexto maximo es de 1024 tokens, adecuado para conversaciones cortas y tareas de continuacion de texto, pero limitado para documentos largos.

El pre-entrenamiento se realizo sobre 6,5 mil millones de tokens en turco procedentes de `moganai/turkishfineweb2-cleaned`, la Wikipedia en turco (`wikimedia/wikipedia`, snapshot 20231101.tr) y datos de matematicas/aritmetica en turco (`ituperceptron/turkish-math-186k`). El post-entrenamiento se estructuro en tres fases: SFT con datasets como Turkish-Alpaca, Databricks Dolly 15k traducido al turco y Turkish Instructions; DPO con `suayptalha/Turkish-DPO-Pairs` y `yusufbaykaloglu/Human-Like-DPO-Dataset-TR`; y finalmente GRPO/RLVR con `BILGEM-AI/GSM8K-TR` para reforzar el razonamiento paso a paso. Todo el pipeline se implemento sin usar `transformers`, `trl` ni `peft`, lo que constituye la principal innovacion tecnica documentada: un entrenamiento reproducible en PyTorch puro con checkpoints intermedios publicados.

## Capacidades

- Generacion de texto en turco con formato de chat (roles system/user/assistant).
- Razonamiento paso a paso reforzado mediante GRPO/RLVR sobre problemas aritmeticos de GSM8K-TR.
- Capacidad de continuacion de texto pura con el checkpoint base (`kalfa_214m_base_bf16.pt`).
- Alineamiento conversacional tras SFT y DPO, orientado a respuestas directas y utiles.
- Tokenizer con tokens especiales de chat y de razonamiento (etiquetas think) para estructurar cadenas de pensamiento.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y multi-step reasoning: limitadas al razonamiento aritmetico entrenado; no se documentan capacidades de agente.
- Capacidades multilingues: solo turco.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional en turco para dominios acotados: el modelo puede gestionar dialogos de pocos turnos con prompts de sistema en turco, adecuado para prototipos de atencion al cliente o asistentes internos donde el contexto de 1024 tokens sea suficiente.
- Generacion de texto y continuacion creativa en turco: con el checkpoint base se pueden construir herramientas de autocompletado o generacion de parrafos para redaccion asistida.
- Resolucion de problemas aritmeticos sencillos: el checkpoint GRPO esta entrenado con GSM8K-TR y puede emplearse en tutores educativos o validadores de ejercicios de primaria y secundaria.
- Experimentacion academica en entrenamiento desde cero: los checkpoints intermedios (base, SFT, DPO, GRPO) permiten estudiar el efecto de cada fase de post-entrenamiento en un modelo pequeno y reproducible.
- Fine-tuning especifico de dominio: al ser Apache-2.0 y 214M de parametros, es viable ajustarlo con LoRA en una unica GPU consumer para tareas como clasificacion de texto turco, extraccion de entidades o resumen de documentos cortos.
- Generacion de datos sinteticos en turco: puede utilizarse para producir pares instruccion-respuesta que alimenten otros modelos o pipelines de evaluacion, dado su coste de inferencia bajo.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en CPU o en GPUs de gama baja para servicios de generacion de texto en turco con baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,5 GB para pesos (213,6M parametros x 2 bytes) mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits: alrededor de 250 MB; en 4 bits: alrededor de 130 MB (no se distribuyen checkpoints cuantizados oficiales, pero el modelo es compatible con tecnicas estandar de cuantizacion si se convierte a GGUF u ONNX).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU para inferencia de baja latencia en lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: el repositorio incluye `model.py` y `tokenizer_utils.py` para inferencia en PyTorch puro; los tags mencionan ONNX, por lo que se puede exportar a ONNX Runtime. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kalfa-214M | 213,6M | 1024 | Turco | Apache-2.0 | Hugging Face (kocahmet1/kalfa-214m-tr) |
| SmolLM2-135M | 135M | 8192 | Ingles (principalmente) | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| Qwen2.5-0.5B | 494M | 32768 | Multilingue (incluye turco parcial) | Apache-2.0 | Hugging Face (Qwen) |
| Llama 3.2 1B | 1,24B | 131072 | Multilingue (turco soportado) | Llama 3.2 Community License | Hugging Face (Meta) |

Kalfa-214M se posiciona como una alternativa especializada en turco frente a modelos multilingues mas grandes: ofrece menor huella de memoria y entrenamiento reproducible, pero con contexto mucho mas corto (1024 frente a 8K-128K) y sin benchmarks publicados que permitan comparar calidad directamente. Frente a SmolLM2-135M, Kalfa es ligeramente mayor y esta orientado exclusivamente al turco, mientras que SmolLM2 esta optimizado para ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo; al entrenarse sobre datos web en turco (FineWeb2, Wikipedia) es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinacion: alto en un modelo de 214M sin benchmarks publicados; no debe usarse en dominios factuales criticos sin verificacion.
- Limitacion de contexto: 1024 tokens restringe tareas de documentos largos, resumen extenso y conversaciones multi-turno largas.
- Limitacion de idioma: solo turco; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datasets de pre-entrenamiento y post-entrenamiento tienen licencias propias (ODC-By, CC BY-SA 3.0, MIT, Apache-2.0) que deben respetarse en productos derivados; en particular, CC BY-SA puede imponer obligaciones de share-alike sobre obras derivadas de esos datos.
- Caveat para produccion: no hay soporte oficial en frameworks de inferencia de alto rendimiento (vLLM, TGI, llama.cpp); el despliegue requiere usar el codigo PyTorch incluido o exportar a ONNX manualmente.
- No se han publicado evaluaciones de seguridad, toxicidad ni robustez frente a jailbreaks.

## Enlaces

- Hugging Face: https://huggingface.co/kocahmet1/kalfa-214m-tr
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/moganai/turkishfineweb2-cleaned
- Wikipedia en turco: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de matematicas en turco: https://huggingface.co/datasets/ituperceptron/turkish-math-186k
- Dataset SFT: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Dataset SFT: https://huggingface.co/datasets/atasoglu/databricks-dolly-15k-tr
- Dataset SFT: https://huggingface.co/datasets/merve/turkish_instructions
- Dataset DPO: https://huggingface.co/datasets/suayptalha/Turkish-DPO-Pairs
- Dataset DPO: https://huggingface.co/datasets/yusufbaykaloglu/Human-Like-DPO-Dataset-TR
- Dataset GRPO/RLVR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
