# Dhanushi34153/my-tuned-slm-assignment

## Resumen
`Dhanushi34153/my-tuned-slm-assignment` es un modelo de generacion de texto publicado en Hugging Face por el usuario Dhanushi34153. Los metadatos del Hub lo etiquetan con la arquitectura SmolLM3 y un total de 3.075.098.624 parametros (aproximadamente 3,08 mil millones), ademas de la tarea `text-generation` y el caracter conversacional. El repositorio pesa 6,2 GB y contiene pesos en formato safetensors compatibles con la libreria `transformers`.

Por su nomenclatura ("my-tuned-slm-assignment"), todo apunta a un ajuste fino de un modelo base SmolLM3 realizado como trabajo academico o de asignatura. La model card esta practicamente vacia: es la plantilla automatica de Hugging Face con "[More Information Needed]" en todas las secciones relevantes, lo que impide confirmar el modelo base exacto, los datos de entrenamiento, la licencia o los idiomas soportados.

Es relevante ahora solo como ejemplo de publicacion de un ajuste fino ligero, pero cualquier evaluacion tecnica seria queda limitada por la ausencia total de documentacion, de resultados de evaluacion y de licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3 (segun tag del Hub); detalles no disponibles |
| Parametros totales | 3.075.098.624 (aprox. 3,08 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El unico dato arquitectonico fiable es el tag `smollm3` y el recuento de parametros del Hub (3,08 B), lo que coincide con la familia SmolLM3-3B de Hugging Face. No obstante, el repositorio no documenta la configuracion concreta (numero de capas, dimension oculta, atencion, tokenizador) ni si se han modificado hiperparametros respecto al modelo base.

Tampoco hay informacion sobre el entrenamiento: ni volumen de tokens, ni composicion del dataset, ni si se aplico RLHF/DPO, ni hiperparametros de ajuste fino. La model card solo menciona de forma generica el calculador de impacto de Lacoste et al. (2019) sin valores. No se puede verificar el proceso de ajuste fino ni su calidad.

## Capacidades
- Generacion de texto conversacional (segun tag `conversational`).
- Tarea declarada en el Hub: `text-generation`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Uso mediante `transformers` con pesos safetensors.
- No hay evidencia documentada de tool calling, function calling, agentes, capacidades multilingues, modo de razonamiento, vision ni audio.

## Casos de uso
- Prototipado academico: emplear el modelo como ejemplo de ajuste fino publicado, util para reproduccion en asignaturas o talleres.
- Generacion de texto en tareas de aula: comparar salidas frente al modelo base SmolLM3-3B para evaluar el efeito del ajuste.
- Pruebas de infraestructura: validar pipelines de `transformers` con un checkpoint real de ~3 B de parametros en formato safetensors.
- Experimentacion con cuantizacion: convertir los pesos a GGUF u otras cuantizaciones para medir latencia en GPU consumer.
- Base para nuevos ajustes: servir como punto de partida para experimentos de fine-tuning con LoRA o full fine-tuning en tareas especificas.
- Demos locales de generacion conversacional: desplegar con `text-generation-inference` o `llama.cpp` tras conversion, siempre que se asuma la falta de garantias de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp16/bf16: aproximadamente 6,15 GB solo para pesos, mas overhead de activaciones; se recomienda 8 a 10 GB.
- VRAM en cuantizacion 4 bits (si se convierte): alrededor de 2 GB de pesos, con overhead tipico de 3 a 4 GB.
- GPU recomendadas para inferencia en fp16: RTX 3090 (24 GB), RTX 4090 (24 GB), A100 40/80 GB, H100.
- En GPU consumer: cabe en RTX 4090/3090 en fp16; en tarjetas de 8 GB solo con cuantizacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` (por la compatibilidad de endpoints), vLLM (no verificado), `llama.cpp` u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dhanushi34153/my-tuned-slm-assignment | 3,08 B | no disponible | no disponible | Ajuste fino sin documentar; quality sin evaluar |
| SmolLM3-3B (Hugging Face) | 3,08 B | hasta 64k en el modelo base original (segun documentacion publica de SmolLM3) | Apache 2.0 en el modelo base original | Modelo base documentado, con rango de contexto configurable |
| Qwen2.5-3B | ~3,1 B | 32k en la version base | Apache 2.0 | Alternativa comun de tamano similar |
| Llama-3.2-3B | ~3,2 B | 128k en la version base | Llama Community License | Alternativa de tamano similar |

No hay datos de rendimiento comparativo para el modelo ajustado; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias
- Model card vacia: no hay informacion sobre datos de entrenamiento, sesgos ni evaluacion.
- Riesgo elevado de alucinacion por ausencia de evaluacion publicada.
- Licencia no disponible: no se puede garantizar uso comercial ni redistribucion.
- Idiomas soportados no declarados.
- Longitud de contexto no confirmada.
- No se ha documentado el modelo base exacto ni la tecnica de ajuste.
- El nombre sugiere caracter academico; se recomienda no usar en produccion sin evaluacion previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Dhanushi34153/my-tuned-slm-assignment
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto de ML: https://mlco2.github.io/impact
