# gatilin/Qwen3-1.7B-URRA-Hybrid-GLA-AWQ-int4-mixed

## Resumen

Qwen3-1.7B-URRA-Hybrid-GLA-AWQ-int4-mixed es una variante experimental del modelo Qwen3-1.7B de Alibaba, publicada por el usuario gatilin. No se trata de un modelo entrenado desde cero, sino de una transcodificacion (transcoding) que reemplaza el 50% de las capas de atencion completa del transformer original por capas de Gated Linear Attention (GLA) de coste O(1) en el cache KV, combinada con una cuantizacion AWQ int4 mixta sensible a la sensibilidad de cada capa, desarrollada dentro del proyecto URRA.

El objetivo declarado es reducir el coste de memoria e inferencia: el peso del modelo baja de 3.281,8 MB en BF16 a 1.398,3 MB (un 58,8% menos), y el cache KV se reduce aproximadamente un 50% al sustituir 14 de las 28 capas de atencion completa por capas GLA. El autor reporta una aceleracion de decodificacion de 2,28x en BF16 con lotes de 4 y secuencias de 4.096 tokens.

Es relevante ahora porque explora una via practica para desplegar modelos de ~1.700 millones de parametros con contexto largo en hardware modesto, combinando tecnicas de arquitectura hibrida (atencion + SSM/linear attention), cuantizacion de 4 bits y recuperacion de escala sin sobrecoste. El modelo tiene 1.144.124.416 parametros reales segun safetensors y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 14 capas de atencion completa + 14 capas de Gated Linear Attention (GLA), derivado de Qwen3-1.7B |
| Parametros totales | 1.144.124.416 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-1.7B soporta contexto largo, pero la model card no especifica el valor de esta variante) |
| Tipos de cuantizacion | AWQ int4 mixta (zero-centered symmetric `int4_mixed`) con recuperacion de escala multiplicativa sin sobrecoste |
| Idiomas soportados | no disponible (la model card no los lista; hereda los del Qwen3-1.7B base, no confirmados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB), requiere `trust_remote_code=True` y codigo personalizado (`urra_hybrid`) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-1.7B, un transformer decoder-only, y aplica un transcoding que sustituye el 50% de las capas de atencion completa por capas de Gated Linear Attention (GLA). El resultado es un modelo hibrido con 14 capas de atencion completa y 14 capas GLA, lo que reduce el cache KV a la mitad y aporta un coste O(1) por capa GLA en la decodificacion. No hay informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset; el proceso descrito es de transcodificacion y cuantizacion, no de entrenamiento desde cero.

La cuantizacion es AWQ int4 mixta, sensible a la sensibilidad de cada capa, con recuperacion de escala multiplicativa sin sobrecoste (zero-overhead multiplicative scale recovery). El autor reporta una verificacion de 8 puntos de despliegue superada (`sha256_ok`, causalidad = 0,0, `inc_cos` = 0,999990), lo que indica que el autor comprobo la coherencia del transcoding. No hay datos sobre RLHF, DPO ni otras fases de alineamiento especificas de esta variante.

## Capacidades

- Generacion de texto autoregresiva con `transformers` y `trust_remote_code=True`.
- Razonamiento y generacion de codigo heredados del Qwen3-1.7B base (no verificados de forma independiente en esta variante).
- Soporte de cache KV reducido: 14 capas de atencion completa mas 14 capas GLA, con aproximadamente la mitad de memoria de cache frente al modelo nativo.
- Capacidad de contexto largo en principio, aunque el valor exacto de ventana no esta documentado en la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en esta variante.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Despliegue en hardware de gama media: al ocupar 1.398,3 MB en int4, el modelo cabe en GPUs consumer con 4-8 GB de VRAM y permite servir generacion de texto con un footprint reducido.
- Inferencia con contexto largo en memoria limitada: la reduccion del 50% del cache KV (956,4 MB para B=4, T=4096) lo hace adecuado para tareas de resumen o QA sobre documentos extensos en equipos con poca memoria.
- Prototipado de arquitecturas hibridas: sirve como referencia para investigadores que quieran evaluar el impacto de sustituir capas de atencion por GLA en un modelo ya entrenado.
- Generacion de codigo asistida en local: el modelo base Qwen3-1.7B tiene capacidad de codigo; esta variante permite ejecutarlo en portatiles o estaciones de trabajo sin GPU dedicada de gran tamano.
- Chat conversacional de baja latencia: la aceleracion de decodificacion reportada (2,28x en BF16 con B=4, T=4096) lo hace util para asistentes conversacionales con requisitos de latencia ajustados.
- Evaluacion de tecnicas de cuantizacion: el pipeline AWQ int4 mixta con recuperacion de escala puede usarse como caso de estudio para medir el impacto de la cuantizacion en la perplexity (WT103 PPL 32,54 frente a 29,32 del hibrido en BF16).
- Pruebas de recuperacion de informacion (passkey): el modelo supera el test passkey en T=256/512/1024 (12/12, 100%), lo que lo hace util para validar el comportamiento de contexto largo en arquitecturas hibridas.

## Benchmarks y rendimiento

| Metrica | Qwen3-1.7B nativo (BF16) | URRA 50% Hybrid + AWQ int4_mixed + Scale Recovery |
|---|---:|---:|
| Tamano de pesos | 3.281,8 MB | 1.398,3 MB (-58,8% vs BF16, -79,4% vs FP32) |
| Capas de cache KV | 28 de atencion completa | 14 de atencion completa + 14 GLA (-50% KV cache) |
| Cache B=4 x T=4096 | 1.799,9 MB | 956,4 MB (-46,9%, 2,28x de aceleracion en decodificacion en BF16) |
| WT103 PPL (16x128) | no disponible | 32,54 (vs 34,03 PTQ, 29,32 BF16 hibrido) |
| Passkey (T=256/512/1024) | 100% | 12/12 (100%) |
| Gate de despliegue de 8 puntos | no disponible | PASS (sha256_ok, causality=0.0, inc_cos=0.999990) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para los pesos en int4, mas el cache KV (956,4 MB para B=4, T=4096).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor verifico en Apple MPS. Para mayor throughput, A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), siempre que se ajuste el tamano de lote y la longitud de contexto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado `urra_hybrid`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la cuantizacion AWQ int4 mixta y el codigo personalizado probablemente limitan su uso en esos motores sin adaptaciones.
- Latencia y throughput: el autor reporta 2,28x de aceleracion en decodificacion en BF16 con B=4 y T=4096; no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-URRA-Hybrid-GLA-AWQ-int4-mixed | 1.144.124.416 | no disponible | AWQ int4 mixta | apache-2.0 | Hugging Face (34 descargas) |
| Qwen3-1.7B (base) | 1.700 millones (nominal) | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B | 1.500 millones | 32.768 tokens | BF16, GGUF, AWQ | apache-2.0 | Hugging Face |

La comparacion con Qwen3-1.7B base es la mas directa: esta variante reduce el peso un 58,8% y el cache KV un 50% a costa de una perplexity ligeramente superior (32,54 frente a 29,32 en el hibrido BF16). No hay datos de benchmarks estandar para comparar con Qwen2.5-1.5B ni con otras alternativas de tamano similar.

## Limitaciones y advertencias

- Modelo experimental con 34 descargas y 0 likes: no hay validacion independiente de su calidad ni de su robustez en produccion.
- Requiere `trust_remote_code=True` y codigo personalizado (`urra_hybrid`), lo que implica ejecutar codigo del autor y limita la portabilidad a otros motores de inferencia.
- La perplexity en WT103 (32,54) es superior a la del hibrido en BF16 (29,32) y a la del PTQ (34,03), lo que indica cierta perdida de calidad por la cuantizacion.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos de esta variante.
- No hay informacion sobre el contexto maximo efectivo tras el transcoding; el test passkey solo cubre hasta T=1024.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-1.7B puede tener terminos adicionales; conviene revisar la licencia del modelo original antes de uso comercial.
- El autor verifica en Apple MPS; el comportamiento en CUDA y en otros backends no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Qwen3-1.7B-URRA-Hybrid-GLA-AWQ-int4-mixed
- Repositorio URRA: https://github.com/isLinXu/urra
