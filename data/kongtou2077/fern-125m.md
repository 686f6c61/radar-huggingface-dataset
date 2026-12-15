# kongtou2077/FERN-125M

## Resumen

FERN-125M es un checkpoint de inferencia en BF16 de la familia FERN (Eliminating Implicit Clocks in Looped Language Models), desarrollado por Jiajun Xu en el College of Robotics de la Beijing Union University y publicado bajo el usuario kongtou2077. Se trata de un modelo de lenguaje de arquitectura transformer con bucle recurrente (looped transformer / recurrent LM), disenado para investigar como eliminar la dependencia de relojes implicitos en modelos recurrentes de profundidad variable. El modelo base tiene 124,0 millones de parametros y se entreno con un presupuesto de 2,0 mil millones de tokens.

El repositorio incluye varios checkpoints comparativos de la misma escala (baselines Ouro-125M, Huginn-125M y Dense-125M iso-FLOP) y un checkpoint adicional de 50,3 millones de parametros. La relevancia de FERN radica en su propiedad de "zero drift" hasta T=2^15 iteraciones (196.608 capas efectivas) con solo 21,5 MB de KV cache y una NLL de 3,685 a 32k, lo que lo convierte en un objeto de estudio para modelos de razonamiento iterativo con memoria acotada.

Es un modelo de investigacion, sin pipeline declarado en Hugging Face, con licencia MIT y sin datos de idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer / recurrent LM (FERNv5DualBankLM) |
| Parametros totales | 124,0 M (checkpoint principal FERN Bare); 50,3 M en variante 50M |
| Parametros activos | no disponible (no es MoE; router_mode="dense_all") |
| Longitud de contexto | no disponible explicitamente; se reporta NLL a 32k y KV de 21,5 MB |
| Tipos de cuantizacion | BF16 (checkpoints oficiales); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, state_dict en BF16) |

## Arquitectura y entrenamiento

FERN es un transformer con bucle recurrente compuesto por un preludio de 2 capas, un nucleo de 6 capas repetido y una coda de 2 capas (n_prelude=2, n_core_layers=6, n_coda=2). El modelo principal usa d_model=768, 12 cabezas de atencion, 4 cabezas KV (GQA), d_ff=3072, core_d_ff=2944, kernel de convolucion conv_k=4, vocabulario de 50.304 tokens y codificacion posicional hibrida con RoPE amortiguado (hybrid_damped_rope). El modo de KV es "dual_bank_live" con w_draft=256 y flex dual bank activado. El checkpoint principal se entreno con 2,0 mil millones de tokens; el baseline Dense iso-FLOP se entreno con 2,5 mil millones.

La innovacion central es la eliminacion de relojes implicitos que en modelos recurrentes provocan deriva al incrementar el numero de iteraciones del bucle. Segun la model card, FERN Bare mantiene cero deriva hasta T=2^15 (196.608 capas efectivas) con una KV cache de 21,5 MB y NLL de 3,685 a 32k. El repositorio tambien incluye una ablacion con regularizador ResReg documentada como resultado negativo. El checkpoint de 50M se reentreno sobre tareas de Stage-1 y tareas de grupo (D4 L=12: 89,8%; D4 L=16: T1 11,7% a T16 51,6%).

## Capacidades

- Modelado de lenguaje autoregresivo en ingles (segun los datos de entrenamiento disponibles; no se declaran idiomas).
- Razonamiento iterativo mediante bucle recurrente con profundidad efectiva variable.
- Capacidad de mantener coherencia a profundidades muy altas (hasta T=2^15) sin deriva, segun el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning fuera del propio bucle recurrente.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre modelos recurrentes: FERN sirve como referencia reproducible para estudiar la deriva en looped transformers y comparar contra baselines Ouro, Huginn y Dense con presupuestos de tokens y FLOPs emparejados.
- Experimentos de profundidad efectiva: permite evaluar el comportamiento de la NLL a 32k con solo 21,5 MB de KV, util para disenar modelos de razonamiento con memoria acotada.
- Benchmark de ablaciones: los checkpoints ResReg, Dense iso-FLOP y Dense pre-anneal permiten reproducir comparativas controladas de arquitectura en un mismo shard de datos.
- Prototipado academico de codificacion posicional: el uso de hybrid_damped_rope y dual bank KV lo hace adecuado para estudiar alternativas a RoPE estandar en modelos recurrentes.
- Evaluacion de regularizadores: el checkpoint ResReg documenta un resultado negativo util para investigadores que disenen regularizadores contra deriva.
- Docencia y formacion: al ser un modelo de 124M en BF16 con licencia MIT, se puede cargar en una unica GPU consumer para demostrar conceptos de transformers recurrentes en cursos de aprendizaje profundo.

## Benchmarks y rendimiento

| Metrica | FERN Bare 125M | Notas |
|---|---|---|
| NLL @ 32k | 3,685 | Reportado en la model card |
| Deriva hasta T=2^15 | 0 | 196.608 capas efectivas |
| KV cache | 21,5 MB | Modo dual_bank_live |
| D4 L=12 (50M) | 89,8% | Checkpoint 50M reentrenado |
| D4 L=16 (50M) | T1 11,7% a T16 51,6% | Checkpoint 50M reentrenado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 250 MB para los pesos del checkpoint de 124M, mas overhead de activaciones y KV cache (21,5 MB reportados para el modo dual bank).
- GPU recomendadas: cualquier GPU con soporte BF16; el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 con amplio margen.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con al menos 1 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la carga oficial es via PyTorch (torch.load) usando la clase FERNv5DualBankLM del repositorio GitHub del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FERN-125M (Bare) | 124,0 M | no disponible (NLL a 32k) | NLL 3,685 @ 32k; zero drift a T=2^15 | MIT | Hugging Face (repo kongtou2077/FERN-125M) |
| Ouro-125M baseline | 123,7 M | no disponible | Baseline emparejado en shard; sin datos numericos en la ficha | no disponible | Incluido en el mismo repo |
| Huginn-125M baseline | 124,6 M | no disponible | Baseline emparejado en shard; sin datos numericos en la ficha | no disponible | Incluido en el mismo repo |
| Dense-125M (iso-FLOP) | 124,8 M | no disponible | Baseline denso de 12 capas; 2,5B tokens | no disponible | Incluido en el mismo repo |

## Limitaciones y advertencias

- Modelo de investigacion: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion.
- No se declaran idiomas soportados; se desconoce si el entrenamiento cubre solo ingles o es multilingue.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K); la unica metrica reportada es NLL a 32k.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- La carga requiere codigo externo del repositorio GitHub del autor (clase FERNv5DualBankLM); no hay integracion con librerias de inferencia estandar.
- La licencia MIT permite uso comercial, pero el modelo no esta validado para aplicaciones productivas.
- El checkpoint de 50M reporta tasas bajas en tareas D4 L=16 (T1 11,7%), lo que sugiere limitaciones en tareas de razonamiento profundo a esa escala.

## Enlaces

- Hugging Face: https://huggingface.co/kongtou2077/FERN-125M
- Repositorio GitHub (codigo, auditorias mecanicistas y preprint PDF): https://github.com/kongtou20070406/FERN-Looped-LM
