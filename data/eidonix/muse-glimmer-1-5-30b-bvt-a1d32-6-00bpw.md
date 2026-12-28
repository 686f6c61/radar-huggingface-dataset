# eidonix/Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw

## Resumen

Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw es una cuantizacion de tipo BVT (Block Vector/Vector Transform) del modelo vision-lenguaje Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario eidonix. Se trata de una cuantizacion pura de post-entrenamiento (Step-0 PTQ), sin fine-tuning ni QAD, calibrada con el conjunto propio EidoCal-PTQ v1.1.0, que comprime los pesos lineales a 6,002048 bits por peso efectivos (18,88 GB) frente a los 8,25 bpw de MXFP8.

El modelo conserva en BF16 exacto los 806 tensores del codificador visual, `embed_tokens` y `lm_head`, y cuantiza las 416 proyecciones de texto (25,16B pesos) mediante la variante A1-D32 con anillo de una sola via de 64 pesos, plano dual 3.0+3.0 y LUTs firmadas de 4+4 KiB. Segun la model card, este esquema supera en calidad al baseline MXFP8 W8A8 (KLD de 0,007234 frente a 0,008233 en el conjunto sellado `eval_confirm_1152`) con un tamano de pesos un 27,2% menor y una velocidad de decodificacion 1,47x mayor en GB10.

Su relevancia radica en que una cuantizacion de 6 bpw sin reentrenamiento consigue mejores metricas de divergencia que un formato FP8 nativo, lo que interesa para desplegar modelos multimodales de 30B en GPU de gama alta con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; vision-language; 52 capas lineales citadas en la model card) |
| Parametros totales | 23.488.920.576 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BVT A1-D32 a 6,00 bpw (PAIR4K-L14, D=32, plano dual 3.0+3.0, LUTs de 4+4 KiB); codificador visual, `embed_tokens` y `lm_head` en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 28,1 GB; 18,88 GB de pesos lineales cuantizados) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo vision-lenguaje de meta-models con 52 capas lineales y un codificador visual de 806 tensores, cuyos detalles internos (tipo de atencion, componicion del dataset, tokens de entrenamiento, uso de RLHF/DPO) no se recogen en la informacion disponible.

La cuantizacion BVT A1-D32 se aplica sobre las 416 proyecciones de texto: cada bloque usa un anillo de una sola via con D=32 (64 pesos), plano dual 3.0+3.0, desplazamiento UE8M0 con delta 3, LUTs de 4+4 KiB (firmadas y de residuo) y plegado de ganancia `beta_e` con un escalar. La calibracion se realizo con EidoCal-PTQ v1.1.0 (conjunto `mix_E`, 910/910 secuencias, sin BOS en posicion 0 ni en mitad de secuencia) usando el dataset `eidonix/eidocal-ptq-traces-muse-glimmer-1.5-30b`. No hubo QAD ni fine-tuning, y se verifico una diferencia maxima absoluta de 0,0 en ida y vuelta CUDA/CPU en las capas L00, L25 y L51.

## Capacidades

- Generacion de texto y capacidades vision-lenguaje heredadas del modelo base Muse-Glimmer-1.5-30B.
- Procesamiento multimodal: el codificador visual se mantiene en BF16 exacto, por lo que la capacidad de vision se conserva sin degradacion por cuantizacion.
- Generacion de codigo, razonamiento y matematicas: no disponible como detalle explicito, pero heredado del modelo base sin cuantificar en `embed_tokens` y `lm_head`.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados en el Hub).
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Despliegue multimodal en GPU Blackwell: al ocupar 18,88 GB de pesos lineales, el modelo cabe en una GPU de 24 GB con margen para activaciones y KV cache, con una decodificacion de 84,59 ms en GB10 (81,8% del ancho de banda de 273 GB/s).
- Sustitucion de baselines FP8: el mantiene 97,47% de agreement T1 frente al profesor BF16, por lo que puede reemplazar un despliegue MXFP8 W8A8 reduciendo un 27,2% la memoria de pesos sin perder calidad medible.
- Inferencia de vision de baja latencia: el codificador visual en BF16 exacto permite usar el modelo en tareas de descripcion de imagenes o VQA sin cuantizar la parte visual.
- Evaluacion de cuantizaciones: el repo incluye `SHA256SUMS.txt` y metricas KLD con IC bootstrap del 95%, lo que lo hace util como referencia reproducible para comparar esquemas de cuantizacion.
- Investigacion en PTQ: al ser una cuantizacion Step-0 sin QAD, permite estudiar el impacto de diferentes calibraciones en un modelo 30B con datos de calibracion publicados.
- Prototipado de asistentes multimodales en entornos con un solo GPU de gama profesional: vLLM o llama.cpp pueden servir el modelo si el formato safetensors cuantizado es compatible con el runtime (no disponible como confirmacion).
- Ajuste fino posterior con LoRA: al preservar `embed_tokens` y `lm_head` en BF16 y el encoder visual intacto, es viable adaptar el modelo a dominios concretos sin recuantizar esas capas.

## Benchmarks y rendimiento

| Modelo (Muse-Glimmer-1.5-30B) | bpw efectivo | Tamano lineal 52L | Decode GB10 | OOD-15 KLD (T1) | eval_dev_384 KLD (T1) | eval_confirm_1152 KLD (T1 / TV95) |
|---|---:|---:|---:|---:|---:|---:|
| Meta QAD NVFP4 | 4,500 | 14,15 GB | 75,87 ms (68,3%) | 0,065270 (91,96%) | 0,040756 (94,00%) | 0,041548 (93,84%) |
| HW MXFP8 W8A8 | 8,250 | 25,95 GB | 124,54 ms (76,3%) | 0,011474 (96,57%) | 0,007842 (97,31%) | 0,008233 (97,33%) |
| BVT R600_DUAL2 6,00 bpw | 6,002 | 18,88 GB | 84,59 ms (81,8%) | 0,013463 (96,34%) | 0,008545 (97,22%) | 0,008848 (97,23% / 0,1142) |
| BVT A1-D32 6,00 bpw (este repo) | 6,002 | 18,88 GB | 84,59 ms (1,47x FP8) | 0,010624 (-7,4% vs FP8) | 0,006793 (-13,4% vs FP8, 97,40% T1) | 0,007234 (-12,1% vs FP8, 97,47% T1 / 0,1027) |

- IC bootstrap pareado del 95% en `eval_confirm_1152` (72.916 posiciones): [0,006911; 0,007600], inferior al MXFP8 W8A8 (0,008233) y 5,74x menor KLD que Meta QAD NVFP4 (0,041548).
- Prueba diagnostica A16 (activaciones BF16) en OOD-15: 0,004927 (97,70% T1, TV95 = 0,0678), un 57,1% por debajo de MXFP8 W8A8.
- Integridad: diferencia maxima absoluta de 0,0 en ida y vuelta CUDA y CPU en L00, L25 y L51; hashes en `SHA256SUMS.txt`.

## Requisitos de hardware

- VRAM estimada: 18,88 GB de pesos lineales cuantizados mas el codificador visual, `embed_tokens` y `lm_head` en BF16, lo que situa el requisito total por encima de los 19 GB antes de activaciones y KV cache; el repo completo pesa 28,1 GB.
- GPU recomendadas: la model card reporta pruebas en GB10 (Blackwell) con 273 GB/s de ancho de banda; no se especifican otras GPU validas.
- Cabe en GPU de consumo de 24 GB (por ejemplo RTX 4090) solo si el margen restante cubre activaciones y KV cache; no disponible como validacion oficial.
- Opciones de despliegue: no disponibles de forma explicita; el repo usa safetensors y la cuantizacion BVT es propietaria, por lo que no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decodificacion de 84,59 ms en GB10 (81,8% de los 273 GB/s), equivalente a 1,47x la velocidad del baseline MXFP8 W8A8.

## Comparativa con modelos similares

| Modelo | bpw efectivo | Tamano lineal | KLD eval_confirm_1152 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| BVT A1-D32 6,00 bpw (este repo) | 6,002 | 18,88 GB | 0,007234 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| BVT R600_DUAL2 6,00 bpw | 6,002 | 18,88 GB | 0,008848 | no disponible | mismo autor, no confirmado |
| HW MXFP8 W8A8 | 8,250 | 25,95 GB | 0,008233 | no disponible | no disponible |
| Meta QAD NVFP4 | 4,500 | 14,15 GB | 0,041548 | no disponible | no disponible |

Frente a R600_DUAL2 del mismo autor, el esquema A1-D32 reduce el KLD un 18,2% con el mismo tamano de pesos. Frente a MXFP8 W8A8 reduce el tamano un 27,2% y el KLD un 12,1%. Frente a NVFP4 es un 34% mas grande pero con 5,74x menor KLD.

## Limitaciones y advertencias

- No se declaran idiomas soportados ni contexto; no se puede confirmar el alcance multilingue ni la ventana maxima.
- La cuantizacion BVT A1-D32 es un esquema propietario del autor; no hay confirmacion de soporte en runtimes estandar, lo que puede impedir el despliegue en vLLM, llama.cpp u Ollama sin trabajo adicional.
- Licencia Apache-2.0 heredada, con `USAGE_POLICY.md` adicional en el repo; revisar antes de uso comercial.
- El repo registra 0 descargas y 0 likes, por lo que la validacion externa es practicamente inexistente mas alla de las metricas del autor.
- Las metricas son KLD contra el profesor BF16 en conjuntos de evaluacion del autor; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- La cuantizacion PTQ sin QAD puede degradar tareas no cubiertas por los conjuntos de calibracion, especialmente en lenguajes o dominios no representados en `mix_E`.
- No hay informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion; deben asumirse las limitaciones del modelo original Muse-Glimmer-1.5-30B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de calibracion: https://huggingface.co/datasets/eidonix/eidocal-ptq-traces-muse-glimmer-1.5-30b
- Otros enlaces (papers, blogs, repos, demos): no disponibles
