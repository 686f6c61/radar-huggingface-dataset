# Hooshaai/svd-linear-attention-roberta-sst2-svd-linear

## Resumen

`Hooshaai/svd-linear-attention-roberta-sst2-svd-linear` es un checkpoint comprimido de clasificacion de texto derivado de `FacebookAI/roberta-base` y ajustado sobre el dataset SST-2 (analisis de sentimiento binario en ingles). El autor aplica una tecnica de compresion basada en descomposicion en valores singulares (SVD) con un modulo denominado `svd_linear`, con rango 16, y un posterior reentrenamiento de la cabeza de clasificacion.

El modelo reduce los parametros de 124.647.170 a 105.892.754 (una tasa de compresion de 1,1771x, equivalente a un 15,05 % menos de parametros) y declara una reduccion de FLOPs del 95,83 %. El checkpoint obtiene un 72,94 % de accuracy y un F1 de 0,7424 en SST-2, con un consumo maximo de VRAM de 307,36 MB y un throughput de 13.298,74 tokens por segundo en la configuracion de evaluacion del autor.

Su relevancia es metodologica mas que de rendimiento: sirve como ejemplo reproducible de compresion por SVD sobre un transformer encoder pequeno, con licencia MIT y compatibilidad con el pipeline `text-classification` de `transformers`. El repositorio tiene un tamano practicamente nulo (0,0 GB reportados) y 7 descargas, lo que indica un artefacto de investigacion o validacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) con modulo de compresion `svd_linear` (SVD de rango 16) |
| Parametros totales | 105.892.754 (comprimido); 124.647.170 en el modelo original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; `seq_len` de evaluacion: 128 |
| Tipos de cuantizacion | no disponible (precision de evaluacion: fp16) |
| Idiomas soportados | no disponible (entrenado sobre SST-2, en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria `transformers`, sin mencion explicita de safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de 12 capas y 124,6 M de parametros, y le aplica una factorizacion SVD con rango 16 sobre las capas lineales seleccionadas (`svd_linear`). Segun el perfil de compresion declarado, no hay capas factorizadas (`Factorized Layers: 0`) ni capas de respaldo (`Fallback Layers: 0`), y el error medio de reconstruccion se reporta como `None`. La configuracion de busqueda de rango (`rank: 16`, `asvd_dynamic_rank: true`, `asvd_energy_threshold: 0.95`) sugiere un esquema de rango adaptativo basado en energia espectral, aunque el checkpoint publicado corresponde al barrido de rango fijo 16.

El ajuste se realiza solo en la cabeza de clasificacion (`finetune_mode: "head"`, 200 pasos), con LoRA configurado (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) sobre los modulos `q_proj,k_proj,v_proj,o_proj,gate_proj,up_proj,down_proj`, optimizador AdamW, learning rate 2e-4, weight decay 0,01, batch size 8, `seq_len` 128 y semilla 42. No se aplica destilacion KL (`kl_distill: false`) ni `gradient_checkpointing`. La evaluacion se ejecuta en fp16 con un limite de 35 % de VRAM (`max_vram_fraction: 0.35`).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre el dataset SST-2.
- Generacion de logits y probabilidades por clase mediante el pipeline `text-classification` de `transformers`.
- Inferencia de baja huella de memoria: 307,36 MB de VRAM en pico segun la evaluacion del autor.
- Alto throughput declarado: 13.298,74 tokens por segundo en la configuracion de benchmark.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y `endpoints_compatible`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento.
- No se declara soporte multilingue; el entrenamiento se limita a SST-2 en ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios: el modelo clasifica frases cortas en ingles (hasta 128 tokens en la configuracion de evaluacion) con un coste de memoria inferior a 310 MB, adecuado para procesar lotes grandes en CPU o GPU de gama baja.
- Filtrado de feedback en tiempo real: por su throughput declarado de 13.298 tokens/s, puede integrarse en pipelines de ingesta para etiquetar comentarios antes de almacenarlos o enrutarlos.
- Clasificacion de tickets de soporte en dos categorias (queja frente a satisfaccion): util como primera capa de triaje en sistemas de atencion al cliente, siempre que el dominio se parezca al de SST-2.
- Modulo de investigacion para estudiar compresion SVD: el checkpoint documenta parametros, tasa de compresion y configuracion de busqueda de rango, lo que permite reproducir experimentos de compresion sobre encoders pequenos.
- Benchmark de eficiencia en despliegues edge: con 105,9 M de parametros y fp16, cabe en GPUs de consumo y en entornos con memoria restringida para medir latencia y throughput frente al modelo base.
- Deteccion de polaridad en encuestas abiertas: clasificacion rapida de respuestas cortas en ingles para agregar metricas de satisfaccion sin recurrir a modelos generativos.
- Base para destilacion o ajuste posterior: al mantener la interfaz de RoBERTa y la licencia MIT, puede servir como punto de partida para tareas de clasificacion mas especificas con reentrenamiento de la cabeza.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre SST-2 (validacion, fecha 2026-09-27, estado `PASS`):

| Metrica | Valor |
|---|---|
| Accuracy | 72,94 % |
| F1 | 0,7424 |
| Precision | 0,7302 |
| Recall | 0,7287 |
| Validation Loss | 0,5371 |
| Parametros originales | 124.647.170 |
| Parametros comprimidos | 105.892.754 |
| Tasa de compresion | 1,1771x |
| Reduccion de parametros | 15,05 % |
| Reduccion de FLOPs | 95,83 % |
| VRAM pico | 307,36 MB |
| Throughput | 13.298,74 tokens/s |

No se han publicado resultados de benchmarks comparativos con el modelo base ni con otras alternativas en la informacion disponible. El 72,94 % de accuracy en SST-2 es notablemente inferior al rango habitual de `roberta-base` ajustado en SST-2, lo que sugiere que la compresion y el ajuste limitado a la cabeza degradan la calidad.

## Requisitos de hardware

- VRAM estimada en inferencia: 307,36 MB en pico segun la evaluacion del autor en fp16; en cuantizacion de 8 bits o 4 bits cabria por debajo de 200 MB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 4090, RTX 3090, A100, H100 y GPUs de portatil como RTX 3050.
- Cabe en GPU de consumo y en CPU: con 105,9 M de parametros en fp16 (unos 212 MB de pesos), es viable en CPU para lotes pequenos y en GPUs integradas.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13.298,74 tokens/s declarados en la configuracion de benchmark del autor (batch 8, `seq_len` 128, fp16, `max_vram_fraction` 0,35); no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-roberta-sst2-svd-linear | 105,9 M (comprimido) | no disponible (eval. 128) | 72,94 % | MIT | Hugging Face, 7 descargas |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | no disponible en la informacion | MIT | Hugging Face, ampliamente usado |
| RoBERTa ajustado en SST-2 (referencia habitual) | 124,6 M | 512 tokens | no disponible en la informacion | MIT | Multiples checkpoints en Hugging Face |
| DistilRoBERTa-base | 82,0 M | 512 tokens | no disponible en la informacion | MIT | Hugging Face |

La comparativa se limita a parametros y licencia porque no se han proporcionado resultados de benchmarks de los modelos alternativos en la informacion disponible. Frente a `roberta-base`, este checkpoint reduce un 15,05 % de parametros pero tambien reduce la accuracy, por lo que la relacion coste-calidad debe evaluarse con datos propios.

## Limitaciones y advertencias

- Accuracy de 72,94 % en SST-2: inferior a lo esperable en RoBERTa ajustado, lo que indica perdida de calidad por la compresion SVD y el ajuste limitado a la cabeza.
- Dominio muy restringido: solo se ha evaluado en clasificacion binaria de sentimiento en ingles; no hay evidencia de generalizacion a otras tareas o idiomas.
- Longitud de contexto no documentada: la evaluacion usa `seq_len` 128, y no se especifica si el modelo conserva los 512 tokens de RoBERTa tras la factorizacion.
- Riesgo de alucinacion no aplicable como tal (es un clasificador), pero si de etiquetas erroneas en textos fuera de distribucion o con negaciones y sarcasmo.
- Sesgos: no se documentan analisis de sesgo; al heredar de RoBERTa-base y SST-2, es probable que arrastre sesgos del corpus de resenas de cine.
- Error de reconstruccion SVD no reportado (`Avg Reconstruction Error: None`), lo que dificulta auditar la fidelidad de la compresion.
- Repositorio con 0,0 GB y 7 descargas: posible artefacto incompleto o de validacion; conviene verificar que los pesos son descargables antes de integrarlo.
- Licencia MIT permite uso comercial, pero no hay garantias ni soporte del autor.
- La configuracion de benchmark incluye decenas de hiperparametros de metodos de compresion no aplicados; solo la combinacion `svd_linear` con rango 16 corresponde al checkpoint publicado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-sst2-svd-linear
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2: https://huggingface.co/datasets/glue (configuracion sst2)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
