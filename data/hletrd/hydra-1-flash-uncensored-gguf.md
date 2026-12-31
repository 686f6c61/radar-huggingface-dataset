# hletrd/hydra-1-flash-Uncensored-GGUF

## Resumen
hydra-1-flash-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo multimodal de Perplexity AI `perplexity-ai/hydra-1-flash`, publicada por el usuario `hletrd` en Hugging Face. El modelo base es un sistema de tipo "image-text-to-text", orientado a tareas conversacionales con entrada de imagen y texto, distribuido bajo licencia MIT pero con acceso restringido (gated), lo que exige aceptar condiciones en el hub.

El repo cuantizado pesa 336,1 GB y declara 313.326.811.966 parametros en los metadatos del Hub. La variante se etiqueta como "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de modificacion de pesos para eliminar mecanismos de rechazo antes de cuantizar. El modelo usa la libreria llama.cpp/GGUF, lo que facilita la ejecucion local, aunque su tamano lo aleja de un despliegue en consumer GPU.

La relevancia de esta ficha radica en que ofrece una alternativa sin filtros de rechazo para despliegues propios con llama.cpp, manteniendo la arquitectura multimodal del modelo original. Los datos publicos disponibles son limitados: no se especifican longitudes de contexto, idiomas, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal image-text-to-text (arquitectura exacta no disponible) |
| Parametros totales | 313.326.811.966 (~313,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos de cuantizacion no disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base, segun metadatos del Hub) |

## Arquitectura y entrenamiento
El modelo deriva de `perplexity-ai/hydra-1-flash`, un modelo multimodal cuyo pipeline en el Hub es `image-text-to-text`. No se dispone de informacion publica sobre el detalle de la arquitectura (atencion, MoE, SSM o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o RL con retroalimentacion.

La variante publicada por `hletrd` se describe como "uncensored" y "abliterated": la ablation elimina o neutraliza direcciones de activacion asociadas al rechazo de peticiones, y se ha cuantizado posteriormente a GGUF. Los metadatos del Hub indican que el modelo base admite endpoints compatibles. No se documenta el procedimiento de cuantizacion, la calibracion ni el impacto sobre la perplexity.

## Capacidades
- Generacion de texto en modo conversacional multi-turno.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Capacidades de razonamiento y codigo propias del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas en la card).
- Comportamiento sin filtros de rechazo por la modificacion abliterated.
- Compatibilidad con endpoints compatibles mediante llama.cpp/GGUF.

## Casos de uso
- Inferencia local de un modelo multimodal: el GGUF permite ejecutar el modelo con llama.cpp en infraestructura propia sin depender de la API del proveedor original.
- Analisis de imagenes en entornos con requisitos de soberania del dato: al ejecutarse en local, las imagenes y conversaciones no salen de la infraestructura.
- Investigacion sobre activaciones y seguridad de modelos abliterated: permite comparar el comportamiento del modelo original frente a la variante sin rechazo.
- Prototipos conversacionales con entrada de imagen: el pipeline image-text-to-text permite construir asistentes que describen, resumen o comentan imagenes.
- Evaluacion de cuantizacion en modelos de gran tamano: el repo permite medir perdida de calidad (perplexity) al cuantizar un modelo de ~313 B parametros.
- Integracion en pipelines dentro de endpoints compatibles: los metadatos indican soporte de endpoints compatibles, util para APIs compatibles con OpenAI en despliegues propios.
- Generacion de codigo y asistencia tecnica: el modelo base se describe como conversacional, aunque no hay verificacion de calidad en codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible directamente. Con 313,3 B parametros, el peso completo en fp16 rondaria 626 GB; la cuantizacion GGUF reduce el requisito, pero el repo contiene 336,1 GB, incompatible con consumer GPU.
- GPU recomendadas: multiples H100 80 GB o A100 80 GB en configuraciones de varios nodos; no disponible la configuracion exacta soportada.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en ninguna configuracion plausible con 313 B parametros.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (llama.cpp server, Ollama segun soporte de la variante, vLLM con backend GGUF no disponible; TGI no disponible).
- Latencia y throughput estimados: no disponible.
- Requisito de acceso: el repo es gated, hay que aceptar condiciones en Hugging Face antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/hydra-1-flash-Uncensored-GGUF | ~313,3 B | no disponible | MIT | Gated, GGUF |
| perplexity-ai/hydra-1-flash (base) | ~313,3 B | no disponible | MIT | Disponible en HF (pipeline image-text-to-text) |
| Otras variantes abliterated de modelos de ~300 B | no disponible | no disponible | variable | no disponible |
| Modelos multimodales abiertos de 70-90 B | no disponible en la busqueda | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion: el modelo base y su variante cuantizada presentan el riesgo habitual de generacion de contenido falso; no hay evaluaciones publicadas para esta variante.
- Sesgos: no se documentan evaluaciones de sesgo; la ablation de rechazo puede incrementar la generacion de contenido sensible o inapropiado.
- Limitaciones de contexto e idioma: no hay datos sobre longitud de contexto ni idiomas soportados.
- Licencia MIT, permisiva, pero el modelo base es de acceso gated: conviene revisar las condiciones de uso aceptadas en Hugging Face.
- Uso en produccion: la cuantizacion a GGUF puede degradar la calidad respecto al modelo base en fp16/bf16; no hay datos de perplexity publicados.
- Tamano de 313 B parametros y 336,1 GB de repo: requiere infraestructura de alto coste; no es viable en consumer GPU.
- No se detallan los procedimientos de abliteration ni su impacto en la utilidad del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
