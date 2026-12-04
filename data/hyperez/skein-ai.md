# hyperez/skein-ai

## Resumen

Skein AI es un adaptador LoRA de tipo PEFT publicado por el usuario hyperez sobre el modelo base google/gemma-4-26B-A4B-it. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a un dominio muy concreto: la respuesta a preguntas basada en documentación de mantenimiento aeronáutico. El adaptador enseña al modelo base a seguir terminología técnica de mantenimiento, a razonar siguiendo rutas de relaciones dentro de una ontología y a producir respuestas con un formato específico que incluye la ruta de evidencia.

La propuesta metodológica es lo más relevante del proyecto: el autor no entrena al modelo para memorizar hechos de mantenimiento, sino que genera los datos de entrenamiento a partir de una ontología (entidades, relaciones y restricciones) y deja que las consultas a hechos reales se resuelvan en tiempo de ejecución contra la ontología y el índice de manuales. De este modo, los hechos no quedan en los pesos y pueden actualizarse sin reentrenar. El adaptador se distribuye con licencia apache-2.0 y soporta coreano e inglés.

El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no incluye resultados de benchmarks publicados. La model card describe con detalle la pipeline de datos y despliegue (16 etapas, dos ejecutables y cuatro almacenes), pero no ofrece métricas cuantitativas de rendimiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible (depende del modelo base; el adaptador LoRA solo contiene los pesos de las matrices de bajo rango) |
| Parametros activos | No disponible con precision (el modelo base es MoE con 4B activos segun su nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona conversion del adaptador a GGUF para llama.cpp) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT (adaptador LoRA); conversion a GGUF para llama.cpp |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT convencional con PEFT sobre el modelo base Gemma 4 26B-A4B-it. La innovacion no esta en la arquitectura del adaptador, sino en la generacion de datos: los ejemplos de entrenamiento se construyen a partir de un esquema de ontologia de mantenimiento con entidades, relaciones y restricciones. El proceso genera entidades ficticias (por ejemplo, X-17 o TO-900) para evitar que el modelo memorice hechos de aeronaves o componentes reales, produce preguntas que solo se resuelven siguiendo rutas de relaciones del esquema y anota la respuesta con la ruta de evidencia recorrida (por ejemplo, X-17 → TO-900 → jefe de mantenimiento). Se anaden variantes con el orden de la evidencia mezclado y con nombres de entidades permutados, y se filtran las filas que violan las restricciones del esquema mediante validacion SHACL. Ademas, solo se conservan para entrenamiento las filas en las que el modelo actual falla incluso recibiendo la evidencia correcta en el contexto; los errores atribuibles a recuperacion o a hechos de la ontologia se corrigen en el indice o en la ontologia, no con entrenamiento.

La model card cita como referencia metodologica KG-SFT (ICLR 2025), un enfoque de generacion de datos de instrucciones a partir de grafos de conocimiento. Las restricciones de la ontologia no se incorporan a la funcion de perdida: se usan unicamente como filtro previo de calidad de los datos. El entrenamiento se ejecuta con tres semillas sobre una sola GPU, con capacidad de reanudacion desde checkpoint, y el adaptador resultante se convierte a GGUF para su uso con llama.cpp. El adaptador no entrena la capa de embeddings, lo que segun el autor evita errores de conversion.

## Capacidades

- Generacion de respuestas tecnicas de mantenimiento aeronautico fundamentadas en evidencia recuperada, con cita explicita de la ruta de relaciones.
- Razonamiento multi-paso sobre rutas de relaciones dentro de una ontologia (seguimiento de cadenas entidad-relacion-entidad).
- Formato de respuesta controlado: conclusion mas ruta de evidencia entre parentesis.
- Capacidad multilingue limitada a coreano e ingles; la model card menciona busqueda de parrafos en ingles a partir de preguntas en coreano mediante el indice de manuales.
- Integracion en un pipeline de agentes con verificacion de permisos, recuperacion de evidencia, comprobacion de respuestas y registro de auditoria (implementado en el ejecutable LLM, no en el adaptador).
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada; la orquestacion de herramientas recae en el ejecutable externo.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistencia a tecnicos de mantenimiento en cabina: el tecnico formula una pregunta sobre condiciones de sustitución de un componente y el sistema devuelve la respuesta junto con la ruta de evidencia y las referencias al manual, lo que permite verificacion inmediata por parte del revisor.
- Consulta de procedimientos con trazabilidad: al exigir que cada respuesta incluya la cadena de relaciones que la sustenta, el adaptador encaja en entornos donde la auditabilidad del razonamiento es un requisito regulatorio.
- Actualizacion de conocimiento sin reentrenamiento: cuando cambian hechos de mantenimiento, se actualiza la ontologia o el indice de manuales y el adaptador sigue siendo valido, lo que reduce el coste operativo de mantener el sistema al dia.
- Despliegue en red aislada: la arquitectura descrita (servidor GPU Windows sin internet, ejecutable ligero en el puesto del tecnico, verificacion de hashes en la instalacion) esta pensada para entornos de defensa o aviacion con requisitos de confidencialidad estrictos.
- Clasificacion y enrutado de feedback: el pipeline incluye una etapa que separa respuestas correctas, incorrectas y corregidas, y decide si el fallo corresponde a hechos, recuperacion o generacion, lo que permite priorizar correcciones sin reentrenar innecesariamente.
- Generacion de material de formacion: la metodologia de generacion de datos a partir de ontologias puede reutilizarse para crear cuestionarios y explicaciones paso a paso sobre relaciones entre componentes y procedimientos.
- Control de calidad documental: la validacion SHACL y la comprobacion de respuestas (frases sin evidencia, pasos omitidos, cifras discrepantes) permiten usar el sistema como filtro previo a la publicacion de respuestas tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 26B parametros totales y 4B activos (MoE), por lo que en cuantizacion de 4 bits se situaria en torno a 14-16 GB, y en 8 bits alrededor de 26-28 GB, aunque estas cifras son estimaciones a partir de la nomenclatura del modelo base y no datos confirmados por el autor.
- GPU recomendadas: el autor menciona entrenamiento en una sola GPU y despliegue en un servidor GPU Windows; no especifica modelos concretos. Para inferencia del modelo base cuantizado a 4 bits serian razonables GPUs consumer de gama alta (RTX 4090, 24 GB) o profesionales (A100, H100) para precisiones mayores.
- Cabe en GPU consumer: probablemente si en cuantizacion de 4 bits con GPUs de 24 GB, aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp (servidor) con adaptador GGUF; el pipeline tambien contempla un ejecutable cliente ligero y un ejecutable LLM orquestador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skein AI (hyperez/skein-ai) | Adaptador LoRA sobre Gemma 4 26B-A4B-it | No disponible | Dominio mantenimiento aeronautico con evidencia ontologica | apache-2.0 | Hugging Face (0 descargas) |
| Modelo base google/gemma-4-26B-A4B-it | 26B totales / 4B activos | No disponible | Modelo generalista MoE | No disponible en la informacion | Hugging Face |
| Alternativas de dominio aeronautico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores LoRA especializados en mantenimiento aeronautico con recuperacion basada en ontologia) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no presenta descargas ni likes, y no incluye resultados de evaluacion publicados; la madurez y el rendimiento real del adaptador no estan verificados de forma independiente.
- El adaptador esta entrenado sobre entidades ficticias; su comportamiento con nombres reales de aeronaves, componentes o manuales depende de la calidad de la ontologia y del indice desplegados en produccion, no del propio adaptador.
- Los idiomas soportados son coreano e ingles; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinacion: aunque el diseno incluye comprobacion de respuestas (frases sin evidencia, pasos omitidos, cifras discrepantes), la model card no cuantifica la tasa de error residual.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base google/gemma-4-26B-A4B-it, cuyos terminos no se detallan en la informacion proporcionada.
- El sistema completo requiere infraestructura adicional (ontologia validada, indice de manuales, ejecutables de orquestacion y auditoria); el adaptador por si solo no reproduce las garantias descritas.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni pruebas con datos reales de mantenimiento, ya que la version publica se entrena con datos sinteticos y fuentes abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/hyperez/skein-ai
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Referencia metodologica citada (KG-SFT, ICLR 2025): no disponible el enlace directo en la informacion proporcionada
- Repositorio de llama.cpp (mencionado para conversion GGUF): https://github.com/ggerganov/llama.cpp
- Documentacion de PEFT: https://huggingface.co/docs/peft
