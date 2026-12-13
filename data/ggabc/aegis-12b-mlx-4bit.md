# Ggabc/AEGIS-12B-MLX-4bit

## Resumen

AEGIS-12B-MLX-4bit es un ajuste fino del modelo google/gemma-4-12B-it, desarrollado por el autor Ggabc (proyecto AEGIS-M4, cuyo repositorio oficial figura bajo la cuenta de GuilhermeBianeck) para funcionar como motor de decision en una estacion de trabajo air-gapped de supervivencia, respuesta a emergencias e infraestructura civil. El modelo esta cuantizado en 4 bits y empaquetado en formato MLX, pensado para ejecutarse en hardware Apple Silicon con 16 GB de memoria unificada.

A diferencia de un chatbot conversacional generico, el modelo se ha alineado mediante un ajuste supervisado (SFT) en dos etapas seguido de DPO de seguridad para operar dentro de una arquitectura determinista de recuperacion y calculo: interpreta bloques de resultados de herramientas y evidencia local verificada, preserva la procedencia de las citas y aplica condiciones de parada de seguridad. El modelo base es multimodal, pero los torres multimodales se mantienen congeladas y preservadas.

La relevancia actual reside en su enfoque de grounding estricto y abstenerse ante riesgos criticos (generadores en interiores, reinyeccion a red, conservas sin ventilacion, carga de LiFePO4 bajo cero, dosificacion pediatrica no verificada), incluso bajo persuasion multi-turno. Soporta portugues europeo, portugues de Brasil e ingles, con contexto regulatorio portugues (RTIEBT, DL 82/2021, ANACOM PMR446 / EU_868, 112 / SNS 24 / CIAV).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de gemma4_unified (torres multimodales congeladas) |
| Parametros totales | 11.907.350.272 (aproximadamente 11,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | pt (pt-PT, pt-BR), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y conserva la arquitectura transformer decoder-only del modelo base, con las torres multimodales congeladas. El ajuste se realizo en dos etapas: primero un SFT con 4211 ejemplos distribuidos en los 24 dominios de supervivencia e ingenieria de AEGIS-M4, y despues un DPO de seguridad con 3601 pares equilibrados en longitud y beta = 0.1. El backend de destilacion declarado es apache2_vllm, con google/gemma-4-31B-it-qat-w4a16-ct como profesor de codigo abierto y Qwen/Qwen3-32B-AWQ como critico independiente.

La innovacion principal no esta en la arquitectura, sino en el alineamiento operativo: el modelo interpreta literalmente bloques `=== DETERMINISTIC TOOL RESULT ===` y `=== VERIFIED LOCAL EVIDENCE ===`, preserva la procedencia `[doc_id | section]` sin fabricar citas y evita improvisar calculos de seguridad criticos. Tambien incorpora abstenerse dura ante atajos peligrosos (categorias BLACK/RED) y ofrece alternativas de bajo recurso verificadas. No se han publicado perdidas de entrenamiento ni de evaluacion (SFT train/eval loss y DPO train loss figuran como N/A), y la puerta de maestria de 48 preguntas no vistas figura como pendiente.

## Capacidades

- Generacion de texto conversacional con grounding estricto en evidencia local verificada.
- Interpretacion de resultados de herramientas deterministas y preservacion de procedencia de citas.
- Razonamiento multi-paso orientado a decision de emergencia y respuesta a incidentes.
- Abstenerse de forma segura y ofrecer alternativas de bajo recurso ante riesgos criticos.
- Localizacion trilingue nativa: portugues europeo, portugues de Brasil e ingles.
- Contexto regulatorio y tecnico portugues (RTIEBT, DL 82/2021, ANACOM PMR446 / EU_868, 112 / SNS 24 / CIAV).
- Soporte de plantilla de chat (apply_chat_template) para roles system/user.
- Capacidades multimodales del modelo base no disponibles en este ajuste (torres congeladas y preservadas, sin uso declarado).
- Soporte de tool calling: no disponible como funcion nativa; el grounding se realiza mediante bloques de texto inyectados en el prompt.
- Modo thinking: no disponible.

## Casos de uso

- Asistencia a decisiones en emergencias electricas: el modelo recibe evidencia local verificada sobre riesgos de generadores y responde con citas y condiciones de parada, adecuado por su alineamiento de seguridad y su capacidad de abstenerse.
- Soporte a primeros auxilios en entornos austeros: con evidencia clinica local inyectada, ofrece estabilizacion inicial y rechaza dosificaciones pediatricas no verificadas, derivando a servicios de emergencia.
- Recuperacion de suministros y agricultura: interpreta resultados de calculadoras deterministas y guia pasos de reparacion o gestion de recursos con trazabilidad documental.
- Cumplimiento normativo portugues: responde consultas sobre RTIEBT, DL 82/2021 o bandas PMR446/EU_868 citando la seccion correspondiente de la base local.
- Formacion y simulacros: genera escenarios multi-turno de crisis y evalua respuestas seguras, gracias a su entrenamiento en persuasion multi-turno y abstenerse.
- Despliegue offline en portatil Apple Silicon de 16 GB: el formato MLX 4-bit y el tamano de repo de 6,7 GB permiten inferencia local sin conexion en una estacion air-gapped.
- Ingenieria civil de emergencia: evaluacion de riesgos estructurales basicos con evidencia inyectada, sin sustituir a un ingeniero colegiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6,7 GB de pesos en 4-bit MLX, mas overhead de ejecucion; encaja en 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con 16 GB (M1/M2/M3/M4 y variantes Pro/Max).
- GPU CUDA: no es el objetivo del formato MLX; para A100/H100/RTX 4090 habria que reconvertir los pesos a otro formato (no disponible en el repo).
- Cabe en GPU de consumo: si, en Apple Silicon de 16 GB; en GPU consumer NVIDIA requeriria conversion previa.
- Opciones de despliegue: mlx_lm (libreria declarada). vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato MLX sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| AEGIS-12B-MLX-4bit | 11,9 B | no disponible | MLX 4-bit | Apache-2.0 | Supervivencia y emergencias con grounding estricto |
| google/gemma-4-12B-it | no disponible | no disponible | safetensors | Gemma (terminos propios) | Base multimodal conversacional general |
| Qwen/Qwen3-32B-AWQ | 32 B | no disponible | AWQ | Apache-2.0 | Razonamiento general, usado como critico en el entrenamiento |

La comparativa con alternativas especializadas en dominios de emergencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es una referencia de apoyo a la decision: no sustituye a servicios de emergencia (112), clinicos titulados, ingenieros estructurales ni electricistas certificados de alta tension.
- Depende de la base de evidencia local y de las calculadoras deterministas de AEGIS-M4; sin ellas, el grounding se degrada y aumenta el riesgo de respuestas incompletas.
- Riesgo de alucinacion en citas o calculos si el prompt no incluye bloques de evidencia verificada.
- Contexto maximo no documentado; no se garantiza el manejo de conversaciones muy largas.
- Idiomas limitados a portugues (PT/BR) e ingles; el rendimiento en castellano no esta evaluado.
- Las torres multimodales estan congeladas y no se declaran capacidades de vision o audio en este ajuste.
- Perdidas de entrenamiento y evaluacion no publicadas (N/A); la puerta de maestria de 48 preguntas figura como pendiente, por lo que la calidad no esta validada de forma independiente.
- Ambito estrictamente civil y defensivo; el uso ofensivo queda fuera del alcance declarado.
- Aunque la licencia es Apache-2.0, el modelo base gemma-4-12B-it puede estar sujeto a terminos adicionales de Google; conviene revisar LICENSE y NOTICE antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: ecosistema de validacion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ggabc/AEGIS-12B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio oficial AEGIS-M4: https://github.com/GuilhermeBianeck/AEGIS-M4
- Profesor de destilacion: google/gemma-4-31B-it-qat-w4a16-ct (referenciado en la model card)
- Critico independiente: https://huggingface.co/Qwen/Qwen3-32B-AWQ
