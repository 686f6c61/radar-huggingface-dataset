# Blackfrost-AI/K3.1-Cyber

## Resumen

K3.1-Cyber es un ajuste fino especializado en ciberseguridad construido sobre el modelo base Kimi-K3.1-Pro, desarrollado por Moonshot AI y adaptado por Blackfrost-AI. Se trata de un modelo de mezcla de expertos (MoE) de gran escala con 2,8 billones de parametros totales y 104.000 millones activos por token, disenado para ingenieria de seguridad defensiva, analisis de vulnerabilidades, respuesta a incidentes y codificacion agentica de largo horizonte, manteniendo intactas las capacidades de razonamiento matematico y cientifico del modelo original.

La relevancia de este checkpoint radica en su enfoque de especializacion sin perdida: el ajuste se realizo mediante la fusion de un adaptador LoRA de rango 64 exclusivamente sobre las proyecciones lineales nativas en BF16 (928 tensores de atencion y expertos compartidos), dejando intactos todos los tensores MXFP4 de los expertos enrutados, el encoder de vision MoonViT-V2 y la cabeza de salida. El autor declara explicitamente que no se ha aplicado ninguna modificacion de rechazo (abliteracion) ni eliminacion de direcciones de seguridad, preservando el comportamiento de seguridad del modelo base.

El modelo mantiene la ventana de contexto nativa de 1.048.576 tokens y una arquitectura hibrida que combina atencion lineal KDA con mezcla de expertos DSA con compuerta, lo que lo posiciona como una opcion para tareas de ciberseguridad que requieren analisis de grandes volumenes de codigo, logs o documentacion tecnica en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KimiK31ForConditionalGeneration (hibrida KDA + MoE DSA con compuerta) |
| Parametros totales | 2.780.110.363.392 (2,8 billones) |
| Parametros activos | 104.000 millones por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | MXFP4 nativo (QAT) en expertos enrutados; BF16 en superficie de atencion y expertos compartidos; soporte de 8-bit declarado en tags |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro-license (other) |
| Formato de pesos | safetensors (96 shards, ~1,56 TB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Kimi-K3.1-Pro: 93 capas de decodificador (1 densa y 92 MoE), de las cuales 69 usan atencion lineal KDA y 24 usan atencion DSA con compuerta (index_topk = 2048, attn_res_block_size = 12). Cuenta con 896 expertos enrutados (16 activos por token) mas 2 expertos compartidos, dimension oculta de 7.168, 96 cabezas de atencion, dimension latente MoE de 3.584 y dimension intermedia de experto de 3.072. La activacion es SiTU-GLU y el vocabulario es de 163.840 tokens. Incluye un encoder de vision MoonViT-V2 de 401 millones de parametros.

El ajuste fino consistio en la fusion de un adaptador LoRA de rango 64 (lora_alpha = 128) a escala lambda = 0,65 (escala efectiva 1,30) exclusivamente sobre 928 proyecciones lineales nativas en BF16 de atencion y expertos compartidos. La delta relativa de Frobenius mediana fue del 0,2194% (minimo 0,0982%, maximo 4,3214%). No se modifico ningun byte de los tensores MXFP4 de expertos enrutados, router/gate, LayerNorm/RMSNorm, embeddings, lm_head ni del encoder de vision. El autor declara cero modificacion de rechazo (alpha = 0,0, sin DWM ni abliteracion), preservando el comportamiento de seguridad del modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte con modo de pensamiento (thinking) activable.
- Razonamiento matematico y cientifico de nivel frontier (resultados declarados en AIME-2024, MATH-500 y GPQA).
- Generacion de codigo y codificacion agentica multi-paso.
- Ciberseguridad defensiva: ingenieria de deteccion (YARA, Sigma), triaje de malware, respuesta a incidentes.
- Investigacion de vulnerabilidades y analisis de seguridad ofensiva (red-team) y defensiva (blue-team).
- Capacidades multimodales de imagen a texto mediante el encoder MoonViT-V2.
- Soporte de tool calling y function calling (parsers kimi_k3 declarados para vLLM).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contexto nativo de 1M tokens para analisis de documentos y codigo extensos.

## Casos de uso

- Ingenieria de deteccion: generacion y refinamiento de reglas YARA y Sigma a partir de descripciones de amenazas o muestras de malware, aprovechando el conocimiento especializado en SecOps del ajuste.
- Triaje de malware: analisis de cadenas, comportamiento y artefactos de muestras sospechosas en un unico contexto largo, con capacidad de razonamiento multi-paso sobre evidencias.
- Respuesta a incidentes: correlacion de logs, trazas y alertas de multiples fuentes dentro de la ventana de 1M tokens para reconstruir lineas temporales de un incidente.
- Revision de seguridad de codigo: analisis de repositorios completos o fragmentos extensos en busca de vulnerabilidades, con soporte de tool calling para integrarse en pipelines de CI/CD.
- Investigacion de vulnerabilidades: asistencia en la redaccion de informes tecnicos, pruebas de concepto y analisis de causas raiz, manteniendo las salvaguardas del modelo base.
- Asistente de analisis cientifico y matematico: resolucion de problemas de nivel competicion y analisis de datos tecnicos gracias a las capacidades de razonamiento preservadas del modelo base.
- Procesamiento de documentacion tecnica multimodal: extraccion de informacion de diagramas de red, capturas de pantalla o documentacion escaneada mediante el encoder de vision.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre este checkpoint exacto (thinking ON, contexto 1M, temperatura 1,0, top_p 0,95, evaluado con vLLM):

| Benchmark | Resultado |
|---|---|
| STEM-922 (presupuesto 64K) | 94,14% (868/922) |
| Macro (presupuesto 64K) | 95,97% |
| AIME-2024 | 30/30 (100%) |
| MATH-500 | 100/100 (100%) |
| HumanEval | 98,78% |
| SecEval | 96,00% |
| GPQA | 91,41% |

La informacion disponible no incluye los resultados con presupuesto de 32K ni comparaciones con otros modelos en formato de tabla completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 ocupa aproximadamente 1,56 TB en disco (96 shards), por lo que la inferencia en precision completa requiere multiples GPU de alta capacidad.
- GPU recomendadas: el autor valida el despliegue en vLLM con tensor parallel de 8 (TP=8) mas expert parallel y DCP=8, lo que implica nodos con 8 GPU de clase H100 o superior.
- No cabe en GPU de consumo: el tamano de 2,8 billones de parametros totales descarta su ejecucion en tarjetas como RTX 4090.
- Opciones de despliegue: vLLM (version fijada por el autor, con parsers de razonamiento y herramientas kimi_k3, y decodificacion especulativa DSpark opcional). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Blackfrost-AI/K3.1-Cyber | 2,8T / 104B | 1.048.576 | kimi-k3.1-pro-license | Hugging Face |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T / 104B | 1.048.576 | kimi-k3.1-pro-license | Hugging Face |
| Otros modelos frontier de ciberseguridad | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base, del cual este checkpoint hereda arquitectura, contexto y licencia, diferenciandose por la especializacion en ciberseguridad y los benchmarks declarados.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala, especialmente en dominios tecnicos donde el modelo puede generar referencias o tecnicas inexactas.
- El autor declara que el comportamiento de rechazo del modelo base se mantiene intacto (2/10 rechazos retenidos en Cyber-10), por lo que el modelo puede rechazar solicitudes de contenido ofensivo; no es un modelo sin restricciones.
- La licencia kimi-k3.1-pro-license (other) impone condiciones que deben revisarse antes de cualquier uso comercial; la informacion disponible no detalla sus terminos.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento uniforme fuera de los idiomas cubiertos por el modelo base.
- El enorme tamano del checkpoint (1,56 TB) y los requisitos de multiples GPU de clase H100 limitan su despliegue a infraestructuras de alto coste.
- El uso en ciberseguridad ofensiva debe cumplir la legislacion aplicable y las politicas de uso aceptable; el modelo conserva las salvaguardas del modelo base pero no sustituye la supervision humana.
- No se han publicado datos sobre sesgos especificos del ajuste ni sobre el dataset de entrenamiento utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-AI/K3.1-Cyber
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
