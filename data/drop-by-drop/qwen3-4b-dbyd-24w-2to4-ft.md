# Drop-by-Drop/Qwen3-4B-DbyD-24W-2to4-FT

## Resumen

Qwen3-4B-DbyD-24W-2to4-FT es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el grupo Drop-by-Drop. Su particularidad es que implementa una cuantizacion aditiva de precision variable ("any-precision"): un unico archivo de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso, y las precisiones menores son prefijos de las mayores, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recargar ni recuantizar el modelo.

El modelo resuelve un problema practico de despliegue: tradicionalmente cada nivel de cuantizacion exige un checkpoint distinto (GPTQ, AWQ, GGUF Q4/Q3/Q2), lo que multiplica el almacenamiento y complica la seleccion en produccion. Con DbyD se dispone de un solo artefacto de 2,6 GB en el Hub que cubre el rango 2-4 bits, con un peso medido de 4,01, 3,01 y 2,01 bits por parametro respectivamente.

La relevancia actual radica en que el metodo subyacente, "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", ha sido aceptado en ICLR 2027 (arXiv:2606.12876), y este checkpoint es la implementacion de referencia sobre un modelo denso de 4B parametros con licencia Apache 2.0, lo que facilita su evaluacion y reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con cuantizacion aditiva DbyD |
| Parametros totales | 2.209.938.944 (metadatos del Hub; el modelo base Qwen3-4B declara ~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada (no se especifica el maximo del checkpoint) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); 4 codebooks aditivos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con modulo `dbyd_hf` incluido en el repo) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-4B, un transformer denso de la familia Qwen3. Sobre el se aplica el metodo Drop-by-Drop: cuatro codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce los valores atipicos antes de cuantizar. La calibracion se realiza sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) y se completa con un ajuste fino por destilacion KL tipo Matryoshka sobre 2 y 4 bits, despues de una calibracion capa por capa.

La innovacion principal es la estructura de prefijos: los bits de menor precision son un subconjunto de los de mayor precision, por lo que el mismo tensor almacenado puede interpretarse a 2, 3 o 4 bits. Esto permite ajustar el compromiso entre memoria y calidad en inferencia mediante `set_bits()` sin recargar pesos. No se documentan datos sobre el corpus de preentrenamiento del modelo base ni sobre fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`, heredada de Qwen3-4B.
- Razonamiento y matematicas: capacidades del modelo base Qwen3-4B, no verificadas especificamente en el checkpoint cuantizado.
- Generacion de codigo: heredada del modelo base; no se aportan evaluaciones especificas tras la cuantizacion.
- Cambio dinamico de precision (2/3/4 bits) en tiempo de ejecucion sin recargar el modelo.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y vision: no documentados para este checkpoint.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: cargar el checkpoint a 4 bits en un servidor con GPU amplia y bajar a 3 o 2 bits en picos de carga o en nodos mas pequenos, sin mantener tres artefactos distintos en el registro de modelos.
- Inferencia en GPU de consumo: a 2 bits el checkpoint ocupa aproximadamente 0,55 GB de pesos, lo que permite ejecutar Qwen3-4B en tarjetas de 8 GB o incluso en equipos con memoria compartida, sacrificando calidad de perplejidad.
- Servicio de chat multi-turno: con contexto de 4096 tokens y un modelo de 4B, es adecuado para asistentes conversacionales de baja latencia en entornos con muchos usuarios concurrentes donde el coste por token es critico.
- Evaluacion de investigacion en cuantizacion: sirve como referencia reproducible del metodo DbyD para comparar curvas de perplejidad frente a GPTQ, AWQ o cuantizacion de precision fija.
- Prototipado de pipelines de generacion en CI: el repo de 2,6 GB y la carga via `snapshot_download` facilitan pruebas automatizadas de calidad de texto en entornos efimeros.
- Despliegue en el borde o en contenedores con limites estrictos de memoria: la posibilidad de arrancar a 2 bits y subir a 4 si hay recursos permite un mismo binario para varios perfiles de hardware.
- Fine-tuning ligero o adaptacion: al estar en transformers y Apache 2.0, puede servir de base para LoRA sobre tareas concretas, aunque la cuantizacion limita la calidad de partida.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 12,43 | 15,46 |
| 4 bits | 4,01 | 11,99 | 16,06 |
| 3 bits | 3,01 | 13,59 | 19,07 |
| 2 bits | 2,01 | 18,63 | 28,72 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor indica que estas cifras provienen de una unica ejecucion y remite al paper para metricas adicionales y comparaciones con el estado del arte.

## Requisitos de hardware

- VRAM estimada para pesos: ~0,55 GB a 2 bits, ~0,83 GB a 3 bits y ~1,1 GB a 4 bits (2,21B parametros por el bitwidth efectivo), mas overhead de activaciones y cache KV para 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para 2-3 bits; RTX 3060/4060, RTX 4090, A100 y H100 son validas, siendo estas ultimas utiles para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores a 2 y 3 bits; a 4 bits conviene 12 GB o mas para contexto completo.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` incluido en el repo (`load_dbyd`), text-generation-inference y endpoints compatibles segun los tags. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DbyD-24W-2to4-FT | 2,21B en checkpoint (base ~4B) | 4096 en evaluacion | 2/3/4 bits en un checkpoint | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | ~4B | No disponible aqui | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen3-4B-GGUF (cuantizaciones Q2/Q3/Q4) | ~4B | No disponible aqui | Un archivo por nivel | Apache 2.0 | Hugging Face |
| Qwen3-4B-GPTQ / AWQ | ~4B | No disponible aqui | 4 bits fijos | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a GGUF, GPTQ o AWQ es el unico artefacto con precision conmutable; la desventaja es un ecosistema de ejecucion mas limitado (solo transformers/TGI documentado) y la ausencia de benchmarks de tareas frente a los formatos mas extendidos.

## Limitaciones y advertencias

- La perplejidad a 2 bits empeora notablemente (18,63 en WikiText-2 frente a 12,43 en FP16), por lo que 2 bits debe considerarse un modo de emergencia y no el modo por defecto.
- Los resultados publicados provienen de una unica ejecucion; no hay intervalos de confianza ni evaluaciones de tareas (MMLU, codigo, matematicas) que confirmen la calidad mas alla de la perplejidad.
- Sesgos conocidos: no documentados; al heredar el modelo base Qwen3-4B, arrastra los sesgos de su corpus de preentrenamiento, no descritos en esta ficha.
- Riesgo de alucinacion: no evaluado tras la cuantizacion; la degradacion a 2-3 bits puede aumentar la incoherencia en generaciones largas.
- Idiomas soportados: no disponibles; no se garantiza el comportamiento multilingue del modelo base tras el ajuste KL.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que los pesos han sido modificados por cuantizacion, por lo que conviene conservar la atribucion al modelo base.
- Caveat de produccion: el codigo de carga depende de un modulo `dbyd_hf` incluido en el propio repo, lo que exige anadir la ruta al `sys.path` y verificar su mantenimiento; no hay integracion documentada con llama.cpp, Ollama o vLLM.
- El contexto maximo real del checkpoint no se especifica; la evaluacion se limita a 4096 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-4B-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper (arXiv): https://arxiv.org/abs/2606.12876
