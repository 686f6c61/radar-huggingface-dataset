# iamaakar/ministral3-3b-asl-lingo-sft

## Resumen

Ministral3-3B-ASL-Lingo-SFT es un ajuste fino supervisado (SFT) del modelo Mistral AI Ministral-3-3B-Instruct-2512-BF16, publicado por el usuario iamaakar en Hugging Face. El modelo se ha entrenado para actuar como la primera etapa de una arquitectura en dos fases orientada a la generacion de lengua de signos americana (ASL): traduce frases y conceptos en ingles a programas linguisticos ASL concisos, codificados mediante las etiquetas gloss y nmm (non-manual markers, es decir, marcadores no manuales como expresiones faciales). Estos programas se pasan despues a un segundo modelo, un renderizador neuronal congelado denominado ASLFlowPoseGenerator v2, que genera movimiento articulado de un puppet ASL de 123 puntos a 60 FPS.

El modelo se ha entrenado con la herramienta White Circle Halo 1.3.0 (comando halo launch sft) sobre Hugging Face Jobs, utilizando una GPU H200 durante aproximadamente 4231,6 segundos, en el marco de la competicion White Circle Halo Post-Training Competition, en la categoria ft-mistral. El dataset de entrenamiento es iamaakar/asl-lingo-sft-v1, propiedad del mismo autor.

Con 3.849.090.048 parametros y un tamano de repositorio de 7,7 GB, se trata de un modelo compacto orientado a una tarea muy especifica dentro del procesamiento de lengua de signos. Su relevancia radica en la propuesta de separar la generacion linguistica (este modelo) de la sintesis de movimiento (el renderizador), un enfoque poco comun que puede facilitar la trazabilidad y la edicion de la produccion signada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, ajuste fino del base Ministral-3-3B-Instruct-2512-BF16) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el modelo base; el repo contiene safetensors) |
| Idiomas soportados | no disponible (entrada en ingles segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI con aproximadamente 3,85 mil millones de parametros. Sobre esta base se aplica un ajuste fino supervisado (SFT) con la herramienta White Circle Halo 1.3.0, ejecutado en Hugging Face Jobs sobre una GPU H200 durante 4231,6 segundos. El dataset utilizado es iamaakar/asl-lingo-sft-v1, aunque la model card no detalla su composicion, numero de tokens ni proceso de curacion.

La innovacion principal no reside en la arquitectura del modelo en si, sino en su rol dentro de un pipeline en dos etapas: este checkpoint se encarga de la traduccion de ingles a programas linguisticos ASL con etiquetas gloss y nmm, mientras que un segundo modelo congelado (ASLFlowPoseGenerator v2, un DiT-1D de flujo rectificado de 57M de parametros con decodificador WholeBody fsq_v9_clean) convierte esos programas en movimiento articulado. No se documenta el uso de RLHF o DPO, ni detalles sobre el preentrenamiento adicional.

## Capacidades

- Traduccion de frases y conceptos en ingles a programas linguisticos ASL estructurados con etiquetas gloss y nmm.
- Generacion de marcadores no manuales (nmm) asociados a la produccion signada.
- Produccion de salida estructurada consumible por un renderizador neuronal externo (ASLFlowPoseGenerator v2).
- Generacion de texto heredada del modelo base Ministral-3-3B-Instruct (no verificada en este ajuste).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card solo menciona entrada en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de programas linguisticos ASL para animacion: el modelo recibe una frase en ingles y devuelve un programa con etiquetas gloss y nmm que alimenta al renderizador ASLFlowPoseGenerator v2, que produce movimiento articulado a 60 FPS en aproximadamente 16 ms por clip.
- Investigacion en traduccion automatica de lengua de signos: sirve como modulo linguistico intermedio evaluable de forma aislada, separando la calidad de la traduccion de la calidad del renderizado.
- Prototipado de avatares signantes: al ser un modelo de 3,8B parametros, puede desplegarse en entornos de desarrollo con recursos moderados para iterar sobre la capa linguistica del pipeline.
- Educacion y aprendizaje de ASL: permite generar representaciones gloss y nmm de frases para comparar con producciones humanas o como material de estudio.
- Benchmarking de competiciones de post-entrenamiento: el checkpoint documenta un flujo reproducible (Halo 1.3.0 sobre H200) util para comparar estrategias de SFT en tareas especializadas.
- Edicion y depuracion de producciones signadas: al generar texto estructurado (gloss y nmm), un desarrollador puede inspeccionar y corregir la salida linguistica antes de renderizar, algo imposible con pipelines end-to-end opacos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,85B parametros, en BF16 se situaria en torno a 8 GB de pesos, y en cuantizaciones de 8 o 4 bits podria reducirse aproximadamente a la mitad o a un cuarto, respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probable en GPUs con 8-16 GB de VRAM en cuantizacion, aunque no esta documentado por el autor.
- Opciones de despliegue: no disponible; al ser un modelo Mistral 3 en safetensors, es compatible en principio con frameworks que soporten dicha arquitectura (vLLM, TGI, llama.cpp, Ollama), pero no se confirma en la model card.
- Latencia y throughput: no disponibles para este modelo; el renderizador asociado reporta aproximadamente 16 ms por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/ministral3-3b-asl-lingo-sft | 3,85B | no disponible | Traduccion ingles a programas ASL (gloss y nmm) | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3,85B | no disponible | Instruccion general | no disponible | Hugging Face |
| ASLFlowPoseGenerator v2 (segunda etapa del pipeline) | 57M | no disponible | Renderizado de movimiento ASL | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su utilidad fuera del pipeline de traduccion a ASL es limitada y no esta evaluada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de traduccion ni de fidelidad linguistica ASL.
- Dataset de entrenamiento no documentado: se desconoce su tamano, composicion y posibles sesgos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir etiquetas gloss o nmm incorrectas o inventadas, especialmente en frases fuera de distribucion.
- Dependencia de un segundo modelo propietario o no publicado (ASLFlowPoseGenerator v2) para obtener la salida final en movimiento.
- Idiomas: la model card solo menciona entrada en ingles; no se documenta soporte multilingue.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaakar/ministral3-3b-asl-lingo-sft
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/iamaakar/asl-lingo-sft-v1
- Herramienta de entrenamiento White Circle Halo: no disponible
- Repositorio de ASLFlowPoseGenerator v2: no disponible
- Paper o blog asociado: no disponible
