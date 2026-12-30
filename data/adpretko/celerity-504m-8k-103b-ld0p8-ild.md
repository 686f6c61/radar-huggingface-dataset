# adpretko/celerity-504m-8k-103b-ld0p8-ild

## Resumen

Celerity 504M 8K es un modelo de lenguaje de aproximadamente 504 millones de parámetros publicado por el usuario `adpretko` en Hugging Face, etiquetado con el identificador de arquitectura propietaria `celerity` y requisitos de `custom_code`. El identificador del repositorio, `celerity-504m-8k-103b-ld0p8-ild`, codifica las principales dimensiones del experimento: 504 millones de parámetros, ventana de 8K tokens y entrenamiento sobre un corpus de 103B tokens. Según la model card, corresponde al experimento `cp_504_msl8k_103b/ld_0.8_ild_cbcore2.6.0`, con un checkpoint final `checkpoint_18608.mdl` convertido a bfloat16 para inferencia.

El modelo se presenta como un experimento de entrenamiento aislado (release de investigación) más que como un producto listo para producción. La información pública es muy escasa: no se declara licencia, idiomas soportados, pipeline ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones en el momento de la consulta. Su interés para desarrolladores e investigadores reside en que documenta una configuración concreta de entrenamiento (LD 0.8_ild, con valores de *inverse layer dropout* interpretados como probabilidades máximas de dropout) y un artefacto convertible y ejecutable en bfloat16 con `trust_remote_code=True`.

El tamaño de 504M y el contexto de 8K lo sitúan en la categoría de modelos pequeños de tipo *small language model*, aptos para ejecución en una única GPU de consumo y para experimentación con técnicas de regularización durante el preentrenamiento. La ausencia de ficha técnica detallada obliga a marcar numerosos campos como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Celerity (familia propietaria, `custom_code`); tipo interno no detallado |
| Parámetros totales | 504M (según denominación del repositorio) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (según denominación `8k` del repositorio) |
| Tipos de cuantización | No disponible (checkpoint convertido a bfloat16; no se publican GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch convertidos a bfloat16 (repositorio gestionado con `custom_code`; no se confirma safetensors) |
| Checkpoint | `checkpoint_18608.mdl` |
| Revisión del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |
| Experimentos de entrenamiento | `cp_504_msl8k_103b/ld_0.8_ild_cbcore2.6.0` |
| Tamaño del repositorio | 1,0 GB |
| Requisito de carga | `trust_remote_code=True` y `model.eval()` |

## Arquitectura y entrenamiento

La arquitectura se describe únicamente con el nombre de familia `celerity`, empaquetada como código personalizado (`custom_code`) dentro del repositorio. No se especifican el número de capas, la dimensión del modelo, el número de cabezas de atención ni si se emplea atención estándar, atención lineal u otra variante. El sufijo `cp_504_msl8k_103b` sugiere un preentrenamiento sobre 103B tokens con longitud máxima de secuencia de 8K tokens, aunque la composición del corpus no se detalla.

La model card indica que el entrenamiento utilizó `LD 0.8_ild`, donde los valores de ILD (*inverse layer dropout*) representan probabilidades máximas de dropout. Esa es la única innovación técnica explícitamente documentada. No se mencionan fases de ajuste fino supervisado, RLHF, DPO ni datos sintéticos. El artefacto publicado es el checkpoint final `checkpoint_18608.mdl` convertido a bfloat16; el detalle completo del proceso de entrenamiento remite al archivo `training_provenance.json` del propio repositorio, que no está incluido en la información disponible.

## Capacidades

- Generación de texto autoregresiva en bfloat16 mediante `trust_remote_code=True`.
- Ventana de contexto de 8K tokens, según la denominación del repositorio.
- No se documentan capacidades de razonamiento avanzado, matemáticas ni generación de código.
- No se documenta soporte de *tool calling* ni *function calling*.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Experimentación en investigación sobre regularización: reproducir o comparar el efecto de la configuración LD 0.8_ild frente a otras variantes de dropout durante el preentrenamiento con un modelo de 504M y contexto de 8K.
- Exploración de modelos pequeños en GPU de consumo: el checkpoint en bfloat16, de 1,0 GB de repositorio, cabe en GPUs de gama media y permite estudiar decodificación y latencia sin infraestructura de clúster.
- Evaluación de la familia Celerity: utilizar el modelo como referencia para estudiar el comportamiento de la arquitectura `celerity` con código personalizado antes de invertir en modelos de mayor escala.
- Base para experimentos de ajuste fino condicional: si se confirma una licencia permisiva (dato no disponible), podría emplearse como punto de partida para tareas concretas de dominio con presupuesto computacional reducido.
- Prototipado de pipelines de inferencia local: probar integraciones con frameworks que soporten código personalizado y bfloat16 para validar tiempos de carga y memoria antes de migrar a modelos más grandes.
- Análisis de provisión de datos: revisar `training_provenance.json` y el experimento `cp_504_msl8k_103b` para auditar configuraciones de datos y hiperparámetros en estudios comparativos de preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en bfloat16 y ~504M de parámetros, el peso ocupa aproximadamente 1,0 GB; con caché KV para 8K tokens y overhead de ejecución se estima un rango de 2 a 4 GB, cifra orientativa dado que no se publican medidas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; adecuadas RTX 3050/3060, RTX 4060, RTX 4070, y tarjetas profesionales como A10, L4 o A100/H100 si se busca mayor throughput.
- Ejecución en GPU de consumo: sí, es viable en GPUs de gama media y alta con bfloat16 o fp16; en GPUs sin soporte nativo de bfloat16 sería necesario fp16 o fp32, con mayor consumo.
- Opciones de despliegue: carga directa con PyTorch y `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este modelo) | 504M | 8K (según denominación) | No disponible | Hugging Face, código personalizado | Experimentación; sin benchmarks |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han proporcionado modelos de referencia en la información |

No se dispone de datos de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Sin model card completa: no se documentan datos de entrenamiento, sesgos conocidos, idiomas ni evaluaciones de seguridad.
- Riesgo de alucinación no cuantificado: un modelo de 504M con 8K de contexto presenta, en general, una capacidad limitada de seguimiento de instrucciones y de coherencia en contextos largos, pero no hay mediciones publicadas para este checkpoint.
- Idiomas no especificados: no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True`: la carga ejecuta código del repositorio, con el riesgo de seguridad que conlleva; conviene auditar el código antes de usarlo en producción.
- Debe llamarse a `model.eval()`: la omisión puede provocar comportamiento incorrecto por capas en modo entrenamiento (dropout activo).
- Naturaleza experimental: el identificador corresponde a un experimento concreto (`cp_504_msl8k_103b/ld_0.8_ild_cbcore2.6.0`) y el repositorio no registra descargas ni interacciones, lo que sugiere bajo nivel de validación comunitaria.
- Conversión a bfloat16: el checkpoint original `checkpoint_18608.mdl` fue convertido; no se documentan pruebas de degradación numérica tras la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ld0p8-ild
- Archivo de procedencia de entrenamiento: `training_provenance.json` (referenciado en la model card, dentro del repositorio)
- Revisión del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4` (referenciada en la model card)
- Otros enlaces (paper, blog, demo, repositorio de código): no disponibles
