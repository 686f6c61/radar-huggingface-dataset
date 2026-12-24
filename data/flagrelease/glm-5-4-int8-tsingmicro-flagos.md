# FlagRelease/GLM-5.4-INT8-tsingmicro-FlagOS

## Resumen

GLM-5.4 es el modelo insignia de Zhipu (Zhongzhi), una familia de modelos de lenguaje de gran escala. Esta ficha concreta corresponde a la adaptación publicada por la comunidad FlagOS de Zhongzhi en el repositorio `FlagRelease/GLM-5.4-INT8-tsingmicro-FlagOS`: una versión cuantizada a INT8 del modelo, empaquetada para su despliegue sobre aceleradores Tsingmicro TX8110 mediante el stack de software FlagOS.

El modelo se presenta como el primero de Zhipu en adoptar una arquitectura Loop Transformer recurrente: ejecuta dos rondas de cómputo recurrente sobre las 28 capas intermedias de la red para aumentar la profundidad computacional efectiva sin incrementar el número de parámetros. Según la documentación de Zhipu, GLM-5.4 alcanza la capacidad intelectual de un modelo de escala 2–3T con un tamaño de parámetros de 750B.

La relevancia de esta publicación es doble: por un lado, la arquitectura recurrente Loop Transformer como alternativa a la escalada pura de parámetros; por otro, la adaptación "Day 0" a hardware no NVIDIA (Tsingmicro, Hygon, Moore Threads, Huawei Ascend), que facilita el despliegue privado y la inferencia a gran escala en plataformas de cómputo alternativas. El repositorio ocupa 767,7 GB, coherente con el formato INT8 de un modelo de 750B de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer recurrente (transformer con computo recurrente en las 28 capas intermedias) |
| Parametros totales | 750B (750 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (formato `compressed-tensors`) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `compressed-tensors`; tag `glm_loop`) |

## Arquitectura y entrenamiento

GLM-5.4 emplea una arquitectura Loop Transformer recurrente. En lugar de apilar más capas, el modelo ejecuta dos rondas de cómputo recurrente sobre las 28 capas intermedias, de modo que la profundidad computacional efectiva aumenta sin elevar el recuento de parámetros. Zhipu afirma que este diseño permite alcanzar una capacidad comparable a modelos de 2–3T con 750B de parámetros. El tag `glm_loop` del repositorio confirma el uso de este esquema.

La model card de esta adaptación no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documenta el método de cuantización INT8 más allá del uso de `compressed-tensors`. La capa de valor añadido de este repositorio es la de sistema: el stack FlagOS (FlagScale para orquestación distribuida, FlagGems como biblioteca de operadores en Triton, FlagCX para comunicación y FlagTree como compilador unificado) permite ejecutar el modelo sobre aceleradores Tsingmicro TX8110 sin reescritura específica, mediante una imagen Docker con vLLM 0.32.0 y Raise 1.4.0 preconfiguradas.

## Capacidades

- Generación de texto y razonamiento general en chino e inglés.
- Generación de código y programación visual: según la model card, el modelo puede escribir código y llamar herramientas profesionales para tareas complejas.
- Capacidades de visión: la documentación menciona "entendimiento visual" y "programación visual" (visual programming, visual recreation), lo que indica soporte multimodal aunque la especificación exacta no se detalla.
- Soporte para tareas de horizonte largo (long-horizon tasks) en escenarios de coding.
- Aplicaciones de creación de vídeo, desarrollo de juegos, modelado 3D y diseño mecánico mediante generación de código y llamada a herramientas.
- Integración con clientes de chat vía AnythingLLM según la guía de la model card.
- Tool calling / function calling: la model card menciona explícitamente la llamada a herramientas profesionales, aunque no detalla el formato ni la API.
- Capacidades multilingües limitadas, según los tags, a chino e inglés.
- Modo de razonamiento extendido o "thinking": no disponible en la información proporcionada.

## Casos de uso

- Programación visual asistida: el modelo puede generar código que renderiza escenas, interfaces o animaciones; la model card cita resultados destacados en "visual programming" y "visual recreation" dentro de un benchmark de 200 casos. Es adecuado para prototipado rápido de UIs y visualizaciones generadas por código.
- Creación de contenido de vídeo por código: al combinar generación de código con llamada a herramientas, el modelo puede orquestar pipelines de renderizado o edición de vídeo. Es relevante por su capacidad declarada de escribir código y ejecutar herramientas especializadas.
- Desarrollo de juegos independiente: generación de lógica de juego, scripts de motor y sistemas de escenas a partir de descripciones en lenguaje natural; el modelo está orientado a tareas de horizonte largo, lo que encaja con proyectos de varias fases.
- Modelado 3D y diseño mecánico: generación de scripts paramétricos (por ejemplo, para herramientas CAD) a partir de requisitos; encaja con la combinación de código y entendimiento visual del modelo.
- Despliegue privado en hardware no NVIDIA: gracias a la imagen FlagOS-Tsingmicro y a la compatibilidad con plataformas como Ascend 910C, Hygon y Moore Threads, el modelo puede ejecutarse en centros de datos con aceleradores alternativos, útil para entornos con requisitos de soberanía o coste energético.
- Servicios de inferencia a gran escala (Token Factory): la adaptación está orientada a despliegues comerciales de inferencia; la cuantización INT8 reduce el requisito de memoria frente a BF16, lo que facilita servir un modelo de 750B en clústeres de 32 aceleradores.
- Asistente de chat en entorno empresarial: la guía de AnythingLLM permite desplegar el modelo como backend de conversación para preguntas y respuestas en chino e inglés con contexto gestionado por el parser del cliente.

## Benchmarks y rendimiento

La model card menciona de forma cualitativa que GLM-5.4 "logró resultados destacados en programación visual, recreación visual y tareas de horizonte largo" en un benchmark propio de 200 casos de coding. Sin embargo, no se proporcionan cifras concretas ni una tabla comparativa con modelos de referencia. La adaptación tampoco publica resultados de rendimiento frente al stack nativo, más allá de indicar que se realizó una "validación de consistencia" en benchmarks públicos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización INT8, los 750B de parámetros requieren del orden de 750 GB de memoria sólo para los pesos; en la práctica, se necesita un clúster. El despliegue documentado utiliza tensor parallelism de 32 (script `test_glm54_tp32.py`) sobre 32 tarjetas TX8110.
- GPU recomendadas (hardware de la adaptación): Tsingmicro TX8110 x 32, con driver `Tsm_driver_0.30279.6` y sistema Ubuntu 22.04.4 LTS.
- Otros aceleradores mencionados por la comunidad FlagOS: Huawei Ascend 910C (edición Token Factory), Hygon y Moore Threads; no se detallan configuraciones para NVIDIA en esta ficha.
- Cabe en GPU de consumo: no. El tamaño del modelo (750B en INT8) exige despliegue multi-nodo o multi-tarjeta de centro de datos.
- Opciones de despliegue: imagen Docker de FlagOS con vLLM 0.32.0 y Raise 1.4.0; la guía arranca un servidor de inferencia offline mediante `test_glm54_tp32.py`. No se documenta soporte de llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. Tampoco se indica el rendimiento de la versión INT8 frente a la original en el stack nativo.

## Comparativa con modelos similares

La información disponible no permite identificar alternativas directas con la misma combinación de arquitectura recurrente, escala de 750B y adaptación a aceleradores Tsingmicro/FlagOS. La comparativa frente a modelos comparables (misma categoría o mismo tamaño) no está disponible en la información proporcionada.

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (esta ficha, INT8-Tsingmicro-FlagOS) | 750B | Loop Transformer recurrente | no disponible | apache-2.0 | Hugging Face y ModelScope vía FlagRelease |
| Alternativas comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta análisis de sesgo. El entrenamiento probablemente refleja sesgos de datos en chino e inglés; se recomienda evaluación previa en contextos sensibles.
- Riesgo de alucinación: no se reportan tasas de alucinación. Como modelo de generación de código y uso de herramientas, puede producir llamadas plausibles pero incorrectas a herramientas.
- Limitaciones de idioma: los tags indican soporte únicamente de chino e inglés. No se garantiza un rendimiento fiable en castellano ni en otros idiomas.
- Licencia: apache-2.0 permite uso comercial y modificación, con obligación de conservar avisos de atribución. Debe verificarse igualmente la condición de la cuantización publicada por FlagRelease.
- Recursos: el modelo no es viable en hardware de consumo; el repositorio de 767,7 GB requiere infraestructura de almacenamiento y red importante.
- Soporte de hardware: la adaptación está probada con TX8110 y stack FlagOS versionado de forma específica (vLLM 0.32.0, Raise 1.4.0). Usar otra versión o placa puede romper la compatibilidad.
- Documentación escasa: no se detallan la longitud de contexto, el método de cuantización ni los datos de entrenamiento, lo que dificulta evaluar la calidad y la seguridad del modelo.
- Las etiquetas de razonamiento o modos especiales no están documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-INT8-tsingmicro-FlagOS
- Descarga vía ModelScope: `modelscope download --model FlagRelease/GLM-5.4-INT8-tsingmicro-FlagOS`
- Imagen Docker: harbor.baai.ac.cn/flagrelease-public/glm5.4-tsingmicro001-gems5.5.0-treenone-cx0.1.0-plugin0.0.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt213-raisa1.4.0-x64-v5.6.3.1112:202612070302
- AnythingLLM: https://anythingllm.com/
- Triton (dependencia de FlagGems): https://github.com/openai/triton
- FlagOS / FlagScale / FlagGems / FlagCX / FlagTree: mencionados en la model card, sin URL directa en la información disponible.
- Modelo base de Zhipu (GLM-5.4): no se proporciona URL en la información disponible.
