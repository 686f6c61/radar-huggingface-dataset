# freakyskittle/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la distribucion en formato GGUF del modelo Cyber-Frost-35B, un ajuste fino (DWM + LoRA) realizado por Blackfrost-AI sobre `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture-of-Experts con 35B parametros totales y unos 3B activos por token. La publica el usuario freakyskittle en Hugging Face como conversiones cuantizadas para llama.cpp, orientadas a ejecucion local y despliegue en hardware modesto. El modelo esta especializado en ciberseguridad y se presenta como "derisked", es decir, con mitigaciones de alineamiento aplicadas por el autor del finetune.

La relevancia de esta ficha esta en el empaquetado: el repositorio ofrece ocho niveles de cuantizacion (desde Q8_0 de 60 GB hasta IQ2_M de 23,8 GB), un proyector de vision en F16 y un modelo drafter DFlash2 para decodificacion especulativa. Incorpora innovaciones arquitectonicas del modelo base como hyper-connections, atencion dispersa QSA, una tabla PLE de n-gramas de unos 20,5B parametros, una cabeza MTP y torre de vision. El pipeline declarado es image-text-to-text.

El modelo base maneja una ventana de contexto de 32.768 tokens segun el ejemplo de uso del autor, y la licencia es Apache-2.0 heredada del modelo original. Con 27.329 descargas en pocos dias, es una de las distribuciones GGUF mas descargadas de esta familia, aunque el numero de likes (11) sugiere una adopcion todavia emergente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador GGUF `qwen4exp`), con hyper-connections, atencion dispersa QSA, tabla PLE de n-gramas, cabeza MTP y torre de vision |
| Parametros totales | 35B (395.158.784 segun safetensors del repo; discrepancia con la cifra nominal de 35B) |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de `llama-server` del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; proyector de vision F16; drafter DFlash2 en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, lo que permite un throughput alto en inferencia a costa de un footprint de memoria elevado. Incorpora varias innovaciones: hyper-connections (conexiones residuales alternativas), atencion dispersa QSA (Query Sparse Attention), una tabla PLE (Per-Layer Embedding) de n-gramas de aproximadamente 20,5B parametros con filas de 128 dimensiones, una cabeza MTP (Multi-Token Prediction) para decodificacion especulativa nativa y una torre de vision para entrada image-text-to-text. El identificador de arquitectura en GGUF es `qwen4exp`, el mismo que usa `unsloth/Qwen4-35B-A3B-GGUF`, por lo que cualquier build de llama.cpp compatible con ese repositorio ejecuta estos ficheros.

El finetune Cyber-Frost-35B se describe como DWM + LoRA sobre el modelo base, orientado a ciberseguridad y marcado como "derisked". No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones se generan desde el fichero Q8_0 con `--allow-requantize`, no desde BF16, y las cuantizaciones IQ usan la imatrix de unsloth calculada sobre el modelo base `Qwen4-35B-A3B`, no sobre este finetune. La tabla PLE, la cabeza MTP y la torre de vision son byte-identicas al modelo base segun la model card del autor.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort`: off, low, medium, high, xhigh) a traves de `chat_template_kwargs`.
- Capacidades de vision (image-text-to-text) mediante el proyector `mmproj-Cyber-Frost-35B-F16.gguf`.
- Especializacion en ciberseguridad: el finetune esta orientado a tareas de seguridad y marcado como derisked.
- Generacion de codigo verificada en el smoke test (script `is_prime` en Python ejecutado correctamente).
- Decodificacion especulativa con drafter DFlash2 (`--spec-type draft-dflash2`, hasta 3 tokens de borrador).
- Cabeza MTP incluida en el fichero principal (`blk.40.nextn.*`) para builds con soporte qwen4exp.
- Plantilla de chat Jinja compatible con Qwen (`tokenizer-compat`), tokenizer BPE `qwen35` (mismo vocabulario que Qwen3.5).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de codigo y deteccion de vulnerabilidades: el modelo puede revisar fragmentos de codigo en busca de patrones inseguros y proponer correcciones, aprovechando su especializacion en ciberseguridad y su capacidad de generacion de codigo verificada.
- Asistente de respuesta a incidentes: con 32.768 tokens de contexto puede procesar logs extensos, trazas y alertas de SIEM en una sola pasada y resumir el alcance de un incidente.
- Generacion de reglas de deteccion: util para redactar reglas Sigma, YARA o Suricata a partir de descripciones en lenguaje natural, un caso tipico de finetunes de seguridad.
- Despliegue local en estaciones de trabajo: la cuantizacion IQ2_M (23,8 GB) permite ejecutar el modelo en GPU de consumo con 24 GB de VRAM manteniendo la tabla PLE en CPU, lo que facilita entornos air-gapped donde no se puede enviar codigo a la nube.
- Auditoria de configuraciones y hardening: el modelo puede revisar ficheros de configuracion (Dockerfiles, manifiestos Kubernetes, politicas IAM) y senalar desviaciones respecto a buenas practicas.
- Analisis de documentos tecnicos con vision: el proyector mmproj permite procesar capturas de pantalla de paneles de administracion, diagramas de red o informes escaneados junto con texto.
- Servicio de chat especializado con contexto largo: con decodificacion especulativa DFlash2 y la cabeza MTP se reduce la latencia en conversaciones multi-turno, adecuado para asistentes de soporte tecnico de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de benchmark de la tarjeta del modelo base corresponden a los pesos BF16 sobre vLLM y no son trasladables a estas cuantizaciones. El unico dato de validacion es un smoke test cualitativo (generacion de un script `is_prime` correcto) en llama-server con backend Vulkan sobre una Radeon 680M, que no constituye una medida de rendimiento.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 60,0 GB, Q6_K 51,3 GB, Q5_K_M 41,0 GB, Q4_K_M 33,5 GB, IQ4_XS 31,0 GB, Q3_K_M 28,9 GB, IQ2_M 23,8 GB. A estas cifras hay que sumar 0,9 GB del proyector de vision si se usa.
- La tabla PLE (unos 20,5B parametros) se recomienda mantener en CPU con `-ot "per_layer_token_embd=CPU,exps=CPU"`, lo que reduce la VRAM necesaria a costa de RAM del sistema.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K sin offload; RTX 4090 (24 GB) o RTX 3090 para IQ2_M con offload parcial de la tabla PLE y los expertos a CPU; GPU con 32 GB o mas (A6000, RTX 5090) para Q4_K_M e IQ4_XS.
- Cabe en GPU de consumo: IQ2_M (23,8 GB) entra justo en 24 GB con offload de PLE y expertos a CPU; Q3_K_M e IQ4_XS requieren 32 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server) con backend Vulkan o CUDA; el autor probo en Vulkan con `GGML_VK_DISABLE_ASYNC=1`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo reporta que el smoke test paso en una Radeon 680M (iGPU), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cyber-Frost-35B-GGUF | 35B | ~3B | 32.768 | Apache-2.0 | GGUF | Finetune de ciberseguridad, vision, MTP, drafter DFlash2 |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache-2.0 (heredada) | safetensors, GGUF | Modelo base sin especializar; referencia de arquitectura |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | Apache-2.0 | GGUF | Cuantizaciones de referencia del modelo base, misma arquitectura `qwen4exp` |

La comparativa se limita al linaje directo del modelo porque en la informacion disponible no se identifican alternativas de ciberseguridad del mismo tamano con datos verificables. No se dispone de cifras de rendimiento comparables entre estas variantes.

## Limitaciones y advertencias

- Las cifras de benchmark del modelo base no son trasladables a estas cuantizaciones, segun advierte el propio autor.
- Las cuantizaciones IQ usan la imatrix del modelo base, no una calculada sobre el finetune, lo que puede degradar la calidad en dominios especificos de seguridad.
- En IQ2_M, los modulos `output_hc_down/up` y el bloque MTP (`blk.40.*`) se almacenan en Q4_K porque la imatrix no tiene datos para ellos.
- El proyector de vision no fue probado en el smoke test ("not tested (vision)"); su correcto funcionamiento con estas cuantizaciones no esta verificado.
- El modelo esta marcado como "derisked", pero no se detalla en la informacion disponible que mitigaciones concretas se aplicaron ni como se validaron.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir referencias, CVE o comandos incorrectos, especialmente critico en contextos de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el tokenizer es BPE `qwen35`, lo que sugiere herencia multilingue de Qwen, pero no se confirma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar la cadena completa de licencias (Qwen4 y el finetune de Blackfrost-AI).
- La tabla PLE debe mantenerse en CPU para un rendimiento razonable; ejecutarla en GPU infla la VRAM muy por encima de las cifras de fichero.
- Los builds de llama.cpp sin soporte qwen4exp MTP ignoran la cabeza MTP; la decodificacion especulativa requiere el drafter DFlash2 y flags especificos.
- El repositorio ocupa 271,9 GB, lo que exige planificacion de almacenamiento si se descargan varias cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/freakyskittle/Cyber-Frost-35B-GGUF
- Modelo base (finetune): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- GGUF del drafter DFlash2: https://huggingface.co/freakyskittle/Cyber-Frost-35B-DFlash2-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
