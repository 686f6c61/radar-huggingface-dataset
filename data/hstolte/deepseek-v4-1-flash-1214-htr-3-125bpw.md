# hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-3.125BPW es una cuantizacion de precision mixta del modelo MoE DeepSeek-V4.1-Flash-1214, realizada por el usuario hstolte con el formato propietario HTR-W1.1 (K3Plus) a 3,125 bits por peso (bpw). El modelo base es un MoE de 549.000 millones de parametros con 384 expertos enrutados (top-6 mas 1 compartido) y dispone de una rama Engram de 196.600 millones de parametros, segun la model card.

La relevancia de esta ficha es que demuestra que un MoE de 549B puede ejecutarse en una unica APU AMD Strix Halo con 128 GB de memoria unificada, en lugar de requerir un cluster multi-GPU, mediante streaming de expertos desde SSD NVMe con el motor HTR-Loom-Serve-DeepSeek. El propio autor reporta un 96,47% de fidelidad QuantMark y una perplexidad de 3,668 frente a 3,664 del profesor FP8/FP4 oficial, es decir, una degradacion muy pequena.

Los pesos no son GGUF ni BF16/FP8 estandar, sino safetensors empaquetados con layout HTR-W1.1, por lo que no cargan en llama.cpp, vLLM ni Transformers sin el runtime dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer): 384 expertos enrutados, top-6 + 1 compartido, con rama Engram |
| Parametros totales | 549B |
| Parametros activos | no disponible (solo se indica top-6 de 384 expertos) |
| Longitud de contexto | no disponible (el prefill se reporta a 4K, 8K y 16K) |
| Tipos de cuantizacion | HTR-W1.1 K3Plus, precision mixta asimetrica K3/K4 a 3,125 bpw |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados HTR-W1.1 (no GGUF, no BF16/FP8 estandar) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos con 384 expertos enrutados, seleccion top-6 mas un experto compartido, y 40 capas segun los datos de la cuantizacion. Incluye capacidad de vision nativa y un modulo de especulacion DSpark-5 para decodificacion especulativa, ademas de una rama Engram de 196.600 millones de parametros.

La cuantizacion HTR-W1.1 K3Plus usa precision mixta guiada por el estimador Fisher: los expertos enrutados llevan K3,00 uniforme (k4=12) en las proyecciones w13 (gate y up) y K4,00 asimetrico (k4=16) en la down-projection w2 de las 15 capas con mayor Fisher (L00, L01, L23, L27, L29-L39, Pool B de 14,0625 MiB por experto), mientras que las otras 25 capas mantienen K3,00 (Pool A de 12,65625 MiB por experto). Los pesos ocupan 208,1 GiB incluyendo el borrador DSpark-5. El entrenamiento del modelo base (numero de tokens, dataset, RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multilingue (ingles, chino y otros).
- Entrada imagen-texto (pipeline image-text-to-text) con vision nativa en el runtime de referencia.
- Razonamiento y generacion de codigo, medidos en los conjuntos cuantitativos KLD4 (dominios Reasoning y Code).
- Llamada a herramientas mediante el formato |DSML| tool calls.
- Modo de razonamiento del modelo base (la model card no detalla la activacion).
- Decodificacion especulativa con el draft DSpark-5, con opcion --spec-shed para reducir coste.
- Servidores HTTP/SSE compatibles con las APIs de OpenAI y Anthropic.

## Casos de uso

- Inferencia local de gran escala en una sola maquina: ejecutar un MoE de 549B en una APU Strix Halo de 128 GB con streaming NVMe, util cuando no se dispone de un cluster multi-GPU.
- Evaluacion de cuantizacion: usar el checkpoint y QuantMark/KLD4 para medir el impacto de 3,125 bpw frente al profesor FP8/FP4 en tareas de razonamiento y codigo.
- Asistente de codigo local: el modelo mantiene un 0,0235 de KL y un 97,33% de Top-1 en el dominio Code, con tool calling |DSML|, para editar y generar codigo en entornos sin salida a la nube.
- Agentes multi-paso con herramientas: las APIs compatibles con OpenAI y Anthropic permiten conectar el motor a frameworks de agentes existentes cambiando solo el endpoint.
- Conversaciones multimodales con imagenes: el pipeline image-text-to-text y la vision nativa permiten describir o razonar sobre capturas y documentos en inglés y chino.
- Servicio interno de chat en ingles y chino: con 24,0 tok/s en decodificacion y 1.296 tok/s en prefill, es adecuado para equipos de desarrollo que necesitan privacidad de datos y evitan costes de API.
- Investigacion sobre precisions mixtas guiadas por Fisher: los pesos K3Plus y los scripts de comparacion sirven para reproducir la metodologia en otros MoE.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| QuantMark Fidelity | 96,47% | 46 modelos evaluados |
| QuantMark Top-1 exacto | 92,05% | evaluacion fp64 exacta |
| KL token-weighted | 0,0390 (0,0360 macro, 10 dominios) | fp64 exacto |
| KLD4 PPL | 3,668 | profesor FP8/FP4: 3,664 |
| KLD4 Top-1 / Top-5 | 92,68% / 99,30% | profesor: 92,68% Top-1 referido en card |
| KLD4 razonamiento | KL 0,0106, Top-1 97,24% | - |
| KLD4 codigo | KL 0,0235, Top-1 97,33% | - |
| Decodificacion | 24,0 tok/s (18,3 en Python, 20,8 techo en caliente T=1) | Strix Halo 128 GB + 2x NVMe Gen4 |
| Prefill | 1.296 tok/s a 16K; 604 a 8K; 424 a 4K | Layer-First Super-Block |
| Ancho de banda GPU | 194-227 GB/s | LPDDR5X-8000, kernels k3p |
| MoE en caliente | 16,6 ms total, 40 capas | gfx1151 |

No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/UMA: 208,1 GiB de pesos, de los que unos 95-105 GiB de expertos calientes permanecen residentes en la memoria unificada; el resto se sirve por streaming desde 1 o 2 NVMe Gen4.
- Hardware objetivo: AMD Ryzen AI Max / Strix Halo con 128 GB de LPDDR5X-8000 y GPU Radeon 8060S (gfx1151), con kernels Wave32-SoA dedicados.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en A100 o H100 de 80 GB sin un esquema de offload equivalente; la model card solo documenta Strix Halo.
- Software de despliegue: exclusivamente HTR-Loom-Serve-DeepSeek (C++20, sin Docker, sin Python en la ruta de servicio). llama.cpp, vLLM y Transformers no cargan estos pesos.
- Latencia y throughput: 24,0 tok/s en decodificacion y 1.296 tok/s en prefill a 16K en el equipo citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW | 549B MoE | no disponible | 96,47% QuantMark Fidelity; PPL 3,668 | MIT | HF, runtime HTR |
| DeepSeek-V4.1-Flash-1214 (base) | 549B MoE | no disponible | PPL 3,664 (profesor FP8/FP4) | no disponible | HF |
| Otras cuantizaciones de DeepSeek-V4.1 | no disponible | no disponible | en QuantMark hay 46 modelos, 10 por encima de 3,125 | no disponible | no disponible |

No hay datos suficientes para comparar con alternativas externas en la informacion disponible.

## Limitaciones y advertencias

- La ficha se basa en metricas reportadas por el autor de la cuantizacion; no se han verificado de forma independiente.
- El checkpoint requiere un runtime propietario: no hay compatibilidad con GGUF ni con las herramientas de inferencia habituales.
- 3,125 bpw implica perdida de precision; el autor reporta 0,0390 de KL y 3,668 de PPL frente a 3,664, pero los errores pueden aumentar en tareas de razonamiento largo.
- La cuantizacion se optimiza para gfx1151 (Strix Halo); en otras GPUs descarta su ventaja de rendimiento y puede no ejecutar los kernels k3p.
- La via de streaming SSD introduce latencia dependiente del almacenamiento y no tiene sentido sin NVMe Gen4.
- El contexto maximo y la lista completa de idiomas no se especifican; solo se reportan en, zh y multilingual.
- La licencia MIT no garantiza permisos de uso del modelo base; el modelo original DeepSeek-V4.1 no detalla su licencia en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; no debe usarse como fuente de verdad sin verificacion.
- El uso comercial del formato HTR-W1.1 no esta detallado en la model card; conviene revisar las condiciones del repositorio del runtime antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Comparativas y scripts: https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- QuantMark: https://github.com/kindlingai/quantmark
