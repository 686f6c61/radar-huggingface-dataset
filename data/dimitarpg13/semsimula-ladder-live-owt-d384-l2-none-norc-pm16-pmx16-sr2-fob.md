# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "SemSimula" (Semantic Simulation). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, sin mecanismo de atención, con inferencia de memoria constante. El modelo tiene una dimensión de estado de 384 (d384), dos capas (l2) y 16 pozos de modo de Poisson (PMX-K16), y se ha entrenado como un flujo de gradiente de primer orden verdadero (FO-b), sin dinámica de segundo orden.

El modelo se entrenó sobre OpenWebText con un presupuesto exacto de 532,48 millones de tokens (32.500 pasos × 32 × 512), siguiendo el mismo calendario y semilla que su gemelo de segundo orden, lo que permite una comparación emparejada paso a paso. Su relevancia es fundamentalmente científica: forma parte de un estudio preregistrado de ablación de mecanismos ("ladder study") que investiga si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual.

El resultado principal es que, con 16 pozos de Poisson, el modelo de primer orden supera ligeramente a su gemelo de segundo orden (perplejidad de validación de 53,73 frente a 54,24, una mejora del 0,9 %), lo que sugiere que los pozos de modo eliminan la ventaja de la dinámica de segundo orden. Es un modelo exclusivamente de investigación, sin utilidad práctica directa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar y mecánica lagrangiana (flujo de gradiente de primer orden, pozos de modo de Poisson) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula ("semsimula"), una línea de modelos de lenguaje conservativos ("conservative-language-model") que sustituyen el mecanismo de atención por un potencial escalar con dinámica física. La variante concreta es PMX-K16: incorpora 16 pozos de modo de Poisson ("Poisson-mode wells") y se entrena como un flujo de gradiente de primer orden verdadero ("first-order gradient flow", FO-b), en el que el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin ninguna variable de velocidad. Las etiquetas del modelo mencionan además geometría riemanniana, geodésicas riemannianas, métrica de Jacobi, espacio de Fock, potencial gaussiano anisotrópico, integrador BAOAB y "cfc", aunque la model card no detalla su papel exacto en esta variante.

El entrenamiento se realizó sobre el conjunto de datos `Skylion007/openwebtext` con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), partiendo del paso 0 con semilla 0, idéntico a su gemelo de segundo orden. Ambos modelos ven los mismos lotes de entrenamiento y evaluación, de modo que su diferencia se mide de forma emparejada (las variaciones de evaluación paso a paso correlacionan a 0,999). El estudio está preregistrado en el documento `First_vs_Second_Order_Series.md` (§9), con hipótesis MS2a y MS2b definidas de antemano. La innovación técnica destacable es la eliminación de la atención y de la dinámica de segundo orden, manteniendo inferencia de memoria constante.

## Capacidades

- Generación de texto en inglés, con perplejidad de validación de 53,73 en OpenWebText (bloque de 512).
- Modelo de lenguaje autorregresivo sin atención ("attention-free") con inferencia de memoria constante.
- Arquitectura de física conservativa: potencial escalar, mecánica lagrangiana, flujo de gradiente de primer orden.
- Capacidad de investigación: sirve como punto de comparación emparejado frente a su gemelo de segundo orden en un estudio de ablación preregistrado.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento ("thinking mode").
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve para reproducir y verificar el resultado de que, con 16 pozos de Poisson, la dinámica de primer orden iguala o supera a la de segundo orden (53,73 frente a 54,24). Es adecuado porque el entrenamiento está preregistrado y emparejado por paso con su gemelo.
- Ablación de mecanismos ("mechanism ablation"): comparar sistemáticamente variantes de la escalera SemSimula (0, 2, 16 y 64 pozos; primer orden frente a segundo orden) sobre el mismo corpus y presupuesto de tokens, gracias al control exacto de 532,48 millones de tokens.
- Estudio de modelos de lenguaje conservativos y basados en energía: analizar cómo un potencial escalar y una métrica de Jacobi sustituyen a la atención en la modelización del lenguaje, con inferencia de memoria constante.
- Evaluación de perplejidad en OpenWebText: usar el modelo como referencia de perplejidad (51,82 en el mejor paso, 31.000; 53,73 asentado) para calibrar otras variantes de la familia.
- Docencia y divulgación sobre modelos físicos: ilustrar cómo se entrena un flujo de gradiente de primer orden con relajación exacta de modos rígidos y sin variables de velocidad.
- Reproducción de experimentos preregistrados: validar las hipótesis MS2a y MS2b del estudio "First vs Second Order", ya que el modelo comparte lotes y semilla con su gemelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada) | 53,73 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Mejor perplejidad | 51,82 (paso 31.000) |
| Perplejidad asentada (media de las tres últimas evaluaciones) | 53,73 (53,77; 53,81; 53,61) |
| Gemelo de segundo orden (PMX-K16) | 54,24 |
| Diferencia frente al gemelo | −0,9 % (emparejada por paso: −0,87 %, dispersión 0,14 %) |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, aunque no se detalla el número de parámetros ni la cuantización.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,3 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: la librería declarada es PyTorch (`library_name: pytorch`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La arquitectura sin atención promete inferencia de memoria constante, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PMX-K16) | no disponible | no disponible | 53,73 | CC-BY-4.0 | Hugging Face |
| Gemelo de segundo orden (PMX-K16) | no disponible | no disponible | 54,24 | CC-BY-4.0 | Hugging Face |
| PMX con 64 pozos (FO-b-PMX) | no disponible | no disponible | 54,02 | CC-BY-4.0 | Hugging Face |
| PM2-PMX16 (FO-b) | no disponible | no disponible | 53,81 | CC-BY-4.0 | Hugging Face |
| SR2 sin pozos (FO-b-OWT) | no disponible | no disponible | 61,16 | CC-BY-4.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia SemSimula, ya que no se proporcionan datos frente a transformers convencionales de tamaño comparable.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés: no hay soporte multilingüe documentado.
- Perplejidad elevada (53,73 en OpenWebText) en comparación con transformers modernos de tamaño similar, lo que indica una calidad de generación limitada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de lenguaje sin ajuste por instrucciones ni RLHF documentado, es esperable una generación poco alineada.
- Sesgos: no documentados; al entrenarse sobre OpenWebText, hereda los sesgos del corpus.
- Longitud de contexto: no disponible; la evaluación se realiza a bloque de 512 tokens, por lo que no hay evidencia de manejo de contextos largos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías ni soporte.
- Caveat importante: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); la hipótesis preregistrada MS2a se registró como "MISS" (el primer orden superó al segundo en −0,9 %).
- No se documentan cuantizaciones, formatos GGUF ni herramientas de despliegue estándar, lo que dificulta su integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Colección "First vs Second Order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección "Gen 3": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio preregistrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
