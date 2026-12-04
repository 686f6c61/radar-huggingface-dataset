# Blackfrost-Research/Ergo-DERISKED-MXFP8-exp

## Resumen

Ergo-DERISKED-MXFP8-exp es un ajuste fino (finetune) del modelo base Amazon-FMR/Ergo-mxfp8, publicado por el colectivo Blackfrost-Research. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 1,14 billones de parametros totales, orientado a generacion de texto, razonamiento y tareas de ciberseguridad (red team, purple team e investigacion de seguridad). El nombre "DERISKED" sugiere una intervencion deliberada para mitigar comportamientos indeseados del modelo base, y el sufijo "exp" indica caracter experimental.

El modelo se distribuye en formato MXFP8 (punto flotante de 8 bits con escala de bloque, estandar OCP), lo que reduce el peso del repositorio hasta unos 1.881 GB frente a los aproximadamente 2,3 TB que ocuparia en BF16. Declara una ventana de contexto de hasta 1 millon de tokens y etiquetas orientadas a razonamiento, lo que lo situa en la categoria de modelos de contexto largo para analisis de grandes volumenes de codigo, logs o documentacion.

La relevancia actual del modelo es limitada y debe matizarse: cuenta con cero descargas, cuatro "likes", acceso restringido (gated) y una licencia propia de Amazon (amazon-ergo) cuyos terminos no se detallan en la informacion disponible. Es, por tanto, un artefacto de investigacion mas que un modelo listo para produccion, y cualquier evaluacion seria exige aceptar las condiciones de acceso en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.139.373.801.216 (~1,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.000.000 tokens (segun etiquetas del repositorio) |
| Tipos de cuantizacion | pesos en MXFP8 (8 bits con escala de bloque); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo (terminos no detallados; acceso restringido) |
| Formato de pesos | safetensors (MXFP8) |
| Tamano del repositorio | ~1.881 GB |
| Modelo base | Amazon-FMR/Ergo-mxfp8 |
| Libreria | transformers |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE (mezcla de expertos) derivado de Amazon-FMR/Ergo-mxfp8, con pesos almacenados en MXFP8. No se especifican el numero de expertos, el numero de expertos activos por token, la profundidad de la red, el tipo de atencion (completa, lineal o hibrida) ni las innovaciones de decodificacion empleadas. Tampoco se detalla el regimen de entrenamiento del ajuste fino: no hay datos sobre volumen de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de alineacion.

El unico dato cualitativo relevante es la etiqueta "derisked", que en la practica indica un proceso de mitigacion de riesgos sobre el modelo base (posiblemente reduccion de refusal excesivo o de comportamientos no deseados en dominios de seguridad ofensiva), junto con "baked-weights", que sugiere que ciertas modificaciones se han integrado directamente en los pesos en lugar de aplicarse en tiempo de inferencia. No hay informacion tecnica que permita verificar el alcance real de estas intervenciones.

## Capacidades

- Generacion de texto conversacional en formato instruccional, segun la etiqueta `conversational`.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), segun la etiqueta `reasoning`.
- Procesamiento de contexto muy largo (hasta 1M tokens), adecuado para corpus extensos.
- Tareas de ciberseguridad: red team, purple team, analisis de vulnerabilidades e investigacion de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Analisis de codigo a gran escala: con una ventana de hasta 1M tokens, el modelo puede ingerir repositorios completos o modulos extensos y razonar sobre dependencias, patrones inseguros y flujos de datos sin trocear el contexto.
- Revision de seguridad de infraestructura como codigo (IaC): analisis de plantillas Terraform, CloudFormation o manifiestos Kubernetes para detectar configuraciones permisivas, secretos embebidos o politicas de IAM demasiado amplias.
- Triaje de logs y telemetria: procesamiento de grandes volumenes de trazas y eventos de seguridad en una sola pasada para correlacionar indicadores y proponer hipotesis de incidente.
- Ejercicios de purple team: generacion de hipotesis de ataque y de deteccion asociadas (reglas Sigma, consultas KQL) a partir de descripciones de entorno, util en laboratorios controlados.
- Formacion y concienciacion: generacion de escenarios de phishing simulados y material didactico de respuesta a incidentes, sujeto a los terminos de la licencia.
- Asistente de investigacion en vulnerabilidades: resumen y contraste de avisos CVE, parches y discusiones tecnicas extensas manteniendo el hilo a lo largo de documentos largos.
- Analisis de contratos o documentacion tecnica extensa: cualquier tarea de lectura y sintesis sobre corpus de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,14 B de parametros en MXFP8, los pesos ocupan aproximadamente 1,14 TB; se necesita un nodo multi-GPU con al menos 1,3-1,5 TB de memoria agregada para pesos y cache KV, y bastante mas para contexto de 1M tokens.
- GPU recomendadas: nodos de 8x H100 80 GB (640 GB) no bastan para los pesos completos; se requiere 8x H200 141 GB (~1,1 TB) como minimo ajustado, o 16x H100/H200 para margen operativo.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 5090, etc.); el modelo excede en dos ordenes de magnitud la VRAM disponible en hardware de escritorio.
- Opciones de despliegue: vLLM o TGI con soporte de MXFP8 y paralelismo tensorial multi-nodo; llama.cpp/Ollama no son viables a este tamano sin cuantizaciones agresivas no publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-DERISKED-MXFP8-exp | ~1,14 B (MoE) | 1M | amazon-ergo (restringida) | Gated en HF |
| Amazon-FMR/Ergo-mxfp8 (base) | no disponible | no disponible | amazon-ergo | Segun repositorio base |
| Alternativas MoE de gran escala | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anonima.
- Licencia amazon-ergo: los terminos de uso comercial no se detallan en la informacion disponible; verificar antes de cualquier despliegue productivo.
- Modelo experimental: el sufijo "exp" y las cero descargas indican ausencia de validacion por la comunidad.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks publicados no hay evidencia de mitigacion.
- Sesgos: no documentados; sin informacion sobre composicion del dataset de ajuste.
- Idiomas: no declarados; el rendimiento fuera del ingles es desconocido.
- Contexto de 1M tokens: la calidad efectiva en ventanas extremas no esta verificada y el coste de cache KV es prohibitivo.
- Uso en ciberseguridad: las capacidades de red team deben emplearse exclusivamente en entornos autorizados; el proceso "derisked" no exime de responsabilidad legal.
- Requisitos de hardware extremos: inviable fuera de infraestructura de centro de datos.
- Sin garantias de soporte: repositorio de investigacion sin mantenimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Ergo-DERISKED-MXFP8-exp
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
