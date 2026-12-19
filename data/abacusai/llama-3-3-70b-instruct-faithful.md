# abacusai/Llama-3.3-70B-Instruct-Faithful

## Resumen

Llama-3.3-70B-Instruct-Faithful es un ajuste fino de meta-llama/Llama-3.3-70B-Instruct publicado por Abacus.AI que incorpora un "Dial" de fidelidad fusionado directamente en los pesos del modelo a fuerza 1.0. Un Dial es, en este caso, una ganancia por unidad MLP aplicada a las columnas de entrada de cada `mlp.down_proj` (2,29 millones de numeros en total): a fuerza `s`, la activacion de cada unidad se escala por `1 + s·gain`. El objetivo es que el modelo resuma y responda estrictamente a partir del pasaje fuente, sin hechos externos ni numeros, nombres o causas inferidos.

La arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto son identicos al modelo base, por lo que se sirve igual que este en vLLM, SGLang o transformers. El modelo tiene 70.553.706.496 parametros y un tamano de repositorio de 141,1 GB en formato safetensors. Su relevancia radica en que reduce la tasa de alucinacion medida con HHEM-2.1-Open del 2,49% (bf16) del base al 0,50%, sin degradar capacidades como GSM8K (196 frente a 194).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), con ganancias por unidad MLP fusionadas en `mlp.down_proj` |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (sin cambios respecto al base) |
| Tipos de cuantizacion | bf16 y FP8 (evaluados en la model card); no se detallan otras |
| Idiomas soportados | no disponible (medido solo en ingles) |
| Licencia | Llama 3.3 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.3-70B-Instruct y no modifica su arquitectura: se mantienen tokenizador, plantilla de chat y longitud de contexto. La unica modificacion son las ganancias del Dial, un numero por unidad MLP que escala las columnas de entrada de `mlp.down_proj` mediante `1 + s·gain`. Nada mas del modelo se entrena.

El proceso de entrenamiento de las ganancias consta de cinco pasos: (1) se usaron 3.573 documentos propios (cc_news, BillSum, Wikipedia), el 29% de entre 500 y 2.500 palabras, descartando cualquier documento que compartiera un 8-grama con documentos del leaderboard publico de Vectara; (2) el modelo congelado genero un borrador extractivo bajo un prompt de sistema de profesor y lo reviso frase a frase contra el pasaje; (3) un juez LLM independiente (gpt-5.4-mini, no HHEM) conservo solo resumenes sin afirmaciones no soportadas, quedando 2.333; (4) las ganancias se entrenaron para reproducir esos resumenes con el prompt actual de Vectara como turno de usuario sin prompt de sistema, en 900 filas y una epoca; (5) la fuerza se eligio sobre 150 documentos propios reservados con el mismo juez LLM, tomando 1.0 porque 1.0 y 1.5 empataron en 1,3% de afirmaciones no soportadas (frente al 8,0% del base).

## Capacidades

- Generacion de texto y resumen extractivo fiel al pasaje fuente.
- Respuestas restringidas a la informacion del documento, sin hechos externos ni inferencias de numeros, nombres o causas.
- Razonamiento matematico preservado: GSM8K (200) pasa de 194 en el base a 196 en el modelo ajustado.
- Capacidades generales del base Llama-3.3-70B-Instruct (codigo, instrucciones, conversacion), aunque la model card solo reporta evaluaciones de fidelidad y GSM8K.
- Sin modo de pensamiento, vision ni audio documentados.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las mediciones se limitan a ingles.

## Casos de uso

- Resumen de noticias y articulos largos: el modelo resume pasajes de 500 a 3.000 palabras con una tasa de alucinacion HHEM del 0,00% en bf16 y 0,20% en FP8 sobre 500 articulos frescos, frente al 3,00% del base, lo que lo hace adecuado para pipelines de resumen donde la fidelidad es critica.
- Resumen de documentos legales y medicos: en el conjunto de prueba de 500 articulos de dominios legales, medicos, cientificos y tecnicos, el juez LLM detecto afirmaciones no soportadas en el 10,2% de los resumenes frente al 29,4% del base, reduciendo el riesgo en entornos regulados.
- Preguntas y respuestas sobre documentacion tecnica: al responder estrictamente desde el pasaje, sirve para asistentes de documentacion interna donde no se permiten datos inventados.
- Generacion de resumenes para auditoria y compliance: la tasa de afirmaciones no soportadas medida por juez LLM (10,2%) permite usar el modelo como primera pasada en flujos de revision documental.
- Integracion en servicios de inferencia existentes: al mantener arquitectura, tokenizador y plantilla de chat del base, se despliega en vLLM, SGLang o transformers sin cambios en el codigo de servicio.
- Evaluacion comparativa de fidelidad: util como referencia para medir tecnicas de mitigacion de alucinacion, dado que la model card documenta el proceso completo de entrenamiento y evaluacion del Dial.

## Benchmarks y rendimiento

Conjunto de prueba: documentos publicos de Vectara (1.006 documentos), prompt actual de Vectara como unico turno de usuario, decodificacion greedy, puntuados con HHEM-2.1-Open a umbral 0,5 con intervalos bootstrap del 95%.

| Modelo | Alucinacion, bf16 | Alucinacion, FP8 | Tasa de respuesta | Palabras medias | GSM8K (200) | Utilidad rechazada / bucle (150) |
|---|---:|---:|---:|---:|---:|---:|
| Llama-3.3-70B-Instruct | 2,49% [1,59; 3,58] | 2,09% | 99,9% | 44 | 194 | 0 / 0 |
| + two-pass teacher prompting (FP8) | – | 0,30% [0,00; 0,60] | 100% | 60 | – | – |
| Este modelo (Dial 1.0) | 0,50% [0,10; 0,99] | 0,30% [0,00; 0,60] | 100% | 56 | 196 | 0 / 0 |

- Comparacion emparejada frente al base en los mismos documentos (bf16): mejora de −2,09 puntos [−3,08; −1,19].
- Documentos largos (500 articulos frescos de 500 a 3.000 palabras): HHEM 0,00% en bf16 y 0,20% en FP8 frente al 3,00% [1,60; 4,60] del base; juez LLM con cualquier afirmacion no soportada: 10,2% frente al 29,4%.
- Advertencia sobre el scorer: el leaderboard oficial usa HHEM-2.3 comercial sobre un conjunto privado de mas de 7.700 articulos. Al re-puntuar nueve modelos del leaderboard con esta configuracion, sus tasas en vivo fueron de 1,2 a 3,6 veces las propias (mediana 2,1) y el ranking solo concuerda de forma laxa (Spearman 0,42). Para este base, el 4,1% en vivo frente al 2,09% propio (FP8) da una ratio de 2,0. A 2,0–2,4 veces, la cifra FP8 se traduce en aproximadamente 0,6–0,7% en vivo, con un extremo superior de 1,2–1,4%; el numero 1 actual esta en 1,8%. Un puesto alto es probable pero no seguro; solo cuenta la ejecucion de Vectara.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 70.553 millones de parametros, en bf16 requiere aproximadamente 141 GB de pesos, y en FP8 aproximadamente 70 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card menciona un endpoint FP8 de Vectara.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM, SGLang y transformers (la model card indica que se sirve igual que el base en estos entornos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alucinacion (HHEM, bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Dial 1.0) | 70,55B | no disponible | 0,50% | Llama 3.3 Community License | Hugging Face (abacusai) |
| Llama-3.3-70B-Instruct | 70,55B | no disponible | 2,49% | Llama 3.3 Community License | Hugging Face (meta-llama) |
| Llama-3.3-70B-Instruct + two-pass teacher prompting (FP8) | 70,55B | no disponible | 0,30% (FP8) | Llama 3.3 Community License | no disponible como pesos publicos |

La comparativa se limita a las filas reportadas en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Medido solo en documentos en ingles de noticias, legales, enciclopedicos y de resumen; el comportamiento en otros idiomas o dominios no esta documentado.
- Los resumenes son aproximadamente un 30% mas largos que los del base (56 frente a 44 palabras), dentro de la regla del 20%.
- La evaluacion de fidelidad depende de HHEM-2.1-Open y de un juez LLM; la correlacion con el leaderboard oficial (HHEM-2.3 sobre conjunto privado) es solo laxa (Spearman 0,42), por lo que las cifras absolutas pueden variar.
- Riesgo de alucinacion residual: 0,50% en bf16 y 0,30% en FP8 segun HHEM, y 10,2% de resumenes con alguna afirmacion no soportada segun juez LLM en documentos largos.
- Licencia Llama 3.3 Community License: es una version modificada de Llama 3.3 (los pesos de `down_proj` se reescalan por columna de entrada); el uso debe cumplir la Acceptable Use Policy de Llama 3.3, y los licenciatarios con mas de 700 millones de usuarios activos mensuales necesitan licencia de Meta.
- Se incluyen LICENSE y NOTICE en el repositorio.
- No se documentan sesgos especificos, soporte de tool calling ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Acceptable Use Policy de Llama 3.3: https://www.llama.com/llama3_3/use-policy
