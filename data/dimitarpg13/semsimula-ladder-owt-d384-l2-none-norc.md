# dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la Generación 2 de la escalera de mecanismos SemSimula. Se trata de un modelo de lenguaje "conservador" (fully-conservative) de arquitectura no transformer y sin atención, basado en un formalismo de potencial escalar y mecánica lagrangiana con espacio de Fock, entrenado sobre OpenWebText con 384 dimensiones de modelo y 2 capas. El brazo concreto que representa este checkpoint es el control "conservative-only", en el que se elimina el mecanismo de Fock (la ruta registro-a-token).

El modelo resuelve un problema de investigación concreto: aislar el coste de cada componente mecanístico de la arquitectura Fock-PARFLM comparándolo con un GPT-2 emparejado bajo el mismo presupuesto de tokens (532.480.000 tokens en todos los brazos). Es relevante ahora porque la model card advierte explícitamente de que esta generación fue entrenada con las fuentes de Vφ y ξ desconectadas (detached), lo que provocó "inanición de gradiente" en las rutas causales; los modelos de la Generación 3 con gradientes vivos cambian sustancialmente los resultados (este brazo pasa de 87,93 a 57,76 de perplejidad). Por tanto, este checkpoint debe considerarse un control histórico, no un modelo de producción.

Arquitectura no transformer, sin atención, con inferencia de memoria constante, potencial gaussiano anisotrópico, integrador BAOAB y geometría riemanniana (métrica de Jacobi). El contexto de entrenamiento es de bloques de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; Fock-PARFLM con potencial escalar conservador (Lagrangian mechanics, energy-based model, physics-informed) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento/evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM, una arquitectura de lenguaje no transformer y sin mecanismo de atención, formulada como un sistema físico: un potencial escalar Vφ y un campo de intercambio ξ que actúan sobre un espacio de Fock, con dinámica integrada mediante el esquema BAOAB y geometría riemanniana (geodésicas riemannianas, métrica de Jacobi). La inferencia tiene coste de memoria constante, lo que la diferencia de los transformers con caché KV creciente. Este brazo concreto ("none-norc") es el control conservador puro: elimina el mecanismo de Fock, es decir, la ruta de registro a token, y conserva únicamente el potencial escalar.

El entrenamiento se realizó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512) idéntico al de todos los brazos de la escalera, con el mismo corpus, tokenizador y lotes de validación. La innovación metodológica es el diseño pre-registrado de la escalera: cinco modelos que difieren en exactamente un mecanismo cada uno, de modo que cada diferencia de perplejidad aísla un componente por construcción. La advertencia crítica de la model card es que esta Generación 2 se entrenó con las fuentes de Vφ y ξ desconectadas (detached), de forma que ningún gradiente de pérdida alcanzaba un token anterior a través de esos canales; esto motivó la Generación 3 con gradientes vivos.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad medida sobre OpenWebText.
- Inferencia con memoria constante (sin caché KV creciente), gracias a la arquitectura sin atención.
- Capacidad de investigación: sirve como control experimental para aislar el efecto del mecanismo de Fock y de la conservatividad.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think): no hay evidencia de ninguna de estas capacidades en la información disponible.
- Multilingüe: no; solo inglés.

## Casos de uso

- Control experimental en estudios de ablación de mecanismos: este checkpoint es el brazo de referencia para medir el coste de eliminar la ruta registro-a-token en la escalera SemSimula, comparándolo con los brazos `attention`, `attention-potential` y `no-exchange` bajo el mismo presupuesto de tokens.
- Reproducción de resultados de investigación: permite verificar la perplejidad declarada (87,93 en validación a bloque 512) y contrastarla con la Generación 3 de gradientes vivos (57,76), documentando el efecto de la desconexión de gradientes.
- Estudio de arquitecturas sin atención: sirve para analizar el comportamiento de modelos de lenguaje basados en potenciales escalares y dinámica lagrangiana frente a transformers emparejados (GPT-2 baseline con PPL 49,81).
- Análisis de eficiencia de memoria en inferencia: al tener memoria constante, es útil para prototipar escenarios de despliegue con presupuesto de memoria fijo, aunque su calidad de generación es limitada.
- Docencia y divulgación técnica: ilustra de forma concreta cómo se diseña una escalera de ablación pre-registrada con presupuesto de tokens igualado.
- Evaluación de métodos de integración física en modelos de lenguaje: permite estudiar el efecto del integrador BAOAB y de la métrica de Jacobi en la dinámica de generación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad a bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 87,93 |

Comparación dentro de la escalera SemSimula (Generación 2, mismo presupuesto de 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL asentada | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, exchange field on | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, exchange field as potential | parte no conservadora del campo de intercambio | 80,90 | 1,624× |
| Fock-PARFLM, no exchange field | el campo de intercambio | 66,98 | 1,345× |
| **Conservative-only control (este modelo)** | mecanismo de Fock (ruta registro-a-token) | **87,93** | **1,765×** |

La model card retira la lectura de estas diferencias como "precio de la conservatividad" o "precio del mecanismo de Fock", porque la convención de fuentes desconectadas invalidaba esa atribución. Con gradientes vivos (Generación 3), este brazo pasa de 87,93 a 57,76 de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,6 GB, lo que sugiere que el checkpoint cabe holgadamente en GPU consumer, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos (0,6 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; la librería declarada es `pytorch`, sin soporte documentado de vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no transformer, es improbable que funcione en los runners estándar de transformers sin código personalizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `semsimula-ladder-owt-d384-l2-none-norc` (este) | no disponible | 512 | 87,93 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` | no disponible | 512 | 49,81 | no disponible | Hugging Face |
| `semsimula-ladder-owt-d384-l2-attention` | no disponible | 512 | 63,51 | no disponible | Hugging Face |
| `semsimula-ladder-owt-d384-l2-none` | no disponible | 512 | 66,98 | no disponible | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-none-norc` (Gen 3, gradientes vivos) | no disponible | 512 | 57,76 | no disponible | Hugging Face |

Los comparables más directos son los otros brazos de la misma escalera; no se dispone de datos de modelos externos de la misma categoría (arquitecturas no transformer basadas en potenciales) en la información proporcionada.

## Limitaciones y advertencias

- Modelo superseded: la propia model card lo marca como "Generation 2 of 3: superseded, kept as the paired control". No debe usarse como modelo de producción.
- Convención de fuentes desconectadas: el entrenamiento desconectó las fuentes de Vφ y ξ, impidiendo que el gradiente de pérdida llegara a tokens anteriores por esos canales; las perplejidades son mediciones correctas de esa convención, pero las lecturas atribuidas al coste del mecanismo de Fock o de la conservatividad están retiradas.
- Calidad de generación limitada: perplejidad de 87,93 frente a 49,81 de un GPT-2 emparejado (1,765× peor), lo que implica un modelado del lenguaje claramente inferior.
- Solo inglés: no hay capacidades multilingües.
- Contexto corto: bloques de 512 tokens; no se documenta extensión de contexto.
- Sin capacidades de agente, tool calling, razonamiento multi-paso ni visión.
- Riesgo de alucinación: no evaluado en la información disponible; por su baja calidad de modelado cabe esperar generaciones poco fiables.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de idoneidad.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos de texto web en inglés.
- Despliegue: al ser una arquitectura no transformer, requiere código personalizado; no hay integración documentada con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo `attention_potential` con gradientes vivos (rglive): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo `no-exchange`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Gen 3 `live-owt-d384-l2-attention-potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Gen 3 `live-owt-d384-l2-none`: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gen 3 `live-owt-d384-l2-none-norc`: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Gen 3 (CFC-BAOAB, gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de investigación sobre inanición de gradiente: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
