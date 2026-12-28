# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face dimitarpg13 dentro del proyecto de investigación semsimula. No es un transformer: se formula como un flujo de gradiente de primer orden derivado de un potencial escalar V_θ, con integración exacta de los modos rígidos y sin bloque de atención ni fuerzas de pares entre tokens. Tiene 76,4 millones de parámetros entrenables y una dimensión de modelo de 384 (d384), dos capas (l2) y 16 pozos de modo Poisson (pm16/pmx16).

El modelo se ha entrenado desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de la escalera experimental del autor, lo que permite comparaciones emparejadas. Su relevancia es metodológica: forma parte de un estudio pre-registrado de ablación de mecanismos ("ladder study") en el que se predijeron resultados antes del entrenamiento y se verificaron después.

El resultado principal de esta variante es que entrenar sin la fuerza de pares V_φ mejora el modelo en lugar de degradarlo: obtiene una perplejidad de validación asentada de 53,39 frente a 53,73 de su gemelo FO-b-PMX-K16 que sí la incluye (−0,63 %). Se distribuye bajo licencia CC-BY-4.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo de lenguaje no-transformer (sin bloque de atención), flujo de gradiente de primer orden sobre potencial escalar V_θ, con 16 pozos de modo Poisson, integrador exacto y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.440.514 (entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los entrenamientos y evaluaciones se realizan con bloques de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repositorio 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer por completo: no hay bloque de atención ni mecanismo de atención, y el modelo se construye como un sistema físico-conservativo donde la dinámica del estado es un flujo de gradiente de primer orden generado por un potencial escalar aprendido. No existe variable de velocidad en ningún punto; los pozos de 16 modos Poisson y los modos rígidos de V_θ se relajan de forma exacta mediante un integrador exacto. La geometría se trata con geodésicas riemannianas y métrica de Jacobi, y el potencial es una gaussiana anisótropa. El modelo implementa además "Poisson-mode registers" (registros de modo) y canales de contexto ξ con enrutado por contenido (cinco canales), etiquetas asociadas a "multi-channel xi" y "Fock-space".

Esta variante concreta, denominada FO-b-PMX-K16-NP, se entrena sin la fuerza de pares enrutada V_φ: no hay red de puntuación (score network), ni enrutado top-k, ni potencial de pares. Los demás tokens solo influyen en un token a través de los cinco canales de contexto ξ enrutados por contenido. Respecto a su gemelo FO-b-PMX-K16 (que sí entrena la fuerza de pares), se eliminan 137.803 parámetros: la propia fuerza de pares, su cabeza de puntuación y su escala por capa; el resto de la configuración es idéntica.

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el mismo calendario, lotes y semilla que FO-b-PMX-K16, lo que habilita la comparación pareada. El autor indica que el modelo propone el uso de "cfc" y "baoab" como componentes asociados, y que se entrena con gradientes en vivo ("live-gradients", generación 3). Respecto a la salud del entrenamiento: no hubo pasos omitidos ni activaciones de watchdog o de detección de picos; la norma global del gradiente superó 1,0 en 15 de los 650 pasos registrados (11 de ellos en el calentamiento, máximo 1,50 en el paso 1.000); el coste fue de 0,974 s por paso y el pico de memoria de entrenamiento fue de 17,5 GB (24,6 GB con evaluación). Toda la comparación sigue un protocolo pre-registrado: las predicciones se propusieron el 2026-11-22, se confirmaron el mismo día y la tolerancia del +2 % se fijó el 2026-11-24 antes del lanzamiento.

## Capacidades

- Generación de texto autorregresiva en inglés, con el pipeline `text-generation`.
- Razonamiento y modelado probabilístico del lenguaje mediante dinámica conservativa sobre un potencial escalar, no mediante atención.
- Evaluación cuantitativa de perplejidad en el conjunto de validación de OpenWebText a bloques de 512 tokens.
- Naturaleza de investigación: sirve como artefacto de ablación reproducible (eliminación de la fuerza de pares) dentro de una escalera experimental con presupuesto de tokens emparejado.
- No dispone de soporte de tool calling / function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso en el sentido de los LLM conversacionales.
- Capacidades multilingües limitadas: solo inglés.
- No dispone de visión, audio, modo de pensamiento ni recuperación de contexto largo más allá de bloques de 512 tokens.

## Casos de uso

- Investigación sobre arquitecturas no-transformer: el modelo sirve para validar si un flujo de gradiente de primer orden derivado de un potencial escalar puede modelar lenguaje con una perplejidad competitiva frente a transformers pequeños (1,072× la de GPT-2 en la comparativa del autor). Es adecuado porque su arquitectura está documentada paso a paso y su resultado es reproducible con un presupuesto de tokens fijo.
- Estudios de ablación mecánica: permite cuantificar el efecto de eliminar la fuerza de pares en un modelo de primer orden comparándolo con su gemelo FO-b-PMX-K16 bajo los mismos datos, semilla y calendario. El autor reporta que prescindir del potencial de pares costó +3,60 % al eliminar la fuerza de un modelo ya entrenado con ella, pero entrenar sin ella mejora −0,68 % sobre 16 ventanas de 512 tokens.
- Reproducción de experimentos con protocolo pre-registrado: los resultados esperados (perplejidad asentada de 53,39 frente a 53,73) se predijeron con probabilidad del 70 % antes de entrenar; el modelo es útil como caso de referencia para metodología experimental en ML.
- Docencia sobre modelos basados en energía y física estadística: el modelo sirve de ejemplo tangible de conservatividad, integración exacta de modos rígidos y geometría riemanniana aplicada a la generación de texto, al no haber atención ni transformer.
- Evaluación de la generación en OpenWebText: es útil para medir perplejidad a bloques de 512 y comparar de forma pareada contra los 5 modelos de la escalera del autor (SR2-NP con 58,51, PMX-K16 con 54,24, etc.).
- Aplicaciones de nicho de generación en inglés de baja exigencia: solo tiene sentido si el requisito es experimentar con modelos basados en energía; no se recomienda para producción general.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| Perplejidad de validación (bloque 512, asentada) | 53,39 | OpenWebText, split de validación |
| Mínimo (best) observado | 51,53 (paso 31.000) | OpenWebText, validación |
| Media de las tres últimas evaluaciones | 53,37 / 53,55 / 53,26 | OpenWebText, validación |
| Ratio frente a GPT-2 | 1,072× | (comparativa declarada por el autor) |

| Comparación (declarada por el autor) | Perplejidad asentada | Diferencia de esta variante |
|---|---|---|
| Esta variante (FO-b-PMX-K16-NP) | 53,39 | — |
| FO-b-PMX-K16 (con fuerza de pares) | 53,73 | −0,63 % |
| PMX-K16 (segundo orden, con fuerza de pares) | 54,24 | −1,57 % |
| SR2-NP (sin pozos) | 58,51 | −8,75 % |
| Arm gpt2-matched | 49,81 | +7,19 % |

## Requisitos de hardware

- El repositorio ocupa 0,9 GB, compatible con cargar el modelo en pesos PyTorch (fp32 a ~0,3 GB solo de parámetros a 76,4 M, aunque el tamaño del repo incluye el formato de checkpoint).
- Memoria pico de entrenamiento reportada por el autor: 17,5 GB sin evaluación y 24,6 GB con evaluación, lo que indica que el entrenamiento cabe en GPUs con 24 GB (RTX 4090).
- No se han publicado datos de VRAM para inferencia ni de cuantización (no disponible).
- No se conocen opciones de despliegue estándar (vLLM, llama.cpp, Ollama o TGI) en la información disponible; la librería declarada es `pytorch`.
- Latencia y rendimiento de inferencia: no disponible. Solo se reporta el coste de entrenamiento (0,974 s por paso).
- GPU recomendadas: no disponible; por el pico de memoria de entrenamiento, hardware de 24 GB o superior parece suficiente, pero no hay confirmación del autor para inferencia.

## Comparativa con modelos similares

| Modelo | Orden | Fuerza de pares | Parametros | PPL asentada | Licencia |
|---|---|---:|---:|---:|---|
| Esta variante (FO-b-PMX-K16-NP) | primero | ninguna | 76.440.514 | 53,39 | CC-BY-4.0 |
| FO-b-PMX-K16 | primero | entrenada | 76.578.318 | 53,73 | no disponible en la información |
| PMX-K16 (segundo orden) | segundo | entrenada | 76.578.318 | 54,24 | no disponible en la información |
| SR2-NP (sin pozos) | segundo | ninguna | 76.434.307 | 58,51 | no disponible en la información |
| gpt2-matched | no disponible | no disponible | no disponible | 49,81 | no disponible en la información |

La comparativa se limita a la escalera experimental del propio autor; no hay modelos externos de la misma categoría comparados en la información disponible. La variante con la perplejidad más baja de la serie es el arm gpt2-matched (49,81), pero no participa en el protocolo de ablación de la fuerza de pares.

## Limitaciones y advertencias

- El propio autor indica que la métrica de perplejidad del model-index no está verificada (`verified: false`); el presupuesto del benchmark es autoreportado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse solo en OpenWebText en inglés, hereda los sesgos habituales de ese corpus.
- Riesgo de alucinación: no se evalúa ni se documenta; no hay datos de calidad de generación más allá de la perplejidad.
- Limitaciones de contexto: la arquitectura y el entrenamiento se definen para bloques de 512 tokens; no se documenta capacidad de contexto extendido.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es experimental y no se recomienda para producción.
- Caveat de investigación: es un artefacto de ablación con cambios de mecanismo respecto a su gemelo FO-b-PMX-K16; cualquier conclusión extraída del modelo debe considerarse en el marco del estudio pre-registrado y de la escalera emparejada.
- El resultado de 53,39 corresponde a la media de las tres últimas evaluaciones; el mínimo fue 51,53 en el paso 31.000, por lo que la variabilidad entre evaluaciones es relevante.
- No hay soporte de tool calling, agentes, visión ni multilingüismo; no debe esperarse un uso de asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Modelo gemelo FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- PMX-K16 (segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- SR2-NP (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Arm gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Collections Gen 3 y first-vs-second-order:
  - https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
  - https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota experimental (stage 3e) del repositorio del proyecto: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3e_FO_b_PMX_K16_Without_Pair_Force.md
- Repositorio semsimula-paper (raíz): https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
