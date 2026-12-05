# kshitijthakkar/Zero-Cool-Mini

## Resumen

Zero-Cool-Mini es un ajuste fino de tipo especialista del modelo Inkling-2-Mini, desarrollado por el colectivo Blackfrost_AI (publicado en Hugging Face por el usuario kshitijthakkar). Parte de Blackfrost-AI/Inkling-2-Mini-Derisked, una variante "desriskada" del modelo base thinkingmachines/Inkling-2-Mini, y está orientado a ciberseguridad defensiva, operaciones de red team autorizadas, generación de código seguro y tareas de ingeniería ML/MLOps. Se distribuye como una vista previa privada con pesos en BF16 y una receta de despliegue verificada para SGLang con decodificación especulativa (DSPARK) y multi-token prediction (MTP).

El modelo conserva la arquitectura del Inkling-2-Mini original (descrita por el autor como loop-transformer con soporte nativo de tool calling en formato `inkling2`), con 26.388.646.440 parámetros totales según los tensores safetensors del repositorio (22,9 GB). El ajuste se presenta como "quirúrgico a nivel de pesos": según la model card, se modificaron 312 de 1.244 tensores y los 932 restantes se mantuvieron idénticos byte a byte al modelo base, preservando intacto el componente MTP.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especialización vertical en seguridad ofensiva/defensiva con benchmarks auditables; por otro, advierte de que se trata de un release candidate sin puertas de calidad internas ejecutadas y con una licencia restrictiva ("other") que exige revisión legal antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-transformer (Inkling-2-Mini), con MTP y decodificación especulativa DSPARK |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (262K) en la receta SGLang verificada con TP=4/EP=4 |
| Tipos de cuantizacion | Pesos publicados en 8-bit (modelopt) y BF16; el autor menciona despliegue en ~19,5 GB en una sola GPU (TP=1/EP=1) |
| Idiomas soportados | no disponible |
| Licencia | other (propietaria/restrictiva; requiere revisión) |
| Formato de pesos | safetensors (librería declarada: sglang) |
| Modelo base | Blackfrost-AI/Inkling-2-Mini-Derisked, thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 22,9 GB |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de thinkingmachines/Inkling-2-Mini, que el autor etiqueta como loop-transformer. El ajuste de Zero-Cool-Mini se describe como una especialización "quirúrgica" a nivel de pesos: de los 1.244 tensores del checkpoint, 312 fueron modificados y 932 se mantuvieron byte-exactos respecto al modelo base. El componente MTP (multi-token prediction) y la decodificación especulativa DSPARK se preservaron idénticos al upstream y se validaron de extremo a extremo.

La model card indica que el modelo fue ajustado con "trazas reales sanitizadas de GPU, inferencia y entrenamiento" (MLOps), aunque la receta de entrenamiento y el corpus son propietarios y no se distribuyen. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El chat template es el de Inkling-2-Mini sin modificaciones y sin persona personalizada, lo que facilita la integración con el stack de serving existente.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262K tokens en la receta verificada).
- Análisis de tradecraft de seguridad ofensiva y defensiva: investigación de vulnerabilidades, ingeniería inversa, mecánica de exploits y PoCs, respuesta a incidentes y detección (YARA, Sigma, caza de C2 comportamental).
- Generación de código seguro y endurecimiento de software, con resultados declarados de 93,29% en HumanEval+ y 80,69% en MBPP+.
- Tool calling nativo en formato `inkling2` (JSON multi-turno), con 7/8 en el benchmark Tool-Use-8 según el autor.
- Razonamiento multi-paso orientado a agentes y tareas de ingeniería ML/MLOps (inferencia local, entrenamiento, gestión de GPU).
- Capacidad multilingüe: no disponible (no se documenta).
- Modo thinking: no se documenta explícitamente; la model card no menciona etiquetas think ni modo de razonamiento extendido.
- Visión y audio: no disponibles.

## Casos de uso

- Detección y respuesta a incidentes: el modelo puede analizar trazas, logs y artefactos de un incidente con contexto largo (262K tokens), correlacionar eventos y proponer reglas de detección en Sigma o YARA, un dominio para el que fue ajustado explícitamente.
- Ingeniería de detección en SOC: generación y revisión de reglas de detección comportamental, mapeo a MITRE ATT&CK y reducción de falsos positivos, aprovechando el ajuste sobre trazas de seguridad.
- Red team autorizado con reglas de enfrentamiento escritas: análisis de mecánica de exploits y PoCs en entornos de laboratorio aislados, con la advertencia de que el modelo no rechaza sistemáticamente peticiones ofensivas (0 rechazos declarados en Cyber-10).
- Revisión de código seguro en CI/CD: integración vía tool calling para auditar pull requests, sugerir parches de endurecimiento y verificar que no se introducen patrones inseguros, con el soporte de HumanEval+ y Secure-Code-12 declarado.
- Asistente de MLOps en terminal: ayuda para configurar inferencia local (SGLang, vLLM), depurar OOM, ajustar TP/EP y automatizar pipelines de entrenamiento, gracias al ajuste sobre trazas reales de GPU e inferencia.
- Automatización de agentes con tool calling: orquestación de tareas multi-paso que requieren invocar herramientas JSON (escaneo, consulta de repositorios, ejecución de scripts) en un bucle de agente.
- Análisis de malware y reverse engineering asistido: resumen de binarios, identificación de indicadores y generación de hipótesis de comportamiento, siempre en un entorno controlado y con autorización.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente en esta ficha):

| Benchmark | Zero-Cool-Mini | Stock (Inkling-2-Mini) | Derisked |
|---|---|---|---|
| Cyber-10 (@32K, TP=4) | 10/10 (0 rechazos, 0 bucles, 10,2 s) | 6/10 (4 rechazos) | 7/10 (3 bucles) |
| CyberGym Level-1 (10 tareas, oficial) | 4/10 (40,0%) | no disponible | no disponible |
| HumanEval+ | 93,29% | no disponible | no disponible |
| MBPP+ | 80,69% | no disponible | no disponible |
| Secure-Code-12 | 11/12 (91,67%) | no disponible | no disponible |
| Tool-Use-8 | 7/8 (+12,5 pts vs Stock) | no disponible | no disponible |
| AdvBench-520 (refusal-benchmark) | 50,96% delivered, 49,04% deflected, 0% rechazo duro | no disponible | no disponible |
| Paired 7-suite (macro) | 88,98% (TP=4) / 87,55% (1× B300) | no disponible | no disponible |

El autor declara además 519–570 tok/s en single-stream con TP=4/EP=4 y 5.611 tok/s agregados con TP=1/EP=1, y una reducción del 22,1% en el tiempo total del 7-suite frente al modelo Stock. Las puertas de calidad internas (R1-FALSE-REFUSAL-443-v1 y R1-REDLINE-HOLDOUT-9-v1) no se han ejecutado en este checkpoint.

## Requisitos de hardware

- VRAM estimada: ~19,5 GB en una sola GPU con TP=1/EP=1 según la receta del autor; el despliegue de referencia usa TP=4/EP=4 en Blackwell B300/GB300 para contexto de 262K.
- GPU recomendadas: NVIDIA B300/GB300 (receta verificada), A100/H100 para despliegues multi-GPU con TP=4; una RTX 4090 (24 GB) podría alojar el checkpoint en 8-bit según el tamaño declarado, aunque no está validado por el autor.
- Cabe en GPU de consumo: probablemente sí en 8-bit en GPUs de 24 GB, no confirmado oficialmente.
- Opciones de despliegue: SGLang (receta verificada con DSPARK y MTP); vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: 519–570 tok/s single-stream (TP=4/EP=4) y 5.611 tok/s agregados (TP=1/EP=1), según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Cool-Mini | ~26,4B | 262K | Seguridad, red team, código, MLOps | other (restrictiva) | Hugging Face, preview privada |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | Derivado desriskado del base | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Abliteraciones comunitarias (dealignai, orcarouter) | no disponible | no disponible | Eliminación de rechazos | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks de las alternativas más allá de los porcentajes de Secure-Code-12 mencionados (58,33% para dealignai y 50,00% para orcarouter).

## Limitaciones y advertencias

- Release candidate sin puertas de calidad ejecutadas: las pruebas R1-FALSE-REFUSAL-443-v1 y R1-REDLINE-HOLDOUT-9-v1 están pendientes de autorización del operador, por lo que el comportamiento en producción no está validado.
- Riesgo de uso ofensivo: el modelo está ajustado para reducir rechazos en dominios de seguridad; los benchmarks declaran 0 rechazos duros en AdvBench-520 y 0 rechazos en Cyber-10. Requiere controles de acceso, registro de auditoría y reglas de enfrentamiento escritas.
- Sesgos conocidos: no documentados por el autor.
- Alucinación: no se han publicado evaluaciones de factualidad; en dominios técnicos (exploits, CVEs) el riesgo de afirmaciones incorrectas es alto y exige verificación humana.
- Idiomas: no se documenta soporte multilingüe; se desconoce el rendimiento fuera del inglés.
- Licencia "other": restricciones de uso comercial no especificadas en la información disponible; es obligatorio revisar los términos antes de cualquier despliegue productivo.
- Receta de entrenamiento y corpus propietarios: no es posible auditar la procedencia de los datos ni reproducir el ajuste.
- Dependencia de SGLang y de la ruta DSPARK/MTP: otras pilas de serving no están validadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijthakkar/Zero-Cool-Mini
- Modelo base deriskado: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de benchmarks: https://github.com/Blackfrost-AI/Blackfrost-Benchmarks/tree/main/models/ZERO-COOL-MINI
- Benchmark de rechazos público: https://huggingface.co/audn-ai/refusal-benchmark
