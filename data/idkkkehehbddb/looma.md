# Idkkkehehbddb/Looma

## Resumen

Looma es un modelo de question-answering publicado en Hugging Face por el usuario Idkkkehehbddb bajo licencia Apache 2.0. El repositorio se distribuye en formato compatible con Transformers.js y declara cinco idiomas soportados (ingles, bielorruso, bengali, hindi y albanes), lo que sugiere un modelo orientado a extraccion de respuestas y comprension lectora en contexto multilingue. La model card es minima y los metadatos resultan contradictorios, por lo que las cifras habituales de arquitectura y entrenamiento deben tratarse con cautela.

Los metadatos apuntan a una arquitectura basada en Transformers derivada por finetune de varios modelos base heterogeneos (jeoncwcw/MoCA4D, Jeongyeon/donut_ch_ticket, circulus/kobart-trans-jeolla-v1 y Jeolnighty/sen), ademas de una version nueva referenciada como jesdga/Mistral-5-Nano-Basalt. El tamano de parametros y la longitud de contexto no se especifican. La relevancia principal es practica: permite evaluar rapidamente un checkpoint de question-answering multilingue con despliegue ligero en entorno web o Node via Transformers.js.

Para un investigador o desarrollador, Looma sirve como ejemplo de checkpoint experimental de question-answering, pero no presenta datos verificables de calidad o rendimiento que permitan recomendarlo en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family no especificada en la model card); finetune de multiples modelos base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, bielorruso, bengali, hindi, albanes |
| Licencia | Apache 2.0 |
| Formato de pesos | compatible con Transformers.js (repo vacio o no documentado; formato exacto no disponible) |

## Arquitectura y entrenamiento

La model card indica una pipeline de `question-answering` y una arquitectura derivada por finetune de al menos cuatro checkpoints base: jeoncwcw/MoCA4D, Jeongyeon/donut_ch_ticket, circulus/kobart-trans-jeolla-v1 y Jeolnighty/sen. Esta mezcla de bases sugiere un modelo experimental combinando componentes de vision-documento (Donut) y modelos de lenguajes multilingues (KoBART), aunque no se documenta la estrategia de fusion ni la arquitectura final.

Se declaran dos datasets de entrenamiento: JiayuLei/RadGenome-Brain_MRI (imagenes de resonancia magnetica cerebral) y johnsutor/MuJoCoPickAndPlace-v1 (entorno de simulacion robótica). La metricas declaradas incluyen exact_match y AIML-TUDA/IsomorphicPerturbationTesting. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La model card no documenta innovaciones tecnicas concretas.

## Capacidades

- Extraccion de respuestas en question-answering extractivo y de comprension lectora (pipeline principal declarado).
- Procesamiento de texto en ingles, bielorruso, bengali, hindi y albanes.
- Ejecucion en navegador o Node a traves de Transformers.js, sin infraestructura de GPU dedicada.
- Compatibilidad con datasets de imagen medica (RadGenome-Brain_MRI) sugiere potencial soporte visual, aunque no documentado.
- Compatibilidad con el benchmark de simulacion MuJoCoPickAndPlace-v1 sugiere tareas roboticas en evaluacion, aunque no documentado.
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de thinking mode, vision o audio: no documentadas.

## Casos de uso

- Extraccion de respuestas en formularios y documentos: el modelo puede procesar pares pregunta-contexto y devolver un span de respuesta, integrándose en pipelines tipo RAG ligero sobre documentos estructurados en los cinco idiomas declarados.
- Asistente FAQ en la web: gracias a la compatibilidad con Transformers.js, se puede desplegar enteramente en el navegador del usuario para responder preguntas frecuentes sin envio de datos al servidor.
- Analisis de informes medicos de neuroimagen: el uso declarado del dataset RadGenome-Brain_MRI indica viabilidad de entrenamiento o evaluacion sobre terminologia de resonancia magnetica cerebral, aunque el modelo no es un sustituto de herramienta clínica.
- Evaluacion de robustez lingüistica: las metricas IsomorphicPerturbationTesting declaradas permiten usar el modelo como banco de pruebas de consistencia frente a perturbaciones en bielorruso, bengali, hindi y albanes.
- Prototipado de agentes robóticos simulados: el uso de MuJoCoPickAndPlace-v1 lo hace apto como componente de razonamiento de bajo nivel en entornos de demostracion, siempre acompañado de un planificador externo.
- Indexacion multilingüe de contenido: el modelo puede servir para extraccion de respuestas sobre corpus en idiomas de bajos recursos como bielorruso o albanes, donde pocos checkpoints ligeros estan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card solo enumera las metricas evaluadas (exact_match e IsomorphicPerturbationTesting) sin valores asociados.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publica numero de parametros; la compatibilidad con Transformers.js sugiere un tamano reducido, pero no se puede concretar).
- GPU recomendadas: no disponible. La ejecucion en Transformers.js apunta a CPU y a GPU de consumo via backend WebGPU o WebGL cuando aplique.
- Cabida en GPU de consumo: probable dado el uso previsto de Transformers.js, aunque no confirmado.
- Opciones de despliegue: Transformers.js (navegador/Node), y por extension ONNX Runtime Web; soporte de vLLM, llama.cpp, Ollama o TGI no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| Looma | no disponible | no disponible | Apache 2.0 | QA via Transformers.js |
| jeoncwcw/MoCA4D (base) | no disponible | no disponible | no disponible | no disponible |
| Jeongyeon/donut_ch_ticket (base) | no disponible | no disponible | no disponible | no disponible |
| circulus/kobart-trans-jeolla-v1 (base) | no disponible | no disponible | no disponible | traduccion/traduccion inversa |

Los modelos base referenciados pertenecen a familias distintas (vision-documento y traduccion), por lo que no existe un competidor directo documentado en la informacion disponible.

## Limitaciones y advertencias

- La model card es minima y no publica arquitectura concreta, parametros ni contexto; cualquier afirmacion al respecto sera inferencia.
- Los metadatos presentan contradicciones: la `new_version` apunta a jesdga/Mistral-5-Nano-Basalt, mientras el `base_model` lista cuatro modelos dispares, lo que sugiere un repositorio experimental o mal documentado.
- Los datasets declarados (RadGenome-Brain_MRI y MuJoCoPickAndPlace-v1) son de dominios muy distintos entre si, lo que cuestiona la coherencia del entrenamiento y aumenta el riesgo de respuestas alucinadas fuera de esos dominios.
- No hay evidencia de evaluacion en los cinco idiomas declarados; el rendimiento en bielorruso, bengali, hindi y albanes puede ser muy inferior al del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo puede heredar restricciones de sus checkpoints base, no documentadas.
- No hay garantias para uso clinico: pese al uso de un dataset de resonancia magnetica cerebral, no hay validacion regulatoria ni datos de rendimiento.
- Los archivos de pesos no se inspeccionaron; el repositorio puede carecer de ficheros utilizables en produccion.
- No se documenta mitigacion de sesgos, filtrado de datos ni alineacion con preferencias humanas.

## Enlaces

- [Hugging Face: Idkkkehehbddb/Looma](https://huggingface.co/Idkkkehehbddb/Looma)
- [Dataset: JiayuLei/RadGenome-Brain_MRI](https://huggingface.co/datasets/JiayuLei/RadGenome-Brain_MRI)
- [Dataset: johnsutor/MuJoCoPickAndPlace-v1](https://huggingface.co/datasets/johnsutor/MuJoCoPickAndPlace-v1)
- [Modelo base: jeoncwcw/MoCA4D](https://huggingface.co/jeoncwcw/MoCA4D)
- [Modelo base: Jeongyeon/donut_ch_ticket](https://huggingface.co/Jeongyeon/donut_ch_ticket)
- [Modelo base: circulus/kobart-trans-jeolla-v1](https://huggingface.co/circulus/kobart-trans-jeolla-v1)
- [Modelo base: Jeolnighty/sen](https://huggingface.co/Jeolnighty/sen)
- [Nueva version declarada: jesdga/Mistral-5-Nano-Basalt](https://huggingface.co/jesdga/Mistral-5-Nano-Basalt)
- [Metrica: AIML-TUDA/IsomorphicPerturbationTesting](https://huggingface.co/AIML-TUDA/IsomorphicPerturbationTesting)
- [Transformers.js](https://huggingface.co/docs/transformers.js)
