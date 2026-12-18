# ant-intl/Shield-Jev-1.0-27B

## Resumen

Shield-Jev-1.0-27B es un checkpoint de pesos completos (merged) publicado por ant-intl, derivado del informe tecnico Shield-Jev-1.0. Se construye a partir del modelo base `baselabs/mammoth-1`, sobre el que se ha fusionado un adaptador LoRA de rango 32 (`lora_alpha=64`, `scaling=2`) en las matrices de proyeccion `model.language_model.*` en precision FP32, con posterior conversion a BF16 (496 matrices de proyeccion fusionadas).

El paquete incluye artefactos adicionales de lectura propios de Shield-Jev: una cabeza de lectura de contexto multi-seleccion de 5 parametros (`mc_context_readout.pt`), pesos congelados de proyeccion de etiquetas candidatas de 255 slots (`slot_weight.pt`) y ficheros de calibracion y metadatos (`temperature.json`, `model.json`, `checkpoint.json`). Esto sugiere un uso orientado a tareas de seleccion/lectura sobre un espacio cerrado de etiquetas candidatas, mas que a generacion libre generica.

El modelo tiene 27.356.728.560 parametros (aproximadamente 27,4 B) y ocupa 54,7 GB en el repositorio del Hub en safetensors, lo que corresponde a pesos en BF16. La ficha del Hub no proporciona licencia, idiomas ni pipeline declarados, y el modelo tiene un historial de descargas nulo en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5` en el Hub; modelo base `baselabs/mammoth-1`) |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), mas artefactos `.pt` y `.json` auxiliares |

## Arquitectura y entrenamiento

La arquitectura es un transformer de aproximadamente 27,4 B de parametros, etiquetado en el Hub con el tag `qwen3_5` y construido sobre `baselabs/mammoth-1`. El proceso de obtencion documentado es una fusion de adaptador LoRA: rango 32, `lora_alpha=64` y factor de escala 2, aplicado sobre las matrices de proyeccion del modulo de lenguaje (`model.language_model.*`). La fusion se realiza en FP32 y el resultado se convierte de nuevo a BF16, afectando a 496 matrices de proyeccion.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal. Lo diferencial del paquete es la capa de lectura: una cabeza de 5 parametros para lectura de contexto multi-seleccion y una proyeccion congelada de 255 slots de etiquetas candidatas, acompanadas de ficheros de temperatura y calibracion. Este diseno apunta a un mecanismo de puntuacion o seleccion entre candidatos predefinidos, no descrito con mas detalle en la model card.

## Capacidades

- Generacion de texto y modelado de lenguaje: capacidades heredadas del modelo base `baselabs/mammoth-1`, no detalladas en la ficha.
- Lectura de contexto multi-seleccion: cabeza especifica `mc_context_readout.pt` de 5 parametros para tareas de seleccion sobre contexto.
- Clasificacion o seleccion sobre espacio cerrado de etiquetas: proyeccion congelada de 255 slots (`slot_weight.pt`).
- Calibracion de probabilidades: ficheros `temperature.json` y `model.json` para ajuste de temperatura y metadatos del checkpoint.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Seleccion de respuestas candidatas en pipelines de evaluacion: el modelo puede puntuar un conjunto cerrado de hasta 255 etiquetas o respuestas mediante `slot_weight.pt` y la cabeza de lectura de contexto, lo que encaja en tareas de reranking o clasificacion de opciones multiples.
- Clasificacion de documentos con taxonomia fija: usando los 255 slots como clases predefinidas, se puede asignar un documento a una categoria sin reentrenar la cabeza de proyeccion.
- Extraccion de respuestas en conjuntos de opciones (estilo examen o QA de opcion multiple): la cabeza `mc_context_readout.pt` esta disenada para leer contexto y seleccionar entre candidatos, adecuada para evaluaciones de razonamiento con respuesta cerrada.
- Calibracion de confianza en produccion: los ficheros `temperature.json` y `checkpoint.json` permiten aplicar una temperatura calibrada a las salidas, util para umbrales de decision en sistemas de moderacion o filtrado.
- Base para fine-tuning especifico: al ser un checkpoint merged en BF16 con pesos completos, sirve como punto de partida para ajuste adicional en tareas de dominio sin necesidad de gestionar adaptadores LoRA.
- Investigacion sobre fusion de adaptadores: el paquete documenta de forma explicita rango, alpha, escala y numero de matrices fusionadas, lo que lo hace util como referencia reproducible para estudiar efectos de merging en modelos de ~27 B.
- Generacion de texto general: si se confirma que el modelo base conserva sus capacidades generativas, podria emplearse en tareas de redaccion o resumen, aunque la ficha no lo documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se necesita al menos 1 GPU de 80 GB (A100 80GB, H100 80GB) para inferencia comoda.
- Cuantizacion a 8 bits: alrededor de 28-30 GB de pesos, viable en 1 GPU de 40 GB (A100 40GB) o en 2 GPU de 24 GB.
- Cuantizacion a 4 bits: alrededor de 14-16 GB de pesos, potencialmente ejecutable en una RTX 4090 de 24 GB con contexto moderado, aunque no se publican GGUF ni cuantizaciones oficiales.
- GPU recomendadas: H100 80GB o A100 80GB para BF16; A100 40GB o configuraciones multi-GPU para 8 bits; RTX 4090 24GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI y transformers; llama.cpp y Ollama requeririan conversion previa a GGUF, no disponible en el repo. Los artefactos `.pt` adicionales requieren codigo especifico del autor no incluido en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shield-Jev-1.0-27B | ~27,4 B | no disponible | no disponible | Hugging Face (ant-intl) | Merge LoRA sobre `baselabs/mammoth-1`, con cabezas de lectura |
| Qwen3 32B (referencia de la familia `qwen3_5`) | ~32 B | no disponible en esta ficha | no disponible | Hugging Face | Familia etiquetada en el Hub; no confirmado como base directa |
| `baselabs/mammoth-1` | no disponible | no disponible | no disponible | Hugging Face | Modelo base declarado del merge |

La comparativa con alternativas concretas no puede completarse con rigor porque la informacion disponible no incluye datos de rendimiento, contexto ni licencia de ninguno de los modelos citados.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial, por lo que no debe asumirse ningun permiso hasta consultar al autor.
- Idiomas no declarados: se desconoce el soporte multilingue real; no se recomienda asumir buen rendimiento en castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Artefactos auxiliares sin codigo: `mc_context_readout.pt`, `slot_weight.pt` y los ficheros de calibracion requieren la implementacion del informe tecnico Shield-Jev-1.0, no incluida en el repositorio; sin ella, el modelo solo es utilizable como checkpoint de lenguaje estandar.
- Repositorio con 0 descargas y 1 like: no hay validacion comunitaria ni reportes de uso en produccion.
- Riesgo de alucinacion: inherente a modelos de ~27 B sin datos de evaluacion; especialmente relevante si se usa en generacion libre en lugar de seleccion sobre etiquetas cerradas.
- Sesgos: no documentados; se desconocen los datos de entrenamiento del modelo base y del adaptador.
- La etiqueta `qwen3_5` en el Hub no garantiza compatibilidad directa con herramientas de la familia Qwen; conviene verificar la configuracion del modelo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ant-intl/Shield-Jev-1.0-27B
- Modelo base declarado: `baselabs/mammoth-1` (referenciado en la model card; no se proporciona URL)
- Informe tecnico Shield-Jev-1.0: referenciado en la model card sin enlace disponible
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
