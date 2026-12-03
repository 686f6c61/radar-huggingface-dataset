# mradermacher/granite-4.2-3b-HTML-GGUF

## Resumen

`mradermacher/granite-4.2-3b-HTML-GGUF` es la version cuantizada en formato GGUF del modelo `wesjos/granite-4.2-3b-HTML`, un ajuste fino (full fine-tune) del modelo base IBM Granite 4.2 de 3.000 millones de parametros, especializado en la generacion de tarjetas HTML y en tareas de razonamiento con modo "thinking". El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants en Hugging Face, y distribuye el modelo en once variantes que van desde Q2_K (1,6 GB) hasta f16 (7,4 GB), lo que permite ejecutarlo en hardware muy modesto.

El modelo hereda la arquitectura transformer decoder-only de la familia Granite 4.x de IBM, con 3.659.737.600 parametros totales segun los pesos en safetensors. Su interes practico reside en que combina un tamano reducido (apto para GPU de consumo y CPU) con un entrenamiento supervisado orientado a generar HTML estructurado, algo poco comun en modelos de esta escala, y mantiene la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial.

La relevancia actual del modelo es doble: por un lado, demuestra que los ajustes finos especializados de modelos pequenos siguen siendo utiles frente a modelos generalistas mas grandes; por otro, la disponibilidad de cuantizaciones GGUF listas para llama.cpp y Ollama lo convierte en una opcion accesible para prototipos locales de generacion de interfaces o contenido web. No obstante, la informacion publicada por el autor es muy escasa y no se han divulgado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia IBM Granite 4.x) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 3.700 millones de parametros, derivado de IBM Granite 4.2 (3B). El autor del modelo base, `wesjos`, realizo un full fine-tune (entrenamiento completo de todos los pesos, no LoRA) sobre el modelo Granite 4.2-3B, segun indican las etiquetas `full-finetune` y `sft` de la model card. El ajuste esta orientado a la generacion de tarjetas HTML (`html-card`) y a tareas con modo de razonamiento explicito (`thinking`).

No se dispone de informacion publicada sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF no incluye detalles sobre el proceso de entrenamiento, y la informacion de busqueda web disponible no contiene resultados relevantes sobre este modelo. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, orientada a tareas de generacion y estructuracion de contenido.
- Generacion de tarjetas HTML: capacidad principal del ajuste fino, segun la etiqueta `html-card`.
- Modo de razonamiento explicito (`thinking`), que permite separar el proceso de razonamiento de la respuesta final.
- Capacidades multilingues limitadas a ingles y chino (`en`, `zh`).
- Compatible con endpoints de inferencia (`endpoints_compatible`), lo que facilita su despliegue en servicios gestionados.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades de vision o audio: no disponible en la informacion publicada.

## Casos de uso

- Generacion de tarjetas HTML en prototipos web: el modelo puede producir fragmentos de HTML estructurado a partir de una descripcion, lo que permite generar vistas previas de componentes de interfaz en herramientas de diseno o entornos de desarrollo de bajo codigo.
- Asistencia en la creacion de plantillas de correo o boletines: dado su entrenamiento en HTML, puede generar estructuras de correo con tablas y estilos en linea, utiles para equipos de marketing que trabajan con contenido repetitivo.
- Despliegue local en equipos sin GPU dedicada: con las cuantizaciones Q4_K_M (2,3 GB) o Q5_K_M (2,7 GB), el modelo puede ejecutarse en CPU mediante llama.cpp u Ollama, lo que lo hace adecuado para entornos de desarrollo con recursos limitados.
- Prototipado rapido de asistentes conversacionales: su tamano reducido permite iterar sobre prompts y flujos conversacionales en local antes de escalar a modelos mayores, manteniendo la licencia Apache 2.0 para uso comercial.
- Generacion de documentacion tecnica con estructuracion HTML: el modelo puede convertir descripciones en tablas y secciones HTML, util para pipelines de documentacion automatizada.
- Educacion e investigacion: su tamano y disponibilidad en GGUF lo convierten en un banco de pruebas asequible para estudiar el efecto del ajuste fino especializado en modelos de 3B y para experimentos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB y 4,5 GB segun cuantizacion (Q4_K_M: 2,3 GB; Q5_K_M: 2,7 GB; Q6_K: 3,1 GB; Q8_0: 4,0 GB; f16: 7,4 GB).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4/Q5; una RTX 4090 o A100 no aporta ventajas significativas dado el tamano del modelo, salvo por mayor throughput en lotes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-HTML (este modelo) | 3,66 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste fino especializado en HTML y thinking |
| IBM Granite 4.2-3B (base) | ~3 B | no disponible | Apache 2.0 | safetensors | Modelo generalista del que deriva |
| Qwen2.5-3B | 3,09 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa generalista multilingue con contexto documentado |
| Llama 3.2-3B | 3,21 B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista con contexto largo, licencia con restricciones |

La comparativa se limita a parametros y licencia, ya que no hay datos de rendimiento publicados para este modelo. Qwen2.5-3B y Llama 3.2-3B son las alternativas mas directas por tamano, pero ninguna de las dos esta especializada en generacion de HTML.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, evaluaciones de seguridad ni pruebas de alucinacion para este ajuste fino.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- La longitud de contexto no esta especificada, lo que impide garantizar su comportamiento en conversaciones largas o documentos extensos.
- Al ser un ajuste fino especializado en HTML, puede degradar su rendimiento en tareas generales de razonamiento o codigo frente al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del ajuste ni sobre posibles problemas de copyright en el contenido HTML generado.
- El modelo base `wesjos/granite-4.2-3b-HTML` tiene muy poca traccion (1 like, 1.795 descargas en el GGUF), por lo que la comunidad y el soporte son practicamente inexistentes.
- No hay informacion sobre el dataset de ajuste fino, lo que impide evaluar posibles sesgos de dominio o contaminacion de datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/granite-4.2-3b-HTML-GGUF
- Modelo base: https://huggingface.co/wesjos/granite-4.2-3b-HTML
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#granite-4.2-3b-HTML-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
