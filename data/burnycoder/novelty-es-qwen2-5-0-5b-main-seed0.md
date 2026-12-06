# BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0

## Resumen

Novelty ES pilot: main es un ajuste fino experimental del modelo Qwen2.5-0.5B-Instruct, desarrollado por BurnyCoder, orientado a la resolución de problemas aritméticos de tipo *countdown*. El modelo parte de la arquitectura Qwen2 (transformer decoder-only denso) con 494.032.768 parámetros y una ventana de contexto heredada del modelo base, y se entrena mediante estrategias evolutivas (evolution strategies, ES) con un término de novedad añadido a la función de recompensa. Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para estudiar si la búsqueda de novedad mejora el entrenamiento por ES en tareas de razonamiento aritmético.

La model card es explícita sobre el alcance: se trata de una adaptación aritmética de uso exclusivamente investigador, sin evidencia de mejoras generales en lenguaje. El resultado principal del experimento es negativo: la hipótesis de mejora direccional no se sostiene en esta semilla, ya que la precisión del brazo *main* no supera al brazo de control entrenado solo con recompensa (ambos 1,12 % greedy), y el intervalo pareado incluye cero.

Ambos checkpoints entrenados superan al modelo original en el conjunto de test (0,29 %), pero ese contraste mezcla ganancias aritméticas con el aprendizaje del formato de respuesta corta, dado que el modelo original agota el límite de tokens en 529 de 2048 respuestas. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen2.5-0.5B-Instruct (revision `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only denso de 0,5 mil millones de parámetros. El entrenamiento utiliza estrategias evolutivas (ES) con perturbaciones en el espacio de coeficientes, comparando dos brazos: uno *main* con un término de novedad añadido a la recompensa y otro *reward_only* de control. Ambos brazos comparten las semillas de perturbación, de modo que los cosenos entre coeficientes aproximan los cosenos entre direcciones de actualización; los coeficientes de ambos brazos empiezan a divergir en la generación 2, con un coseno de 0,86 en la generación 19 y de 0,92 para el desplazamiento acumulado.

El término de novedad aportó de media un 0,18 % (máximo 1,16 %) de la norma de cada vector de coeficientes aplicado en el brazo *main*, y el mayor bonus por candidato fue de 0,0625 en unidades de z-score. Un 20 % de la norma del término de novedad era común a todos los candidatos, lo que en ES solo aporta 1/N de la actualización esperada y añade varianza. El término de novedad directo representa el 1,0 % de la diferencia de coeficientes entre *main* y control; el resto proviene de las puntuaciones de tarea divergentes una vez separadas las trayectorias. La tarea de entrenamiento es *countdown*: construir expresiones aritméticas legales con un conjunto de números para alcanzar un objetivo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Resolucion de problemas aritmeticos de tipo *countdown*: construccion de expresiones con suma, resta, multiplicacion y division sobre un conjunto de numeros.
- Produccion de expresiones aritmeticas legales en formato de respuesta corta (bloque de respuesta unico).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible; el entrenamiento se limita a la tarea aritmetica.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre entrenamiento por estrategias evolutivas: el checkpoint sirve como artefacto reproducible para replicar el experimento de novedad frente a recompensa sola, con semillas y configuracion registradas.
- Auditoria metodologica de experimentos de RL/ES: permite contrastar los brazos *main* y *reward_only* y verificar la afirmacion de que el termino de novedad no produce mejora direccional.
- Estudio de formatos de respuesta en modelos pequenos: util para analizar como el ajuste fino cambia la tasa de agotamiento del limite de tokens (de 529/2048 en el original a 0/2048 en los entrenados).
- Analisis de validez de expresiones aritmeticas: permite examinar la diferencia entre legalidad de la expresion y alcance del objetivo, con datos por particion (tres, cuatro y cinco numeros).
- Reproduccion de evaluaciones con pass@k: el modelo incluye resultados de pass@1 y pass@8 sobre un subconjunto fijo, util para comparar metodos de decodificacion.
- Base para experimentos de *novelty search* en dominios acotados: puede extenderse a otras tareas de razonamiento con verificador automatico, dado su bajo coste computacional (0,5B parametros).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la tarea *countdown* (una respuesta greedy por problema):

| Condicion | Precision test greedy | Intervalo 95 % | Precision hard greedy | pass@1 test original | pass@8 test original |
|---|---|---|---|---|---|
| original | 0,29 % | 0,10 % - 0,54 % | 0,10 % | 0,12 % | 0,89 % |
| main | 1,12 % | 0,68 % - 1,61 % | 0,00 % | 0,27 % | 2,06 % |
| reward_only | 1,12 % | 0,68 % - 1,61 % | 0,10 % | 0,22 % | 1,67 % |

Datos adicionales de la model card: el modelo original alcanzo el limite de tokens en 529 de 2048 respuestas, frente a 0 en ambos brazos entrenados. En problemas con solucion solo por resta (714 de 2048), la precision fue de 0,28 % en ambos brazos; en el resto, 1,57 % en ambos. El checkpoint *main* resolvio 3 problemas en solitario y el control otros 3; el p-valor exacto bilateral de McNemar post-hoc es 1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 (0,5B parametros) y en torno a 0,3-0,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante conversion a GGUF, y vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision countdown (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novelty ES main (este) | 494 M | no disponible | 1,12 % | Apache 2.0 | Hugging Face |
| Novelty ES reward_only (control) | 494 M | no disponible | 1,12 % | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | 0,29 % | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y al brazo de control del mismo experimento, ya que no se han proporcionado datos de otros modelos en la informacion disponible.

## Limitaciones y advertencias

- El resultado principal del experimento es negativo: no hay evidencia de que el termino de novedad mejore la precision frente al control con recompensa sola; el intervalo pareado incluye cero.
- Una unica pareja de semillas no permite distinguir si la divergencia entre brazos refleja un efecto sistematico de novedad o variabilidad de trayectoria especifica de la semilla.
- Los intervalos publicados excluyen la variabilidad entre semillas de entrenamiento.
- La mejora frente al modelo original mezcla ganancias aritmeticas con el aprendizaje del formato de respuesta corta, por lo que no debe interpretarse como mejora de razonamiento general.
- La validez de las expresiones empeora en los problemas de cinco numeros respecto al modelo original; la mejora de validez no se transfiere de forma uniforme.
- El scorer historico acepto un bloque de respuesta completo aun con un delimitador extra; con la lectura de etiquetas balanceadas cambian 9 recompensas del brazo de novedad y 11 del control en esta fase, aunque la diferencia en las salidas finales es de +0,000 puntos porcentuales (intervalo -0,244 a +0,244). Los resultados de entrenar con etiquetas balanceadas son desconocidos.
- Modelo de uso exclusivamente investigador, sin evidencia de mejoras generales en lenguaje; no apto para produccion como modelo de proposito general.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara el modelo como research-only en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0
- Repositorio del proyecto (preregistro, codigo y procedencia): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training
- Auditoria cientifica independiente: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Revision independiente (2026-12-05): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/neurips-review-2026-12-05.md
- Mediciones crudas inmutables: https://huggingface.co/datasets/BurnyCoder/novelty-es-pilot-artifacts/tree/949e2dcb385bc2b7088c40444ef879b76596317d
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Configuracion de decodificacion del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/generation_config.json
- Configuracion de MiniLM (limite de 256 tokens WordPiece): https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/sentence_bert_config.json
- Sintaxis de expresiones Python del verificador: https://docs.python.org/3.12/reference/expressions.html
