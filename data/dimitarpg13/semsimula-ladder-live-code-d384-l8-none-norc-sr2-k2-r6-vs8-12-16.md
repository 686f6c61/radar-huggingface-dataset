# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16

## Resumen

Este modelo, `semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16` (abreviado K2-L8-R6-VS-CODE), es un modelo de lenguaje conservador desarrollado por el investigador independiente dimitarpg13 como parte de la tercera generación (Gen 3) de la familia SemSimula. A diferencia de un transformer convencional, no emplea bloques de atención: cada fuerza sobre un token es el gradiente de un potencial escalar aprendido a contexto fijo, inspirado en la mecánica lagrangiana y los modelos basados en energía.

El modelo se entrena sobre código Python (dataset CodeParrot clean) y aborda una pregunta de investigación concreta: si se entrena con un número de pasos de integración N sorteado en cada paso del optimizador entre {8, 12, 16} sobre un tiempo de integración fijo T = 8, la pila completa de capas se comporta como una aproximación de un flujo continuo que "refina" al evaluarse con más pasos. Esto lo distingue de su modelo padre, entrenado solo con N = 8, que pierde rendimiento al evaluarse con más pasos.

Su relevancia es principalmente científica: alcanza una perplejidad de 5,65 sobre CodeParrot validación, un 13,9% por detrás de un GPT-2 emparejado en tokens (4,96), a cambio de una propiedad de refinamiento de pila completa verificada empíricamente. Es un artefacto de investigación con licencia CC-BY-4.0, útil para quien estudie arquitecturas no basadas en atención, integradores simplécticos aplicados a modelado de lenguaje o estudios de ablation pre-registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservador no transformer (sin atención, sin registro ni campo de intercambio); potencial escalar aprendido con pozos anisotrópicos gaussianos de rango 6, integrador BAOAB/CFC |
| Parametros totales | 53.115.092 |
| Parametros activos | no disponible (arquitectura no MoE; todos los parámetros participan en cada paso) |
| Longitud de contexto | 512 tokens (bloque de evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (codigo Python) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia SemSimula de modelos de lenguaje conservadores: en lugar de atención, el modelo define un potencial escalar aprendido del que se derivan fuerzas sobre los tokens, de modo que la dinámica es (casi exactamente) conservadora. La única excepción medida es el término straight-through de la selección top-k de fuentes del potencial de pares, que puede eliminarse en evaluación con una pérdida de 0,0006 nats. Este modelo concretamente usa 8 capas con 2 pozos de rango 6 (potencial gaussiano anisótropo), sin normalización por capas (norc) ni campo de intercambio. La dinámica se integra con esquemas tipo BAOAB/CFC y el marco formal se apoya en espacio de Fock, geometría riemanniana y la métrica de Jacobi, según las etiquetas del repositorio.

El entrenamiento empleó exactamente 315.392.000 tokens (19.250 pasos × batch 32 × bloque 512) sobre los mismos lotes que el modelo padre K2-L8-R6-CODE, con la particularidad central: el número de pasos de integración N sobre el tiempo fijo T = 8 se sorteaba en cada paso del optimizador entre {8, 12, 16} (6.525, 6.416 y 6.309 pasos respectivamente). El modelo se evalúa en N = 8, emparejado paso a paso con su padre. No se menciona RLHF ni DPO: es un modelo base entrenado con la pérdida de perplejidad sobre código. Los gradientes son "en vivo" (live-gradients) y el estudio es pre-registrado, con monitores de salud de ejecución (norma de gradiente mediana 0,41 tras el paso 2.000, un único pico de 3,97 recortado en el paso 12.000, memoria pico de 63,6 GB en entrenamiento).

## Capacidades

- Generacion de texto a nivel de token sobre codigo Python, con pipeline de Hugging Face `text-generation`.
- Modelado de lenguaje con dinámica conservadora: todas las fuerzas provienen de un potencial aprendido, lo que permite estudiar propiedades de flujo continuo y refinamiento por subdivisión de pasos.
- Refinamiento de pila completa: al ejecutar las 8 capas con más pasos de integración (N de 8 a 16, incluidos valores nunca vistos como 9, 10, 11, 13, 14, 15), el modelo computa esencialmente la misma función (dentro de 0,01 nats); a N = 32 dentro de 0,08 nats.
- No hay soporte declarado de tool calling, function calling, agentes, visión ni audio.
- No está indicado soporte multilingüe: el entrenamiento es sobre código Python en inglés.

## Casos de uso

- Investigacion en arquitecturas sin atencion: sirve como punto de comparación empírica frente a transformers en tareas de modelado de código, con resultados pre-registrados y reproducibles.
- Estudios de integracion numerica en deep learning: permite verificar experimentalmente si una pila de capas discretas aproxima un flujo continuo, subdividiendo pasos sin reentrenar.
- Ablations controladas de mecanismos: forma parte de una colección (estudio ladder de profundidad) que compara 2, 4 y 8 capas, 2 frente a 8 pozos, y rango 4 frente a 6 con presupuesto de tokens emparejado.
- Modelado de codigo Python a pequena escala: generación y evaluación de perplejidad sobre CodeParrot, útil como baseline experimental ligero (0,2 GB de repo).
- Reproduccion de experimentos de modelos basados en energia: con licencia CC-BY-4.0 y notas complementarias publicadas, es adecuado para replicar los experimentos de refinamiento (Gate 3, Cell 6b-7).
- Ensenanza y divulgacion cientifica: la conexión con mecánica lagrangiana, métrica de Jacobi y geometría riemanniana lo hace didáctico para cursos sobre físicas-informed machine learning.

## Benchmarks y rendimiento

Único resultado publicado (declarado por el autor, no verificado):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), split validacion | Perplejidad (bloque 512, asentada, media de las tres ultimas evaluaciones de 500 pasos) | 5,6506 |

Comparativa dentro de la propia familia (perplejidad asentada sobre CodeParrot validacion):

| Modelo | Capas | Pozos | Rango | Entrenado en N | Perplejidad | Frente al GPT-2 emparejado |
|---|---:|---:|---:|---|---:|---:|
| L8-CODE | 8 | 8 | 4 | 8 | 5,35 | +8,0% |
| K2-L8-CODE | 8 | 2 | 4 | 8 | 5,67 | +14,3% |
| K2-L8-R6-CODE | 8 | 2 | 6 | 8 | 5,54 | +11,8% |
| K2-L8-R6-VS-CODE (este modelo) | 8 | 2 | 6 | 8, 12, 16 | 5,65 | +13,9% |
| GPT-2 emparejado (no publicado en el Hub) | 8 | — | — | — | 4,96 | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados.

## Requisitos de hardware

- Memoria en entrenamiento: pico de 63,6 GB (con los caminos de 16 pasos) y 55,4 GB en evaluacion, segun los datos del autor; requiere A100 de 80 GB o hardware equivalente (el autor uso Colab, presumiblemente con A100).
- Inferencia: no se publican cifras de VRAM de inferencia; dado el tamano del repo (0,2 GB) y los 53,1M de parametros en fp32, deberia caber con holgura en GPUs de consumo (del orden de 1-2 GB de pesos, mas overhead de la integracion numerica, no cuantificado por el autor).
- Velocidad de entrenamiento declarada: 5,5 s por paso con checkpoint de la fuerza V_phi y sin checkpointing de capas.
- Despliegue: PyTorch puro; no se mencionan compatibilidades con vLLM, llama.cpp, Ollama ni TGI (al no ser un transformer estandar, es probable que no sean aplicables sin adaptacion).
- No hay datos de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Perplejidad (CodeParrot) | Licencia |
|---|---:|---:|---|---:|---|
| K2-L8-R6-VS-CODE (este) | 53,1M | 512 | Conservador sin atencion | 5,65 | CC-BY-4.0 |
| GPT-2 emparejado del autor | ~53,1M (14,2M fuera de embeddings) | 512 | Transformer | 4,96 | no disponible (no esta en el Hub) |
| K2-L8-R6-CODE (padre) | 53,1M | 512 | Conservador sin atencion | 5,54 | CC-BY-4.0 |
| CodeParrot small (referencia de la misma familia de datos) | ~125M | 1024 | Transformer | no disponible en esta ficha | Apache-2.0 |

El contraste relevante es interno: el modelo pierde un 13,9% de perplejidad frente al transformer emparejado, pero gana la propiedad de refinamiento de pila completa, que el padre entrenado solo a N = 8 no tiene (pierde 1,3 y 1,7 nats al evaluarse a 24 y 32 pasos).

## Limitaciones y advertencias

- Rendimiento inferior al transformer equivalente: un 13,9% peor en perplejidad que el GPT-2 emparejado; no es un modelo competitivo en calidad de generacion de codigo.
- Conservacion casi exacta pero no perfecta: el termino straight-through del potencial de pares rompe la conservacion de forma medible (aunque solo 0,0006 nats si se elimina en evaluacion).
- Contexto muy corto: 512 tokens, insuficiente para archivos de codigo largos o conversaciones.
- Entrenado unicamente sobre codigo Python en ingles; sin garantias fuera de esa distribucion.
- Sin cuantizacion publicada ni formatos de despliegue estandar (GGUF, safetensors no confirmados); la integracion requiere codigo propio del autor.
- Resultados no verificados por terceros: la perplejidad y las curvas de refinamiento son declaraciones del autor (metrica marcada como `verified: false`).
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero al ser un modelo experimental a muy pequeña escala (656 descargas, 0 likes), no hay comunidad ni soporte.
- Riesgo de alucinacion y sesgos: no evaluado; al ser un modelo de investigacion sin alignment, no debe usarse en produccion.

## Enlaces

- Model card: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16
- Modelo padre (K2-L8-R6-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Coleccion Gen 3 depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Repositorio del paper (notas complementarias, Gate 3): https://github.com/dimitarpg13/semsimula-paper
- Notas sobre experimentos de refinamiento y entrenamiento con pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Notebook de diagnostico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
