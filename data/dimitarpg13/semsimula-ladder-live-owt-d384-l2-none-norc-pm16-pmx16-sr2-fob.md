# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la serie "Semantic Simulation" (SEMSIMULA), un programa experimental que explora modelos de lenguaje conservativos (energy-based models con potencial escalar) en lugar de la arquitectura transformer con atención. Este checkpoint concreto es el gemelo de primer orden (FO-b) del modelo PMX-K16, con 16 pozos de modo de Poisson y entrenado como un flujo de gradiente de primer orden puro, sin dinámica de segundo orden (sin velocidad ni inercia).

El modelo se entrena sobre OpenWebText con un presupuesto exacto de 532,48 millones de tokens (32.500 pasos × 32 × 512) y una dimensión de 384 (d384) con 2 capas (l2). Su relevancia es metodológica: forma parte de un estudio pre-registrado de ablación ("first vs second order") que compara pares de modelos idénticos salvo por el orden de la dinámica, para determinar si el núcleo conservativo necesita dinámica de segundo orden. El resultado declarado es que, con 16 pozos, el modelo de primer orden supera ligeramente a su gemelo de segundo orden (perplejidad 53,73 frente a 54,24, −0,9 %).

Es un modelo pequeño (repo de 0,3 GB), sin atención, con memoria de inferencia constante, orientado exclusivamente a inglés y publicado bajo licencia CC-BY-4.0. No es un modelo de producción, sino una pieza de evidencia experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free); modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, con 16 pozos de modo de Poisson (pm16) y modo pmx16; flujo de gradiente de primer orden (FO-b) |
| Parametros totales | no disponible (dimensión d384, 2 capas; el tamaño del repo es de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo pertenece a la familia SEMSIMULA de "conservative language models": en lugar de la autoatención, modela la generación como un sistema físico con un potencial escalar y dinámica lagrangiana, con relajación exacta de los modos rígidos y del "muelle congelado" de los pozos. La variante PMX-K16 incorpora 16 pozos de modo de Poisson. En este checkpoint la dinámica se reduce a un flujo de gradiente de primer orden verdadero: no hay variable de velocidad ni inercia en ningún punto. Las etiquetas de la model card mencionan además geometría riemanniana, geodésicas, métrica de Jacobi, espacio de Fock, integrador BAOAB y potencial gaussiano anisotrópico como componentes del marco experimental.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la "escalera" Gen 3, desde el paso 0 con semilla 0, igual que su gemelo de segundo orden. Ambos modelos ven los mismos lotes de entrenamiento y evaluación, de modo que la comparación es pareada (las variaciones de evaluación paso a paso correlacionan a 0,999). El estudio está pre-registrado en el repositorio `semsimula-paper` (nota `First_vs_Second_Order_Series.md`, §9), con hipótesis declaradas de antemano (MS2a y MS2b).

## Capacidades
- Generación de texto en inglés (pipeline: text-generation).
- Modelado de lenguaje autorregresivo con perplejidad medida sobre OpenWebText.
- Inferencia sin atención, con memoria constante respecto a la longitud de secuencia (según las etiquetas de la model card).
- No se documentan capacidades de razonamiento avanzado, matemáticas, código, visión, audio, tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingüe: limitada al inglés según el campo `language`.

## Casos de uso
- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la atención es imprescindible en modelado de lenguaje a pequeña escala, gracias a su presupuesto de entrenamiento exacto y reproducible (532,48 M tokens).
- Estudios de ablación de dinámica (primer vs segundo orden): al estar emparejado con su gemelo de segundo orden y compartir lotes de entrenamiento y evaluación, permite medir el efecto del orden de la dinámica con comparación pareada y correlación de 0,999.
- Reproducción de experimentos pre-registrados: el diseño y las hipótesis están documentados en `First_vs_Second_Order_Series.md`, lo que facilita replicar el resultado (perplejidad 53,73) y verificar las predicciones fallidas (MS2a).
- Evaluación de modelos energy-based con potencial escalar: útil para investigadores que quieran analizar la estabilidad y el comportamiento de pozos de modo de Poisson (K=16) en la generación de texto.
- Prototipado académico de inferencia de memoria constante: su naturaleza sin atención permite experimentar con despliegues de memoria acotada en entornos de investigación con recursos limitados.
- Docencia y divulgación: como ejemplo didáctico de modelo de lenguaje no transformer, con código y notas asociadas en el repositorio del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, asentada) | 53,73 (media de las tres últimas evaluaciones cada 500 pasos: 53,77; 53,81; 53,61) |
| Mejor perplejidad registrada | 51,82 en el paso 31.000 |
| Gemelo de segundo orden (PMX-K16) | 54,24 |
| Diferencia frente al gemelo | −0,9 % (comparación pareada por paso: −0,87 %, dispersión 0,14 %) |

Contexto comparativo del estudio (pares del mismo autor, OpenWebText, 532,5 M tokens):

| Par | Segundo orden | Primer orden | Diferencia |
|---|---:|---:|---:|
| OpenWebText sin pozos | 58,32 | 61,16 | +4,9 % |
| OpenWebText, 64 pozos | 54,63 | 54,02 | −1,1 % |
| OpenWebText, 16 pozos (este modelo) | 54,24 | 53,73 | −0,9 % |
| OpenWebText, 2 pozos | 54,71 | 53,81 | −1,6 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que la huella en memoria es reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del repo (0,3 GB) y la dimensión d384.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch, por lo que el despliegue sería mediante código PyTorch propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PMX-K16) | no disponible (d384, l2) | no disponible | 53,73 | CC-BY-4.0 | Hugging Face |
| PMX-K16 (segundo orden, gemelo) | no disponible (d384, l2) | no disponible | 54,24 | CC-BY-4.0 | Hugging Face |
| FO-b-OWT (sin pozos) | no disponible (d384, l2) | no disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| PM64-PMX16 (64 pozos) | no disponible (d384, l2) | no disponible | 54,63 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias
- Modelo de investigación: no está pensado para producción ni para tareas generales; su propósito es la ablación experimental.
- Solo inglés: el campo `language` declara únicamente en.
- Perplejidad elevada (53,73) para un modelo de lenguaje: es coherente con un modelo pequeño (d384, 2 capas) y un presupuesto de entrenamiento de 532,48 M tokens, pero lo hace inadecuado para generación de texto de calidad.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de este tamaño y presupuesto es esperable un riesgo alto.
- Sesgos: no documentados; el entrenamiento sobre OpenWebText hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para ello.
- Resultado pre-registrado fallido: la hipótesis MS2a (ventaja de segundo orden del +1 % al +4 % con K=16) no se cumplió (−0,9 %), lo que debe tenerse en cuenta al interpretar el resultado.
- No hay soporte documentado de cuantización, tool calling, agentes ni despliegue en servidores de inferencia estándar.
- El resultado de perplejidad está marcado como no verificado (`verified: false`) en el model-index.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (escalera OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota pre-registrada del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
