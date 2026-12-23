# mradermacher/Euphoria-27B-GGUF

## Resumen

Euphoria-27B-GGUF es la distribucion en formato GGUF del modelo Euphoria-27B, desarrollado por ProjectEuphoria y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 26.895.998.464 parametros (aproximadamente 27B) especializado en escritura creativa, segun indican sus etiquetas de continued-pretraining, reinforcement-learning y rubric-guided-rl. El modelo base esta publicado en el repositorio ProjectEuphoria/Euphoria-27B y esta orientado a tareas de generacion creativa en ingles.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas en GGUF listas para ejecucion local con llama.cpp y herramientas compatibles, con un rango de cuantizaciones que va desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), lo que permite desplegar el modelo en hardware de consumo con las cuantizaciones mas bajas. El repositorio incluye tambien archivos mmproj (Q8_0 y f16) que actuan como suplemento multimodal.

La informacion disponible sobre arquitectura, contexto, licencia y datos de entrenamiento es limitada: la model card del cuantizador es una plantilla estandar de mradermacher que no detalla estos aspectos, y no se han publicado resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de tipo transformer segun la libreria transformers; detalles no especificados) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |
| Tamano del repositorio | 189,8 GB |
| Modelo base | ProjectEuphoria/Euphoria-27B |
| Pipeline | reinforcement-learning |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de detalles especificos sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que se trata de un modelo de aproximadamente 27B parametros, con pipeline de reinforcement-learning y etiquetas que apuntan a continued-pretraining, reinforcement-learning y rubric-guided-rl, lo que sugiere un entrenamiento en fases que incluye preentrenamiento continuado y ajuste mediante aprendizaje por refuerzo guiado por rubricas.

Los datasets referenciados en la model card son Euphoria-Writing-Corpus-70M y Euphoria-Creative-Writing-Reasoning-SFT-300k, ambos de ProjectEuphoria. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO mas alla de la mencion al reinforcement learning y al rubric-guided RL. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a escritura creativa, segun las etiquetas creative-writing y los datasets de escritura creativa referenciados.
- Razonamiento aplicado a escritura creativa, segun el dataset Euphoria-Creative-Writing-Reasoning-SFT-300k.
- Conversacion multi-turno (etiqueta conversational en los metadatos del Hub).
- Capacidades multimodales potenciales: el repositorio incluye archivos mmproj (Q8_0 y f16) descritos como multi-modal supplement, aunque no se detalla que modalidades cubre.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta especializado en escritura creativa mediante preentrenamiento continuado sobre un corpus de escritura (Euphoria-Writing-Corpus-70M), por lo que es adecuado para redactar relatos, dialogos y desarrollo de personajes en ingles.
- Asistencia a escritores en fase de borrador: con las cuantizaciones Q4_K_M o Q5_K_M (16,9 y 19,5 GB) puede ejecutarse localmente para generar y revisar borradores de forma iterativa sin depender de servicios en la nube.
- Generacion de contenido creativo en pipelines editoriales: la disponibilidad de GGUF permite integrar el modelo en flujos con llama.cpp para produccion de textos en lote en ingles.
- Experimentacion en investigacion sobre RL guiado por rubricas: el modelo sirve como referencia para estudiar el efecto de rubric-guided RL en calidad creativa, dado su pipeline de reinforcement-learning.
- Prototipado de asistentes conversacionales en ingles: la etiqueta conversational y la compatibilidad con endpoints permiten desplegarlo como backend de chat en entornos de prueba.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 11 cuantizaciones distintas del mismo modelo, lo que facilita medir el impacto de la cuantizacion en calidad y rendimiento en tareas creativas.
- Despliegue en hardware de consumo: las versiones Q2_K a Q4_K_S (11,2 a 15,7 GB) permiten ejecutar el modelo en GPU de consumo con 16 GB o mas de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, sin contar overhead de contexto): Q2_K 11,2 GB; Q3_K_S 12,2 GB; Q3_K_M 13,6 GB; Q3_K_L 14,9 GB; IQ4_XS 15,6 GB; Q4_K_S 15,7 GB; Q4_K_M 16,9 GB; Q5_K_S 18,8 GB; Q5_K_M 19,5 GB; Q6_K 22,2 GB; Q8_0 28,7 GB.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, las cuantizaciones Q4 requieren aproximadamente 16-17 GB de VRAM, lo que encaja con GPU de consumo de 24 GB (por ejemplo, RTX 4090) o superiores; las versiones Q6_K y Q8_0 requieren 22-29 GB, propias de GPU profesionales como A100 o H100.
- Cabe en GPU de consumo: si, con las cuantizaciones Q2_K a Q4_K_M en GPU de 16-24 GB de VRAM; las cuantizaciones Q5 y superiores requieren mas memoria.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, entre otras compatibles con el formato); el modelo base es compatible con transformers. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con modelos alternativos de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Euphoria-27B-GGUF | 26,9B | No disponible | No disponible | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y sobre un corpus de escritura creativa, es previsible un sesgo hacia ese dominio y idioma.
- Riesgo de alucinacion: no se documenta; como modelo generativo de 27B orientado a creatividad, debe supervisarse en usos factuales.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta especificada, lo que impide garantizar conversaciones o documentos largos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse su uso comercial sin consultar el repositorio del modelo base (ProjectEuphoria/Euphoria-27B).
- Caveats para produccion: la model card del cuantizador es una plantilla generica sin documentacion tecnica del modelo; las cuantizaciones Q3_K_M estan marcadas como lower quality; los archivos mmproj son suplementos multimodales cuyo proposito exacto no se detalla; el repositorio ocupa 189,8 GB en total, lo que exige planificar el almacenamiento.
- La fecha de creacion del repositorio (2026-12-20) y el reducido numero de likes (1) sugieren un modelo poco validado por la comunidad; conviene evaluarlo con pruebas propias antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Euphoria-27B-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Euphoria-27B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Euphoria-27B-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Dataset de escritura: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT de razonamiento creativo: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
