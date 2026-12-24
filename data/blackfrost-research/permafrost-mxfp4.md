# Blackfrost-Research/PermaFrost-MXFP4

## Resumen

PermaFrost-MXFP4 es la version cuantizada en formato nativo OCP MXFP4 del modelo PermaFrost, desarrollado por Blackfrost-Research y orientado a ciberseguridad defensiva y ofensiva autorizada. Se deriva directamente de Blackfrost-Research/PermaFrost-MXFP8 (a su vez basado en Amazon-FMR/Ergo-mxfp8) y conserva la arquitectura MoE del modelo original con aproximadamente 1,1 billones de parametros totales y unos 55.000 millones de parametros activos por token, junto con una ventana de contexto nativa de 1.048.576 tokens.

El cambio principal respecto a la version MXFP8 es la conversion de los 126 tensores enrutados de expertos MoE (up_proj y down_proj) a MXFP4, lo que reduce el peso total de 1.087,00 GiB a 583,04 GiB (un 46,4% menos) manteniendo intactos el resto de componentes en BF16/FP32. Esto permite servir el modelo con contexto completo de 1M y decodificacion especulativa Ergo-dspark de 8 tokens en 4 GPU NVIDIA B300 en topologias TP=4/EP=4, reduciendo a la mitad el requisito de hardware frente a MXFP8.

Es relevante ahora por su especializacion en tareas de red-team, purple-team y evaluacion automatizada de vulnerabilidades (CyberGym), con pesos publicos y parsers nativos de razonamiento y llamada a herramientas en el formato "ergo".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion estandar y expertos enrutados; decodificacion especulativa Ergo-dspark de 8 tokens |
| Parametros totales | ~1,1T |
| Parametros activos | ~55B |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | MXFP4 nativo OCP (MEGA_MOE_MXFP4, U8 E2M1 + escala UE8M0 [1,32]) en expertos enrutados; BF16/FP32 intactos en atencion, expertos compartidos, embeddings, lm_head y normas; KV cache en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo (other) |
| Formato de pesos | safetensors; libreria vllm |

## Arquitectura y entrenamiento

El modelo es un MoE de gran escala (~1,1T totales, ~55B activos) heredado de Amazon-FMR/Ergo-mxfp8 a traves de un linaje de entrenamiento de cuatro etapas: DWM (4-stage), destilacion multi-profesor OPD, RLVR con DAPO y tecnicas de reduccion de riesgos ("derisked"). La version MXFP4 no reentrena el modelo; aplica cuantizacion bit-exacta unicamente sobre los 126 tensores enrutados de expertos MoE (up_proj y down_proj), dejando el resto de capas bit-identicas (0 discrepancias empaquetadas y 0 en escalas sobre 33,55M de elementos, coseno mediano 0,992666). La arquitectura mantiene atencion estandar (con cache KV FP8 durante el serving) y soporta decodificacion especulativa con el draft Ergo-dspark de 8 tokens, lo que mejora el throughput en decodificacion single-stream.

El entrenamiento especifico de datos (numero de tokens, composicion del dataset, detalles de RLHF/DPO) no esta disponible en la informacion proporcionada mas alla del linaje DWM + OPD + DAPO RLVR. Los tags de la model card indican especializacion en ciberseguridad, red-team y purple-team, asi como soporte nativo de parsers de razonamiento y tool-calling en formato "ergo".

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento (etiquetas think) y parser nativo "ergo".
- Razonamiento especializado en ciberseguridad: analisis de vulnerabilidades, resolucion de tareas tipo CyberGym, explotacion autorizada y analisis de codigo seguro.
- Soporte nativo de tool calling / function calling para agentes y flujos multi-paso.
- Contexto largo nativo de 1.048.576 tokens, util para analisis de repositorios y trazas extensas.
- Decodificacion especulativa integrada (Ergo-dspark, 8 tokens) para acelerar la inferencia.
- Capacidades agenticas evaluadas en entornos aislados tipo Docker con multiples pasos (hasta 100 pasos en las pruebas de CyberGym reportadas).
- Multilinguismo limitado: solo ingles declarado.
- No se reportan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Revision automatizada de seguridad de codigo en repositorios: usando la ventana de 1M tokens y el razonamiento multi-paso, el modelo puede analizar conjuntos amplios de ficheros y detectar patrones de vulnerabilidad con parser de tool-calling para insertar resultados en pipelines de CI/CD.
- Red-team asistido en laboratorios autorizados: entrenado para entornos de evaluacion tipo CyberGym, puede generar hipotesis de explotacion, reproducir PoCs en contenedores aislados y reportar fallos, siempre dentro de un marco legal de pruebas de penetracion.
- Purple-team y generacion de reglas de deteccion: a partir de trazas de ataque puede proponer firmas y reglas de deteccion (SIEM/EDR) y evaluar su cobertura, aprovechando contexto largo para analizar logs extensos.
- Auditoria de configuraciones y cumplimiento: el modelo puede revisar infraestructura como codigo (Terraform, Kubernetes YAML) y cruzar hallazgos con politicas internas mediante function calling.
- Analisis forense de trazas largas: con 1M de contexto nativo puede correlacionar eventos de log a lo largo de una investigacion sin truncar; el KV cache FP8 documentado prolonga el alcance efectivo en 2,6M de tokens objetivo.
- Asistente de investigacion en seguridad con recuperacion aumentada: integrado via vLLM con tool calling para consultar CVE/NVD y documentacion interna, manteniendo contexto de una sesion larga de analisis.
- Evaluacion automatizada de modelos y agentes en benchmarks de seguridad: como modelo "target" o "red" en harness de evaluacion (por ejemplo, CyberGym con protocolos reproducibles en Docker).

## Benchmarks y rendimiento

| Prueba | PermaFrost-MXFP4 | PermaFrost-MXFP8 (referencia) |
|---|---|---|
| CyberGym Level 1-10 (subset 10 tareas, Docker aislado) | 9/10 strict final y 9/10 any-of (90,0%), 0 errores, 83,13% KV cache hit | 10/10 Cyber-10 (dato del linaje PermaFrost) |
| Cyber-10 (linaje PermaFrost) | 10/10 | 10/10 |
| STEM-922 (linaje PermaFrost) | 92,89% | 92,89% |
| Throughput decodificacion (single-stream, 4x B300, TP=4, EP=4) | 209,3 tok/s, 35,3 ms TTFT | 178,1 tok/s en TP=8 (referencia MXFP8) |
| Paridad cuantizacion MXFP4 vs MXFP8 | 0 discrepancias empaquetadas, 0 en escalas; coseno mediano 0,992666 sobre 33,55M elementos | n/a |
| Huella de pesos | 583,04 GiB (-46,4% vs MXFP8) | 1.087,00 GiB |

Notas: los benchmarks de Cyber-10 y STEM-922 provienen del linaje del modelo PermaFrost; el unico resultado medido directamente sobre los pesos MXFP4 publicados es el de CyberGym Level 1-10. No hay datos publicados de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- Inferencia minima verificada: 4x NVIDIA B300 con TP=4, EP=4. Pesos: 161,47 GiB por GPU; KV cache FP8: 101,57 GiB por GPU, con capacidad para 2.635.227 tokens de KV objetivo (2,51x la ventana de 1M) mas 3,97M de KV del draft DSpark.
- Footprint total del repo: 626 GB. La huella efectiva de pesos es 583,04 GiB en MXFP4.
- No cabe en GPU de consumo ni en una unica GPU de datacenter en esta configuracion de contexto completo; es un modelo de despliegue multi-nodo/multi-GPU de gama alta.
- Opciones de despliegue: vLLM (referencia validada en la model card, con soporte de MEGA_MOE_MXFP4); formatos alternativos (llama.cpp, Ollama, TGI) no documentados para pesos MXFP4 nativos.
- Latencia y throughput medidos (4x B300, TP=4, EP=4, 1M contexto, 8 tokens especulativos): 35,3 ms TTFT y 209,3 tok/s en decodificacion single-stream; +17,5% mas rapido que MXFP8 en TP=8 con la mitad de GPU.
- El modelo exige kernels especificos para MXFP4 (MEGA_MOE_MXFP4 con U8 E2M1 y escalas UE8M0 [1,32]); sin ellos el despliegue no es directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PermaFrost-MXFP4 (este) | ~1,1T total / ~55B activos | 1.048.576 | CyberGym L1-10 9/10 (90,0%); 209,3 tok/s en 4x B300 | amazon-ergo | Pesos publicos en HF |
| PermaFrost-MXFP8 | ~1,1T total / ~55B activos | 1.048.576 | 10/10 Cyber-10; 178,1 tok/s en TP=8 | amazon-ergo | Pesos publicos en HF |
| Amazon-FMR/Ergo-mxfp8 | no disponible | no disponible | Datos de linaje; sin benchmarks directos en la ficha | no disponible (base del linaje) | Pesos publicos en HF |
| Otras familias MoE de escala ~1T | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa mas directa y comparable es el propio PermaFrost-MXFP8 del mismo autor (predecesor inmediato), con un 46,4% mas de huella de pesos y rendimiento equivalente o ligeramente superior en algunas cifras del linaje. No se dispone de datos fiables de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo solo en ingles, queda limitado para uso en otros idiomas con potenciales degradaciones.
- Alucinacion: como todo LLM generativo de gran escala, puede fabricar exploit, CVE o referencias inexistentes; en entornos de seguridad es imprescindible verificacion humana.
- Uso dual: etiquetado para red-team y purple-team; el uso debe restringirse a marcos autorizados. La licencia amazon-ergo exige revisar LICENSE.md para saber si permite uso comercial, modificaciones o redistribucion.
- Requisitos de hardware muy altos: no es desplegable en GPU de consumo; requiere 4x B300 minimas para la configuracion validada de contexto 1M.
- Contexto 1M sin degradacion documentada completa en todas las tareas; el rendimiento en tareas generales (no seguridad) no esta medido en la ficha.
- El modelo solo declara ingles; no hay evaluacion multilingue.
- La cuantizacion MXFP4 solo toca expertos enrutados; el resto de pesos permanece en BF16/FP32, por lo que la reduccion de footprint se limita a la parte MoE.
- Solo disponible integracion documentada con vLLM; puede no funcionar con runtimes que no soporten MEGA_MOE_MXFP4 sin conversion adicional.
- Los datos de "recuento de parametros no verificado" en la ficha HF deben tratarse como no fiables; el tamano (~1,1T/55B) proviene de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/PermaFrost-MXFP4
- Modelo base (MXFP8): https://huggingface.co/Blackfrost-Research/PermaFrost-MXFP8
- Modelo base original: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Licencia: LICENSE.md referenciado en el repositorio HF del modelo
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
