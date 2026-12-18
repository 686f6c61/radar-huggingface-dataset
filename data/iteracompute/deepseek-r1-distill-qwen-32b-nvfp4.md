# IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en precision mixta NVFP4 (W4A16) del modelo de razonamiento DeepSeek-R1-Distill-Qwen-32B de DeepSeek, publicada por IteraCompute. El modelo base es un Qwen2ForCausalLM de 64 capas entrenado por destilacion del modelo de razonamiento DeepSeek-R1 sobre la arquitectura Qwen2-32B, orientado a tareas de razonamiento paso a paso, matematicas y codigo.

La relevancia de esta build reside en la compresion: reduce el checkpoint en BF16 de 61,03 GiB a 19,25 GiB (-68,5%), lo que permite desplegar un modelo de 32B en una unica GPU de 24 GB (RTX 4090, L4, A10G) o de 32 GB (RTX 5090, RTX PRO 6000). Emplea cuantizacion microscaling NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, manteniendo en BF16 nativo las capas sensibles (embed_tokens, lm_head, biases de atencion y RMSNorms).

El modelo se distribuye bajo licencia MIT, con pesos en safetensors y soporte para vLLM mediante compressed-tensors. Esta optimizado para GPUs NVIDIA Blackwell, aunque puede ejecutarse en arquitecturas anteriores con los kernels adecuados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM, 64 capas) |
| Parametros totales | 32B (modelo base DeepSeek-R1-Distill-Qwen-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16), E2M1 con group_size=16 y escalas FP8-E4M3; capas sensibles en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, 5 shards, 1667 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only Qwen2ForCausalLM de 64 capas y aproximadamente 32B de parametros, obtenido por DeepSeek mediante destilacion de conocimiento del modelo de razonamiento DeepSeek-R1. El proceso de destilacion transfiere patrones de razonamiento (cadenas de pensamiento internas con etiquetas think) desde el modelo profesor hacia la arquitectura Qwen2, lo que permite al modelo destilado generar trazas de razonamiento antes de emitir la respuesta final. No se dispone de datos detallados sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La build NVFP4 de IteraCompute cuantiza las 448 matrices lineales densas de las 64 capas con NVFP4 E2M1 (group_size=16) y escalas FP8-E4M3 por bloque, con escalas globales co-fusionadas para los pares gate_proj/up_proj y q_proj/k_proj/v_proj. Se preservan en BF16 nativo los 152K embeddings de embed_tokens, lm_head, los 192 biases de atencion QKV y las 129 RMSNorms. El SQNR medio de las capas lineales cuantizadas es de 20,477 dB (minimo 20,39 dB, RMSE aproximado del 9,47%). La cuantizacion se realizo desde el commit fijado 711ad2ea6aa40cfca18895e8aca02ab92df1a746 con verificacion estructural y sumas SHA256.

## Capacidades

- Generacion de texto con razonamiento paso a paso (cadenas de pensamiento con etiquetas think).
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo.
- Soporte multilingue (ingles, chino y otros idiomas).
- Conversacion multi-turno.
- Capacidad de seguir instrucciones complejas derivada del entrenamiento del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por las cadenas de pensamiento, sin confirmacion explicita de soporte de agentes.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido: el modelo genera cadenas de pensamiento explicitas antes de la respuesta final, lo que lo hace adecuado para resolver problemas de algebra, calculo y estadistica donde se requiere justificar cada paso.
- Generacion de codigo en entornos con VRAM limitada: al caber en una GPU de 24 GB, puede desplegarse en estaciones de trabajo con RTX 4090 para autocompletado y generacion de codigo sin depender de GPUs de datacenter.
- Asistente de analisis tecnico: la ventana de contexto y el razonamiento estructurado permiten analizar documentacion tecnica, informes y especificaciones, produciendo resumenes con justificacion.
- Prototipado de agentes de razonamiento: las trazas think permiten depurar y auditar el proceso de decision del modelo en pipelines de investigacion sobre razonamiento automatico.
- Educacion y tutoria: el modelo puede explicar conceptos paso a paso en ingles y chino, con trazas de razonamiento visibles para el estudiante.
- Despliegue en edge o servidores con GPU consumer: la compresion del 68,5% frente a BF16 permite servir el modelo en infraestructura de bajo coste con vLLM y compressed-tensors.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de NVFP4 frente a MXFP4 o BF16 en tareas de razonamiento, dado el SQNR documentado de 20,477 dB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,25 GiB de pesos (20,67 GB) mas KV cache y overhead de runtime; aproximadamente 21-23 GB en configuraciones tipicas de contexto corto, lo que permite ejecucion en GPUs de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para kernels NVFP4 nativos; RTX 4090, L4, A10G (24 GB) y A100/L40S (40-48 GB) como alternativas.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB).
- Opciones de despliegue: vLLM con compressed-tensors (libreria declarada), y en general backends que soporten NVFP4/compressed-tensors. No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano checkpoint | Licencia |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (BF16) | 32B | No disponible | BF16 | 61,03 GiB | MIT |
| IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4 | 32B | No disponible | NVFP4 W4A16 | 19,25 GiB | MIT |
| IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4 | 32B | No disponible | MXFP4 | 18,34 GiB | MIT |

La build NVFP4 ofrece mayor fidelidad (SQNR 20,477 dB frente a 18,903 dB de la MXFP4) a cambio de un checkpoint ligeramente mayor (19,25 GiB frente a 18,34 GiB). La build MXFP4 esta orientada a GPUs no Blackwell (RTX 4090, A100, H100 con Marlin y AMD ROCm), mientras que NVFP4 esta optimizada para Blackwell.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo destilado de DeepSeek-R1, puede heredar sesgos del modelo profesor y del dataset de entrenamiento.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje; las cadenas de pensamiento no garantizan correccion factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible; el soporte multilingue se declara pero los idiomas principales son ingles y chino.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial.
- Caveats para produccion: la cuantizacion NVFP4 requiere kernels y versiones de vLLM compatibles con compressed-tensors; en GPUs no Blackwell el rendimiento puede degradarse o requerir kernels alternativos. El SQNR de 20,477 dB implica un RMSE aproximado del 9,47% en capas lineales, lo que puede afectar tareas de alta precision numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
