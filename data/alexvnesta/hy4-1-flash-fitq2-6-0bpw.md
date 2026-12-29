# alexvnesta/Hy4.1-flash-FITQ2-6.0bpw

## Resumen

Hy4.1-flash-FITQ2-6.0bpw es una cuantizacion de 6.00 bits por peso (bpw) en formato FITQ 2.0 del modelo multimodal `tencent/Hy4.1-flash`, publicada por el usuario alexvnesta con la herramienta Morrowmake/fitq v2.0.3. El modelo base es un transformer MoE con torre de vision SigLIP2 y un drafter especulativo DFly 2.1, y esta cuantizacion busca reducir el peso en disco y en GPU manteniendo una calidad casi sin perdidas respecto a la referencia BF16.

La relevancia de esta variante esta en su politica de proteccion: las tablas Engram, la torre de vision SigLIP2, el drafter DFly 2.1, los embeddings, `lm_head` y 333 tensores de alta sensibilidad se conservan en BF16 exacto, mientras el resto se reparte entre codebooks de 8 a 2 bpw. El resultado son 113,64 GiB de pesos en GPU (111,19 GiB de texto) y 118,02 GiB de tablas Engram en host, con un total en disco de 231,72 GiB, pensado para servir en 2× A100 80GB con pipeline parallelism y contexto de hasta 400K tokens.

El repo acumula 0 descargas y 0 likes en el momento de la consulta y ocupa 0.0 GB segun los metadatos de Hugging Face, lo que contrasta con los 231,72 GiB que declara la model card; conviene verificar el estado real de los shards antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con torre de vision SigLIP2, tablas Engram y drafter especulativo DFly 2.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 400K tokens (segun notas de serving); 1.584.694 tokens de KV cache BF16 |
| Tipos de cuantizacion | FITQ 2.0 a 6,00 bpw medios (codebooks de 8,00 a 2,00 bpw); activaciones A8 dinamicas por bloque de 128; BF16 exacto en vision, drafter, embeddings, `lm_head` y Engram |
| Idiomas soportados | no disponible |
| Licencia | other (`tencent-hy-license`) |
| Formato de pesos | FITQ 2.0 (39 shards de ~4 GiB, con `fitq_manifest.json` y SHA-256) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un MoE multimodal (tags `moe`, `vision`, `engram`, `speculative-decoding`) con torre de vision SigLIP2 y decodificacion especulativa DFly 2.1. No hay datos en la informacion disponible sobre el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Esta variante no reentrena el modelo, solo cuantiza: aplica FITQ 2.0 con sensibilidad de Hessian por gradiente de salida bilateral (`H_out`, `FITQ_DAMP=0.05`) y asigna codebooks por tensor. El reparto resultante es 25,1% del peso a 8,00 bpw, 41,7% a 6,00 bpw y el resto en escalones de 5,50 a 2,00 bpw, con 65.074 hashes verificados y 99.223.552 escalas finitas. La integridad se comprueba con `fitq verify` (PASS) y declara compatibilidad nativa con TP=1, TP=2 y TP=4.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline `image-text-to-text` con torre SigLIP2 en BF16.
- Vision y computer-use: evaluacion en ScreenSpot-v2 (n=102 capturas) con 90,20% de acierto.
- Tool calling / function calling: JSON de tool-calling con 100,0% de validez y 96,67% de acierto en herramienta y argumentos.
- Modo de razonamiento con etiquetas think y consenso paralelo (`N=4` parallel thinking segun la model card).
- Recuerdo en contexto largo: 3/3 aciertos literales en prueba multi-needle a 32K.
- Decodificacion especulativa integrada mediante DFly 2.1, con 70-80% de aceptacion reportada.
- Idiomas: no disponible, aunque hay un dominio de evaluacion "Multilingual".

## Casos de uso

- Agentes de computer-use y automatizacion de UI: el modelo toma capturas de pantalla y devuelve acciones, con 90,20% en ScreenSpot-v2; encaja en tareas de navegacion y control de escritorio con contexto largo.
- Asistentes de codigo en produccion: con tool-calling JSON valido al 100% y evaluacion de dominio Code (KL 0,00189), puede integrarse en pipelines de CI/CD para revision y generacion asistida.
- Generacion de interfaces web y shaders: evaluaciones especificas en Web App (96,0 puntos) y WebGL Shader (82,5 puntos) con 44,6K y 95,2K tokens respectivamente.
- Analisis de documentos largos con recuperacion exacta: la ventana de 400K y 3/3 aciertos en multi-needle a 32K permiten resumen y QA sobre contratos o informes extensos.
- Escenarios 3D y simulacion fisica: puntuaciones de 96,3 en un caso de "Orbital Slingshot" y 100,0 en arquitectura PBR con 6/6 comprobaciones.
- Atencion al cliente multimodal mult-turno: la KV cache de 1,58M tokens y el cache multimodal al 93% de aciertos favorecen conversaciones largas con imagenes.
- Razonamiento estructurado y categoricos: el dominio Structured mantiene 100,00% de Top-5 match frente a BF16, adecuado para extraccion de datos y JSON.
- Despliegue on-premise con presupuesto de 2× A100 80GB: el split PP=2 (24,18) permite servir el modelo con 57,8 y 60,1 GiB por GPU.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente a la referencia BF16 del modelo base (84 documentos, 88.450 tokens):

| Dominio | KL 4,08 bpw | KL 6,00 bpw | Mejora | Top-5 match |
|---|---:|---:|---:|---:|
| Code | 0,00342 | 0,00189 | 1,81× | 100,00% |
| Structured | 0,00321 | 0,00195 | 1,65× | 100,00% |
| STEM | 0,00413 | 0,00267 | 1,55× | 100,00% |
| Agentic | 0,00657 | 0,00395 | 1,66× | 100,00% |
| Multilingual | 0,00807 | 0,00399 | 2,02× | 100,00% |
| Long Context (10,5K) | 0,00707 | 0,00415 | 1,70× | 99,98% |
| Chat | 0,01163 | 0,00607 | 1,92× | 100,00% |
| Reasoning Core (agentic+code+stem) | 0,00471 | 0,00284 | 1,66× | 0/50.670 flips de alta confianza |

Otras metricas declaradas:

| Prueba | Resultado 6,00 bpw | Referencia |
|---|---|---|
| Perplejidad vs BF16 (3,0275) | 3,0130 (-0,48%) | 4,08 bpw: +0,36% |
| ScreenSpot-v2 (n=102) | 90,20% (92/102) | FP8 API: 87,25% |
| Orbital Slingshot | 96,3 (61,3K tok) | FP8: 96,0 (57,9K tok); DeepSeek 1214: 73,0 (245,6K tok) |
| Browser OS | 96,0 (44,6K tok) | FP8: 100,0 (48,7K tok); DeepSeek 1214: 96,0 (255,4K tok) |
| N64 Portals | 82,5 (95,2K tok) | FP8: 91,2 (55,8K tok); DeepSeek 1214: 80,3 (322,1K tok) |
| Courtyard (PBR) | 100,0 (6/6, 79,8K tok) | Media N=4: 99,3 |
| Multi-needle 32K | 3/3 | - |
| Tool-calling JSON | 100,0% valido / 96,67% tool+args | - |

## Requisitos de hardware

- Pesos en GPU: 113,64 GiB totales (111,19 GiB de texto, 0,87 GiB de torre de vision BF16 y 1,59 GiB de drafter DFly 2.1).
- Tablas Engram: 118,02 GiB en BF16 exacto, servidas desde RAM de host o NVMe.
- Tamano en disco: 231,72 GiB (248,80 GB) en 39 shards de ~4 GiB.
- GPU recomendadas: 2× NVIDIA A100 80GB PCIe con PP=2 y `VLLM_PP_LAYER_PARTITION=24,18` (57,8 GiB en GPU 0 y 60,1 GiB en GPU 1).
- Consumo: `--gpu-memory-utilization 0.95` acomoda 1.584.694 tokens de KV cache BF16 para longitud maxima de 400K.
- No cabe en GPU de consumo: 113,64 GiB de pesos exceden cualquier tarjeta unica tipo RTX 4090 (24 GB).
- Despliegue: vLLM con CUDA graphs `FULL_AND_PIECEWISE`, DFly 2.1 y `HY41_PP_DECODE_SPLIT=1`; soporte nativo TP=1/2/4. Otras herramientas (llama.cpp, Ollama, TGI) no aparecen en la informacion disponible.
- Throughput medido: 90-106 tok/s con c=1; 350-472 tok/s agregados con c=4-5 en cargas agenticas de codigo y vision, 87% de acierto de prefix cache y 93% de cache multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash FITQ2 6,0 bpw | no disponible | 400K | PPL 3,0130; ScreenSpot-v2 90,20%; KL 0,00284 en Reasoning Core | tencent-hy-license | repo HF alexvnesta (0 descargas), 231,72 GiB |
| tencent/Hy4.1-flash (BF16) | no disponible | 400K | Referencia de calidad del modelo base | tencent-hy-license | HF tencent |
| Hy4.1-flash FP8 (API) | no disponible | no disponible | ScreenSpot-v2 87,25%; Orbital 96,0; Browser OS 100,0; N64 91,2 | no disponible | API OpenRouter |
| Hy4.1-flash 4,08 bpw FITQ | no disponible | 400K | KL entre 1,55× y 2,02× peor; PPL +0,36% | tencent-hy-license | variante de cuantizacion del mismo autor |
| DeepSeek-V4.1-Flash 1214 | no disponible | no disponible | Orbital 73,0; Browser OS 96,0; N64 80,3 con 3,4×-5,7× mas tokens | no disponible | comparativa citada en la model card |

## Limitaciones y advertencias

- La licencia `tencent-hy-license` no es una licencia abierta estandar; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- La model card no detalla sesgos, idiomas soportados ni riesgos de alucinacion; el dominio Chat es el peor en KL (0,00607), lo que indica mayor deriva en conversacion libre.
- El repo ocupa 0.0 GB segun Hugging Face, frente a 231,72 GiB declarados, y la fecha de creacion y actualizacion es del mismo dia; puede tratarse de una subida incompleta o en curso.
- Los requisitos de host son altos: 118,02 GiB de tablas Engram en RAM/NVMe con streaming, lo que obliga a infraestructura con memoria de host abundante.
- Sin acceso a GPU de gama de consumo: 113,64 GiB de pesos en GPU impiden pruebas locales fuera de estaciones o servidores con multiples aceleradores.
- La cuantizacion es de 6,00 bpw medios, no uniforme: el 4% del peso baja a 4,00 bpw o menos, con riesgo de degradacion en tensores sensibles pese al auto-proteccion de 333 tensores.
- La evaluacion de calidad se limita a 84 documentos y 88.450 tokens; no se publican MMLU, HumanEval ni GSM8K del modelo base en la informacion disponible.
- El modo de razonamiento paralelo `N=4` multiplica el coste de inferencia; el texto de la model card queda cortado en esa seccion y no detalla sus resultados.

## Enlaces

- Hugging Face: https://huggingface.co/alexvnesta/Hy4.1-flash-FITQ2-6.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantizador: https://github.com/Morrowmake/fitq
- Licencia: LICENSE en el repositorio de Hugging Face
- Evaluacion: `eval_report.json` y `fitq_manifest.json` incluidos en el repositorio
- Imagenes de evaluacion: `assets/fitq2_kl_comparison.png`, `assets/courtyard_visual_comparison.png`, `assets/llm_benchmark_comparison.png`
