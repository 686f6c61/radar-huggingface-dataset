# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied` (abreviado SR2-T) es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del programa SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y fuerzas de par enrutadas, entrenado desde cero sobre OpenWebText con embeddings de entrada y cabeza de salida atados (tied embeddings). Tiene 57.273.422 parámetros y una dimensión oculta de 384.

El modelo forma parte de un estudio de ablación en escalera (ladder study) pre-registrado que compara cuatro variantes en una rejilla de dos factores: presencia o ausencia de fuerza de par y embeddings atados o separados. SR2-T es la cuarta esquina de esa rejilla: conserva la fuerza de par y ata los embeddings, lo que reduce el número de parámetros en 19,3 millones (25 %) respecto a SR2, pero degrada la perplejidad de validación de 58,32 a 61,27.

Su relevancia es fundamentalmente científica: documenta una interacción negativa entre dos mecanismos de diseño (la fuerza de par y el atado de embeddings) y sirve como evidencia para decidir qué configuración usar en despliegue dentro de esta familia de modelos no-transformer y sin atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención; potencial escalar con fuerzas de par y embeddings atados (tied embeddings) |
| Parametros totales | 57.273.422 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,5 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de la familia SemSimula, descrita por el autor como un núcleo conservativo con integrador exacto, potencial gaussiano anisotrópico, espacio de Fock, geometría riemanniana con métrica de Jacobi y dinámica tipo BAOAB/CFC. No emplea mecanismo de atención. La variante SR2-T ata la matriz de embedding de entrada (50.257 × 384) con la cabeza de salida, manteniendo el sesgo de salida, lo que elimina la cabeza separada de SR2.

El entrenamiento se realizó desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico en corpus, tokenizador, semilla y lotes de validación al resto de modelos de la comparativa. El autor reporta 1,28 s por paso de entrenamiento en una A100, con pico de memoria de 20,6 GB en entrenamiento y 25,0 GB con evaluación, y lote de 16 con 2 acumulaciones. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad sobre OpenWebText.
- Arquitectura sin atención y sin transformer, pensada como objeto de estudio de mecanismos conservativos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.
- Soporte multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado frente a SR2, SR2-NP y SR2-NP-T para estudiar el efecto del atado de embeddings y de la fuerza de par.
- Reproducción de experimentos pre-registrados: permite verificar las predicciones ST1–ST4 del autor y la interacción documentada entre ambos mecanismos.
- Estudio de modelos de lenguaje conservativos: útil para analizar dinámicas lagrangianas, integradores exactos y potenciales escalares en tareas de modelado de lenguaje.
- Benchmark de perplejidad en OpenWebText: referencia para validar implementaciones propias de la familia SemSimula con el mismo presupuesto de tokens (532,48 M).
- Análisis de eficiencia de parámetros: con 57,3 M de parámetros y 0,5 GB de repositorio, es adecuado para experimentos en una sola GPU y para comparar el coste del atado de embeddings (19,3 M de parámetros ahorrados).
- Docencia y divulgación: ejemplo práctico de modelo de lenguaje no-transformer, sin atención, entrenado desde cero con presupuesto de cómputo modesto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, settled) | 61,27 |
| Mejor perplejidad observada | 59,24 (paso 31.000) |
| Evaluaciones del promedio settled | 61,38 / 61,31 / 61,13 |

Comparativa declarada por el autor en la model card:

| Modelo | Fuerza de par | Cabeza de salida | Parámetros | PPL settled | Frente a GPT-2 |
|---|---|---|---:|---:|---:|
| SR2-T (este modelo) | sí | atada | 57.273.422 | 61,27 | 1,230× |
| SR2 | sí | separada | 76.572.110 | 58,32 | 1,171× |
| SR2-NP | no | separada | 76.434.307 | 58,51 | 1,175× |
| SR2-NP-T | no | atada | 57.135.619 | 59,35 | 1,192× |
| gpt2-matched | — | atada | no disponible | 49,81 | 1,000× |

Interacción documentada (perplejidad settled): con fuerza de par, el atado cuesta +4,9 % (0,049 nats); sin fuerza de par, cuesta +1,4 % (0,014 nats). El valor de la fuerza de par pasa de +0,3 % sin atar a −3,2 % con atado; la interacción es de 0,035 nats.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,3 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,23 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor reporta entrenamiento en una A100 (pico de 20,6 GB en entrenamiento, 25,0 GB con evaluación). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (0,5 GB de repositorio), aunque no hay datos de latencia ni de soporte de cuantización.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, 1,28 s por paso en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-T (este modelo) | 57.273.422 | no disponible | 61,27 | CC-BY-4.0 | Hugging Face |
| SR2 | 76.572.110 | no disponible | 58,32 | CC-BY-4.0 (según familia) | Hugging Face |
| SR2-NP | 76.434.307 | no disponible | 58,51 | CC-BY-4.0 (según familia) | Hugging Face |
| SR2-NP-T | 57.135.619 | no disponible | 59,35 | CC-BY-4.0 (según familia) | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es de investigación y no está pensado para producción; la model card lo enmarca en un estudio de ablación pre-registrado.
- Perplejidad de validación de 61,27, un 23,0 % peor que el brazo gpt2-matched (49,81) y un 5,1 % peor que SR2.
- La combinación de fuerza de par y embeddings atados degrada el rendimiento: el autor recomienda explícitamente que, en despliegue, un modelo con embeddings atados prescinda de la fuerza de par.
- Las cuatro predicciones pre-registradas (ST1–ST4) fallaron, lo que indica que el comportamiento observado contradice las hipótesis iniciales del autor.
- Solo soporta inglés; no hay datos de contexto máximo ni de cuantización.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de 57 M de parámetros entrenado con 532,48 M de tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan condiciones adicionales.
- No hay soporte declarado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied
- SR2 (variante sin atar): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-T: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de configuración y puntuación (stage 3d): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3d_SR2_Tied_With_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
