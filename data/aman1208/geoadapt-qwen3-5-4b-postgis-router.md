# aman1208/GeoAdapt-Qwen3.5-4B-PostGIS-Router

## Resumen

GeoAdapt-Qwen3.5-4B-PostGIS-Router (también denominado GeoAdapt-Planner) es un adaptador LoRA publicado por el usuario aman1208 sobre el modelo base Qwen/Qwen3.5-4B, especializado en planificación geoespacial estructurada. El modelo convierte instrucciones en lenguaje natural en salida JSON estricta que contiene consultas PostGIS (EPSG:4326), planes de enrutamiento inteligente con conciencia de riesgos y llamadas a herramientas MCP con control de permisos. Se ha desarrollado en el marco de la Adaptive Intelligence Challenge mediante la plataforma Adaption (Adaptive Data y AutoScientist).

El problema que aborda es el de los errores sistemáticos de los modelos generalistas de 3B a 8B parámetros en microservicios PostGIS y de enrutamiento predictivo: confundir unidades esféricas y planares al no aplicar el cast `::geography`, intercambiar los ejes de coordenadas (latitud/longitud frente a longitud/latitud), omitir filtros de visibilidad por tenant (RBAC) y ejecutar operaciones de escritura sin confirmación o sin adaptar la ruta a riesgos detectados por visión por computador.

El modelo base Qwen3.5-4B aporta 4B parámetros y una ventana de contexto de 262K tokens, según la model card. El adaptador se distribuye en formato PEFT/safetensors (0,2 GB de repositorio) bajo licencia Apache-2.0, lo que permite uso comercial y autoalojamiento. Su relevancia actual radica en que ofrece un planificador compacto y de baja latencia como componente desacoplado para plataformas geoespaciales de pila completa (3D, visión por computador y PostGIS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=64, dropout=0,05, 3 épocas, learning rate 2e-4 con schedule coseno, módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj) sobre el checkpoint Qwen/Qwen3.5-4B. El entrenamiento se realizó con Adaption AutoScientist en modo instrucción, con 2 iteraciones, objetivo de win rate de 0,88 y 250 filas de aumento por dominio; la ejecución registró 2/2 iteraciones completadas y un mejor win rate de 0,6579. La cooptimización conjunta ajustó los pesos de la mezcla de instrucciones y los hiperparámetros de SFT/alineación para maximizar la validez del esquema JSON estricto, la precisión de `::geography` en EPSG:4326 y el cumplimiento de las barreras de RBAC.

El conjunto de datos se preparó con el pipeline Adaptive Data (seed=42) y contiene 1.200 ejemplos estratificados (1.079 de entrenamiento y 121 de test reservado) basados en un esquema de producción que integra PostGIS, OSRM/LSTM/XGBoost y 3D Gaussian Splatting. La composición es la siguiente: consultas de proximidad y buffer esférico en PostGIS (28 %), joins espaciales de bounding box y multitable (24 %), planes de enrutamiento inteligente con conciencia de riesgos (22 %), llamadas a herramientas MCP que preservan permisos (18 %) y rechazos ante inyección SQL y exfiltración (8 %). La salida se valida con Pydantic v2 (esquema GeoIntelligenceOutput) y un verificador estático de AST de PostGIS e invariantes RBAC.

## Capacidades

- Generación de SQL espacial PostGIS en EPSG:4326 con cast correcto a `::geography` (ST_DWithin, ST_Distance, ST_Intersects, ST_MakeEnvelope).
- Normalización de coordenadas y corrección del orden de ejes (latitud/longitud) a partir de prompts en lenguaje natural.
- Planificación de enrutamiento inteligente con selección dinámica entre `lowest_predicted_eta` y `balanced_eta_risk` (peso de riesgo alfa entre 0 y 5) según señales de peligro de SegFormer/YOLO.
- Llamada a herramientas MCP (tool calling) con lista de permitidos para lectura (`search_locations`, `get_3dgs_job_status`, `list_vision_models`, `query_platform_docs`) y propuestas de escritura sujetas a confirmación (`create_geo_feature`, `submit_3dgs_job`).
- Aplicación de filtros de visibilidad por tenant (RBAC) en consultas multiusuario sobre `geo_features`.
- Rechazo de ataques adversarios: inyecciones DROP/DELETE, encadenamiento de sentencias con `;`, sondeo de tablas de hashes de contraseñas, elusión de RBAC y exfiltración de secretos o prompts.
- Salida JSON de objeto único verificada contra un esquema Pydantic v2, apta para consumo programático.
- Capacidades multilingües: únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Consultas geoespaciales en lenguaje natural sobre PostGIS: el modelo traduce peticiones como "restaurantes a menos de 1 km de esta coordenada" a SQL con `ST_DWithin(...::geography, radius_m)`, evitando el error de interpretar metros como grados y devolviendo resultados acotados en lugar de todo el planeta.
- Enrutamiento predictivo con conciencia de riesgos: en un servicio de rutas que recibe telemetría de SegFormer/YOLO sobre inundaciones u obstáculos, el modelo cambia automáticamente de `lowest_predicted_eta` a `balanced_eta_risk` con un peso de riesgo ajustado, integrándose en el pipeline de planificación sin lógica ad hoc.
- Agentes MCP para plataformas geoespaciales: el modelo emite llamadas a herramientas con distinción entre lectura permitida y escritura que exige `requires_confirmation: true`, lo que permite construir agentes que consultan estado de trabajos 3DGS o buscan ubicaciones sin riesgo de mutaciones no autorizadas.
- Asistente de consultas multiusuario con RBAC: en un portal con datos de distintos propietarios, el modelo inserta el filtro `(gf.visibility = 'public' OR gf.owner_id = :viewer_id)` en cada consulta, reduciendo fugas de datos entre tenants en entornos con muchos usuarios.
- Generación de joins espaciales para análisis de corredores: el modelo construye consultas con `ST_MakeEnvelope(..., 4326)` y buffers sobre `saved_routes` (`route_geom::geography`) para calcular intersecciones con características cercanas a una ruta guardada, útil en herramientas de análisis de movilidad.
- Validación y barrera de seguridad en pipelines de datos: el modelo actúa como filtro previo que rechaza prompts con inyección SQL o intentos de exfiltración antes de que lleguen a la base de datos, complementando el verificador estático de AST.
- Planificación de trabajos de reconstrucción 3D: el modelo consulta el estado de `reconstruction_jobs` mediante joins espaciales y propone el envío de nuevos trabajos con confirmación explícita, encajando en flujos de trabajo de fotogrametría o Gaussian Splatting.

## Benchmarks y rendimiento

La model card incluye una sección de evaluación reproducible con `scripts/eval_single_gpu_colab.py` sobre 121 prompts de test reservado (`data/eval.jsonl`), comparando el modelo base Qwen/Qwen3.5-4B con el modelo ajustado. Sin embargo, la tabla de resultados está truncada en la información disponible: solo se muestran las cabeceras (Metric, Base Model, Fine-Tuned Model (Adaption), Delta) sin filas de datos. El único dato numérico de rendimiento disponible es el mejor win rate de AutoScientist (0,6579) registrado durante el entrenamiento.

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 4B en precisión completa se estiman del orden de 8-10 GB, y en cuantización de 4 bits aproximadamente 3-4 GB, aunque estos valores no están confirmados en la documentación.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (4B), cabría esperar compatibilidad con GPU de consumo como RTX 4090 o RTX 3090, pero no se documenta.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 4B, aunque no se confirma en la información disponible.
- Opciones de despliegue: no disponible. Al ser un adaptador PEFT sobre Qwen3.5-4B, requeriría cargar el modelo base más el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ajustado (la tabla de benchmarks está truncada), por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, se compara con el modelo base y con alternativas de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| GeoAdapt-Qwen3.5-4B-PostGIS-Router | 4B (adaptador LoRA) | 262K | Apache-2.0 | PostGIS, enrutamiento, MCP |
| Qwen/Qwen3.5-4B (base) | 4B | 262K | Apache-2.0 | Uso general |
| Alternativas de 4B para SQL/agentes | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables específicos de la misma categoría (planificadores geoespaciales PostGIS de 4B) con datos de rendimiento publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado únicamente en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: la salida se valida con Pydantic v2 y un verificador estático de AST, pero no se documenta la tasa de fallos del esquema en el test reservado (la tabla de benchmarks está truncada).
- Limitaciones de contexto o idioma: el modelo solo soporta inglés; el contexto de 262K corresponde al modelo base y no se confirma que el adaptador lo aproveche plenamente.
- Restricciones de licencia: Apache-2.0 permite uso comercial y autoalojamiento, pero conviene verificar las obligaciones de atribución y la licencia del modelo base.
- Caveats para producción: el mejor win rate de AutoScientist fue 0,6579, por debajo del objetivo de 0,88, lo que sugiere que la cooptimización no alcanzó el umbral deseado; además, el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción. El adaptador requiere cargar el modelo base Qwen3.5-4B, lo que añade complejidad de despliegue. No se documentan opciones de cuantización ni integraciones con motores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/aman1208/GeoAdapt-Qwen3.5-4B-PostGIS-Router
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: custom-geoadapt-postgis-smart-routing-sft-v1 (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
