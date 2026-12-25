# ambitionmagician/drbrentallenjensen-geosteering

## Resumen

Geosteering Specialist (Demo) es un modelo de lenguaje especializado en geosteering (navegacion geologica de pozos dirigidos) desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se distribuye como un ajuste fino del modelo base SmolLM3-3B de Hugging Face, publicado en formato GGUF cuantizado (Q4_K_M) para su uso en local sin conexion.

El modelo resuelve la necesidad de consultar conceptos e interpretacion de geosteering en entornos de campo sin acceso a internet ni a servicios en la nube, funcionando en hardware convencional. El repositorio pesa 1,9 GB y el modelo base tiene 3.075.098.624 parametros.

Su relevancia actual radica en que es un ejemplo de especializacion ligera sobre un modelo abierto pequeno, distribuible en Ollama y llama.cpp, con una licencia permisiva (Apache-2.0) y una evaluacion declarada por el autor de +0,7878 F1 medio sobre el modelo base en un examen propio de geosteering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B, ajustada con adapter mergeado); no disponible el detalle de configuracion especifica |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint SmolLM3-3B de HuggingFaceTB y aplica un adapter especializado en geosteering que se fusiona (merge) en los pesos del modelo base antes de cuantizar a GGUF Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor declara una evaluacion propia: un incremento de +0,7878 en F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen held-out de geosteering compuesto por ejercicios templatizados en distribucion (templated in-distribution drills). El propio autor advierte que la puntuacion en ejercicios no constituye una garantia de rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles sobre conceptos e interpretacion de geosteering.
- Explicacion de ideas tecnicas de forma sencilla y comparacion de opciones.
- Desarrollo de ejemplos guiados (worked examples) paso a paso.
- Generacion de preguntas tipo examen o de repaso para estudio.
- Redaccion de preguntas para consultar a un experto humano.
- Uso completamente offline, sin dependencia de nube ni de cuenta de usuario.
- No se mencionan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio y repaso de geosteering en campo: el modelo permite consultar conceptos de ventana objetivo (target window) y correlacion de registros (log correlation) sin conexion, lo que resulta adecuado en entornos remotos o durante vuelos donde no hay internet.
- Formacion de personal tecnico: sirve como companero de estudio para explicar ideas, comparar alternativas de interpretacion y generar preguntas de examen antes de una certificacion.
- Generacion de preguntas para expertos: ayuda a redactar preguntas tecnicas bien formuladas que luego se trasladan a un geosteerer licenciado o a un especialista en sitio.
- Consulta rapida de referencia en perforacion dirigida: ofrece explicaciones orientativas sobre interpretaciones geologicas, siempre como apoyo y no como sustituto del criterio profesional.
- Preparacion de material didactico: puede generar ejemplos guiados y explicaciones introductorias para cursos internos de geosteering.
- Asistente offline en dispositivos de gama media: al ser un GGUF Q4_K_M de 1,9 GB, puede ejecutarse en portatiles o equipos sin GPU dedicada mediante Ollama o llama.cpp para consultas puntuales sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento aportado por el autor es el siguiente:

| Evaluacion | Modelo base | Geosteering Specialist | Diferencia |
|---|---|---|---|
| Examen held-out de geosteering (mean token-set F1) | No disponible el valor absoluto | No disponible el valor absoluto | +0,7878 |

El autor aclara que esta evaluacion corresponde a ejercicios templatizados en distribucion y no garantiza el rendimiento en aplicaciones reales de campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en cuantizacion Q4_K_M (tamano del archivo GGUF); con overhead de contexto y ejecucion en llama.cpp, el consumo real de memoria suele situarse en torno a 2,5-3,5 GB, aunque no se han publicado cifras oficiales.
- GPU recomendadas: no se especifican; el modelo esta pensado para hardware convencional y ejecucion en CPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (por ejemplo, GTX 1650 4 GB o superiores) y tambien en CPU.
- Opciones de despliegue: Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-geosteering`), llama.cpp y cualquier runner compatible con GGUF; el repositorio esta marcado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados del modelo como para establecer una comparativa cuantitativa fiable con alternativas. A continuacion se comparan caracteristicas estructurales basicas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geosteering Specialist (Demo) | 3,07 B | No disponible | Apache-2.0 | Hugging Face (GGUF) y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3,07 B | No disponible | Apache-2.0 | Hugging Face |
| Alternativas especializadas en geosteering | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno de demostracion y que "puede ser fluido y estar equivocado"; no debe usarse para decisiones operativas reales.
- No es un sustituto del juicio profesional licenciado, de la normativa vigente ni de los procedimientos de sitio; solo ofrece recomendaciones orientativas.
- Riesgo de alucinacion en un dominio tecnico especializado, agravado por el tamano reducido del modelo.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de conversaciones largas.
- La evaluacion declarada proviene de un examen interno del autor con ejercicios templatizados, no de benchmarks independientes ni de datos de campo.
- Riesgo de sobreajuste al conjunto de evaluacion en distribucion y posible degradacion fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso queda del lado del usuario.
- La version publicada es una demo gratuita; el autor menciona una version Pro de pago con un especialista mayor y biblioteca de referencia, sin publicar detalles en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geosteering
- Pagina en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geosteering
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
