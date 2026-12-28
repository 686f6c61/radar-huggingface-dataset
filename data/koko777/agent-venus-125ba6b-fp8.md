# koko777/Agent-Venus-125BA6B-FP8

## Resumen

Agent-Venus-125BA6B-FP8 es una version cuantizada en FP8 del modelo multimodal de agentes Agent-Venus-125BA6B, desarrollado por el equipo Venus de Ant Group sobre la base Qwen/Qwen3.8-Flash-Next (arquitectura Qwen4ExpForConditionalGeneration). Se trata de un modelo MoE multimodal de 125.000 millones de parametros totales y 6.000 millones activos, con una ventana de contexto nativa de 262.144 tokens ampliable a 1.048.576 mediante YaRN.

Esta publicacion concreta, subida por el usuario koko777, aplica una cuantizacion de pesos FP8 E4M3 con bloques de 128x128 y activaciones dinamicas, siguiendo el mismo esquema que el checkpoint oficial Qwen/Qwen3.8-Flash-Next-FP8. El resultado reduce el tamano del checkpoint de 360,0 GB (BF16) a 236,7 GB, un 34 % menos, manteniendo en BF16 las partes criticas para la precision: atencion dispersa, Gated DeltaNet, expertos compartidos, torre de vision y la tabla de embeddings n-gram PLE de 51.200 millones de parametros.

Su relevancia radica en que permite desplegar un modelo de agentes multimodal de gran escala en configuraciones de 2xH200 con vLLM, manteniendo llamadas a herramientas, razonamiento extendido y decodificacion especulativa MTP nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con Qwen Sparse Attention (12 capas), Gated DeltaNet (36 capas de atencion lineal), PLE y capa MTP; clase Qwen4ExpForConditionalGeneration |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | 6.000 millones (6B) |
| Longitud de contexto | 262.144 tokens nativos; 1.048.576 con YaRN (factor 4) |
| Tipos de cuantizacion | FP8 E4M3 con bloques de 128x128 y escalas BF16 (weight_scale_inv); pesos restantes en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Qwen Community License 1.0 (heredada del modelo base) |
| Formato de pesos | Safetensors cuantizados FP8, compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo combina 48 capas MoE con 512 expertos enrutados cada una, ademas de una capa MTP (multi-token prediction) con sus propios expertos enrutados. La atencion alterna entre Qwen Sparse Attention con indexador (12 capas) y Gated DeltaNet de atencion lineal (36 capas), lo que reduce el coste computacional en contextos largos. Incluye ademas un mecanismo PLE (probabilistic lookup embedding) con una tabla de n-gramas de 51.200 millones de parametros, que en esta cuantizacion se mantiene deliberadamente en BF16 y se descarga a memoria host por defecto.

La cuantizacion se realizo mediante RTN (round-to-nearest) por bloques de 128x128 sin datos de calibracion: para cada tile se calcula `scale = absmax / 448` y se redondea a float8_e4m3fn, almacenando la escala en BF16. Solo se cuantizan los expertos enrutados de las 48 capas MoE y de la capa MTP (75.264 tensores); el resto de componentes (atencion, DeltaNet, expertos compartidos, routers, hiperconexiones, torre de vision, embed_tokens, lm_head y PLE) permanecen en BF16. El repositorio incluye el script convert_venus_fp8.py que realiza la conversion y divide los tensores fusionados de expertos al formato por experto.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con modo de pensamiento configurable mediante `reasoning_effort` (por defecto "xhigh", ajustable a "medium").
- Llamada a herramientas y function calling, con parser de tool calls qwen3_coder en vLLM.
- Comportamiento agentico multi-paso, orientado a tareas de agentes eficientes.
- Razonamiento extendido con presupuesto de tokens amplio para respuestas de pensamiento.
- Capacidades de vision integradas mediante torre visual en BF16.
- Decodificacion especulativa nativa mediante MTP (multi-token prediction).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con prefix caching y contextos muy largos (hasta 465k tokens probados en evaluacion interna).

## Casos de uso

- Agentes autonomos con llamadas a herramientas: el modelo puede encadenar multiples pasos de razonamiento y ejecutar function calling gracias al parser qwen3_coder y al modo de pensamiento extendido, adecuado para orquestacion de tareas complejas.
- Analisis de documentos e imagenes de gran extension: con 262.144 tokens nativos y hasta 1.048.576 con YaRN, permite procesar informes extensos, capturas o diagramas junto con texto en una sola pasada.
- Asistentes de codigo en produccion: la evaluacion interna reporta 180/229 (78,6 %) en un subconjunto de LiveCodeBench, lo que lo hace viable para generacion y revision de codigo con soporte de tool calling en pipelines de CI/CD.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con contexto largo y entrada de imagenes, util para soporte tecnico que requiera interpretar capturas de pantalla o documentos.
- Sistemas de agentes con memoria y recuperacion: la tabla PLE de n-gramas y el contexto extendido facilitan tareas de recuperacion y seguimiento de estado en flujos largos.
- Despliegue en infraestructura Hopper: al estar cuantizado en FP8 y probado en 2xH200 con TP2+EP2, encaja en entornos de inferencia de alto rendimiento con vLLM 0.34.0.
- Evaluacion de agentes en entornos simulados: el modelo esta disenado para el frente de capacidad-seguridad en inteligencia agentica eficiente, segun el paper asociado.

## Benchmarks y rendimiento

Los datos disponibles provienen de arneses internos de validacion servidos con vLLM 0.34.0 en una instancia de 2xH200, con `reasoning_effort` en "xhigh". No son leaderboards publicos y no se realizo comparacion KL entre BF16 y FP8.

| Evaluacion | Resultado |
|---|---|
| Tool-call round-trip, vision, chat/reasoning smoke | pass |
| Suite de pantalla/rendimiento (65 filas: tool, trace, decode c1/c8, 64k-465k) | 63/65 |
| Coding board (12 muestras) | 11/12 |
| LiveCodeBench podado (subconjunto interno de 229 tareas) | 180/229 = 78,6 % |
| Comparacion pareada contra Qwen3.8-Flash-Next FP8 (209 ids) | 172/209 = 82,3 % de capacidad, McNemar p = 0,26 (empate) |

Rendimiento medido en la misma instancia: decode c1 de 5,75 ms/token (174 tok/s), batch c8 de 830 tok/s, TTFT en contexto largo de 2,3 s en frio y 0,5 s en caliente a 64k, y 17,4 s / 2,5 s a 465k.

## Requisitos de hardware

- VRAM estimada: aproximadamente 125 GiB de pesos residentes en GPU con el offload por defecto de PLE a memoria host; unos 95 GiB adicionales del checkpoint se tratan como memoria host, no VRAM.
- GPU recomendadas: 2xH200 con tensor parallelism 2 y expert parallelism 2 (configuracion probada con vLLM 0.34.0). El modelo esta orientado a arquitectura Hopper.
- No cabe en GPU de consumo: el tamano del checkpoint (236,7 GB) y los requisitos de TP+EP lo excluyen de tarjetas como RTX 4090.
- Opciones de despliegue: vLLM 0.34.0 con `--tensor-parallel-size 2 --enable-expert-parallel`, `--trust-remote-code`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`. Soporte de decodificacion especulativa MTP con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.
- Nota critica: TP+EP es obligatorio; el TP plano divide el ancho intermedio de los expertos (640 a 320), que no es divisible por el bloque FP8 de 128.
- Latencia y throughput: 174 tok/s en decode c1, 830 tok/s en batch c8, TTFT de 2,3 s / 0,5 s a 64k y 17,4 s / 2,5 s a 465k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-FP8 (este) | 125B totales / 6B activos | 262.144 nativos, 1.048.576 con YaRN | 78,6 % en LiveCodeBench interno; empate con Qwen3.8-Flash-Next FP8 (p = 0,26) | Qwen Community License 1.0 | Hugging Face (koko777) |
| inclusionAI/Agent-Venus-125BA6B (BF16) | 125B totales / 6B activos | 262.144 nativos, 1.048.576 con YaRN | No disponible en la informacion proporcionada | Qwen Community License 1.0 | Hugging Face (inclusionAI) |
| Qwen/Qwen3.8-Flash-Next-FP8 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Referencia de comparacion: 82,3 % de capacidad frente a este modelo (empate estadistico) | No disponible en la informacion proporcionada | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos en otros idiomas.
- Riesgo de alulcinacion: no se han publicado metricas especificas de tasas de alucinacion; el modo de razonamiento "xhigh" por defecto puede aumentar la latencia y el consumo de tokens.
- Limitaciones de contexto e idioma: solo soporta ingles y chino; la ventana de 1.048.576 tokens requiere YaRN y no se ha validado en esta cuantizacion mas alla de 465k en evaluacion interna.
- Restricciones de licencia: Qwen Community License 1.0, heredada del modelo base; es necesario revisar sus condiciones para uso comercial.
- Caveats de produccion: la cuantizacion FP8 no incluye comparacion KL frente a BF16, por lo que la degradacion exacta de calidad no esta cuantificada; TP+EP es obligatorio y el TP plano es incompatible con los bloques de 128; la tabla PLE (51.200 millones de parametros) permanece en BF16 y consume memoria host; no se han publicado resultados en leaderboards publicos.
- Este checkpoint es una cuantizacion no oficial subida por un tercero (koko777), no por Ant Group ni Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/koko777/Agent-Venus-125BA6B-FP8
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Paper (arXiv): https://arxiv.org/abs/2612.39625
- Licencia: https://huggingface.co/koko777/Agent-Venus-125BA6B-FP8/blob/main/LICENSE
