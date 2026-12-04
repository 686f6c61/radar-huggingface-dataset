# mradermacher/kouman-edge-1b-GGUF

## Resumen

Kouman Edge 1B es un modelo de lenguaje de aproximadamente 1.236 millones de parametros (1,2B) desarrollado por Tree AI Lab, un laboratorio vinculado a Costa de Marfil. El modelo esta disenado especificamente para despliegue en el borde (edge AI) y dispositivos moviles, con un enfoque claro en el soporte de lenguas minoritarias de Africa Occidental: baoule (bci) y dioula (dyu), junto con frances e ingles. La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo con llama.cpp en hardware de bajos recursos.

El modelo resuelve un problema concreto de inclusion linguistica: la mayoria de los LLM disponibles estan dominados por ingles y chino, con una representacion marginal de lenguas africanas. Kouman Edge 1B se posiciona como una alternativa ligera y local para comunidades, investigadores y desarrolladores que necesitan procesamiento de lenguaje natural en baoule o dioula sin depender de infraestructura en la nube.

La relevancia actual del modelo radica en su combinacion de tamano reducido (apto para moviles), soporte de lenguas de bajos recursos y una licencia restrictiva que limita el uso comercial sin autorizacion explicita. Es un caso representativo de la tendencia hacia modelos especializados y regionales frente a los modelos generalistas de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta en la informacion disponible) |
| Parametros totales | 1.235.814.432 (aprox. 1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | baoule (bci), dioula (dyu), frances (fr), ingles (en) |
| Licencia | kouman-license-1.0 (uso no comercial; uso comercial requiere licencia de Tree AI Lab) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer compatible con la libreria transformers. El modelo base es Tree-AI-lab/kouman-1.0-edge-1B, y esta version es una cuantizacion GGUF estatica realizada por mradermacher. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

El diseno "edge" sugiere optimizaciones para inferencia en dispositivos con recursos limitados, aunque no se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF permite reducir el modelo hasta 0,7 GB en Q2_K, lo que facilita su ejecucion en moviles y sistemas embebidos mediante llama.cpp.

## Capacidades

- Generacion de texto conversacional en baoule, dioula, frances e ingles.
- Procesamiento de lenguaje natural en lenguas africanas de bajos recursos (baoule, dioula), un nicho poco cubierto por modelos generalistas.
- Inferencia local en dispositivos de borde (moviles, Raspberry Pi, portatiles de gama baja) gracias a su tamano reducido y cuantizacion GGUF.
- Soporte de conversaciones multi-turno (el tag "conversational" aparece en la informacion del modelo).
- Compatibilidad con llama.cpp y ecosistema GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente en lenguas locales: el modelo puede gestionar conversaciones en baoule o dioula para servicios publicos o comercios en Costa de Marfil, alli donde los modelos generalistas no ofrecen cobertura linguistica.
- Traduccion asistida frances-dioula/baoule: util para ONGs, administraciones y medios de comunicacion que necesitan traducir contenidos a lenguas locales con un modelo que cabe en un movil.
- Educacion en zonas con conectividad limitada: despliegue en dispositivos Android o Raspberry Pi para tutoria basica en lengua materna sin conexion a internet.
- Investigacion linguistica: generacion de corpus sinteticos y analisis de estructuras en baoule y dioula para proyectos academicos de documentacion de lenguas minoritarias.
- Prototipado rapido en edge AI: desarrolladores que quieran experimentar con LLM en moviles pueden usar las cuantizaciones Q4_K_S o Q4_K_M (0,9 GB) con llama.cpp en un telefono de gama media.
- Asistentes de voz offline en comunidades rurales: integrado con un motor de reconocimiento de voz local, el modelo puede ofrecer respuestas en lengua local sin depender de la nube.
- Evaluacion de modelos multilingues: sirve como referencia para comparar el rendimiento de LLM grandes frente a modelos pequenos especializados en lenguas africanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (Q2_K) y 2,6 GB (f16), pasando por 0,9 GB (Q4_K_M) y 1,4 GB (Q8_0).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 2-4 GB de VRAM es suficiente (GTX 1050, RTX 3050, integradas modernas).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en la mayoria de moviles de gama media-alta.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), y cualquier runtime compatible con GGUF. Para el modelo base en transformers, se puede usar la libreria transformers estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 1,2B en Q4_K_M en CPU moderna se espera un throughput del orden de decenas de tokens por segundo, pero no se confirma con datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kouman Edge 1B | 1,2B | no disponible | bci, dyu, fr, en | kouman-license-1.0 (no comercial) | GGUF, safetensors |
| Qwen2.5-1.5B | 1,5B | 32K (tipico) | multilingue amplio (sin bci/dyu) | Apache 2.0 | GGUF, safetensors |
| Llama 3.2 1B | 1,2B | 128K | multilingue (sin bci/dyu) | Llama 3.2 Community License | GGUF, safetensors |
| Gemma 2 2B | 2,6B | 8K | multilingue (sin bci/dyu) | Gemma Terms of Use | GGUF, safetensors |

La ventaja diferencial de Kouman Edge 1B es el soporte nativo de baoule y dioula, ausente en los modelos comparables. Su desventaja principal es la licencia restrictiva (no comercial) frente a Apache 2.0 de Qwen o la licencia de Llama, mas permisiva para uso comercial. En tamano y requisitos de hardware es comparable a Llama 3.2 1B y Qwen2.5-1.5B.

## Limitaciones y advertencias

- Licencia restrictiva: la Kouman License 1.0 solo permite uso personal, de investigacion o educacion. Cualquier uso comercial o el alojamiento del modelo para terceros (API, SaaS, chatbot), incluso gratuito, requiere una licencia comercial de Tree AI Lab.
- El acceso al modelo base esta sujeto a un formulario gated con aceptacion de la licencia Kouman y la licencia comunitaria de Llama de Meta, lo que sugiere que el modelo base podria derivar de la arquitectura Llama.
- Riesgo de alucinacion: al ser un modelo de 1,2B, la coherencia factual y la robustez en razonamiento son limitadas en comparacion con modelos de mayor tamano.
- Cobertura limitada de contexto: no se documenta la longitud de contexto; en modelos de este tamano suele ser reducida, lo que limita conversaciones largas.
- Idiomas: fuera de bci, dyu, fr y en, el rendimiento no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; los datos de entrenamiento en lenguas minoritarias pueden estar desequilibrados.
- Produccion: la licencia y el tamano reducido lo hacen poco adecuado para tareas de alta precision sin validacion humana; el uso en produccion comercial requiere negociacion de licencia.
- La cuantizacion GGUF de mradermacher es una redistribucion; la responsabilidad sobre la calidad del modelo base recae en Tree AI Lab.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/kouman-edge-1b-GGUF
- Modelo base: https://huggingface.co/Tree-AI-lab/kouman-1.0-edge-1B
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/kouman-edge-1b-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#kouman-edge-1b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
