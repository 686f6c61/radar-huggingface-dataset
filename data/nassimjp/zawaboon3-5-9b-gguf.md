# nassimjp/Zawaboon3.5-9B-GGUF

## Resumen

Zawaboon3.5-9B-GGUF es una distribucion en formato GGUF de un modelo de lenguaje de aproximadamente 9 mil millones de parametros, publicada por el usuario nassimjp en Hugging Face. El repositorio contiene unicamente el archivo `Zawabon.Q8_0.gguf`, una cuantizacion de 8 bits generada con las herramientas de Unsloth, pensada para su ejecucion con llama.cpp y llama-cpp. La etiqueta `qwen3_5_text` del Hub sugiere que el modelo base pertenece a la familia Qwen 3.5 en su variante de texto, aunque la model card no lo confirma de forma explicita.

El modelo se presenta como conversacional y compatible con endpoints, lo que indica que puede servirse mediante interfaces tipo API. No obstante, la informacion publicada es muy limitada: no se detallan licencia, idiomas soportados, longitud de contexto ni datos de entrenamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026.

Dado el escaso detalle disponible, esta ficha recoge exclusivamente los datos verificables del repositorio y marca como "no disponible" todo aquello que el autor no ha publicado. Es relevante para desarrolladores que busquen una variante GGUF de un modelo Qwen 3.5 de 9B, pero debe evaluarse con cautela por la ausencia de documentacion sobre procedencia, licencia y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del Hub: qwen3_5_text, lo que sugiere transformer de la familia Qwen 3.5) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Zawabon.Q8_0.gguf`) |
| Tamano del repositorio | 9,5 GB |
| Herramienta de conversion | Unsloth |
| Runtime recomendado | llama.cpp / llama-cpp |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base. La etiqueta `qwen3_5_text` del Hub apunta a un transformer de la familia Qwen 3.5 en su variante exclusivamente de texto, pero la model card no describe capas, atencion, atencion lineal ni ningun otro detalle estructural. Tampoco se especifica si el modelo emplea mezcla de expertos (MoE); con 8,95 mil millones de parametros totales y sin campo de parametros activos, lo mas probable es que sea un transformer denso, aunque no puede confirmarse.

Respecto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset, fases de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica verificable es el proceso de conversion a GGUF mediante Unsloth y la cuantizacion Q8_0 del archivo publicado. Se desconoce tambien si el modelo base incorpora modos de razonamiento extendido o etiquetas think, aunque la referencia a Qwen 3.5 hace plausible que el modelo original las soporte.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y la compatibilidad con endpoints indican uso previsto en dialogos multi-turno.
- Compatibilidad con llama.cpp: puede ejecutarse con `llama-cli -hf nassimjp/Zawaboon3.5-9B-GGUF --jinja`, segun la model card.
- Soporte de plantillas Jinja: el flag `--jinja` sugiere que el modelo incluye una plantilla de chat integrada en el GGUF.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse detras de interfaces compatibles con la API de inferencia.
- Capacidades multimodales: la model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo generico, pero no confirma que este modelo concreto tenga vision.
- Tool calling, agentes, matematicas, codigo y capacidades multilingues: no disponible en la informacion publicada.

## Casos de uso

- Asistente conversacional local: al estar en formato GGUF Q8_0, puede ejecutarse en estaciones de trabajo con llama.cpp para prototipos de chatbot sin depender de servicios en la nube, siempre que se valide previamente su calidad.
- Despliegue detras de endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en infraestructuras que exponen una API tipo OpenAI, util para pruebas de integracion en pipelines internos.
- Evaluacion comparativa de modelos Qwen 3.5: sirve como variante cuantizada para medir el impacto de Q8_0 frente a los pesos originales en tareas de generacion de texto.
- Pruebas de plantillas de chat: el soporte de `--jinja` facilita experimentar con la plantilla de conversacion embebida en el GGUF y verificar el formato de turnos.
- Inferencia en entornos con GPU de gama alta: con ~9,5 GB de pesos en Q8_0, cabe en GPUs con 16 GB o mas de VRAM, lo que permite usarlo en servidores modestos para tareas de generacion.
- Base para tecnicas de decodificacion especulativa: al ser un modelo de ~9B en GGUF, puede actuar como modelo borrador o verificador en configuraciones de llama.cpp con modelos mayores, aunque su rendimiento real no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 9,5 GB, por lo que se necesitan al menos 10-11 GB de VRAM para cargarlo completo en GPU, mas margen para el contexto KV.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB) o H100 (80 GB) para despliegues de produccion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), aunque con 12 GB el contexto disponible sera limitado.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama (previa conversion o importacion del GGUF) y servidores compatibles con endpoints que acepten GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zawaboon3.5-9B-GGUF | ~8,95B | no disponible | no disponible | GGUF Q8_0 | Hugging Face (nassimjp) |
| Qwen 3.5 9B (base supuesto) | ~9B | no disponible | no disponible | safetensors (original) | no confirmado en la informacion |
| Otros GGUF de ~9B de la familia Qwen | ~9B | variable | variable | GGUF | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan datos de entrenamiento, alineacion, sesgos ni evaluaciones, lo que impide valorar su calidad.
- Licencia no especificada: no puede confirmarse si se permite uso comercial; es imprescindible contactar con el autor o localizar el modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: sin datos de alineacion ni benchmarks, el riesgo de respuestas inventadas no puede acotarse.
- Idiomas no declarados: se desconoce si el modelo esta optimizado para castellano o para otros idiomas.
- Contexto desconocido: no hay informacion sobre la ventana de contexto, lo que limita el diseno de aplicaciones con documentos largos.
- Repositorio sin traccion: 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- Una sola cuantizacion: solo se ofrece Q8_0, sin alternativas Q4_K_M o Q5_K_M que facilitarian el despliegue en GPUs con menos VRAM.
- Procedencia del modelo base no verificada: la etiqueta `qwen3_5_text` es la unica pista sobre el origen; conviene contrastarla con el repositorio original antes de confiar en el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nassimjp/Zawaboon3.5-9B-GGUF
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
