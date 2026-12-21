# Finish-him/msc-academy-rag-v1

## Resumen

`Finish-him/msc-academy-rag-v1` es un adaptador LoRA de tipo SFT publicado por el usuario Finish-him (MSC Labs) sobre el modelo base `Qwen/Qwen2.5-0.5B` de Alibaba Cloud. El adaptador está entrenado para actuar como el componente generador de un sistema RAG educativo en portugués (tutor "Arquímedes" de MSC Academy), recibiendo fragmentos recuperados de una base de conocimiento e produciendo respuestas didácticas ancladas en ese contexto.

El repositorio se llama `msc-academy-rag-v1`, pero el autor aclara explícitamente que el adaptador no implementa recuperación: es únicamente el generador. La base de recuperación (dataset `msc-academy-rag-v1`) está en construcción y no se ha publicado. El entrenamiento se realizó con TRL y LoRA/SFT sobre un dataset privado de 213 fragmentos (116 en portugués, 97 en inglés), de los cuales 210 siguen marcados para revisión humana.

Es relevante como ejemplo de fine-tuning de bajo coste sobre un modelo de 0,5B para dominios concretos y como caso de publicación honesta sin benchmarks formales: el autor declara explícitamente que no publica números hasta cerrar la evaluación. El adaptador se distribuye bajo Apache-2.0 y el modelo base también es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | Aproximadamente 0,5B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors PEFT; no se publican versiones GGUF) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base `Qwen/Qwen2.5-0.5B` |
| Libreria | PEFT |
| Pipeline | text-generation |
| Tamano del repo | 0,0 GB (adaptador pequeno) |
| Descargas / likes | 51 descargas, 0 likes |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B`, un transformer decoder-only de 0,5B parámetros de la familia Qwen2.5. El ajuste se realizó mediante LoRA y SFT (supervised fine-tuning) usando la librería TRL de Hugging Face, con infraestructura de Hugging Face Jobs. No se especifican hiperparámetros de LoRA (rango, alpha, módulos objetivo) ni número de pasos o épocas.

Los datos de entrenamiento provienen de un dataset privado llamado `msc-academy-rag-v1`, con 213 fragmentos (116 en portugués y 97 en inglés). El autor indica que la revisión humana no está completada: 210 de los 213 fragmentos siguen marcados para revisión y no existe un informe público de calidad de datos. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales. Tampoco se describen innovaciones técnicas específicas más allá del propio pipeline LoRA/SFT.

## Capacidades

- Generación de texto en portugués e inglés, orientada a respuestas didácticas de tutoría.
- Funcionamiento como generador dentro de un pipeline RAG: el contexto recuperado debe inyectarse en el prompt antes de la consulta del usuario.
- Conversación de un turno o multi-turno básica, heredada del modelo base Qwen2.5-0.5B.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a portugués e inglés según la model card.

## Casos de uso

- Tutoría educativa anclada en una base de conocimiento: el adaptador se usa como generador en un pipeline RAG donde el sistema de recuperación obtiene fragmentos de la base de MSC Academy y los inyecta en el prompt; el modelo produce respuestas didácticas en portugués citando ese contexto. Es adecuado por su ajuste específico al rol de tutor y su bajo coste de inferencia.
- Experimentación académica con RAG de bajo coste: investigadores pueden montar un pipeline RAG completo sobre un modelo de 0,5B para evaluar técnicas de recuperación, prompting y anclaje sin requerir GPUs grandes.
- Prototipado de asistentes de estudio en portugués: para validar flujos de pregunta-respuesta con contexto inyectado en entornos educativos antes de escalar a modelos mayores.
- Generación de explicaciones didácticas a partir de material de curso: dado un fragmento de apuntes recuperado, el modelo puede reformularlo como explicación para estudiantes; el ajuste SFT favorece el registro pedagógico.
- Evaluación comparativa de adaptadores LoRA sobre Qwen2.5-0.5B: sirve como referencia para comparar estrategias de fine-tuning en dominios educativos con presupuesto reducido.
- Despliegue en entornos con recursos muy limitados: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en CPU o GPUs consumer pequeñas, útil para demos locales o entornos educativos sin infraestructura dedicada.
- Base para construir un asistente bilingüe portugués-inglés de nicho: el dataset de entrenamiento cubre ambos idiomas, aunque la calidad no está evaluada formalmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que sigue la regla de publicar solo números medidos y que la evaluación formal frente a la línea base está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precisión completa (fp32) ocupa aproximadamente 2 GB de pesos; en fp16/bf16 alrededor de 1 GB; en cuantización de 4 bits puede bajar por debajo de 1 GB. El adaptador LoRA añade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para el modelo base en fp16; no requiere A100, H100 ni GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: carga mediante `transformers` + `peft` (como muestra la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp tras convertir el modelo fusionado a GGUF, aunque no se publican pesos fusionados ni GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Finish-him/msc-academy-rag-v1` | ~0,5B (base) + LoRA | No disponible | Tutor educativo en portugués para RAG | Apache-2.0 | Adaptador PEFT en Hugging Face |
| `Qwen/Qwen2.5-0.5B` | 0,5B | No disponible en la información proporcionada | Modelo base generalista | Apache-2.0 | Pesos completos en Hugging Face |
| `Qwen/Qwen2.5-1.5B` | 1,5B | No disponible en la información proporcionada | Modelo base generalista de mayor tamaño | Apache-2.0 | Pesos completos en Hugging Face |

La comparativa se limita al modelo base y a la variante de mayor tamaño de la misma familia, ya que no se han identificado adaptadores públicos directamente comparables en el ámbito educativo en portugués a partir de la información disponible.

## Limitaciones y advertencias

- Tamaño muy reducido (0,5B) y estado preview v1: capacidad limitada de razonamiento y conocimiento factual.
- Dependencia estricta de la recuperación: sin contexto RAG inyectado, el modelo no dispone de la base de conocimiento de MSC Academy y no debe usarse como modelo factual autónomo.
- Riesgo de alucinación: el autor advierte explícitamente que puede alucinar y recomienda anclar siempre las respuestas a la fuente recuperada y citar el fragmento.
- Evaluación formal pendiente: no existen benchmarks publicados frente a la línea base, por lo que no hay evidencia objetiva de mejora respecto al modelo base.
- Calidad de datos no verificada: 210 de los 213 fragmentos del dataset de entrenamiento siguen marcados para revisión humana y no hay informe público de calidad.
- Base de recuperación no publicada: el pipeline RAG completo no es reproducible tal como se describe, ya que el componente de recuperación está en construcción.
- Idiomas limitados a portugués e inglés; no se documenta rendimiento en otros idiomas.
- Uso en producción crítica desaconsejado por el propio autor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse la atribución al modelo base Qwen2.5-0.5B (archivo NOTICE) y al adaptador (archivo LICENSE).

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Finish-him/msc-academy-rag-v1
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería TRL: https://github.com/huggingface/trl
- Sitio de MSC Labs: https://msccompany.com.br
