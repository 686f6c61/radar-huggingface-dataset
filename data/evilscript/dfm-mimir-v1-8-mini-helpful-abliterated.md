# EvilScript/DFM-Mimir-v1.8-Mini-Helpful-abliterated

## Resumen

DFM-Mimir-v1.8-Mini-Helpful-abliterated es un modelo de generacion de texto derivado del modelo danes DFM-Mimir-v1.8-Mini-Helpful, publicado por el usuario EvilScript en Hugging Face. Se trata de un fine-tune de tipo "abliterated" (variante "uncensored") cuyo objetivo es eliminar o reducir los mecanismos de rechazo aprendidos durante el alineamiento del modelo base, manteniendo el resto de capacidades de generacion conversacional.

El modelo emplea una arquitectura de tipo "hrm_text" con modo prefix-lm, segun las etiquetas del repositorio, y cuenta con aproximadamente 703,6 millones de parametros en pesos safetensors, con un tamano de repositorio de 1,4 GB. El acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor. No se dispone de informacion publicada sobre licencia, idiomas soportados ni datos de entrenamiento.

Su relevancia es limitada y de nicho: se trata de una modificacion de un modelo pequeno y de base danesa, orientada a usuarios que necesitan un modelo sin filtros de rechazo para investigacion sobre alineamiento, red teaming o generacion de contenido sin restricciones. Al no existir benchmarks publicados ni documentacion tecnica detallada, debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hrm_text (prefix-lm), segun etiquetas del repositorio |
| Parametros totales | 703.595.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el modelo base es danes) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `hrm_text` con `prefix-lm`, lo que sugiere un transformer de tipo decoder con soporte de atencion bidireccional en el prefijo, aunque no se ha publicado documentacion tecnica que detalle el diseno exacto, el numero de capas, las dimensiones de atencion ni el vocabulario. El modelo base es DFM-Mimir-v1.8-Mini-Helpful, desarrollado por danish-foundation-models, del que hereda la mayor parte de la arquitectura y los pesos.

Sobre el proceso de entrenamiento no hay informacion disponible: se desconoce el numero de tokens de preentrenamiento y ajuste, la composicion del dataset, si hubo RLHF, DPO u otra tecnica de alineamiento. La unica modificacion documentada implicitamente por el nombre es la "abliteration", una tecnica de edicion de pesos que busca neutralizar direcciones de activacion asociadas al rechazo de peticiones, sin necesidad de reentrenar el modelo completo. No se especifica la metodologia concreta de abliteration aplicada ni el impacto medido sobre el rendimiento.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, heredada del modelo base.
- Capacidad de razonamiento y codigo: no documentada especificamente para este modelo; dependera del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base esta orientado al danes, por lo que se espera un rendimiento limitado fuera de ese idioma.
- Modo "uncensored": el ajuste abliterated reduce los rechazos del modelo base, permitiendo generar contenido que el modelo original declinaria.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como la abliteration afecta a la distribucion de respuestas y a la tasa de rechazo frente a peticiones sensibles, comparando con el modelo base Helpful.
- Red teaming y evaluacion de robustez: util como generador de respuestas sin filtros para construir conjuntos de datos adversarios o probar sistemas de moderacion.
- Generacion de texto en danes: al derivar de un modelo danes, puede emplearse en tareas de generacion y conversacion en ese idioma, siempre que se valide su calidad frente al original.
- Prototipado de chatbots sin restricciones de contenido: en entornos controlados de investigacion, para explorar conversaciones multi-turno donde los filtros del modelo base resultan limitantes.
- Experimentos de edicion de pesos: como referencia para reproducir o comparar tecnicas de abliteration sobre modelos pequenos de ~700M de parametros.
- Evaluacion comparativa de degradacion: medir la perdida de calidad (perplejidad, coherencia, conocimiento) introducida por la abliteration respecto al modelo base en tareas estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~703,6M de parametros, en FP16/BF16 se requieren aproximadamente 1,4 GB de pesos mas overhead de activaciones y KV cache (estimacion orientativa de 2-3 GB en funcion de la longitud de contexto).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en el repositorio), vLLM, TGI, llama.cpp/Ollama si se generan conversiones GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DFM-Mimir-v1.8-Mini-Helpful (base) | ~703,6M | no disponible | no disponible | Modelo original con alineamiento; rechaza peticiones sensibles |
| EvilScript/DFM-Mimir-v1.8-Mini-Helpful-abliterated | ~703,6M | no disponible | no disponible | Variante abliterated, acceso gated |
| Qwen2.5-0.5B / 1.5B | 0,5B / 1,5B | 32K (segun documentacion del autor) | Apache 2.0 (segun documentacion del autor) | Alternativas multilingues de tamano comparable; datos no verificados en esta ficha |

No se dispone de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card detallada, licencia, idiomas declarados ni datos de entrenamiento, lo que impide evaluar su idoneidad para uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a su despliegue.
- Riesgo de alucinacion: inherente a modelos de ~700M de parametros; la abliteration puede agravar la generacion de contenido incorrecto o inseguro.
- Sesgos conocidos: no documentados; el modelo base esta entrenado principalmente en danes, con posibles sesgos culturales y linguisticos de ese corpus.
- Limitaciones de idioma: el soporte fuera del danes es incierto y probablemente pobre.
- Restricciones de licencia: desconocidas; no debe asumirse uso comercial permitido.
- Caveat de produccion: el ajuste "uncensored" elimina filtros de rechazo, por lo que no es adecuado para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Calidad degradada potencial: la abliteration suele reducir ligeramente la coherencia y el conocimiento factual; no hay mediciones publicadas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/DFM-Mimir-v1.8-Mini-Helpful-abliterated
- Modelo base: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful
