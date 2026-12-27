# EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 es una cuantizacion de 3 bits (W3A8) del checkpoint de 16 bits meta-models/Muse-Glimmer-1.5-30B, publicada por EliovpAI. El trabajo pertenece a un tercero y no cuenta con el respaldo de Meta. El objetivo es ejecutar un modelo de 30.000 millones de parametros con capacidad multimodal dentro de una unica GPU de consumo profesional AMD Radeon AI PRO R9700 de 32 GB (gfx1201), algo que el checkpoint original en BF16 no permite.

La cuantizacion emplea GPTQ propio con matrices mixtas de 3 y 4 bits, una base Hadamard-128 en bloque para las matrices de atencion y MLP, activaciones E4M3 de 8 bits por token y escalas ajustadas tras GPTQ. El repositorio pesa 16,6 GB e incluye la parte de vision sin modificar en BF16 (vision.safetensors, 3,8 GB). La ventana de contexto por defecto es de 262.144 tokens.

Es relevante porque demuestra la viabilidad de inferencia de un modelo de 30B multimodal en hardware AMD con ROCm mediante el runtime Paiton (plugin sobre vLLM), con pares de decodificacion especulativa (drafter DFlash2 en repositorio aparte). Con 133 descargas y publicado el 24 de diciembre de 2026, se trata de un proyecto reciente y de nicho, destinado a usuarios de RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 bloques (segun la tabla de formato de pesos); base del modelo meta-models/Muse-Glimmer-1.5-30B |
| Parametros totales | 30B (segun el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por defecto |
| Tipos de cuantizacion | W3A8 (pesos de 3 bits, activaciones E4M3 de 8 bits); mezcla de 3 y 4 bits en o_proj y down_proj; salida en 5 bits; embeddings en int8; vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con manifiesto de formato en trunk/w3rot-manifest.json y sumas de comprobacion en SHA256SUMS; solo compatible con el runtime Paiton |
| Tamano del repositorio | 16,6 GB |
| Libreria | Paiton (plugin vLLM, ROCm) |
| GPU objetivo | AMD Radeon AI PRO R9700, gfx1201, 32 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 bloques con atencion completa y MLP, mas un modulo de vision que el servidor activa con el flag `--vision`. La cuantizacion no retrena el modelo completo: aplica GPTQ sobre el checkpoint de 16 bits (revision `4bc2b405`) y, para las matrices principales de atencion (q, k, v y gate) y MLP (gate y up), usa 3 bits con niveles de -4 a 3, una escala de 16 bits por fila y un bit adicional por cada 8 pesos vecinos que desplaza medio nivel (3,125 bits por peso efectivos). Las capas o_proj y down_proj se reparten entre 3 y 4 bits (16/36 y 19/33 bloques respectivamente), la matriz de salida usa 5 bits y los embeddings int8 por filas.

Las entradas de las matrices en 3 bits se almacenan en una base Hadamard-128 en bloque; el runtime transforma las activaciones a esa base, las cuantiza a 8 bits E4M3 por token y multiplica. Tras el GPTQ solo se entrenaron las escalas contra las salidas del modelo de 16 bits, sin cambiar los niveles almacenados. La calibracion uso 2 millones de tokens de FineWeb-Edu, OASST2, CodeFeedback, NuminaMath-CoT, Hermes function calling, Aya, Cosmopedia y trayectorias de SWE-Gym, mas 1 millon de tokens generados por el propio modelo de 16 bits (problemas de matematicas, codigo y preguntas autoformuladas, con filtro de duplicados de 8 palabras frente a GSM8K y HumanEval). Las escalas se ajustaron con 4 millones de tokens de las mismas fuentes. No hay datos del entrenamiento original del modelo base en la informacion disponible. El autor ofrece un drafter separado (DFlash2 W4A8) para decodificacion especulativa, que observa solo los ultimos 2.048 tokens.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo ajustables (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Entrada multimodal de imagenes cuando el servidor se inicia con `--vision` (pesa 3,8 GB en BF16 y se mantiene sin cuantizar).
- Codigo y matematicas: el autor reporta cifras de GSM8K, HumanEval, LiveCodeBench y MMLU-Pro frente al modelo de 16 bits.
- Decodificacion especulativa con drafter externo (DFlash2 W4A8) para acelerar la generacion.
- Atencion a contextos muy largos: 262.144 tokens por defecto; lectura de prompts de 47K tokens a 3.046 tok/s.
- Compatibilidad con vLLM via plugin Paiton en ROCm (no usa llama.cpp, Ollama ni TGI).
- No se documentan en la informacion disponible capacidades de tool calling, agentes o audio.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas y leer historiales extensos en una sola GPU R9700 de 32 GB, a 210-261 tok/s con decodificacion especulativa.
- Analisis de documentos tecnicos largos: la lectura de prompts de 47K tokens a 3.046 tok/s permite procesar informes extensos en servidores de 32 GB sin dividir el contexto.
- Analisis de imagenes en produccion: con `--vision`, el autor reporta 779/1.000 y 2.334/3.000 respuestas correctas en tareas visuales, dentro del rango del modelo de 16 bits en MI355X, lo que lo hace apto para inspeccion de imagenes o extraccion de informacion visual.
- Generacion de codigo en pipelines de desarrollo: HumanEval de 97,9 % frente al 99,1 % del modelo de 16 bits; la degradacion es pequena y medible, con coste de memoria reducido a 16,6 GB.
- Razonamiento matematico en step-by-step: GSM8K de 97,1 % (frente a 97,0 % del 16 bits) hace viable usar el modelo para asistencia matematica con razonamiento en el nivel low sin perdida estadisticamente apreciable.
- Inferencia en hardware AMD de consumo profesional: es uno de los pocos caminos documentados para correr un 30B multimodal en ROCm/gfx1201 con vLLM, relevante para laboratorios con nodos RDNA4.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion ponderada, 1 peticion (BetterBench, prompts cortos), con/sin razonamiento | 210,3 / 261,2 tok/s |
| Throughput total con 1 / 2 / 4 / 8 peticiones simultaneas | 198,6 / 333,0 / 504,5 / 702,0 tok/s |
| Lectura de prompt (47K tokens) | 3.046 tok/s |
| KL frente al modelo de 16 bits (127 textos, mismo token mas probable) | 0,055; 91,6 % |
| KL en 359 textos de razonamiento | 0,034 |
| GSM8K (16-bit / este) | 97,0 / 97,1 % (perdio 8, gano 9 de 2.638) |
| HumanEval (16-bit / este) | 99,1 / 97,9 % (perdio 4, gano 0 de 328) |
| Preguntas visuales (1.000, R9700) | 779 correctas (3 ejecuciones: 761-779) frente a 774-781 del 16-bit en MI355X |
| LiveCodeBench, QualityBench xhigh | 79,4 % frente a 83,4 % |
| MMLU-Pro, QualityBench xhigh | 81,8 % frente a 83,8 % |
| Diferencia global en QualityBench xhigh / low | -0,7 puntos / sin diferencia significativa |

La comparativa 4-bit del mismo autor reporta un KL de 0,032 frente a 0,055 de esta versión de 3 bits.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 16,6 GB en disco (incluida la vision BF16 de 3,8 GB); con overhead de KV cache y buffers para 262.144 tokens cabe en una GPU de 32 GB, segun el autor.
- GPU recomendada: AMD Radeon AI PRO R9700 (gfx1201, 32 GB); las pruebas de precision se hicieron en MI355X.
- No hay version CUDA documentada: el formato solo carga en el runtime Paiton.
- Opciones de despliegue: Paiton (plugin de vLLM para ROCm), con lanzador `models/Muse-Glimmer-1.5-30B/run-muse-glimmer.sh`; llama.cpp, Ollama y TGI no estan soportados.
- Decodificacion especulativa: drafter DFlash2 W4A8 en repositorio separado, con 2.048 tokens de ventana.
- Latencia y throughput: 210,3 tok/s de decodificacion ponderada (1 peticion con razonamiento), 261,2 sin razonamiento; 702 tok/s con 8 peticiones; 3.046 tok/s leyendo 47K tokens. Los prompts largos reducen los tok/s por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Este modelo (W3A8, RDNA4) | 30B | 262.144 | 3 bits, GPTQ, Hadamard | Apache 2.0 | KL 0,055; GSM8K 97,1 %; HumanEval 97,9 % |
| Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 | 30B | 262.144 (mismo base) | 4 bits | Apache 2.0 | KL 0,032; recomendado por el autor si se busca maxima fidelidad |
| Muse-Glimmer-1.5-30B (16 bits, meta-models) | 30B | 262.144 (mismo base) | BF16 | no disponible en la informacion | KL 0; GSM8K 97,0 %; HumanEval 99,1 %; no cabe en 32 GB |

No hay en la informacion disponible otros modelos cuantizados de 30B para RDNA4 que sirvan de comparativa directa.

## Limitaciones y advertencias

- Solo funciona con el runtime Paiton: otros programas no pueden cargar el formato.
- Perdida de precision medible con `reasoning_effort` en xhigh: 0,7 puntos en QualityBench, con peores resultados en LiveCodeBench (79,4 frente a 83,4 %) y MMLU-Pro (81,8 frente a 83,8 %).
- Los benchmarks de QualityBench se corrieron con pesos en kernels estandar en MI355X, no en el servidor R9700; las cifras de velocidad y memoria son de builds anteriores de la imagen.
- El drafter solo ve los ultimos 2.048 tokens, lo que reduce la tasa de aceptacion en tareas que repiten texto antiguo.
- Sin datos sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- La licencia Apache 2.0 aplica a la cuantizacion; no se documenta la licencia del modelo base ni restricciones de uso comercial adicionales.
- Es un proyecto de tercero no afiliado ni respaldado por Meta.
- Se trata de un modelo reciente (24-25 de diciembre de 2026) con 133 descargas y sin likes: su nivel de mantenimiento y soporte comunitario es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version 4-bit: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Drafter DFlash2: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Repositorio del plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo y opciones: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Instrucciones para imagenes: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B#pictures
- Tablas de QualityBench: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B#qualitybench
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fine
