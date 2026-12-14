# Driw0x/minimind-rocm-pytorch

## Resumen

MiniMind ROCm — PyTorch checkpoints (Dense and MoE) es un conjunto de pesos de entrenamiento del proyecto MiniMind, un modelo de lenguaje de pequeno tamano orientado a experimentacion y docencia. Lo publica el usuario Driw0x en Hugging Face y recoge los checkpoints nativos en formato `.pth` entrenados y evaluados sobre Windows con AMD ROCm, usando una tarjeta grafica AMD Radeon RX 7800 XT. El repositorio incluye variantes densas (Dense) y de mezcla de expertos (MoE), asi como adaptadores LoRA, DPO y destilacion.

El modelo resuelve el problema de disponer de una referencia reproducible y ligera para estudiar el ciclo completo de entrenamiento (pretrain, SFT, LoRA, DPO y destilacion) en hardware AMD, un ecosistema menos cubierto que el de NVIDIA/CUDA. Con 63,91 M de parametros en la variante densa y 198,42 M totales en la MoE (63,94 M activos, top-1 de 4 expertos), hidden size de 768, 8 capas y vocabulario de 6.400 tokens, esta pensado para entornos con recursos limitados.

Es relevante ahora por dos motivos: primero, porque documenta de forma transparente las perdidas de referencia y las metricas de repeticion de cada etapa, lo que permite comparar Dense frente a MoE con el mismo protocolo; segundo, porque su adaptacion a ROCm ofrece un caso practico para quien quiera reproducir el pipeline MiniMind fuera de CUDA. No es un checkpoint autocontenido de Transformers: requiere el codigo y el tokenizer del proyecto MiniMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variantes Dense y MoE) |
| Parametros totales | 63,91 M (Dense) / 198,42 M (MoE) |
| Parametros activos | 63,91 M (Dense) / 63,94 M (MoE, top-1 de 4 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (state_dict nativo de MiniMind, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con hidden size de 768, 8 capas y vocabulario de 6.400 tokens. La variante MoE anade capas feed-forward con 4 expertos enrutados y seleccion top-1 por token, con un objetivo auxiliar de balanceo del router durante el entrenamiento. El autor advierte que el recuento de parametros activos no es una medida de FLOPs ni prueba de un coste de inferencia identico al denso.

El entrenamiento se estructura en etapas: Pretrain sobre `pretrain_t2t.jsonl` (y su version mini), Full SFT sobre `sft_t2t.jsonl`, LoRA sobre datos medicos (`lora_medical.jsonl`), DPO sobre `dpo.jsonl` y destilacion desde el profesor MoE hacia un estudiante denso. Los datasets provienen de `jingyaogong/minimind_dataset`. La evaluacion se realizo el 27 de octubre y el 24 de noviembre de 2026 con `scripts/diagnose_validation.py`, usando 256 registros aleatorios de los conjuntos de entrenamiento con `seed=42` y decodificacion greedy determinista.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento basico y respuesta a instrucciones tras la etapa de SFT.
- Ajuste por preferencias mediante DPO (checkpoint `dpo_768.pth`).
- Adaptacion a dominio especifico mediante LoRA (ejemplo medico en `lora_medical_768.pth`).
- Destilacion de conocimiento de un profesor MoE a un estudiante denso (`full_dist_768.pth`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Docencia e investigacion sobre entrenamiento de LLM: el repositorio permite reproducir el ciclo pretrain, SFT, LoRA, DPO y destilacion con checkpoints intermedios y metricas documentadas, lo que facilita comparar etapas con el mismo protocolo.
- Estudio de arquitecturas MoE a pequena escala: la variante MoE con 4 expertos y top-1 permite analizar el efecto del enrutamiento y del objetivo de balanceo sin necesidad de grandes clusters.
- Validacion de pipelines en hardware AMD: la adaptacion a ROCm y la RX 7800 XT sirven como referencia para quien quiera entrenar o inferir MiniMind fuera de CUDA.
- Experimentos de destilacion: el par profesor MoE / estudiante denso (`full_dist_768.pth`) permite medir la transferencia de conocimiento con perdidas SFT comparables (1,3698 frente a 1,3771 del denso SFT).
- Ajuste fino con LoRA en dominios concretos: el adaptador medico demuestra el flujo de especializacion sobre un modelo base pequeno, replicable en otros dominios.
- Pruebas de alineacion con DPO: el checkpoint `dpo_768.pth` permite estudiar el efecto de las preferencias sobre la repeticion y las perdidas de referencia en un modelo de 63,91 M de parametros.
- Prototipado de generacion de texto en chino e ingles con recursos minimos: al caber en una GPU de consumo, sirve para validar prompts y flujos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos disponibles son perdidas de referencia y perplejidad (PPL = exp(loss)) sobre 256 registros de los conjuntos de entrenamiento, no resultados de benchmarks estandar como MMLU o HumanEval.

| Checkpoint | Pretrain loss | Pretrain PPL | SFT loss | SFT PPL | Repeticion externa |
|---|---:|---:|---:|---:|---:|
| Dense Mini Pretrain | 1,8275 | 6,22 | 2,5207 | 12,44 | 0,795 |
| Dense Mini Full SFT | 1,9992 | 7,38 | 1,5663 | 4,79 | 0,361 |
| Dense Full Pretrain | 1,6372 | 5,14 | 2,8685 | 17,61 | no disponible |
| Dense Full SFT | 1,8730 | 6,51 | 1,3771 | 3,96 | 0,244 |
| MoE Full Pretrain | 1,5468 | 4,70 | 2,1544 | 8,62 | 0,842 |
| MoE Full SFT | 1,7544 | 5,78 | 1,2994 | 3,67 | 0,262 |
| Dense Full SFT + LoRA (merged) | 1,9250 | 6,86 | 1,4830 | 4,41 | 0,451 |
| Dense DPO | 1,8730 | 6,51 | 1,3772 | 3,96 | 0,237 |
| Dense distilled student | 1,9377 | 6,94 | 1,3698 | 3,93 | 0,218 |

La repeticion externa es la media del ratio de 3-gramas de caracteres repetidos sobre ocho prompts con decodificacion greedy y `max_new_tokens=256`; un valor menor indica menos repeticion, no mayor correccion factual. Las perdidas se calculan sobre muestras de los propios conjuntos de entrenamiento, por lo que no son resultados de generalizacion en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 63,91 M de parametros (Dense) y pesos en FP32 el modelo ocupa del orden de 0,25 GB, y la variante MoE de 198,42 M ronda 0,8 GB, por lo que cabe en cualquier GPU de consumo moderna.
- GPU recomendadas: AMD Radeon RX 7800 XT (usada por el autor con ROCm); por tamano, cualquier GPU con al menos 2 GB de VRAM deberia bastar.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama baja y media.
- Opciones de despliegue: no disponible; al ser pesos `.pth` nativos de MiniMind, se requiere el codigo y el tokenizer del proyecto, y no se garantiza su carga con `AutoModelForCausalLM.from_pretrained()` ni con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind ROCm Dense (este repo) | 63,91 M | no disponible | Apache 2.0 | `.pth` nativo | Hugging Face, 0 descargas |
| MiniMind ROCm MoE (este repo) | 198,42 M (63,94 M activos) | no disponible | Apache 2.0 | `.pth` nativo | Hugging Face, 0 descargas |
| MiniMind original (jingyaogong/minimind) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | GitHub y Hugging Face |
| Alternativas de tamano similar (p. ej. modelos TinyLlama o Qwen pequenos) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las perdidas reportadas se calculan sobre muestras de los conjuntos de entrenamiento, no sobre un conjunto held-out, por lo que no miden generalizacion.
- La metrica de repeticion externa mide 3-gramas repetidos con decodificacion greedy; un valor bajo no implica mayor correccion factual.
- El checkpoint MoE Full Pretrain muestra una repeticion externa alta (0,842), lo que sugiere problemas de degeneracion en esa etapa.
- El adaptador LoRA fusionado empeora las perdidas de referencia y la repeticion respecto al Dense Full SFT (1,4830 de SFT loss y 0,451 de repeticion frente a 1,3771 y 0,244).
- Los pesos son `state_dict` nativos de MiniMind; no son checkpoints autocontenidos de Transformers y requieren el codigo y el tokenizer del proyecto.
- El autor advierte que la presencia de los archivos MoE en la tabla no confirma que esten subidos al Hub; la disponibilidad de LoRA, DPO y destilacion debe verificarse por separado.
- Idiomas limitados a chino e ingles; no se documenta soporte multilingue adicional.
- Longitud de contexto no disponible, lo que impide garantizar conversaciones de contexto largo.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, aunque es esperable en un modelo de este tamano entrenado con datasets acotados.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de pesos derivados de MiniMind conviene revisar las condiciones del proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/Driw0x/minimind-rocm-pytorch
- Codigo y adaptacion ROCm: https://github.com/Driw0x/minimind
- Proyecto MiniMind original: https://github.com/jingyaogong/minimind
- Dataset upstream: https://huggingface.co/datasets/jingyaogong/minimind_dataset
- Script de diagnostico: https://github.com/Driw0x/minimind/blob/master/scripts/diagnose_validation.py
