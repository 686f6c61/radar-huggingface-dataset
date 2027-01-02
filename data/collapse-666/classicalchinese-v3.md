# collapse-666/ClassicalChinese-V3

## Resumen

ClassicalChinese-V3 es un modelo de generacion de texto de 247.786.112 parametros (aproximadamente 0,25B) desarrollado por el usuario collapse-666 y publicado en Hugging Face. Emplea la arquitectura del decodificador de texto Muse-Glimmer y esta especializado en chino clasico (wenyanwen), con capacidad de leer tanto caracteres tradicionales como simplificados y de responder en chino clasico tradicional. Se entrenó en tres fases: preentrenamiento sobre 10B tokens de corpus de chino antiguo, ajuste supervisado (SFT) con datos de conversacion destilados de un profesor y un corpus de dialogos en chino clasico tradicional, y finalmente una microafinacion con cuantizacion consciente (QAT) en NVFP4.

Su relevancia radica en ser un modelo extremadamente pequeno y ligero, orientado a un nicho muy concreto (preguntas y respuestas, glosas de textos clasicos y dialogos breves en wenyanwen) y con licencia AGPL-3.0. No esta disenado para conocimiento moderno, razonamiento extenso ni precision historica, segun las propias limitaciones declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer (decodificador de texto, implementacion personalizada `MuseGlimmerHFForCausalLM`) |
| Parametros totales | 247.786.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (pesos originales); QAT en NVFP4; GGUF disponible en repositorio externo |
| Idiomas soportados | zh (lectura de chino clasico tradicional y simplificado; salida en chino clasico tradicional) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (243 tensores, 991.170.376 bytes en F32) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura del decodificador de texto Muse-Glimmer, con implementacion personalizada mediante codigo remoto (`trust_remote_code=True`). Es un transformer autoregresivo de aproximadamente 0,25B de parametros. No se dispone de informacion sobre el numero de capas, dimension oculta ni mecanismo de atencion especifico.

El entrenamiento siguio tres fases: preentrenamiento sobre 10B tokens de corpus de chino antiguo; ajuste supervisado (SFT) con datos de conversacion destilados de un profesor y un corpus de dialogos en chino clasico tradicional; y microafinacion con cuantizacion consciente (QAT) en NVFP4. La plantilla de chat formatea los mensajes como `問：{contenido}\n` y anade `答：` al generar. No se menciona RLHF ni DPO. La model card emplea las etiquetas think junto con una plantilla de conversacion, aunque no se detalla su uso tecnico.

## Capacidades

- Generacion de texto en chino clasico (wenyanwen) a nivel de caracter.
- Lectura de chino clasico en caracteres tradicionales y simplificados, con respuesta en chino clasico tradicional.
- Preguntas y respuestas sobre conceptos clasicos, glosas de obras y dialogos breves en wenyanwen.
- Capacidad conversacional basica de un turno o multiples turnos muy cortos mediante la plantilla de chat.
- Soporte limitado de razonamiento y conocimiento moderno (no garantizado por el autor).
- No se documenta tool calling, function calling ni soporte de agentes.

## Casos de uso

- Preguntas y respuestas sobre conceptos clasicos: el modelo responde a preguntas como "何謂仁？" en chino clasico, adecuado para propositos educativos y demostraciones de wenyanwen.
- Glosas de obras clasicas: puede explicar el significado de pasajes o terminos clasicos en chino clasico tradicional, util como apoyo a lectores de textos antiguos.
- Generacion de dialogos breves en wenyanwen: util para prototipos de conversacion o ficcion en estilo clasico con respuestas de poca extension.
- Demostraciones de modelos pequenos en chino clasico: su tamano de 0,25B permite ejecutarlo en entornos con recursos limitados para experimentos academicos.
- Integracion en pipelines educativos ligeros: dada su licencia AGPL-3.0, puede incorporarse en aplicaciones de aprendizaje de chino clasico que respeten dicha licencia.
- Investigacion sobre QAT en NVFP4: el modelo permite evaluar el impacto de la cuantizacion consciente de cuantizacion en un transformer pequeno de dominio especifico.
- Generacion de ejercicios de lectoescritura en chino clasico: puede servir para crear preguntas y respuestas breves de practica de wenyanwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en F32 ocupan aproximadamente 0,92 GB (991.170.376 bytes). Con cuantizacion NVFP4 o GGUF el consumo se reduce notablemente, aunque no se documentan tamanos exactos. El repo ocupa 2,5 GB en total.
- GPU recomendadas: por su tamano, cabe en cualquier GPU consumer moderna, incluidas RTX 3060, RTX 4090 o tarjetas con 4 GB o mas de VRAM; tambien en A100, H100 o T4 si se prioriza throughput masivo.
- Cabe en GPU consumer: si, practicamente en cualquiera con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; GGUF disponible en el repositorio `collapse-python/ClassicalChinese-v3-GGUF` para llama.cpp u Ollama; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassicalChinese-V3 | 247.786.112 | no disponible | Chino clasico (wenyanwen), inestructura Muse-Glimmer | AGPL-3.0 | Hugging Face (safetensors y GGUF) |
| ClassicalChinese-V2 | no disponible | no disponible | Version previa del mismo proyecto | no disponible | Hugging Face (`collapse-python/ClassicalChinese-V2`) |
| Alternativas de chino clasico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con modelos similares de chino clasico en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo pequeno a nivel de caracter; el autor declara que no garantiza conocimiento moderno, razonamiento extenso ni precision historica.
- Las entradas en chino vernaculo o no clasico pueden producir respuestas inestables.
- La salida se realiza en chino clasico tradicional, lo que puede no encajar con aplicaciones que esperen chino simplificado o moderno.
- Riesgo de alucinacion y de errores de glosa o datos historicos, derivado de su naturaleza generativa y del tamano del modelo.
- La licencia AGPL-3.0 impone obligaciones copyleft para uso comercial y distribucion derivada; revisar su cumplimiento antes de integrarlo en productos cerrados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor en local; conviene revisar `hf_model.py` y `model.py` antes de su uso.
- No se documenta la longitud de contexto soportada, lo que limita su uso en tareas con entradas largas.
- No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/collapse-666/ClassicalChinese-V3
- Repositorio GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v3-GGUF
- Version V2: https://huggingface.co/collapse-python/ClassicalChinese-V2
