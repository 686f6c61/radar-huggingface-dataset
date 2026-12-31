# kor1232/Pruzhinpurg-Core-2B

## Resumen

Pruzhinpurg-Core-2B es un modelo de lenguaje multimodal de tipo image-text-to-text publicado por el usuario kor1232 en Hugging Face. No es un entrenamiento desde cero, sino un merge lineal (mediante mergekit) de dos modelos: `unsloth/Qwen3.5-2B` con peso 0,8 y un modelo propio denominado `./my_qwen_ft` con peso 0,2, ambos derivados de la familia Qwen3.5. El resultado es un checkpoint de 2.213.241.664 parámetros en precisión bfloat16, con un tamaño de repositorio de 4,4 GB.

El modelo hereda la arquitectura, la ventana de contexto y las capacidades multimodales del modelo base Qwen3.5-2B, pero al tratarse de un merge experimental con un modelo fine-tuneado no documentado, sus características exactas de entrenamiento, idiomas y licencia no están disponibles en la información publicada. Su relevancia es limitada: se trata de un experimento de fusión de pesos con cero descargas y cero likes en el momento de la consulta, sin benchmarks ni documentación técnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles concretos no disponibles) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Metodo de merge | Linear (mergekit), pesos 0,8 / 0,2 |
| Modelo base | unsloth/Qwen3.5-2B |
| Tamano del repo | 4,4 GB |

## Arquitectura y entrenamiento

El modelo se ha construido mediante un merge lineal de pesos con mergekit (metodo Linear, referencia arXiv:2203.05482). La configuracion YAML declara dos modelos: `unsloth/Qwen3.5-2B` con peso 0,8 y `./my_qwen_ft` con peso 0,2, en dtype bfloat16. El segundo componente es un fine-tune local del autor cuyo dataset, hiperparametros y procedimiento de entrenamiento no se documentan en la model card.

Al ser un merge de pesos y no un entrenamiento adicional, no hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas propias. Todas las capacidades arquitectonicas (atencion, contexto, multimodalidad) se heredan del modelo base Qwen3.5-2B, cuyas especificaciones no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`), heredado del modelo base.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la documentacion publicada; se asumen las del modelo base Qwen3.5-2B, pero no se detallan.
- Soporte multilingue: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales multimodales: al heredar el pipeline image-text-to-text de Qwen3.5-2B, puede usarse para experimentar con preguntas y respuestas sobre imagenes en entornos de investigacion, aunque sin garantias de calidad por la falta de evaluacion.
- Experimentacion con tecnicas de model merging: sirve como ejemplo reproducible de merge lineal con mergekit (pesos 0,8/0,2) para investigadores que estudien la interpolacion de pesos entre un modelo base y un fine-tune.
- Base para fine-tuning posterior: al ser un checkpoint de 2,2B parametros en safetensors y compatible con transformers, puede partirse de el para ajustes especificos en tareas de vision-lenguaje.
- Evaluacion comparativa de merges: util para medir el impacto de un merge 80/20 frente al modelo base original en tareas concretas de image-text-to-text.
- Despliegue en entornos con recursos limitados: con 2,2B parametros y pesos bfloat16 (4,4 GB), es viable en GPUs de gama media para inferencia experimental, siempre que se cuantice o se use hardware con al menos 6-8 GB de VRAM.
- Docencia y demostraciones tecnicas: como ejemplo practico de como se documenta y publica un merge en Hugging Face con mergekit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y KV cache (dependiente de la longitud de contexto, no disponible).
- En cuantizacion de 8 bits: en torno a 2,5-3 GB; en 4 bits: en torno a 1,5-2 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4). Para cuantizacion 4 bits, GPUs consumer con 4-6 GB podrian ser suficientes.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores en bfloat16; en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, llama.cpp, Ollama o TGI si se generan los formatos correspondientes (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruzhinpurg-Core-2B | 2,21B | no disponible | si (image-text-to-text) | no disponible | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | si | no disponible | Hugging Face |
| Qwen3.5-2B (original) | ~2B | no disponible | si | no disponible | Hugging Face |

La comparativa se limita al modelo base y su version de unsloth, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada. El merge no aporta datos verificables que permitan afirmar mejoras frente al base.

## Limitaciones y advertencias

- Modelo experimental sin evaluacion: cero descargas, cero likes y sin benchmarks publicados; no hay evidencia de su calidad.
- El segundo componente del merge (`./my_qwen_ft`) no esta documentado: se desconoce el dataset, el procedimiento de fine-tuning y el posible sesgo introducido.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse la licencia del modelo base Qwen3.5-2B antes de cualquier uso en produccion.
- Idiomas y longitud de contexto no disponibles: no se puede planificar su uso multilingue ni con contextos largos sin verificar el modelo base.
- Riesgo de alucinacion: inherente a los modelos de 2B parametros y no mitigado por documentacion alguna.
- Al ser un merge lineal, puede degradar capacidades del modelo base si los pesos del fine-tune no son compatibles; no hay evaluaciones que lo descarten.
- Fecha de creacion en metadatos (2026-12-31): conviene verificar la procedencia y autenticidad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kor1232/Pruzhinpurg-Core-2B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- mergekit: https://github.com/cg123/mergekit
- Paper del metodo Linear: https://arxiv.org/abs/2203.05482
