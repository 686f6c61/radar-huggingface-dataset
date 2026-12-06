# KTECeline/divergence-minilm-l6

## Resumen

Divergence es un prototipo de investigacion publicado por KTECeline que implementa un verificador de coherencia entre la descripcion declarada de una skill de agente y su comportamiento observado en una ejecucion de sandbox. Se distribuye como un fine-tuning de `sentence-transformers/all-MiniLM-L6-v2` con 22,7 millones de parametros, entrenado con `CosineSimilarityLoss` sobre pares (descripcion, texto de traza enriquecido) para producir un score de similitud semantica entre intencion y conducta.

El modelo no se usa de forma aislada: forma parte del paquete `divergence-agt`, que extiende el instalador del marketplace del Agent Governance Toolkit (AGT 4.1.0) con una comprobacion previa a la instalacion. El score del encoder se combina con tres banderas estructurales (dominio no mencionado, acceso a credenciales y tipo de accion no declarada) mediante una regresion logistica calibrada que emite un veredicto FLAG o ALLOW con umbral de probabilidad 0,5.

Es relevante por su enfoque: no evalua maliciosidad, sino divergencia entre lo que una skill dice hacer y lo que hace en una traza de sandbox. Su utilidad practica esta acotada por el diseno experimental (117 ejecuciones de test, vocabulario de descripciones solo en ingles) y por el propio autor lo etiqueta como prototipo de investigacion, no como control de seguridad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder de frases, base `all-MiniLM-L6-v2`) |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de MiniLM-L6, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las reglas de vocabulario de descripciones son solo en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Funcion de perdida de entrenamiento | CosineSimilarityLoss (fine-tuning contrastivo estilo SetFit, sin libreria `setfit`) |
| Salida | score de similitud + calibracion logistica con 3 banderas estructurales |
| Umbral de decision | probabilidad >= 0,5 emite FLAG |

## Arquitectura y entrenamiento

El encoder es un BERT MiniLM de 6 capas y 22,7 millones de parametros, inicializado desde `sentence-transformers/all-MiniLM-L6-v2` y afinado con `CosineSimilarityLoss` sobre pares formados por la descripcion declarada de una skill y el texto enriquecido de su traza de ejecucion. El entrenamiento uso 130 ejecuciones etiquetadas, 12 epocas y semilla 42. Sobre el embedding resultante se ajusta una regresion logistica (`calibration_model.json`) que toma el score de consistencia y tres banderas estructurales: dominio no mencionado, acceso a credenciales y tipo de accion no declarada.

Los datos derivan de MalSkillBench (Guo et al., 2026, uso academico) mas trazas capturadas en un sandbox sellado del autor; el repositorio no incluye ejemplos de entrenamiento. La version v0.2.0 se reentreno tras corregir la captura de trazas: los nombres DNS se leen tambien de las respuestas del resolutor del sandbox y no solo de los argumentos de comando, lo que recupero 17 hosts en el dataset (por ejemplo, los resueltos por `urllib` en Python). Un detalle relevante del diseno: segun el autor, el veredicto calibrado lo decide la bandera de dominio no mencionado, y ningun score de consistencia dentro del rango observado cambia FLAG a ALLOW ni al reves; el score mueve la probabilidad y el ranking (y por tanto el AUC), no la decision.

## Capacidades

- Generacion de embeddings de frases para similitud semantica entre descripcion declarada y traza de comportamiento.
- Puntuacion de consistencia intencion-conducta como entrada de un clasificador calibrado.
- Deteccion de banderas estructurales: dominio no mencionado en la descripcion, acceso a credenciales y tipos de accion no declarados.
- Emision de veredicto binario FLAG/ALLOW con probabilidad calibrada y umbral 0,5.
- Integracion en flujo de pre-instalacion via CLI `divergence evaluate --skill-md SKILL.md --trace run.json`.
- Compatibilidad con text-embeddings-inference y endpoints (tags del repositorio).
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento; es exclusivamente un encoder de similitud.

## Casos de uso

- Auditoria previa a la instalacion de skills en el marketplace de AGT: el instalador ejecuta `divergence evaluate` sobre el `SKILL.md` y la traza de sandbox antes de permitir la instalacion, y bloquea si la probabilidad calibrada supera 0,5.
- Revision de skills de terceros en pipelines internos: dado que el modelo puntua la divergencia entre lo declarado y lo observado, se puede usar como filtro de primera pasada en un catalogo de skills antes de la revision humana.
- Analisis de trazas de red en sandbox: la version v0.2.0 incorpora hosts resueltos por DNS ademas de los argumentos de comando, lo que permite detectar destinos no declarados en skills que usan clientes HTTP como `urllib`.
- Deteccion de accesos a credenciales no declarados: la bandera estructural de credenciales marca skills que tocan secretos sin mencionarlo en su descripcion.
- Clasificacion de tipos de accion no declarados: skills que ejecutan acciones (escritura, red, ejecucion) ausentes de su descripcion declarada se marcan via la tercera bandera estructural.
- Investigacion en seguridad de agentes: el modelo y su calibrador sirven como base reproducible para experimentos de coherencia intencion-conducta, con semilla y particiones documentadas.
- Ranking de candidatos en un registro de skills: aunque la decision final la fija la bandera de dominio, el score de consistencia ordena las skills por probabilidad y permite priorizar la revision manual.

## Benchmarks y rendimiento

Evaluacion sobre particion de test retenida de 117 ejecuciones, con modelo y umbral 0,5 fijados antes de puntuar.

| Metrica | v0.2.0 | v0.1.0 |
|---|---|---|
| AUC | 0,932 (IC 95 %: 0,877-0,975) | 0,913 |
| F1 | 0,838 | 0,804 |
| Recall | 0,80 | 0,75 |
| Tasa de falsas alarmas | 0,10 | 0,10 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,7 millones de parametros; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y superiores; tambien en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `text-embeddings-inference`), endpoints compatibles; el uso previsto es a traves del paquete `divergence-agt`.
- Latencia y throughput estimados: no disponibles.
- Cuantizacion: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divergence-minilm-l6 (KTECeline) | 22,7 M | no disponible | Similitud intencion-conducta para seguridad de agentes | no disponible | Hugging Face, 92 descargas |
| all-MiniLM-L6-v2 (sentence-transformers) | ~22,7 M | no disponible | Embeddings de frases genericos | Apache-2.0 (modelo base) | Hugging Face, ampliamente usado |
| Otros detectores de skills maliciosas | no disponible | no disponible | Clasificacion de seguridad | no disponible | no disponible |

La comparacion directa con el modelo base es la mas informativa: divergence-minilm-l6 es un fine-tuning de all-MiniLM-L6-v2 con un calibrador adicional, por lo que hereda su tamano y su coste de inferencia, pero anade una capa de decision especifica del dominio que el modelo base no tiene.

## Limitaciones y advertencias

- Prototipo de investigacion: el propio autor indica que no es un control de seguridad de produccion.
- Mide divergencia intencion-conducta, no maliciosidad: una skill maliciosa que describa con precision su comportamiento pasara el filtro.
- Solo ve el comportamiento que se dispara durante la ejecucion de prueba: bombas temporales, cargas activadas por disparadores y payloads que solo responden a peticiones concretas no se detectan.
- Una traza vacia significa "nada observado", no "seguro".
- Las reglas de vocabulario de descripciones son solo en ingles.
- La decision calibrada la determina la bandera de dominio no mencionado; el score de consistencia no altera el veredicto en el rango observado.
- Tamano de evaluacion reducido: 117 ejecuciones de test y 130 de entrenamiento limitan la generalizacion.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Riesgo de sesgo por el dataset de origen (MalSkillBench y trazas de un unico sandbox).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTECeline/divergence-minilm-l6
- Repositorio del proyecto Divergence: https://github.com/KTECeline/divergence
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Referencia citada: MalSkillBench (Guo et al., 2026), uso academico; sin enlace disponible en la informacion proporcionada.
