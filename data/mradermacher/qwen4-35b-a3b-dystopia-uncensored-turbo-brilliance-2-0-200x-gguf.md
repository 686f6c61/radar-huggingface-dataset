# mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF

## Resumen

Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF es la version cuantizada en formato GGUF de un fine-tune comunitario sobre una base Qwen4 de arquitectura Mixture of Experts (MoE), publicado por DavidAU y cuantizado por mradermacher. El modelo esta orientado a usos sin filtros de contenido (etiquetas "uncensored" y "abliterated") y a un conjunto amplio de modos de instruccion y razonamiento, segun la model card.

El repositorio ocupa 413 GB e incluye 11 cuantizaciones GGUF estaticas (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) mas dos ficheros mmproj para soporte multimodal. Los metadatos del Hub declaran 56.376.690.560 parametros totales, aunque el nombre comercial del modelo indica 35B-A3B (35B totales, 3B activos), una discrepancia que conviene verificar antes de usarlo en produccion.

Su relevancia practica es limitada: se trata de un derivado experimental con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con una model card que no documenta datos de entrenamiento, contexto ni detalles arquitectonicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa transformers/bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible solo indica que se trata de un modelo de tipo Mixture of Experts (MoE) derivado de Qwen4, con etiquetas que mencionan "unsloth", "finetune" y "abliterated". No se documenta el numero de capas, dimensiones de atencion, funcion de activacion, ni si emplea atencion lineal o decodificacion especulativa.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o abliteration explicita (aunque la etiqueta "abliterated" sugiere que se elimino la direccion de rechazo del modelo base). La model card menciona "54 instruct modes", "54 low reasoning modes", "54 high reasoning modes", "54 Xhigh reasoning modes" y varios "AI Constructs" (Brainstorm, Universal Teacher, Agent, Coder, etc.), pero no explica como se implementan tecnicamente ni si son prompts predefinidos o cambios en los pesos.

## Capacidades

- Generacion de texto conversacional en 16 idiomas (arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita).
- Modos de razonamiento con etiquetas think, segun las etiquetas "thinking" y "reasoning" del repositorio.
- Soporte de tool calling y function calling (etiquetas "tools", "agents", "harness").
- Capacidades multimodales parciales: el repositorio incluye ficheros mmproj (Q8_0 y f16) para suplemento multimodal, aunque no se detalla que modalidades cubre.
- Escritura creativa y roleplaying, segun las etiquetas "creative writing", "story", "fiction", "roleplaying".
- Generacion de codigo, segun la etiqueta "coder" y el "Coder AI Construct".
- Comportamiento "uncensored" y "abliterated": el modelo ha sido modificado para reducir rechazos de contenido.

## Casos de uso

- Escritura creativa sin restricciones tematicas: el modelo esta disenado para generar ficcion y roleplaying sin los filtros habituales de los modelos alineados, lo que lo hace adecuado para proyectos literarios que aborden temas sensibles.
- Generacion de codigo en entornos de desarrollo: la etiqueta "coder" y el soporte de tool calling permiten integrarlo en asistentes de programacion, aunque la falta de benchmarks impide garantizar su calidad frente a alternativas.
- Agentes multi-paso: las etiquetas "agents" y "harness" sugieren soporte para flujos agenticos con llamadas a herramientas, util en automatizacion de tareas.
- Experimentacion en investigacion sobre alineacion y seguridad: al ser un modelo "abliterated", puede servir como caso de estudio para comparar comportamientos con y sin filtros.
- Procesamiento multilingue: con 16 idiomas declarados, puede emplearse en tareas de traduccion o generacion multilingue, aunque sin evaluacion publicada de calidad por idioma.
- Despliegue local en cuantizaciones bajas: las versiones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecutar el modelo en hardware con VRAM limitada, util para prototipos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,7 GB (Q2_K) y 60,4 GB (Q8_0) solo para los pesos; hay que anadir el espacio para el contexto KV, que no se puede estimar sin conocer la longitud de contexto.
- GPU recomendadas: para Q4_K_M (36,7 GB) se necesita al menos una GPU de 48 GB (A6000, L40S) o dos de 24 GB; para Q8_0 (60,4 GB) se requiere A100 80GB, H100 o configuracion multi-GPU.
- Cabe en consumer GPU: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) pueden caber en una RTX 4090 de 24 GB solo con offloading parcial a CPU; Q4_K_S (35,3 GB) no cabe en una sola consumer GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye ficheros mmproj para soporte multimodal en llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF | 56,4B (metadatos) / 35B-A3B (nombre) | no disponible | apache-2.0 | GGUF en Hugging Face |
| Modelo base DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x | no disponible | no disponible | apache-2.0 | transformers/bfloat16 |
| Qwen4-35B-A3B (modelo oficial de referencia) | 35B-A3B segun nomenclatura | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo al no haber benchmarks publicados.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: no hay evaluaciones publicadas que cuantifiquen la fiabilidad del modelo.
- El etiquetado "uncensored" y "abliterated" implica que el modelo puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Discrepancia entre el nombre (35B-A3B) y los metadatos del Hub (56,4B parametros totales): conviene verificar la arquitectura real antes de planificar el despliegue.
- La model card no documenta longitud de contexto, datos de entrenamiento ni detalles de la arquitectura MoE, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Aunque la licencia declarada es apache-2.0, el modelo deriva de Qwen4 y de un fine-tune comunitario; conviene revisar las condiciones del modelo base y del fine-tune original antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; la propia model card recomienda Q4_K_S o Q4_K_M como equilibrio.
- No hay cuantizaciones imatrix/weighted disponibles segun la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
