# local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE

## Resumen
DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE es un paquete de cuantizacion de terceros publicado por local-inference-lab sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se trata de una compresion de tipo MoE (mezcla de expertos) con enrutamiento Top-6 sobre 384 expertos, reducida a una tasa efectiva de 2.654 bits por peso (2.600 bpw de carga util mas CSF en linea sin perdida) mediante el esquema Hybrid TrellisMX de cuatro tasas {k2, p25, k3, k4}, sin poda de expertos.

El modelo conserva capacidad multimodal (pipeline image-text-to-text) y se distribuye con un nucleo unificado firmado para GB202 que soporta configuraciones tensor-parallel TP=1 y TP=2, con offload por niveles y una cache KV gestionada de hasta 7,08 millones de tokens en 2x96 GB. El repositorio ocupa 603,2 GB y la licencia declarada es MIT.

Su relevancia radica en que permite ejecutar un modelo de gran escala con contexto de hasta 1 millon de tokens en hardware de consumo profesional (2x96 GB o 2xH200), con una fidelidad declarada superior a cuantizaciones de 2,50 y 3,00 bpw de otros autores en evaluaciones OOD y agenticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento discreto Top-6 sobre 384 expertos (segun la model card); multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE Top-6 sobre 384 expertos) |
| Longitud de contexto | hasta 1M tokens (prueba needle PASS en 262K, 524K y 1M) |
| Tipos de cuantizacion | Hybrid TrellisMX de 4 tasas {k2, p25, k3, k4}; 2.600 bpw de carga util, 2.654 bpw efectivo con CSF sin perdida; formatos referenciados: e2m1, e4m3, p25, MXFP8, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | paquete de runtime FLARE/Hyperflare (nucleo GB202 unificado); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de DeepSeek con 384 expertos y enrutamiento discreto Top-6, lo que implica que pequenas diferencias de redondeo en las GEMM pueden cambiar que expertos se activan en los primeros tokens. Sobre esa base, local-inference-lab aplica una cuantizacion hibrida de cuatro tasas (k2, p25, k3, k4) que combina distintos formatos de baja precision segun la sensibilidad de cada capa, con CSF en linea sin perdida y sin eliminar ningun experto.

El proceso de destilacion se denomina v7 2-Wave Hybrid QAD y emplea 268,44 millones de tokens. El paquete resultante se firma como nucleo unificado gb202-tp1+tp2-202612181442, con 386,16 GiB, LCM=2 y cero divergencias declaradas. Incluye soporte de vision y un runtime de inferencia FLARE con gestion de cache KV por niveles (L1/L2 con Sleep/Wake) y colocacion de expertos mediante knapsack para maximizar la residencia en VRAM.

## Capacidades
- Generacion de texto y razonamiento en contexto largo, con ventana de hasta 1M tokens verificada mediante pruebas needle.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento agentico multi-paso y uso de herramientas, evaluado con metricas de KLD agentico en 2K y 8K.
- Generacion de codigo y tareas de ingenieria de software, con evaluacion en curso sobre SWE-bench Verified-100.
- Ejecucion en configuraciones tensor-parallel TP=1 y TP=2 con offload por niveles.
- Cache KV gestionada de hasta 7,08M tokens en 2x96 GB y 11,67M tokens en una sola GPU de 96 GB.
- No se documentan capacidades de audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Analisis de documentos extensos: con contexto de hasta 1M tokens y cache KV de 7,08M tokens en 2x96 GB, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado.
- Asistentes de programacion agentica: el soporte de razonamiento multi-paso y la evaluacion en SWE-bench Verified-100 lo hacen adecuado para agentes que editan repositorios y ejecutan pruebas en bucles de varias iteraciones.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en infraestructura de 2x96 GB: la configuracion gb202-tp2-pool mantiene el 92,4% de los expertos en VRAM con 23-24K tok/s de prefill y hasta 965,7 tok/s de decodificacion con C=16, apta para servicios de inferencia con requisitos de latencia moderados.
- Recuperacion aumentada de contexto largo: la ventana de 1M tokens permite incluir grandes corpus recuperados sin truncar, util en busqueda empresarial y analisis legal.
- Evaluacion comparativa de cuantizaciones: el paquete incluye benchmarks de fidelidad frente a otras cuantizaciones, por lo que sirve como referencia para decidir entre 2,65 bpw y 2,35 bpw segun el equilibrio entre fidelidad y velocidad.
- Inferencia en una sola GPU de 96 GB: la configuracion gb202-tp1-pool con offload a RAM (180G) permite ejecutar el modelo con el 38,9% de expertos residentes, util para entornos de desarrollo y pruebas.

## Benchmarks y rendimiento
Los datos disponibles son de fidelidad de cuantizacion (KLD y Top-1 OOD) y de rendimiento del runtime, no de benchmarks estandar como MMLU o HumanEval.

| Metrica | Resultado | Comparativa declarada |
|---|---|---|
| OOD Top-1 (15 documentos no vistos) | 93,54% | Supera a diffbot EXL3 3.00 (93,44%) y a Mia-AiLab EXL3 2.50 |
| KLD OOD Raw-Text | 0,03203 | -28,0% frente a Mia-AiLab EXL3 2.50 (0,04447) |
| KLD agentico 2K (PyTorch) | 0,0888 | -39,4% frente a Mia-AiLab EXL3 2.50 |
| KLD agentico 8K (PyTorch) | 0,0779 | no disponible |
| KLD agentico 2K / 8K (Live FLARE) | 0,0850 / 0,0909 | no disponible |
| KLD Python | 0,00997 | Mejor que diffbot EXL3 3.00 |
| KLD Docs | 0,04029 | Mejor que diffbot EXL3 3.00 |
| SWE-bench Verified-100 | En curso (referencia nativa 1214: 55/100 en Turn-50) | Evaluacion oficial pendiente |
| Prefill frio (128K/262K/524K/1M) | 23,0K / 24,0K / 23,6K / 22,6K tok/s | Configuracion gb202-tp2-pool |
| Decodificacion 32K (C=1/4/8/16) | 167,9 / 521,4 / 708,8 / 965,7 tok/s | Configuracion gb202-tp2-pool |
| Needle 1M | Frio 44,4 s, caliente 0,39 s | PASS |

## Requisitos de hardware
- VRAM estimada: el nucleo ocupa 386,16 GiB; en 2x96 GB con pool de 76G se mantiene el 92,4% de los expertos en VRAM (152 de 164,5 GiB).
- GPU recomendadas: 2x96 GB (GB202) como configuracion recomendada; 2xH200 con pool de 84G para residencia del 100%; una sola GPU de 96 GB con offload a 180G de RAM para TP=1.
- Cabe en GPU de consumo profesional: si, en 2x96 GB; no hay datos para RTX 4090 u otras GPU de 24 GB.
- Opciones de despliegue: runtime Docker ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp; configuraciones gb202-tp2-pool y gb202-tp1-pool; builds personalizados TP=3/4 desde la rama source. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 9,6K tok/s (TP=1, 128K) a 24,0K tok/s (TP=2); decodificacion de 62,5 tok/s (TP=1, C=1) a 965,7 tok/s (TP=2, C=16); needle de 1M en 44,4 s en frio y 0,39 s en caliente.

## Comparativa con modelos similares

| Modelo | BPW | Tamano del nucleo | Contexto / KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX 2.65bpw (este) | 2,654 efectivo | 386,16 GiB | Hasta 1M; 7,08M KV en 2x96 GB | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-TrellisMX 2.35bpw FLARE (mismo autor) | 2,35 | no disponible | 22,28M KV en 2x96 GB | MIT | Hugging Face |
| Mia-AiLab EXL3 2.50 | 2,50 | no disponible | no disponible | no disponible | no disponible |
| diffbot EXL3 3.00 | 3,00 | ~22 GiB mayor que este | no disponible | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214 nativo (MXFP4) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- La model card advierte que las comparativas de KLD entre motores distintos no son directamente comparables: diferencias de 1 ULP en las GEMM pueden cambiar aproximadamente 1/6 de los expertos enrutados y generar KLD de 0,06-0,08 entre dos motores nativos sin modificar.
- Los resultados de SWE-bench Verified-100 estan en curso y no se han publicado; la cifra de 55/100 corresponde al modelo nativo, no a esta cuantizacion.
- El paquete requiere un runtime especifico (FLARE 0.7.5-lil-dcp) y no se documenta compatibilidad con formatos estandar como GGUF o safetensors.
- La residencia completa en VRAM exige 2xH200 o builds TP=3/4 personalizados; en 2x96 GB parte de los expertos reside en RAM.
- No se especifican los idiomas soportados ni los sesgos conocidos del modelo base.
- La licencia MIT se declara en el repositorio, pero no se detallan restricciones adicionales del modelo base.
- El riesgo de alucinacion no se cuantifica en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces
- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version 2.35 bpw: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Rama source: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE/tree/source
- Graficas de cuantizacion: https://local-inference-lab.ai/ds41-1214-quant-landscape.html
- Imagen Docker: ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp
