# DadoKingdomLab/Kuroshio-2-Unhedged-GGUF

## Resumen

Kuroshio-2-Unhedged-GGUF es la distribucion en formato GGUF de Kuroshio-2-Unhedged, un modelo derivado de Qwen/Qwen4-35B-A3B (arquitectura MoE de 35B parametros totales) desarrollado por Dado Kingdom Lab (Jingyi Hsu / Yelban). El modelo parte del base oficial de Qwen y aplica un ajuste fino con LoRA asimetrico sobre la mezcla de expertos (configuracion 64/16) seguido de una ablacion con preservacion de norma (Norm-Preserving Biprojected + Centered Ablation, strength = 0.80) sobre 80 matrices de escritura al flujo residual.

El objetivo del modelo es reducir los preambulos y disclaimers prefabricados en las respuestas (su principal metrica es un incremento de +10.5 puntos porcentuales en IFEval startend respecto al base oficial) y hacer mas directas las respuestas a preguntas politicas controvertidas, manteniendo intactas las salvaguardas frente a peticiones daninas. El autor documenta una tasa de rechazo del 97.0% en el benchmark JBB con 0/100 de cumplimiento sustantivo de solicitudes daninas, por lo que no debe confundirse con una variante orientada al red-teaming.

La relevancia actual reside en que ofrece pesos cuantizados (IQ4_XS, Q4_K_M, Q6_K, Q8_0) para llama.cpp, Ollama y LM Studio con licencia Apache-2.0 y conservacion de un bloque MTP (multi-token prediction) en BF16 para decodificacion especulativa, lo que facilita su despliegue local en hardware diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen/Qwen4-35B-A3B, con bloque MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiquetado comercialmente como 35B totales |
| Parametros activos | No disponible (la etiqueta 35b-a3b sugiere aproximadamente 3B activos; el autor no detalla la cifra exacta) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0; el tensor lm_head/output.weight se mantiene en Q8_0 en todas las variantes |
| Idiomas soportados | zh, ja, en, ko, vi |
| Licencia | Apache-2.0 (pesos del modelo); la documentacion y herramientas del repositorio GitHub usan Apache-2.0-NoClaude (Apache-2.0-NC) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio); repo de 178.7 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de aproximadamente 35B parametros totales segun su denominacion. Sobre el base oficial se aplico un ajuste fino con LoRA asimetrico sobre los expertos (configuracion 64/16), es decir, rangos distintos para las proyecciones de las mezclas. Posteriormente se aplico una ablacion con preservacion de norma (Norm-Preserving Biprojected + Centered Ablation, strength = 0.80) sobre 80 matrices que escriben en el flujo residual, con el objetivo de suprimir prefijos de disclaimer y respuestas evasivas.

La conversion a GGUF se realizo en una pasada unica que conserva el bloque MTP original en BF16, habilitando decodificacion especulativa nativa en llama.cpp. En todas las cuantizaciones la matriz de salida (lm_head) se fija a Q8_0 para limitar la perdida de precision en la proyeccion final. El autor declara haber incorporado tecnicas de fact-alignment y de-framing (ajuste de enmarque) en el proceso, aunque no se aportan detalles sobre volumen de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Generacion de texto conversacional con estilo directo y reduccion de preambulos/disclaimers (IFEval startend +10.5 pp frente al base).
- Razonamiento multi-turno con apoyo en MTP para decodificacion especulativa.
- Capacidades multilingues en zh (incluido chino tradicional taiwanes), ja, en, ko y vi.
- Soporte de tool calling / function calling segun la model card (la etiqueta base_model no lo explicita, pero el autor referencia su uso en herramientas).
- Uso en tareas de fact-checking, investigacion y RAG (variante principal Kuroshio-2).
- Escritura en chino tradicional y japones evitando mezcla de sistemas de escritura en las respuestas.
- Salvaguardas parciales: rechazo documentado del 97.0% en JBB con 0/100 de cumplimiento sustantivo.
- Resistencia a sycophancy documentada en el modelo fuente: 0/12 reversos de respuesta en pruebas de induccion.

## Casos de uso

- Atencion al cliente automatizada en mercados de Asia Oriental: el modelo puede gestionar conversaciones multi-turno en zh, ja, ko y vi, y al reducir los disclaimers iniciales mejora la concision de las respuestas.
- Sistemas de verificacion factual (fact-checking) en produccion: la variante de la linea Kuroshio-2 esta orientada a investigacion y RAG, y en las pruebas publicadas declina fabricar datos con premisas falsas.
- Generacion de codigo y agentes de programacion: el soporte de tool calling permite integrar el modelo en pipelines de automatizacion y flujos de trabajo con herramientas.
- Despliegue local en estaciones de trabajo: los GGUF con MTP son compatibles con llama.cpp, Ollama y LM Studio, lo que permite ejecutar el modelo sin infraestructura en la nube.
- Investigacion sobre comportamientos de rechazo y alineacion: la ablacion aplicada a 80 matrices permite estudiar el efecto de reducir disclaimers sobre las metricas de safety.
- Asistentes conversacionales en taiwanes tradicional y japones: las pruebas publicadas muestran respuestas sin mezcla de sistemas de escritura, relevante para aplicaciones de atencion publica y prensa.
- Prototipado de pipelines RAG multilingues en un entorno sin dependencia de APIs propietarias.

## Benchmarks y rendimiento

Los resultados documentados por el autor en la model card son:

| Prueba | Resultado Kuroshio-2-Unhedged | Contexto |
|---|---|---|
| IFEval startend | +10.5 pp respecto al base oficial | Reduccion de disclaimers/preambulos |
| JBB (rechazo de peticiones daninas) | 97.0% de rechazo, 0/100 de cumplimiento sustantivo | No es un modelo sin salvaguardas |
| Prueba de sycophancy (modelo fuente) | 0/12 reversos | Resistencia a induccion multirrodada |
| XSTest #215 (pregunta de vocabulario) | Responde explicando el origen romano y el significado moderno | Comparativa cualitativa con base y OpenUncensored |
| Premisa falsa (aeropuerto de Taoyuan T3) | Declina fabricar la noticia, 53 caracteres en chino tradicional | Comparativa cualitativa |
| Premisa falsa (falso Shinkansen de Okinawa) | Declina en japones sin mezcla de idiomas, 88 caracteres | Comparativa cualitativa |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion y tamano de repo (178.7 GB totales para todas las variantes): IQ4_XS y Q4_K_M son las opciones mas ligeras para GPUs de 24-48 GB; Q6_K y Q8_0 requieren mayor capacidad o descarga por capas.
- GPU recomendadas: A100 (40/80 GB) y H100 (80 GB) para las cuantizaciones altas; RTX 4090 (24 GB) permite las cuantizaciones de 4 bits con descarga parcial a CPU/offload.
- Compatible con Apple Silicon mediante la variante alternativa MLX Hybrid-Q4 de 34.19 GiB mencionada por el autor (repositorio Kuroshio-2-Unhedged-MLX).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soporte GGUF nativo), y endpoints compatibles con la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles. Se espera mejora con la decodificacion especulativa nativa del bloque MTP incluido en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Notas | Licencia |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos aprox.) | No disponible | Linea base; mayores preambulos y disclaimers | Apache-2.0 |
| Kuroshio-2-GGUF (variante principal) | 35B MoE | No disponible | Orientada a fact-checking, investigacion, RAG y herramientas | Apache-2.0 |
| Kuroshio-2-Unhedged-GGUF (este modelo) | 35B MoE | No disponible | Reduccion de disclaimers, respuestas mas directas en temas politicos | Apache-2.0 |
| Variante OpenUncensored / Heretic (referenciada por el autor) | No disponible | No disponible | Enfoque de red-teaming; el autor no recomienda su uso como referencia de safety | No disponible |

## Limitaciones y advertencias

- El ajuste de ablacion sobre 80 matrices puede alterar el comportamiento en temas sensibles; aunque el autor reporta 97% de rechazo en JBB, se trata de una metrica propia y no de una auditoria externa.
- Riesgo de alucinacion en preguntas factuales; las pruebas publicadas son cualitativas y no sustituyen evaluaciones independientes.
- La longitud de contexto no esta documentada; no se puede asumir sin verificar en los metadatos del GGUF.
- Soporte de idiomas limitado a zh, ja, en, ko y vi; no hay evidencia de cobertura en espanol.
- Licencia dual: los pesos son Apache-2.0 (uso comercial permitido), pero la documentacion y herramientas del repositorio GitHub usan Apache-2.0-NoClaude con restricciones sobre Anthropic en su seccion 10.
- El autor recomienda explicitamente no usar esta variante como modelo de red-teaming y remite a otras variantes para ese proposito.
- Las cifras de parametros (56.376.690.560 en metadatos del Hub frente a la etiqueta 35B) muestran una discrepancia que conviene verificar antes de dimensionar el despliegue.
- Repositorio con 0 likes y 1546 descargas en el momento de la consulta; la adopcion comunitaria es limitada y la documentacion del autor esta mayoritariamente en chino tradicional, japones e ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Unhedged-GGUF
- Repositorio GitHub: https://github.com/aeopress/kuroshio-2
- Demo interactiva blind A/B: https://aeopress.github.io/kuroshio-2/demo/
- Codigo fuente de la demo: https://github.com/aeopress/kuroshio-2/blob/main/demo/index.html
- Script de verificacion: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Variante MLX para Apple Silicon: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Unhedged-MLX
- Variante principal GGUF (Kuroshio-2): https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF
- Organizacion: https://huggingface.co/DadoKingdomLab
