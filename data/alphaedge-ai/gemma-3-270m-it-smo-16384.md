# alphaedge-ai/gemma-3-270m-it-smo-16384

## Resumen

`gemma-3-270m-it-smo-16384` es una version recortada (trimmed) de `google/gemma-3-270m-it`, publicada por `alphaedge-ai` y optimizada para el idioma samoano (`sm`). El modelo reduce el vocabulario original de 262.144 tokens a 16.384, lo que disminuye el numero de parametros de 268.098.176 a 110.811.776 (un 58,67% menos) y el tamano del repositorio a unos 0,2 GB. La tecnica de trimming elimina los tokens poco relevantes para el idioma objetivo y conserva el resto de la arquitectura del modelo base.

El resultado es un modelo de generacion de texto conversacional muy ligero, pensado para escenarios con recursos limitados y para procesar texto en samoano. Al haber eliminado tokens de otros idiomas, su rendimiento fuera del samoano puede degradarse de forma notable. Es relevante ahora porque demuestra como adaptar modelos multilingues grandes a idiomas de bajos recursos mediante reduccion de vocabulario, sin reentrenar desde cero.

La ficha se basa en la model card y los metadatos del Hub; no se dispone de informacion adicional sobre benchmarks o detalles internos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 (modelo recortado); 268.098.176 en el original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `quantized` se refiere a la relacion con el modelo base) |
| Idiomas soportados | samoano (`sm`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reduccion del 93,75% frente al original) |
| Tamano del repo | 0,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3, y conserva su arquitectura y pesos salvo por la reduccion del vocabulario. El proceso de trimming se aplico mediante la tecnica descrita en el blog de Hugging Face sobre trimming, usando como dataset de mineria `lbourdois/fineweb-2-trimming`, con 106.185 textos empleados para identificar los tokens relevantes del samoano. Se eliminaron los tokens poco frecuentes en ese idioma, pasando de 262.144 a 16.384 entradas en el vocabulario, lo que reduce tanto la matriz de embeddings como la cabeza de salida y, con ello, el numero total de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO en el modelo base. La model card indica que el modelo recortado deberia comportarse de forma similar al original en el idioma objetivo, pero advierte de que puede rendir peor en otros idiomas al haberse eliminado tokens ajenos al samoano.

## Capacidades

- Generacion de texto conversacional en samoano, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo `-it` base.
- Generacion de codigo y matematicas: capacidad no verificada en este recorte; depende de que los tokens necesarios no se hayan eliminado del vocabulario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al samoano; el resto de idiomas puede degradarse.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en este modelo de texto.

## Casos de uso

- Generacion de texto en samoano en entornos con recursos muy limitados: el modelo ocupa unos 0,2 GB en safetensors y puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para prototipos y despliegues en dispositivos con poca memoria.
- Chatbot conversacional en samoano: la plantilla de chat integrada permite construir asistentes multi-turno sencillos para atencion al publico en ese idioma.
- Traduccion o resumen asistido de textos en samoano: util como base para tareas de procesamiento de lenguaje natural en un idioma de bajos recursos, siempre que se valide la calidad.
- Educacion y prototipado linguistico: permite experimentar con modelos de lenguaje en samoano sin necesidad de infraestructura pesada.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio para evaluar el impacto de reducir el vocabulario en el rendimiento de un modelo pequeno.
- Despliegue en el edge o en navegador: su tamano reducido facilita integraciones en aplicaciones locales o entornos con memoria restringida.
- Filtrado y clasificacion de texto en samoano: puede usarse para tareas simples de etiquetado o generacion de respuestas cortas, con validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~110,8 M de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 0,45 GB, y en fp16/bf16 alrededor de 0,22 GB, sin contar el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan GGUF, Ollama ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-smo-16384` | 110,8 M | no disponible | samoano | Gemma Terms of Use | Recorte del Gemma 3 270M con vocabulario de 16.384 tokens |
| `google/gemma-3-270m-it` | 268,1 M | no disponible | multilingue | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de ~100-300 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se detallan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo de lenguaje pequeno, puede generar contenido incorrecto o inventado; se recomienda validacion humana en produccion.
- Limitaciones de contexto o idioma: el vocabulario reducido a 16.384 tokens elimina tokens de otros idiomas, por lo que el rendimiento fuera del samoano puede degradarse de forma significativa. La longitud de contexto no esta documentada.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: no se han publicado benchmarks que validen el rendimiento del recorte frente al original; conviene evaluar en el caso de uso concreto antes de desplegar. El tag `quantized` en los metadatos se refiere a la relacion con el modelo base, no a una cuantizacion especifica de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-smo-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
