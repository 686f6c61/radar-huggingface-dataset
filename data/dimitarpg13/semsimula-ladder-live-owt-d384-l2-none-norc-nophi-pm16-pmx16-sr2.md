# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

Este modelo es un checkpoint de investigación de la familia semsimula, desarrollado por el autor independiente dimitarpg13, que explora una arquitectura de lenguaje no basada en transformer ni en atención. Se trata de un modelo de lenguaje "conservativo" fundamentado en mecánica lagrangiana: en lugar de calcular atención sobre pares de tokens, integra de forma exacta un flujo de segundo orden amortiguado con 16 pozos de modo de Poisson (pozos de potencial anisótropo gaussiano) que actúan como registros de contexto.

El modelo se denomina PMX-K16-NP y es la variante de la generación 3 entrenada sin la fuerza de par (pair force) enrutada. Resuelve una pregunta de ablación de mecanismos: si en un flujo de segundo orden la interacción de pares aporta algo medible. El veredicto publicado es que no: la perplejidad de validación apenas cambia (54,21 frente a 54,24, un −0,06 %), mientras que en primer orden prescindir de ella mejora un 0,63 %.

Es relevante por su valor metodológico más que por su rendimiento: forma parte de un estudio de escalera (ladder study) pre-registrado, con presupuesto de tokens emparejado, que aísla el efecto de mecanismos arquitectónicos concretos. Tiene 76.440.514 parámetros, se entrena sobre OpenWebText y solo soporta inglés. El contexto no está especificado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, integrador exacto de segundo orden (BAOAB) y 16 pozos de modo de Poisson |
| Parámetros totales | 76.440.514 (entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es no transformer y sin atención. El modelo se formula como un sistema dinámico conservativo: un potencial escalar genera fuerzas y la generación avanza mediante un integrador de segundo orden amortiguado (BAOAB, variante de Langevin) aplicado de forma exacta. Los 16 pozos de modo de Poisson (potencial gaussiano anisótropo) actúan como registros de contexto. Los tokens se comunican únicamente a través de cinco canales de contexto enrutados por contenido (ξ, multi-channel xi), sin red de puntuación (score network), sin enrutamiento top-k y sin potencial de pares. La formulación es plenamente conservativa y se apoya en geometría riemanniana (geodésicas, métrica de Jacobi). El nombre del checkpoint codifica la configuración: d384 (dimensión), l2 (capas), pm16/pmx16 (pozos), sr2 (segunda generación de escalera), none/norc/nophi (sin enrutamiento, sin phi).

El entrenamiento se realizó desde cero sobre el dataset Skylion007/openwebtext, con un presupuesto de exactamente 532.480.000 tokens (32.500 pasos × 32 × 512). Comparte corpus, tokenizador, calendario, lotes y semilla con PMX-K16, de modo que la comparación es emparejada. No se menciona RLHF ni DPO. La innovación destacable es la ablación pre-registrada de la fuerza de par en un flujo de segundo orden: el modelo tiene 137.803 parámetros menos que su padre al eliminar la fuerza de par, su cabeza de puntuación y su escala por capa.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelado de lenguaje autorregresivo con perplejidad de validación medida sobre OpenWebText.
- Razonamiento de contexto largo a través de los canales ξ y los pozos de modo, sin atención explícita.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking mode).
- Su función principal es servir como artefacto de investigación para estudios de ablación de mecanismos.

## Casos de uso

- Investigación en arquitecturas no transformer: sirve como punto de comparación controlado para medir el efecto de eliminar la fuerza de par en flujos de segundo orden, con presupuesto de tokens y semilla emparejados.
- Reproducción de estudios de ablación pre-registrados: el modelo completa un diseño factorial 2×2 (orden × fuerza de par) junto a sus tres hermanos, útil para validar metodologías de ciencia experimental en IA.
- Estudio de modelos de lenguaje basados en energía: permite analizar cómo un potencial escalar y un integrador de Langevin generan texto, frente a la atención softmax convencional.
- Docencia y divulgación: ilustra mecánica lagrangiana, integradores simplécticos y geometría riemanniana aplicados a modelado de lenguaje con un modelo de 76 M de parámetros manejable.
- Experimentos de perplejidad a bloque 512: útil como referencia de perplejidad (54,21) en OpenWebText para trabajos que comparen arquitecturas alternativas a GPT-2.
- Pruebas de infraestructura de entrenamiento: su registro de salud de ejecución (sin pasos omitidos, norma de gradiente controlada) lo hace adecuado como caso de prueba de pipelines de entrenamiento de segundo orden.
- No se recomienda para aplicaciones de producción de texto, atención al cliente o generación de código, dado su carácter de investigación y su rendimiento limitado.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) sobre OpenWebText, split de validación:

| Modelo | Orden | Fuerza de par | Parámetros | PPL asentada | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (PMX-K16-NP) | Segundo | Ninguna | 76.440.514 | 54,21 | 1,088× |
| PMX-K16 | Segundo | Entrenada | 76.578.318 | 54,24 | 1,089× |
| FO-b-PMX-K16-NP | Primero | Ninguna | 76.440.514 | 53,39 | 1,072× |
| FO-b-PMX-K16 | Primero | Entrenada | 76.578.318 | 53,73 | 1,079× |
| SR2-NP (sin pozos) | Segundo | Ninguna | 76.434.307 | 58,51 | 1,175× |
| Brazo gpt2-matched | — | — | — | 49,81 | 1,000× |

La métrica "asentada" es la media de las tres últimas evaluaciones (54,19; 54,31; 54,12); el mejor valor fue 52,26 en el paso 31.000. La perplejidad se mide a bloque 512. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,4 M de parámetros, en FP32 ocupa aproximadamente 0,3 GB de pesos; en FP16 unos 0,15 GB, más estados del integrador y activaciones. No se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede usar RTX 3060, RTX 4090, A100 o H100 sin problemas de capacidad.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna.
- Opciones de despliegue: al ser un modelo PyTorch no transformer, no es compatible con vLLM, TGI ni llama.cpp de forma estándar; requiere el código de inferencia propio de semsimula. Ollama no lo soporta.
- Latencia y throughput estimados: no disponibles; el integrador de segundo orden con pasos BAOAB puede ser más costoso por token que una pasada transformer de tamaño equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (PMX-K16-NP) | 76,4 M | No disponible | 54,21 | CC-BY-4.0 | Hugging Face |
| PMX-K16 | 76,6 M | No disponible | 54,24 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16-NP | 76,4 M | No disponible | 53,39 | CC-BY-4.0 | Hugging Face |
| GPT-2 (referencia gpt2-matched) | ~124 M | 1.024 | 49,81 | MIT | Hugging Face |

La comparación relevante es con los hermanos de la escalera semsimula y con GPT-2 como referencia de la misma familia de datos. El modelo no supera a GPT-2 en perplejidad (1,088× peor), y la variante de primer orden sin fuerza de par es la mejor de la escalera (53,39).

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés; no hay soporte multilingüe documentado.
- Perplejidad superior a GPT-2 (54,21 frente a 49,81), por lo que la calidad de generación es limitada.
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus OpenWebText hereda los sesgos de Reddit.
- Longitud de contexto no especificada; las evaluaciones usan bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- No es compatible con los runners estándar (vLLM, llama.cpp, TGI); requiere código propio para inferir.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Modelo padre PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante de primer orden sin fuerza de par: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Variante de primer orden con fuerza de par: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- SR2-NP sin pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota metodológica stage 3f: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
