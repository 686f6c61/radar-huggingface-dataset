# Jerimyhawk/Spiced-Musings-30B-BCQ

## Resumen

Spiced-Musings-30B-BCQ es una conversión cuantizada del modelo base Cyclone-Labs/Spiced-Musings-30B mediante el formato BCQ (desarrollado por Trecto), orientada específicamente a la GPU AMD BC-250. La conversión es no oficial y no está respaldada por los autores del modelo original. El resultado es un paquete de pesos de 11,10 GiB residentes en GPU (objetivo de tamaño 11,1 GiB), pensado para ejecutarse exclusivamente en el runtime PreonStar sobre Vulkan.

El interés de esta ficha radica en su naturaleza de cuantización experimental más que en innovaciones propias de arquitectura: se trata de una variante que solo funciona con el toolchain de Trecto (bcq-quant y PreonStar), no es compatible con GGUF ni con los servidores habituales. La model card reporta una divergencia KL de 0,0273 y un acuerdo top-1 del 94,0 % frente al original en BF16 sobre los 64 tokens más probables.

El modelo hereda del original la orientación a roleplay, narración y generación de texto sin filtros; está marcado como no apto para todos los públicos y contiene contenido NSFW. La información de arquitectura, parámetros y contexto del modelo base no está disponible en la documentación proporcionada. Excluye el codificador visual: según la model card, PreonStar no lo ejecuta, así que la conversión es solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Cyclone-Labs/Spiced-Musings-30B; nomenclatura "muse_glimmer") |
| Parametros totales | No disponible (la denominación comerciales sugiere 30B, sin confirmación en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (valor de ejemplo en el comando de lanzamiento; el máximo real no se especifica) |
| Tipos de cuantizacion | BCQ (formato propietario de Trecto; no es GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ (paquete para PreonStar; 11,10 GiB residentes en GPU) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento del modelo base en la información proporcionada. La model card de la conversión se limita a identificarlo como una cuantización BCQ del checkpoint `5d4cfdbdc1` de Cyclone-Labs/Spiced-Musings-30B, con la etiqueta `muse_glimmer` como familia de modelo. Tampoco hay datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF, DPO o ajuste fino por preferencias.

La única información técnica sustantiva sobre la conversión es el procedimiento de cuantización: se ejecutó bcq-quant (commit `9eed3f58f5`) sobre los pesos del modelo base, con herramientas de PreonStar en el commit `866d38df47`. La evaluación reportada mide divergencia KL desde la fuente en BF16 sobre los 64 tokens principales en texto reservado, ajustada con el corpus de calibración propio de bcq-quant (retokenizado para Muse Glimmer) y medida antes de agrupar la cabeza de salida. El resultado es KLD 0,0273 y 94,0 % de acuerdo top-1. El codificador visual fue excluido deliberadamente.

## Capacidades

- Generación de texto conversacional y creativo, con orientación a roleplay y narración.
- Capacidad de generación sin filtrado de censura (etiquetado como uncensored), incluyendo contenido NSFW.
- Soporte de conversaciones multi-turno (modelo tipo instruct/chat, aunque no se detalla el formato de prompt en la información proporcionada).
- Operación exclusivamente en modo texto: el codificador visual no está incluido y PreonStar no lo ejecuta.
- Compatibilidad con servidor HTTP mediante `p36-server` (puerto configurable) sobre Vulkan.
- No hay evidencia en la documentación de soporte de tool calling, agentes, matemáticas, código ni capacidades de razonamiento extendido.
- Conectores declarados en los tags: text-generation-inference, unsloth (posible origen del flujo de conversión). Se advierte que la inferencia práctica está restringida a PreonStar.

## Casos de uso

- Roleplay y escritura creativa asistida: el modelo está ajustado para personajes y storytelling, y puede operar en ventana de 8K tokens para mantener coherencia en escenas largas. Es adecuado si se ejecuta en una BC-250 u otra GPU compatible con PreonStar.
- Generación narrativa sin filtros editoriales: por su carácter uncensored, encaja en proyectos privados de ficción adulta o guiones personales, siempre bajo controles propios de contenido y con audiencia informada.
- Experimentación con cuantizaciones BCQ: útil como caso de estudio para ingenieros que quieran evaluar el formato de Trecto frente a GGUF, midiendo KLD y calidad percibida.
- Prototipos offline en hardware AMD de bajo presupuesto: la BC-250 es una APU de gama baja con memoria compartida; el paquete de 11,10 GiB está dimensionado para caber en esa arquitectura.
- Servidor local HTTP de texto: el binario `p36-server` expone la inferencia por puerto, lo que permite montar una API local para pruebas y pequeños pipelines de generación.
- Verificación de integridad de la cuantización: el script `tests/muse_glimmer_check.py` compara logits frente a `golden_ref.json` (calculado en PyTorch), útil para validar reproduciendo el entorno antes de integrar el modelo en producción.
- Asistente de escritura para comunidades cerradas: con 8K de contexto y estilo narrativo, puede usarse para reescritura o continuación de relatos, siempre asumiendo las limitaciones de contexto e idioma.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| Divergencia KL (top-64 tokens, frente a BF16) | 0,0273 |
| Acuerdo top-1 | 94,0 % |

No hay benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores miden solo la fidelidad de la cuantización, no la capacidad general del modelo, y no son directamente comparables con otros releases de Trecto porque la calibración usa un corpus distinto.

## Requisitos de hardware

- VRAM: 11,10 GiB de pesos residentes en GPU, más overhead de contexto y runtime (no cuantificado en la ficha). Sin memoria adicional estimada oficialmente.
- GPU objetivo: AMD BC-250 (APU con memoria compartida), con requisito de Vulkan.
- Compatibilidad con GPU consumer: no confirmada fuera de BC-250; la model card indica explícitamente que el paquete no se ha probado en velocidad ni en una BC-250 real.
- Opciones de despliegue: únicamente PreonStar (v2026.12.27 o posterior) con `p36-server --vulkan`. No funciona con llama.cpp, Ollama, vLLM ni TGI en su forma actual.
- Latencia y throughput: no disponibles; no se han realizado pruebas de velocidad según el autor.
- Contexto sugerido: `--ctx 8192` en el ejemplo de lanzamiento.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Como referencia interna, sería equiparable a otras cuantizaciones del mismo modelo base (GGUF, EXL2, AWQ) o a releases previos de Trecto, pero no hay datos conjuntos de calidad o rendimiento para establecer una tabla.

| Modelo | Relación | Datos comparables |
|---|---|---|
| Cyclone-Labs/Spiced-Musings-30B | Modelo base (BF16) | Referencia para KLD; resto no disponible |
| Otras cuantizaciones del mismo base | Alternativa hipotética | No disponibles |

## Limitaciones y advertencias

- Riesgo de alucinación: no cuantificado; el modelo base es un LM de texto sin datos de evaluación de veracidad.
- Sesgos: no documentados; el carácter uncensored y el ajuste para roleplay pueden amplificar sesgos y contenido problemático.
- Contenido: modelo marcado `not-for-all-audiences` y etiquetado NSFW; hay que gestionar filtros y audiencia.
- Licencia: Apache-2.0, pero la conversión es no oficial y no avalada por los autores del modelo base; revisar también las condiciones del modelo base.
- Portabilidad: formato BCQ propietario, incompatible con GGUF y con los runtimes estándar; solo PreonStar.
- Sin pruebas de rendimiento: el autor indica que no se ha medido velocidad ni se ha verificado en una BC-250.
- Calibración distinta: la KLD no es directamente comparable con otras publicaciones de Trecto.
- Contexto limitado al ejemplo atestiguado de 8192 tokens; no se documenta el máximo real.
- Idiomas: no especificados; no se garantiza buen rendimiento fuera del inglés o del idioma de entrenamiento.
- Capacidades omitidas: el codificador visual no está presente; no hay soporte confirmado de tool calling ni de razonamiento multi-paso.
- Integración con TGI: aunque aparece en los tags, no hay evidencia de que el formato BCQ sea ejecutable por text-generation-inference.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jerimyhawk/Spiced-Musings-30B-BCQ
- Modelo base: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- bcq-quant (repositorio): https://github.com/Trecto34/bcq-quant
- Commit de bcq-quant usado: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e
- PreonStar (repositorio): https://github.com/Trecto34/PreonStar
- Commit de PreonStar usado: https://github.com/Trecto34/PreonStar/commit/866d38df4725c5a1f83f44e3f64c9fc2beabe05f
