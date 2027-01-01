# jonardi/Ion-150M

## Resumen
Ion-150M es un modelo de lenguaje de 151.025.664 parametros desarrollado por jonardi, entrenado integramente desde cero (inicializacion aleatoria, sin transferencia de pesos) y publicado como continuacion a escala de su modelo previo Ion-25M. Utiliza la arquitectura stock Qwen3ForCausalLM, lo que permite ejecutarlo sin modificaciones en transformers, llama.cpp, Ollama, LM Studio y vLLM.

El modelo emplea atencion con GQA, SwiGLU, QK-RMSNorm y RoPE con theta 500.000, con una ventana de contexto nativa de 8.192 tokens y un vocabulario de 49.152 tokens via tokenizer ByteLevel BPE con formato ChatML de SmolLM2. Su relevancia radica en ser un experimento de entrenamiento desde cero con el optimizador Moonlight Muon combinado con AdamW, orientado al estudio de modelos pequenos conversacionales.

Se trata de un checkpoint temprano (v1) con solo 917,5 millones de tokens de preentrenamiento, muy inferior a los 16.100 millones de Ion-25M, pero que supera a este ultimo en ARC-Easy (+8,25 puntos) y HellaSwag (+7,75 puntos). Su entrenamiento posterior de Anneal y SFT se realizo en una GPU Kaggle T4 gratuita en bfloat16 emulado, limitado a unas 85 iteraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA + SwiGLU + QK-RMSNorm) |
| Parametros totales | 151.025.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (rope_theta = 500.000) |
| Tipos de cuantizacion | GGUF Q8_0 disponible; safetensors en FP16/BF16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Datos adicionales de arquitectura: 18 capas, hidden_size 768, intermediate_size 2.048, 12 cabezas Q y 4 cabezas KV (head_dim 64), RMSNorm con eps 1e-6, embeddings de entrada/salida atados.

## Arquitectura y entrenamiento
Ion-150M es un transformer decoder-only de tipo Qwen3 con 18 capas, dimension oculta 768, MLP intermedio de 2.048 con SwiGLU y atencion GQA (12 cabezas Q, 4 cabezas KV, head_dim 64). La normalizacion usa Pre-RMSNorm mas QK-RMSNorm, y el tokenizer es un ByteLevel BPE de 49.152 tokens con plantilla ChatML de SmolLM2. El modelo usa atencion estandar (no hay SSM, linear attention ni decodificacion especulativa documentada).

El preentrenamiento consumio 917.504.000 tokens con loss final de 2,6086, sobre un corpus compuesto por FineWeb-Edu, Cosmopedia-v2, FineMath-4+ y Python. Se combino el optimizador Moonlight Muon (lr 3e-3) en matrices 2D con AdamW (lr 1.5e-3) en embeddings y normas. Tras el preentrenamiento en 1x B200 se aplico una fase breve de Anneal y SFT en una Kaggle T4 (bfloat16 emulado, 1,6k tok/s) limitada a unas 85 iteraciones, con sft_final_loss de 1,62. No se documenta RLHF ni DPO. Existe un checkpoint intermedio del preentrenamiento (ckpt_pretrain_0.92B.pt) para reanudar Anneal, SFT o RL.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla ChatML y tokens `<|im_start|>` / `<|im_end|>` (calibracion del token de parada debil en v1, segun el autor).
- Razonamiento aritmetico basico limitado: GSM8K 3,33%.
- Conocimiento general muy bajo: MMLU 27,50% y HellaSwag 33,50%.
- Generacion de codigo practicamente nula en este checkpoint: MBPP 0,00% atribuido al corte de ~85 pasos de SFT.
- Capacidad conversacional: el autor indica que v1 ya supera a Ion-25M en ARC-Easy y HellaSwag, pero el seguimiento de instrucciones esta subentrenado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso
- Experimentacion academica de preentrenamiento desde cero: el modelo permite reproducir y comparar el efecto del optimizador Muon y AdamW en modelos pequenos, con checkpoints intermedios disponibles para retomar fases de Anneal y SFT.
- Ejecucion local en CPU: con el GGUF Q8_0 (155 MB) alcanza 115,5 tok/s de generacion y 375,3 tok/s de evaluacion de prompt en un i7-8700, util para prototipado de generacion de texto en entornos sin GPU.
- Base para investigacion en ajuste fino (SFT/RL): el repositorio incluye `ckpt_pretrain_0.92B.pt`, orientado a reanudar pipelines de entrenamiento con hardware modesto.
- Evaluacion de infraestructura de inferencia: al usar arquitectura Qwen3 stock, permite probar llama.cpp, Ollama, LM Studio, vLLM y transformers sin parches, sirviendo como banco de pruebas de despliegue.
- Desarrollo de integraciones de chat: la plantilla ChatML y el context de 8.192 tokens permiten validar pipelines de conversacion multi-turno, aunque la calidad de respuesta sera baja por el subentrenamiento de SFT.
- Educacion y docencia: modelo de 151M con licencia Apache 2.0 apto para demostrar el funcionamiento interno de transformers (GQA, RoPE, RMSNorm) en cursos de IA open source.
- Generacion de texto corto en aplicaciones embebidas: el tamano de 155 MB en Q8_0 cabe en dispositivos con recursos muy limitados, con el limite de que el ingles y la calidad son bajos.

## Benchmarks y rendimiento
Evaluacion en la suite ciega de 1.607 preguntas del autor (ARC-Easy 400, HellaSwag 400, MMLU 400, MBPP 257, GSM8K 150):

| Modelo | Parametros | Tokens pretrain | ARC-Easy (400) | HellaSwag (400) | MMLU (400) | MBPP (257) | GSM8K (150) | AVG5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ion-150M v1 | 151M | 0,92B | 45,50% | 33,50% | 27,50% | 0,00% | 3,33% | 21,97% |
| Ion-25M v29b | 25M | 16,1B | 37,25% | 25,75% | 30,25% | 6,23% | 3,33% | 19,63% |

No hay resultados publicados en la informacion disponible frente a modelos externos.

## Requisitos de hardware
- VRAM estimada: dwesas en FP16 requieren aproximadamente 302 MB solo de pesos (más activaciones y KV cache por 8.192 tokens); en GGUF Q8_0 el archivo ocupa 155 MB.
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM; fue preentrenado en 1x B200 y ajustado en Kaggle T4, pero una RTX 4090, RTX 3090 o incluso GPU integrada modernas sobran.
- Cabe en cualquier consumer GPU desde hace varias generaciones, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf jonardi/Ion-150M:ion-150m-v1-q8_0.gguf -c 8192 --temp 0.3 --repeat-penalty 1.12`), Ollama, LM Studio, transformers (`AutoModelForCausalLM` en float16), llama-cpp y vLLM.
- Rendimiento medido en CPU: 115,5 tok/s de generacion y 375,3 tok/s de prompt eval en i7-8700, 6 hilos, `-ngl 0`. No se informa throughput en GPU.

## Comparativa con modelos similares

| Criterio | Ion-150M v1 | Ion-25M v29b | Qwen3 stock (cualquier tamano) |
|---|---|---|---|
| Parametros | 151M | 25M | Segun variante (no disponible la variante exacta) |
| Contexto | 8.192 | No disponible | 8.192 como minimo en Qwen3 (segun autor) |
| Tokens pretrain | 0,92B | 16,1B | No disponible |
| AVG5 | 21,97% | 19,63% | No disponible |
| Licencia | Apache 2.0 | No disponible en la informacion proporcionada | Apache 2.0 (segun arquitectura, no confirmado) |
| Disponibilidad | Hugging Face, GGUF, transformers | Hugging Face | Hugging Face |

Solo se dispone de comparacion directa con Ion-25M del mismo autor; no hay datos frente a otros modelos pequeños de tercera parte.

## Limitaciones y advertencias
- Subentrenamiento severo: 917,5M tokens de preentrenamiento es muy poco para 151M de parametros; los benchmarks lo reflejan (MMLU 27,50%, MBPP 0,00%).
- SFT incompleto: ~85 iteraciones en Kaggle T4 en bfloat16 emulado, con sft_final_loss 1,62; el autor advierte que MBPP y la calibracion del token de parada estan subentrenados.
- Seguimiento de instrucciones debil: puede generar respuestas no formativas o no seguir el rol de asistente en conversaciones.
- Alucinaciones: alta probabilidad de afirmaciones incorrectas dado el bajo entrenamiento; no apto para uso en produccion sin post-entrenamiento adicional.
- Idioma: solo entrenado en ingles; no hay capacidad documentada en castellano ni otros idiomas.
- Sesgos: no hay informacion proporcionada sobre evaluacion de sesgos; al provenir de corpus web (FineWeb-Edu, Cosmopedia-v2) puede reflejar sesgos de dichos datasets, aunque no esta medido.
- Licencia Apache 2.0 permite uso comercial, pero la calidad actual lo desaconseja para produccion sin fine-tuning.
- Riesgo de token de parada: el autor indica que la calibracion del stop token esta pendiente de la version v1b.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jonardi/Ion-150M
- Modelo previo del autor: https://huggingface.co/jonardi/Ion-25M
- Archivo GGUF: https://huggingface.co/jonardi/Ion-150M (ver `ion-150m-v1-q8_0.gguf` en el repositorio)
- Repositorio llama.cpp (mencionado en la model card): https://github.com/ggml-org/llama.cpp
- Documentacion de vLLM (mencionado): https://github.com/vllm-project/vllm
- Documentacion de Ollama (mencionado): https://ollama.com
