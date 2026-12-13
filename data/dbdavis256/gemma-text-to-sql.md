# dbdavis256/gemma-text-to-sql

## Resumen

`dbdavis256/gemma-text-to-sql` es un adaptador LoRA publicado en Hugging Face por el usuario dbdavis256 sobre el modelo base `google/gemma-4-E2B`. Su proposito concreto es la traduccion de preguntas en ingles a consultas SQL, con un sesgo tematico hacia dominios de ciberseguridad, ya que fue entrenado con el subconjunto de ciberseguridad del dataset sintetico Gretel text-to-SQL. No se trata de un modelo completo, sino de pesos de adaptador que requieren cargar el modelo base para funcionar.

El modelo resuelve el problema clasico de text-to-SQL: dado un esquema de base de datos y una pregunta en lenguaje natural, generar la sentencia SQL correspondiente. La eleccion de un modelo base pequeno de la familia Gemma 4 (variante E2B) sugiere un objetivo de despliegue ligero, aunque la model card no proporciona detalles sobre la arquitectura interna del base ni sobre el numero exacto de parametros.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con una evaluacion puramente manual. Es util como ejemplo de fine-tuning QLoRA con TRL sobre Gemma 4 para una tarea vertical, pero no debe considerarse un modelo listo para produccion sin una evaluacion exhaustiva previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base: google/gemma-4-E2B) |
| Parametros totales | no disponible (adaptador LoRA; el base es Gemma 4 E2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base cargado en 4-bit durante el entrenamiento (QLoRA); cuantizaciones de inferencia no documentadas |
| Idiomas soportados | Ingles (entrenado y evaluado en ingles; no se declaran otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante supervised fine-tuning (SFT) con la libreria TRL, usando QLoRA: el modelo base `google/gemma-4-E2B` se carga en precision de 4 bits y sus pesos permanecen congelados, mientras que solo se actualizan los pesos del adaptador LoRA. Las versiones de framework declaradas son TRL 1.20.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. El repositorio ocupa 4,9 GB, coherente con un adaptador que acompana a un base de varios miles de millones de parametros.

Los datos de entrenamiento provienen del subconjunto de ciberseguridad del dataset sintetico `philschmid/gretel-synthetic-text-to-sql`. La model card no especifica el numero de ejemplos, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El prompt de entrenamiento sigue un formato de chat con un mensaje de sistema que define al modelo como traductor text-to-SQL y un mensaje de usuario que encapsula el esquema entre etiquetas SCHEMA y la pregunta entre etiquetas USER_QUERY. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en ingles y un esquema de base de datos proporcionado en el prompt.
- Especializacion en dominios de ciberseguridad (el dataset de entrenamiento es el subconjunto de ciberseguridad de Gretel).
- Manejo de esquemas con multiples tablas y columnas, incluyendo funciones de agregacion como COUNT y COUNT DISTINCT, segun el ejemplo de la model card.
- Soporte de conversacion por roles (system y user) mediante la API de chat de Transformers.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues no declaradas: el entrenamiento y la evaluacion son exclusivamente en ingles.

## Casos de uso

- Generacion de consultas de analitica de amenazas: dado un esquema de tabla `threat_intelligence` con columnas de IP, dominio y fuente, el modelo traduce preguntas como "cuantas IP unicas hay" a SQL con COUNT DISTINCT. Es adecuado por su entrenamiento especifico en el subconjunto de ciberseguridad del dataset Gretel.
- Asistente interno para analistas SOC: el modelo puede convertir preguntas en lenguaje natural sobre logs o indicadores en consultas SQL ejecutables contra un data lake de seguridad, reduciendo la barrera de SQL para perfiles junior.
- Prototipado rapido de interfaces de consulta: integrado en un cuadro de busqueda en lenguaje natural sobre una base de datos de eventos, el adaptador genera la sentencia que luego se valida y ejecuta. Su tamano reducido (base E2B) facilita el despliegue en entornos con recursos limitados.
- Generacion de SQL en pipelines de enriquecimiento de datos: el modelo puede producir consultas de agregacion para resumir datasets de inteligencia antes de pasarlos a etapas posteriores de un pipeline ETL.
- Educacion y formacion en SQL: como herramienta de demostracion de traduccion natural a SQL en dominios de seguridad, mostrando al alumno la consulta generada y permitiendo compararla con la referencia.
- Base para fine-tuning adicional: al ser un adaptador LoRA sobre Gemma 4 E2B, sirve como punto de partida para ajustar la tarea text-to-SQL a otros dominios (finanzas, salud) con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobacion manual (spot check) con un esquema de ejemplo, en la que el modelo genero una consulta con COUNT DISTINCT sobre las columnas `ip_address` y `domain`. El autor senala que la consulta de referencia del dataset agrupaba por `source` y que el modelo interpreto la pregunta como un total global, lo que evidencia una desviacion semantica respecto a la referencia. No se reporta execution accuracy sobre el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Al tratarse de un adaptador sobre Gemma 4 E2B, el requisito depende del base; con cuantizacion en 4 bits y un base de pocos miles de millones de parametros, es plausible que quepa en GPUs de consumo, pero no hay cifras confirmadas.
- GPU recomendadas: no disponibles. Por el perfil del base, cabria esperar viabilidad en RTX 3090, RTX 4090 y GPUs de datacenter como A100 o H100, pero sin datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base y el uso de QLoRA, aunque no esta confirmado.
- Opciones de despliegue: la model card usa la API `pipeline` de Transformers con `device_map="auto"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbdavis256/gemma-text-to-sql | Adaptador sobre Gemma 4 E2B | no disponible | Text-to-SQL en ciberseguridad | no disponible | Hugging Face (0 descargas) |
| philschmid/gretel-synthetic-text-to-sql (dataset) | no aplica | no aplica | Dataset de entrenamiento | no disponible | Hugging Face |
| google/gemma-4-E2B (base) | no disponible | no disponible | Modelo generalista | no disponible | Hugging Face |

No se dispone de informacion suficiente para comparar con otros adaptadores text-to-SQL de la misma categoria (por ejemplo, variantes sobre CodeLlama o sobre modelos de la familia Qwen) sin inventar datos. La comparativa se limita al modelo base y al dataset de origen.

## Limitaciones y advertencias

- Sin resultados de benchmarks publicados: la unica evaluacion es un spot check manual, insuficiente para estimar la calidad real en produccion.
- Riesgo de alucinacion y desviacion semantica: el ejemplo de la model card muestra que el modelo puede interpretar mal la intencion de la pregunta (total global frente a agrupacion por `source`), generando SQL sintacticamente valido pero semanticamente incorrecto.
- Restriccion a ingles: no se declaran capacidades multilingues; las preguntas en castellano no estan soportadas por el entrenamiento.
- Dominio estrecho: entrenado sobre el subconjunto de ciberseguridad de Gretel, por lo que su rendimiento fuera de ese dominio es incierto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Gemma 4 E2B y del adaptador antes de cualquier despliegue.
- Riesgo de sesgo: al derivar de un dataset sintetico, puede reproducir los sesgos de generacion del dataset original.
- Advertencia del autor: revisar el SQL generado en cuanto a esquema, dialecto y logica antes de ejecutarlo.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dbdavis256/gemma-text-to-sql
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Dataset de entrenamiento: https://huggingface.co/datasets/philschmid/gretel-synthetic-text-to-sql
- Libreria TRL: https://github.com/huggingface/trl
