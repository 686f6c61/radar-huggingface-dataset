# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt

## Resumen
DeepSeek-V4.1-Flash-1214-STQ-Basalt es una cuantizacion de terceros, publicada por florian862-art, del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214. Se distribuye como un unico fichero autocontenido en formato `.basalt` v2 y combina una columna vertebral nativa MXFP8/BF16, un proyector de vision en BF16, un borrador especulativo DSpark en Q8_0 y una tabla Engram en Q6_K. El paquete se anuncia con un consumo activo de 122-217 GiB de RAM+VRAM y descarga en streaming de 150 GiB de flujos Engram desde NVMe.

El modelo base es un MoE multimodal de la familia DeepSeek, orientado a tareas image-text-to-text y disponible en ingles y chino. Esta variante aplica cuantizacion STQ (Structured Trellis Quantization) con codificacion `PAIR1` v8 sobre las 40 capas MoE y sus 15.360 expertos enrutados, con alocacion de bits mixta por experto y compensacion de error sensible a activaciones.

Su relevancia practica reside en el tamano del repositorio (1.704,3 GB) y en la intencion de reducir el requisito de memoria activa para ejecutar un MoE multimodal en estaciones de trabajo con GPU de consumo y NVMe, mediante el motor Basalt v0.8.0 o superior. La licencia declarada es MIT y el modelo acumula 2.461.756 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (familia DeepSeek-V4.1) con codificacion de expertos STQ `PAIR1` v8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 40 capas y 15.360 expertos enrutados; no se detallan parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ/Trellis `PAIR1` v8 en capas MoE; MXFP8/BF16 en backbone; BF16 en proyector de vision; Q8_0 en borrador especulativo DSpark; Q6_K en Engram |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (fichero unico autocontenido, motor Basalt) |

## Arquitectura y entrenamiento
El modelo es un MoE multimodal heredado de DeepSeek-V4.1-Flash-1214. La model card detalla que conserva intactos el backbone nativo `1214` en MXFP8/BF16 (atencion, expertos compartidos, embeddings y `lm_head`), el proyector de vision en BF16 con modo `--vision dynamic`, un borrador especulativo DSpark en Q8_0 para decodificacion especulativa y una tabla Engram convertida a Q6_K con similitud coseno superior a 0,9997 respecto a MXFP8, que ahorra 38,6 GiB en disco y se mantiene fuera de RAM mediante `--ple-io direct`.

La innovacion principal es la cuantizacion STQ `PAIR1`, que usa codificacion de trellis estructurada sobre teselas de pesos rotadas con Hadamard, asignacion de precision variable por experto (mayor precision en expertos de alto impacto) y compensacion de error sensible a activaciones. La cuantizacion se realizo directamente desde los pesos oficiales de deepseek-ai/DeepSeek-V4.1-Flash-1214, sin usar pesos GGUF ni repositorios de terceros. Se ofrecen los niveles de 1.750bpw, 2.250bpw y 3.250bpw; la revision `1.750bpw-v2` publicada el 22 de diciembre de 2026 reduce un 3,9 % el KLD multidominio respecto a v1. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades
- Generacion de texto y razonamiento con una arquitectura MoE multimodal.
- Comprension de imagenes y prompts image-text-to-text mediante el proyector de vision BF16.
- Soporte multilingue en ingles y chino.
- Decodificacion especulativa con el borrador DSpark en Q8_0 para aumentar la tasa de generacion.
- Ejecucion en GPU mediante el motor Basalt con multi-GPU (`--gpu-mode peer` y slots peer compactos).
- Carga de la tabla Engram en streaming directo desde NVMe (`--ple-io direct`), sin ocupar RAM.
- Soporte de kernels CUDA, AVX2 y ampliacion AVX2 de decodificacion ancha.
- Capacidades de tool calling, agentes o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue de un asistente multimodal en una estacion de trabajo con GPU de consumo: el paquete esta disenado para ejecutarse con 122-217 GiB de RAM+VRAM activos y streaming NVMe, permitiendo interfaces conversacionales con imagenes y texto sin servidores de clase H100.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas y texto en ingles o chino y generar resumenes estructurados.
- Generacion asistida de texto bilingue en entornos corporativos con usuarios en ingles y chino: el modelo cubre ambos idiomas en un unico artefacto.
- Investigacion en tecnicas de cuantizacion: el pack incluye verificacion reproducible con `skalith-verify` y metricas publicadas de KLD-100 sobre WikiText-2, Top-1 multidominio y estabilidad de bucle a 16K.
- Evaluacion comparativa de motores de inferencia MoE: el formato Basalt v2 permite medir latencia, aceptacion del borrador especulativo DSpark y consumo de memoria frente a otras cuantizaciones.
- Prototipado de asistentes vision-lenguaje en local con licencia MIT: la licencia permisiva facilita la integracion en productos internos o comerciales.
- Experimentacion con decodificacion especulativa en produccion: el borrador DSpark Q8_0 incluido permite estudiar el impacto en throughput por peticion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas propias de cuantizacion y verificacion: reduccion del 3,9 % de KLD multidominio en `1.750bpw-v2` (6 de 6 grupos de dominio), mejora de +0,68 puntos porcentuales en WikiText-2 Top-1 y cero bucles en pruebas de estabilidad a 16K. Se afirma que la variante `3.250bpw` ocupa el puesto 1 en la categoria de 256 GB de QuantMark y que `2.250bpw` y `1.750bpw-v2` presentan el mejor KL exacto publicado en menos de 165 GiB y menos de 135 GiB, respectivamente.

## Requisitos de hardware
- VRAM activa estimada: 122-217 GiB de RAM+VRAM segun nivel de cuantizacion y configuracion; los 150 GiB de flujos Engram se leen desde NVMe con `--ple-io direct`.
- Almacenamiento: 1.704,3 GB de repositorio; el pack `1.750bpw` ocupa aproximadamente 280 GiB.
- GPU recomendadas: configuraciones multi-GPU con soporte peer (el README cita `--gpu-mode peer` y slots peer compactos); no se especifican modelos de GPU concretos.
- Cabida en GPU de consumo: el diseno apunta a estaciones de trabajo con GPU de consumo y NVMe, pero el consumo activo de 122 GiB minimo excede el VRAM de una unica RTX 4090; no esta confirmado en la informacion disponible que quepa en una sola GPU de consumo.
- Opciones de despliegue: motor Basalt v0.8.0 o superior mediante fichero `.basalt` v2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el aumento de velocidad frente a cuantizaciones estandar se atribuye a STQ `PAIR1`, kernels optimizados y decodificacion especulativa DSpark, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Basalt | MoE, 15.360 expertos enrutados | no disponible | STQ `PAIR1` v8, MXFP8/BF16, Q8_0, Q6_K; `.basalt` v2 | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible | MXFP8/BF16 nativo | no disponible | Hugging Face |
| Otras cuantizaciones STQ de florian862-art (1.750bpw, 2.250bpw, 3.250bpw) | MoE, 15.360 expertos enrutados | no disponible | STQ `PAIR1` v8; `.basalt` v2 | MIT | Hugging Face |
| Cuantizaciones escalares/GGUF de terceros | no disponible | no disponible | GGUF / block quant | no disponible | no recomendadas por el autor |

La comparativa de rendimiento cuantitativo con modelos de la misma categoria (MMLU, HumanEval, etc.) no esta disponible. En la informacion proporcionada tampoco se identifican modelos alternativos de terceros con datos comparables.

## Limitaciones y advertencias
- Riesgo de alucinacion y sesgos: la model card no publica evaluaciones de sesgo ni de fiabilidad factual para este pack; cualquier uso en produccion debe acompanarse de validacion propia.
- Idiomas: solo se declara soporte de ingles y chino; no se garantiza el comportamiento en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible; las pruebas de estabilidad a 16K solo cubren bucles.
- Licencia MIT: permisiva, pero debe verificarse que la licencia del modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) no impone condiciones adicionales para uso comercial.
- Dependencia de motor: solo se ejecuta nativamente en Basalt v0.8.0 o superior; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requisitos de memoria: 122 GiB minimos de RAM+VRAM activos. No esta confirmado que quepa en una unica GPU de consumo.
- Re-encodes y repacks de terceros: el autor advierte de riesgo de degradacion silenciosa o menor aceptacion del borrador especulativo si se usan repacks STQ sin verificacion KLD y de logits.
- La model card muestra iconos y enlaces promocionales a Ko-fi y a lanzamientos propios; los datos de descargas y metricas provienen del propio autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/jesdga95/basalt
- Pull requests de Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Repositorio Skalith: https://github.com/florian862-art/skalith
- Sitio Skalith: https://florian862-art.github.io/skalith/
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt/blob/main/LICENSE
