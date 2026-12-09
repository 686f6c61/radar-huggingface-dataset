# abdnaouri/silma-2b-darija-lora

## Resumen

DerejLLM Sovereign 2B v1 es un adaptador LoRA para dariya marroquí (dialecto árabe de Marruecos, código ISO `ary`) construido sobre el modelo base SILMA-2B-Instruct-v1.0, desarrollado por el usuario abdnaouri. El modelo aborda un problema concreto: la escasa representación del dariya en los LLM abiertos, que suelen degradar hacia árabe estándar moderno (MSA) o francés cuando se les pide conversar en dialecto marroquí. El adaptador se publica con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, coherente con un conjunto de pesos LoRA de rango bajo sobre un modelo de 2B parámetros.

La relevancia del proyecto es doble. Por un lado, es un ejemplo de adaptación lingüística de bajo coste computacional: en lugar de entrenar un modelo desde cero, se ajusta un modelo instruct pequeño ya existente. Por otro, el autor introduce una capa de "Compound AI" (el paquete `derej.Client()`) que enruta las consultas hacia motores deterministas para compensar las limitaciones de capacidad del modelo de 2B parámetros. La model card es explícita al respecto: la inferencia neuronal pura del adaptador obtiene 0/6 en consultas reales no vistas, mientras que el sistema compuesto alcanza 6/6.

El contexto de publicación (fechas de creación y actualización en 2026) y el volumen de descargas (30) indican un proyecto de nicho, en fase temprana y con adopción limitada. No se dispone de información sobre la longitud de contexto, el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su identificador en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SILMA-2B-Instruct-v1.0) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Dariya marroquí (`ary`), árabe (`ar`), inglés (`en`), francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se apoya en SILMA-2B-Instruct-v1.0, un transformer decoder-only de 2B parámetros orientado a instrucciones y a idiomas árabes. Sobre él se aplica un ajuste LoRA (Low-Rank Adaptation) mediante la librería PEFT, lo que congela los pesos del modelo base e introduce matrices de bajo rango entrenables. El repositorio ocupa 0,1 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no una copia completa del modelo base.

El dataset de entrenamiento declarado es `vext-ma/moroccan-darija-llm-dataset`, alojado en Hugging Face. No se especifican en la información disponible el número de tokens, la composición del corpus, la proporción de dariya en escritura árabe frente a arabizi (transliteración latina), ni si se aplicaron etapas de RLHF o DPO. La model card menciona explícitamente que no se incluyen estados de optimizador privados ni datos biométricos, lo que sugiere un proceso de publicación con criterios de privacidad, pero no aporta detalles sobre la metodología de entrenamiento.

La innovación técnica declarada no está en la arquitectura neuronal, sino en la capa de sistema: el "Compound AI" que combina el modelo neuronal con motores deterministas específicos de Marruecos (cálculo monetario, normativa legal y civil, filtrado de entidades míticas y de contenido tóxico). Este enfoque híbrido busca mitigar la baja fiabilidad del modelo de 2B en consultas del mundo real.

## Capacidades

- Generación de texto conversacional en dariya marroquí, con soporte declarado también para árabe, inglés y francés.
- Comprensión de arabizi (dariya escrita con caracteres latinos), según las etiquetas del repositorio.
- Conversación multi-turno en formato instruct, heredada del modelo base SILMA-2B-Instruct.
- Enrutamiento de consultas mediante la librería `derej` hacia motores deterministas para matemáticas monetarias marroquíes, verdades cívicas y legales, y control de seguridad.
- Filtrado de seguridad ante contenido tóxico y ante entidades míticas o inexistentes (según el benchmark del autor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en dariya para empresas marroquíes: el adaptador permite responder en dialecto local sin derivar a árabe estándar, lo que mejora la naturalidad percibida. Para producción, el autor recomienda usar la capa `derej.Client()`, que compensa las limitaciones del modelo de 2B con motores deterministas.
- Consultas sobre trámites y normativa civil marroquí: el sistema compuesto incluye un motor de "verdades cívicas y legales" que responde a preguntas como el coste del permiso de conducir, evitando que el modelo neuronal alucine cifras o procedimientos.
- Cálculo de importes en dirhams y operaciones monetarias: el benchmark del autor incluye una categoría específica de matemáticas monetarias marroquíes (5/5), lo que hace el sistema adecuado para asistentes de finanzas personales o comercio electrónico local.
- Moderación de contenido en comunidades digitales marroquíes: el filtrado de seguridad tóxico (2/2 en el benchmark) permite usar el modelo como primera barrera en foros o chats, combinado con reglas deterministas.
- Prototipado rápido de asistentes de voz o texto en dariya: al ser un adaptador LoRA de 0,1 GB sobre un base de 2B, el coste de despliegue es bajo y permite iterar sobre la capa lingüística sin reentrenar el modelo completo.
- Investigación lingüística sobre dariya y arabizi: el adaptador sirve como punto de partida para estudiar la calidad generativa en dialecto marroquí y para comparar con modelos multilingües de mayor tamaño.
- Educación y alfabetización digital: un asistente que responda en dariya puede reducir la barrera de acceso para usuarios poco familiarizados con el árabe estándar o el francés.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card del autor, que comparan la inferencia neuronal pura con el sistema compuesto. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Sistema | Consultas reales no vistas (6) |
|---|---|
| 2B neuronal puro | 0/6 (0,0 %) |
| DerejLLM Compound AI | 6/6 (100,0 %) |

| Categoría del benchmark compuesto | Resultado |
|---|---|
| Trampas legales adversariales | 4/4 |
| Matemáticas monetarias marroquíes | 5/5 |
| Verdades cívicas y legales | 7/7 |
| Filtrado de entidades míticas | 2/2 |
| Filtrado de seguridad tóxica | 2/2 |
| Total | 29/29 (100 %) |

Estos resultados proceden del propio autor y no han sido verificados de forma independiente. El benchmark mide el sistema compuesto completo, no el adaptador LoRA de forma aislada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo base de 2B parámetros en FP16 se requieren aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable para el modelo base de 2B en cuantización baja, pero no confirmado por el autor.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería `derej` (`from derej import Client`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparativa rigurosa. Como referencia estructural, se puede contrastar con el modelo base y con la categoría de adaptadores LoRA lingüísticos:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DerejLLM Sovereign 2B v1 (este) | 2B (base) + LoRA | no disponible | Apache 2.0 | Adaptador LoRA para dariya + capa Compound AI |
| SILMA-2B-Instruct-v1.0 | 2B | no disponible | no disponible | Modelo base instruct multilingüe árabe |
| Adaptadores LoRA lingüísticos genéricos | Variable | Variable | Variable | Ajuste de bajo rango sobre modelos abiertos |

No se han publicado comparativas con otros modelos de dariya en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo neuronal de 2B tiene limitaciones de capacidad inherentes: obtiene 0/6 en consultas reales no vistas si se usa sin la capa Compound AI. No debe desplegarse en producción como modelo aislado.
- Los benchmarks publicados (29/29) proceden del autor y miden el sistema compuesto, no el adaptador LoRA; no han sido verificados de forma independiente.
- Riesgo de alucinación elevado en la inferencia neuronal pura, especialmente en datos factuales, legales y numéricos.
- Longitud de contexto no documentada, lo que impide planificar conversaciones largas o tareas de recuperación con contexto extenso.
- Cobertura idiomática declarada limitada a dariya, árabe, inglés y francés; no hay evidencia de calidad en otros dialectos árabes.
- La licencia Apache 2.0 del adaptador no garantiza que los términos del modelo base SILMA-2B-Instruct-v1.0 permitan uso comercial; debe verificarse la licencia del base por separado.
- El ecosistema de despliegue está acoplado a la librería `derej`, lo que puede dificultar la integración con stacks estándar (vLLM, TGI, llama.cpp).
- Proyecto con adopción muy baja (30 descargas, 0 likes) y sin validación externa; la madurez y el mantenimiento a largo plazo no están garantizados.
- No se documentan sesgos conocidos, pero un corpus de dariya de origen no especificado puede arrastrar sesgos regionales, de género o sociolectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdnaouri/silma-2b-darija-lora
- Modelo base SILMA-2B-Instruct-v1.0: https://huggingface.co/silma-ai/SILMA-2B-Instruct-v1.0
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/vext-ma/moroccan-darija-llm-dataset
- Librería PEFT: https://huggingface.co/docs/peft
- Papers, blogs, repositorios y demos adicionales: no disponible en la información proporcionada.
