# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied` (SR2-T) es un modelo de lenguaje experimental de 57,3 millones de parametros desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecanica lagrangiana, con un integrador exacto (BAOAB) y una fuerza de pares enrutada, entrenado desde cero sobre OpenWebText. La variante SR2-T anade embeddings de entrada y cabeza de salida atados (tied embeddings), una matriz de 50.257 x 384 compartida entre ambas posiciones.

El modelo forma parte de un estudio de ablacion pre-registrado (ladder study) que compara cuatro combinaciones de fuerza de pares y atado de embeddings bajo el mismo presupuesto de tokens (532,48 millones), corpus, tokenizador y lotes de validacion. Su relevancia es fundamentalmente cientifica: sirve para medir si mecanismos inspirados en fisica (fuerzas conservativas, metricas riemannianas, espacio de Fock) pueden competir con arquitecturas de atencion en generacion de texto, y para documentar interacciones entre componentes.

Con una perplejidad de validacion de 61,27 en bloques de 512 tokens, queda un 23,0% por encima de la referencia GPT-2 emparejada en presupuesto (49,81), por lo que hoy es una pieza de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar anisotropico gaussiano, fuerza de pares enrutada, integrador BAOAB y geometria riemanniana (metrica de Jacobi) |
| Parametros totales | 57.273.422 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria pytorch); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento
El modelo pertenece a la generacion 3 del proyecto SemSimula y sustituye el bloque de atencion por una dinamica conservativa: cada token se situa en un paisaje de potencial escalar y la evolucion se resuelve con un integrador exacto de tipo BAOAB, con una fuerza de pares enrutada y canales multiples xi. La variante SR2-T ata la matriz de embeddings de entrada (50.257 x 384) con la cabeza de salida, manteniendo el sesgo de salida; esto reduce el parametraje en 19.298.688 parametros (25%) respecto a SR2.

El entrenamiento se realizo desde cero sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos x 32 x 512), lote de 16 con 2 acumulaciones, semilla y calendario identicos a los otros brazos de la rejilla. No se menciona RLHF ni DPO. El autor documenta un resultado clave de la ablacion: con embeddings atados, la fuerza de pares degrada el modelo un 3,2%, de modo que la interaccion entre ambos mecanismos es positiva en perplejidad (0,035 nats, diez veces el efecto de la fuerza de pares sin atar). Las cuatro predicciones pre-registradas (ST1 a ST4) fallaron.

## Capacidades
- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje y evaluacion mediante perplejidad sobre OpenWebText (split de validacion).
- Reproduccion de experimentos de ablacion de mecanismos (fuerza de pares, atado de embeddings) bajo presupuesto de tokens igualado.
- Capacidad de investigacion en modelos fisicos: integracion conservativa, potenciales anisotropicos gaussianos, metricas riemannianas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles.

## Casos de uso
- Investigacion academica en arquitecturas no transformer: el modelo permite comparar directamente un mecanismo conservativo con una referencia GPT-2 emparejada en tokens y datos, usando el mismo tokenizador y los mismos lotes de validacion.
- Reproduccion de estudios de ablacion: los cuatro brazos de la rejilla (SR2, SR2-T, SR2-NP, SR2-NP-T) permiten replicar el analisis de interaccion entre fuerza de pares y atado de embeddings con semilla y calendario fijos.
- Docencia en modelos generativos: sirve para ilustrar como se entrena un modelo de lenguaje sin atencion y que ocurre al atar embeddings, con metricas publicadas y predicciones pre-registradas.
- Analisis de eficiencia de parametros: con 57,3 millones de parametros y 0,5 GB de repo, es adecuado para estudiar el compromiso entre tamano, perplejidad y coste de entrenamiento (1,28 s por paso en una A100).
- Evaluacion de tecnicas de integracion numerica: el uso de BAOAB y de fuerzas conservativas permite experimentar con integradores y potenciales en un dominio de texto real.
- Base para experimentos de continuacion de la escalera: el autor indica que los brazos atados restantes de la rejilla de productizacion parten de la premisa de eliminar la fuerza de pares cuando los embeddings estan atados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validacion, bloque de 512 tokens:

| Modelo | Fuerza de pares | Cabeza de salida | Parametros | PPL asentada | Diferencia frente a este modelo | Frente a GPT-2 |
|---|---|---|---:|---:|---:|---:|
| SR2-T (este modelo) | si | atada | 57.273.422 | 61,27 | - | 1,230x |
| SR2 | si | separada | 76.572.110 | 58,32 | +5,1% | 1,171x |
| SR2-NP | no | separada | 76.434.307 | 58,51 | +4,7% | 1,175x |
| SR2-NP-T | no | atada | 57.135.619 | 59,35 | +3,2% | 1,192x |
| gpt2-matched | - | atada | no disponible | 49,81 | +23,0% | 1,000x |

Notas del autor: la PPL asentada es la media de las tres ultimas evaluaciones (61,38; 61,31; 61,13); el mejor valor fue 59,24 en el paso 31.000. La rejilla de interaccion muestra un coste del atado de +4,9% con fuerza de pares y +1,4% sin ella; el valor de la fuerza de pares es +0,3% sin atar y -3,2% con atado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 57,3 millones de parametros en precision de 32 bits los pesos ocupan unos 0,23 GB, y en 16 bits unos 0,11 GB, a lo que hay que sumar el estado del integrador y las activaciones.
- GPU recomendadas: el entrenamiento se realizo en una A100 con pico de 20,6 GB (25,0 GB con evaluacion). Para inferencia no se especifican GPU recomendadas.
- GPU de consumo: por tamano de pesos cabe en cualquier GPU de consumo moderna; no se documentan pruebas concretas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es PyTorch y la arquitectura no es transformer, por lo que las herramientas estandar de inferencia no son aplicables sin adaptacion.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento, 1,28 s por paso en una A100 con el checkpoint de la fuerza de pares activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-T (este modelo) | 57,3 M | 512 | 61,27 | CC-BY-4.0 | Hugging Face |
| SR2 | 76,6 M | 512 | 58,32 | no disponible en la informacion | Hugging Face |
| SR2-NP | 76,4 M | 512 | 58,51 | no disponible en la informacion | Hugging Face |
| SR2-NP-T | 57,1 M | 512 | 59,35 | no disponible en la informacion | Hugging Face |
| gpt2-matched | no disponible | 512 | 49,81 | no disponible en la informacion | Hugging Face |

Los cuatro brazos SemSimula comparten corpus, tokenizador, presupuesto de tokens y lotes de validacion, por lo que la comparativa es directamente controlada. Frente a un transformer emparejado en presupuesto (gpt2-matched), SR2-T presenta un 23,0% mas de perplejidad.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; el entrenamiento usa unicamente OpenWebText en ingles, por lo que hereda los sesgos de ese corpus.
- Riesgo de alucinacion: no se evalua; es un modelo de investigacion de 57 millones de parametros con perplejidad alta, no apto para respuestas factuales sin verificacion.
- Limitaciones de contexto e idioma: ventana de 512 tokens y solo ingles; no hay soporte multilingue.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es experimental y no se ofrece ninguna garantia de calidad.
- Caveat de produccion: la arquitectura no es transformer y carece de soporte en herramientas habituales de despliegue (vLLM, llama.cpp, Ollama, TGI); requiere codigo PyTorch propio.
- Resultado negativo documentado: con embeddings atados, la fuerza de pares empeora el modelo un 3,2%, y las cuatro predicciones pre-registradas del autor fallaron; la variante atada sin fuerza de pares (SR2-NP-T) obtiene mejor perplejidad que este modelo.
- Las metricas del model-index estan marcadas como no verificadas.
- No se dispone de datos de cuantizacion, latencia de inferencia ni benchmarks estandar (MMLU, HumanEval, GSM8K).

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied
- SR2 (brazo sin atado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-T: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de etapa 3d (configuracion y puntuacion): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3d_SR2_Tied_With_Pair_Force.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
