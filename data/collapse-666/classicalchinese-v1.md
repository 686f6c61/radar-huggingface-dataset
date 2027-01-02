# collapse-666/ClassicalChinese-V1

## Resumen

ClassicalChinese-V1 es un modelo de generacion de texto de caracteres en chino clasico (wenyan) desarrollado por el usuario collapse-666. Con aproximadamente 0,075 B (74.860.032 parametros), emplea la arquitectura del decodificador de texto Muse-Glimmer, un diseno personalizado que requiere `trust_remote_code=True` para cargarse en Transformers. El modelo esta orientado a la lectura y generacion de chino clasico, tanto en tradicion simplificada como en tradicional, y su plantilla de conversacion anade automaticamente la instruccion de responder en chino clasico tradicional.

Resulta relevante por su proposito especifico y poco habitual: es un modelo muy pequeno (menos de 100 millones de parametros), entrenado a nivel de caracteres, destinado a preguntas sobre el significado de terminos y a dialogos breves en registro clasico. Su licencia AGPL-3.0 y la presencia de pesos safetensors y una variante GGUF lo hacen facilmente desplegable en CPU o GPU consumer, aunque su reducida escala impone limites claros en conocimiento moderno y razonamiento largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer (decodificador de texto, implementacion personalizada `MuseGlimmerHFForCausalLM`) |
| Parametros totales | 74.860.032 (~0,075 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 en el repo principal; variantes GGUF Q* en el repo GGUF |
| Idiomas soportados | chino (zh), en registro clasico; lectura de chino clasico tradicional y simplificado |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (147 tensores, 299.455.688 bytes) y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Muse-Glimmer, una familia de decodificadores de texto implementada en el repo como `MuseGlimmerHFForCausalLM` (ficheros `hf_model.py` y `model.py`), lo que obliga a usar `trust_remote_code=True`. Es un modelo a nivel de caracteres, con tokenizador basado en `tokenizer.json`, `vocab.json` y `merges.txt`. No se ha publicado informacion sobre el corpus de entrenamiento, el numero de tokens procesados ni sobre tecnicas de alineacion como RLHF o DPO.

La model card indica que la plantilla de chat incorpora automaticamente la instruccion de responder en chino clasico tradicional, lo que sugiere un ajuste con datos conversacionales en ese registro. No se detallan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en chino clasico (wenyan), con respuesta preferente en escritura tradicional.
- Lectura de chino clasico en caracteres tradicionales y simplificados.
- Preguntas de definicion y explicacion de terminos clasicos (por ejemplo, "que es ren").
- Dialogo breve y registros sencillos en chino clasico.
- Plantilla de chat integrada que fuerza el registro de respuesta.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multimodal (vision, audio) ni modo de razonamiento explicito.

## Casos de uso

- Consulta terminologica de textos clasicos: el modelo puede responder preguntas como el significado de conceptos del canon confuciano en registro clasico, apropiado por su entrenamiento especifico en wenyan.
- Asistente educativo de chino clasico: util en entornos de aprendizaje para dialogos breves con vocabulario y sintaxis clasicos, dado que su plantilla de chat controla el registro de respuesta.
- Generacion de respuestas estilisticas en aplicaciones de nicho (juegos, ficcion, interfaces) que requieran un tono clasico tradicional, aprovechando su tamano reducido para ejecucion local.
- Normalizacion tradicional/simplificada en textos clasicos: al manejar ambos conjuntos de caracteres, puede servir como componente auxiliar para tareas de conversion o analisis en pipelines de procesamiento linguistico.
- Prototipado y experimentacion con la arquitectura Muse-Glimmer: su codigo personalizado en el repo lo convierte en una base ligera para probar el pipeline de Transformers y la exportacion a GGUF.
- Despliegue en entornos sin GPU: la variante GGUF permite inferencia en CPU para demostraciones educativas o tareas de bajo volumen sin requisitos de memoria elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos F32 de ~300 MB, el modelo requiere menos de 1 GB de memoria; en GGUF cuantizado (Q4/Q5) puede bajar de los 200 MB.
- GPU recomendadas: cualquier GPU consumer es sobrada; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, incluso en GPUs de gama baja con poca VRAM; tambien funciona en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere el codigo personalizado), llama.cpp u Ollama mediante los GGUF del repo `collapse-python/ClassicalChinese-v1-GGUF`.
- Latencia y throughput estimados: no disponible; por tamano, la inferencia es practicamente instantanea en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClassicalChinese-V1 (collapse-666) | ~0,075 B (caracteres) | no disponible | AGPL-3.0 | Hugging Face, safetensors + GGUF |
| Modelos de chino clasico de escala estandar (familia Qwen/LLaMA adaptados) | 7 B o mas | 32K o mas en casos publicados | variable | no disponible para comparacion directa en la informacion |

No hay en la informacion proporcionada modelos comparables documentados con datos verificables; la comparativa se limita a constatar la escala muy reducida del modelo frente a LLM generalistas de 7 B o superiores, que manejan mejor el conocimiento moderno y el razonamiento largo.

## Limitaciones y advertencias

- Modelo de caracteres de escala muy reducida (~0,075 B): no garantiza conocimiento moderno, razonamiento largo ni exactitud historica.
- Los textos generados pueden contener errores facticos o alucinaciones sobre hechos historicos o fuentes clasicas.
- El rendimiento con entradas en chino vernacular o en idiomas distintos del chino puede ser inestable.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de lectura de textos extensos.
- Licencia AGPL-3.0: su uso en productos o servicios en red implica obligaciones de copyleft; revisar su compatibilidad con el modelado de negocio antes de un despliegue comercial propietario.
- `trust_remote_code=True` obliga a ejecutar codigo personalizado del autor; conviene auditar `hf_model.py` y `model.py` antes de usarlo en entornos de produccion.
- La model card indica que la plantilla de chat no asegura el registro correcto de respuesta en todos los casos.
- No hay soporte de agentes, tool calling ni razonamiento multi-paso, por lo que no es adecuado para esos escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/collapse-666/ClassicalChinese-V1
- Repo GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v1-GGUF
