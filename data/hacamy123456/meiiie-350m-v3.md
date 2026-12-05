# hacamy123456/Meiiie-350M-v3

## Resumen

Meiiie-350M-v3 es un modelo de lenguaje decoder-only de 350,987,311 parametros entrenado desde inicializacion aleatoria por el proyecto Neko Core (autor hacamy123456) para generar prosa, conversacion y verso clasico en vietnamita. No parte de pesos preentrenados de terceros ni de vocabularios externos: el tokenizador es propio (VN-BPE-32768-v2) y el corpus es exclusivamente vietnamita. Se publica bajo licencia Apache 2.0 y se distribuye como un unico checkpoint PyTorch en FP16 de 702,3 MB.

El modelo emplea una arquitectura transformer de 48 capas y d_model 768, con GQA (12 cabezas de atencion, 4 de clave-valor), SwiGLU, QK-Norm, RoPE con theta 100.000 y varios mecanismos de profundidad poco habituales en modelos de este tamano: SmearGate, Canon-4, Block AttnRes y Value Residual, ademas de una memoria lexica hasheada Engram de 65.536 buckets. La longitud de contexto es de solo 1.024 tokens, lo que lo situa en la gama de modelos pequenos orientados a CPU.

Su relevancia es acotada pero concreta: es un hito abierto de entrenamiento from-scratch en un idioma con poca representacion en modelos pequenos, con una disciplina de datos documentada (1.094.530 documentos descartados por filtros deterministas, aislamiento train/eval por hash y cuarentena de fugas de benchmarks) y unas cifras de rendimiento declaradas honestamente modestas. El autor lo presenta como paso intermedio hacia un preentrenamiento denso en texto educativo (Stage 6B) y RL verificable (Dr.GRPO-RSI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (48 capas, d_model 768, SwiGLU, GQA, QK-Norm, RoPE theta 100.000, SmearGate, Canon-4, Block AttnRes, Value Residual, Engram-65.536) |
| Parametros totales | 350.987.311 (350,99 M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint FP16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), `meiiie_350m_v3_stage6a_sft_v8_compact_fp16.pt` (702,3 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 48 capas con hidden size 768 y FFN de 2.176 unidades con activacion SwiGLU. La atencion es Grouped-Query Attention con 12 cabezas de consulta y 4 de clave-valor, con QK-Norm y RoPE theta 100.000. Sobre esa base se anaden mecanismos de estabilidad y profundidad: SmearGate, Canon-4 (kernel 4), Block AttnRes (block size 8) y Value Residual, junto con RMSNorm (eps 1e-6), logit_softcap de 30,0 y z_loss de 1e-4. La memoria lexica Engram-65.536 (65.536 buckets, engram_dim 128) implementa una busqueda hasheada de n-gramas en O(1). El tokenizador propio VN-BPE-32768-v2 tiene 32.768 entradas y una ratio de 4,955 bytes por token.

El entrenamiento consta de dos fases. El preentrenamiento acumula 3.960 millones de tokens unicos de vietnamita (11,3 tokens por parametro): 1.960 millones en las etapas 1-5 y 2.001 millones nuevos en la etapa 6A (15.250 pasos a 131.072 tokens por paso en una GPU Blackwell de 96 GB), con mezcla de FineWeb2 vie_Latn (64,6 %), FinePDFs vie_Latn (31,3 %) y Wikipedia VI (4,1 %). La etapa 6A partio de Meiiie-160M v2.5 mediante duplicacion de profundidad y expansion de la tabla Engram que preservan la funcion (verificado con delta CE y max_logit_diff de 0,000000). El ajuste posterior (SFT v8.2) usa 10.137 filas de entrenamiento y 1.049 de evaluacion, con perdida enmascarada solo en el turno del asistente y NEFTune con alpha 5,0. El optimizador combina NorMuon para pesos 2D y AdamW para embeddings y parametros 1D, con schedule WSD, annealing sobre libros literarios y EMA de 0,995.

## Capacidades

- Generacion de texto en vietnamita: prosa, conversacion multi-turno y verso clasico (Luc Bat verificado con `prosody.py` en el corpus de SFT).
- Conversacion: el SFT v8.2 incluye 1.351 dialogos naturales de 4 turnos con reconocimientos cortos y cambios de tema.
- Razonamiento y matematicas: no se documentan capacidades especificas ni resultados en benchmarks de este tipo.
- Codigo: no se documenta soporte de generacion de codigo.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo vietnamita; el vocabulario es puro vietnamita y no se declara transferencia a otros idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de prosa vietnamita de dominio general: el modelo esta entrenado sobre FineWeb2, FinePDFs y Wikipedia en vietnamita, por lo que puede redactar textos informativos y divulgativos en ese idioma con un estilo coherente, dentro de su ventana de 1.024 tokens.
- Creacion de verso clasico vietnamita: el SFT incluye ejemplos de Luc Bat verificados metricamente, lo que lo hace util para generar y completar poemas en esa forma con cierta fidelidad estructural.
- Prototipado de conversacion en vietnamita: con 1.351 dialogos de 4 turnos en el SFT, sirve para construir demos de chatbot ligero en CPU sin depender de APIs externas.
- Investigacion sobre entrenamiento from-scratch: al publicar arquitectura, recetas de filtrado y curvas de evaluacion, es un caso de estudio replicable para quienes investigan modelos pequenos en idiomas de bajos recursos.
- Despliegue en entornos con CPU exclusivamente: con 702,3 MB en FP16 y 7,3-8,1 tokens por segundo en CPU, puede ejecutarse en portatiles o servidores sin GPU para tareas de generacion por lotes de baja concurrencia.
- Generacion de texto aumentada con recuperacion en vietnamita: su ventana de 1.024 tokens limita el contexto directo, pero puede combinarse con un recuperador externo que le pase pasajes cortos para tareas de resumen o respuesta extractiva.
- Filtrado y normalizacion de corpus vietnamitas: las heuristicas de calidad descritas (ratio de diacriticos, deteccion de spam, AI-slop) pueden reutilizarse junto al modelo para anotar o descartar documentos en pipelines de datos.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion, pero en la informacion proporcionada solo aparece el inicio de esa seccion y las curvas de perdida de validacion de la etapa 6A (`eval_stage6.bin`: 2,4610 -> 2,4179 -> 2,3999 -> 2,3803, sin pasos omitidos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes en vietnamita) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Perdida de validacion (etapa 6A) | 2,4610 -> 2,4179 -> 2,3999 -> 2,3803 (monotona decreciente) |
| Throughput en CPU (FP16) | 7,3-8,1 tokens/s |
| Tamano del checkpoint | 702,3 MB |
| Tokens por parametro | 11,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP16 ocupa 702,3 MB; en FP32 serian aproximadamente 1,4 GB. No se documentan cuantizaciones de 8 o 4 bits.
- GPU recomendadas: el autor no especifica requisitos de GPU; el modelo se presenta como ejecutable en CPU. Cualquier GPU consumer con 2 GB o mas de VRAM puede alojar los pesos en FP16.
- GPU consumer: cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: el unico formato publicado es PyTorch (.pt), por lo que la via directa es cargar el checkpoint con PyTorch. No se proporcionan pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa no documentada. vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput: 7,3-8,1 tokens/s en CPU segun el autor; no se publican cifras para GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de Meiiie-350M-v3 que permitan una comparacion cuantitativa. A continuacion se comparan caracteristicas estructurales con alternativas de tamano y proposito similares en la familia de modelos pequenos multilingues o especializados.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Meiiie-350M-v3 | 350,99 M | 1.024 | vi | Apache 2.0 | PyTorch (.pt) |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue (incluye vi) | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 362 M | 8.192 | principalmente ingles | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | 2.600 M | 8.192 | multilingue | Gemma license | safetensors, GGUF |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada. Meiiie-350M-v3 destaca por su especializacion en vietnamita y su contexto corto, mientras que las alternativas ofrecen mayor cobertura idiomatica y ventanas de contexto mas amplias.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos, conversaciones extensas o tareas de recuperacion con muchos pasajes.
- Solo vietnamita: no hay soporte declarado ni evidencia de transferencia a otros idiomas; el tokenizador esta disenado exclusivamente para vietnamita.
- Riesgo de alucinacion: al ser un modelo de 350 M entrenado con 3,96 B tokens (11,3 tokens por parametro), su conocimiento factual es limitado y puede generar afirmaciones incorrectas con fluidez.
- Capacidades de razonamiento, matematicas y codigo no documentadas; no debe asumirse que las tenga.
- Sin soporte documentado de tool calling, agentes ni modos de pensamiento.
- Sesgos: no se documenta una evaluacion de sesgos; el corpus incluye texto web (FineWeb2, FinePDFs) filtrado heuristicamente, lo que no elimina sesgos de origen.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como hito de investigacion.
- Un unico formato de pesos (.pt) sin cuantizaciones oficiales; el despliegue en ecosistemas como llama.cpp u Ollama requiere conversion no documentada.
- Cifras de rendimiento autodeclaradas por el autor sin verificacion independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/hacamy123456/Meiiie-350M-v3
- GitHub del proyecto: https://github.com/meiiie/Meiiie-LLM
- Perfil del autor en GitHub: https://github.com/meiiie
- Informe tecnico (referenciado en la model card): TECHNICAL_REPORT.md dentro del repositorio de Hugging Face
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
