# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6` es un modelo de lenguaje de investigacion desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Generation 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar V_θ y en mecanica lagrangiana, con inferencia de memoria constante y sin atencion. La variante K4-R6 ("four wells of rank 6") es un brazo del estudio de cribado de "wells" que evalua si un banco mas pequeno de pozos de mayor rango puede sostener el modelo.

El modelo tiene 64.761.802 parametros totales y fue entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos x 32 x 512). Su perplexity de validacion asentada es 59,61 en bloques de 512 tokens, frente a 58,32 de SR2 (8 pozos x rango 4) y 49,81 de la variante emparejada con GPT-2. La relevancia de este modelo es fundamentalmente cientifica: sirve para medir el efecto de la geometria del banco de pozos en un modelo no-transformer, con llamadas pre-registradas y resultados reportados de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free; modelo de lenguaje conservativo con potencial escalar V_θ y mecanica lagrangiana (familia SemSimula, Generation 3) |
| Parametros totales | 64.761.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, una linea de modelos de lenguaje conservativos que sustituyen la atencion por un potencial escalar V_θ integrado mediante mecanica lagrangiana. La variante concreta es SR2 ("conservative-only model") en la que los modos rigidos se integran como osciladores amortiguados exactos. La innovacion de esta version K4-R6 es el banco de pozos: cuatro pozos de rango 6 en lugar de ocho de rango 4, de modo que V_θ empuja cada token en como maximo 24 direcciones en vez de 32. El banco de pozos es el mayor bloque de parametros del modelo: 23.616.772 parametros en V_θ frente a los 35.427.080 de SR2, una reduccion de 11.810.308 parametros, todos ellos en el banco.

El entrenamiento uso el mismo corpus (OpenWebText), tokenizer, horario y semilla que el resto de brazos del estudio. Se consumieron exactamente 532.480.000 tokens en 32.500 pasos de 32 secuencias de 512 tokens, con 9,95 horas de entrenamiento en una A100 de 40 GB (1,10 s por paso) y un pico de memoria de 31,2 GB en entrenamiento y 30,6 GB en evaluacion. El modelo es Generation 3 y las llamadas (predicciones) se propusieron y confirmaron antes del entrenamiento, con resultados publicados en la nota de cribado de pozos del repositorio.

## Capacidades

- Generacion de texto autorregresiva en ingles, con inferencia de memoria constante y sin mecanismo de atencion.
- Modelado de lenguaje con perplexity competitiva dentro de su familia (59,61 asentada en OpenWebText a bloques de 512).
- Capacidad de investigacion controlada: permite estudiar ablaciones de mecanismo (eliminacion de pozos, proyeccion sobre direcciones compartidas) sobre checkpoints entrenados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo "thinking", vision ni audio. Las etiquetas de razonamiento no se mencionan en la model card.

## Casos de uso

- Investigacion academica en arquitecturas no-transformer: el modelo permite comparar el efecto de la geometria del banco de pozos (4x6 frente a 8x4 y 2x6) con presupuesto de tokens identico, lo que lo hace adecuado para estudios de ablacion de mecanismo con condiciones controladas.
- Reproduccion de experimentos pre-registrados: las llamadas KS1-KS5 documentadas y sus resultados permiten validar hipotesis sobre la importancia de cada pozo y direccion en capas 0 y 1.
- Evaluacion de modelos conservativos en entornos de memoria limitada: al ser attention-free y de memoria constante, puede servir como referencia para medir viabilidad de despliegue en hardware con restricciones de memoria frente a transformers de tamano similar.
- Modelado de lenguaje en ingles a pequena escala: con 64,7 millones de parametros y perplexity 59,61, es util para experimentos de pre-entrenamiento a escala de laboratorio con un presupuesto de 532 millones de tokens.
- Estudio de la relacion entre parametros en el potencial y calidad: la reduccion de 11,8 millones de parametros del banco con un coste de +2,2% de perplexity ofrece un punto de calibracion para disenar arquitecturas mas eficientes.
- Benchmark de mecanismos de integracion: la integracion exacta de modos rigidos como osciladores amortiguados puede compararse frente a integradores aproximados en tareas de generacion de texto, usando este checkpoint como referencia.

## Benchmarks y rendimiento

| Modelo | Pozos x rango | Direcciones | Parametros V_θ | PPL asentada | Frente a SR2 | Frente a GPT-2 |
|---|---|---|---|---|---|---|
| Este modelo (K4-R6) | 4 x 6 | 24 | 23.616.772 | 59,61 | +2,2% | 1,197x |
| SR2 (Gen 3) | 8 x 4 | 32 | 35.427.080 | 58,32 | - | 1,171x |
| K2-R6 | 2 x 6 | 12 | 11.810.306 | 65,12 | -8,5% | 1,307x |
| gpt2-matched | - | - | - | 49,81 | +19,7% | 1,000x |

La metrica declarada en el model-index es perplexity de validacion de OpenWebText (split validation) a bloque 512, asentada como media de las ultimas tres evaluaciones de 500 pasos: 59,61. El mejor valor fue 57,71 en el paso 31.000 (SR2: 56,49, tambien en el paso 31.000). La brecha frente a SR2 es de +0,0219 nats con desviacion estandar de 0,0007 en las ultimas siete evaluaciones, por lo que se considera medida y no ruido. El modelo lidera en la fase estable (-0,017 nats de media entre los pasos 5.000 y 21.000), pero SR2 lo supera a partir del paso 10.000 y la fase de decaimiento consolida la tendencia. La ganancia por decaimiento es de 0,175 nats frente a 0,193 de SR2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico de memoria reportado es 30,6 GB durante evaluacion y 31,2 GB en entrenamiento en FP32 sobre A100 de 40 GB.
- GPU recomendadas: A100 40 GB (configuracion usada por el autor para entrenamiento y evaluacion).
- Cabe en GPU consumer: no disponible; con 64,7 millones de parametros el modelo es pequeno, pero no se han publicado pruebas en GPU consumer ni cuantizaciones.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La libreria declarada es PyTorch.
- Latencia y throughput: no disponible para inferencia; en entrenamiento se reportan 1,10 s por paso con 32 secuencias de 512 tokens en A100 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (K4-R6) | 64.761.802 | No disponible | 59,61 | CC-BY-4.0 | Hugging Face |
| SR2 (8x4) | No disponible (V_θ: 35.427.080) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| K2-R6 (2x6) | No disponible (V_θ: 11.810.306) | No disponible | 65,12 | CC-BY-4.0 | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no hay soporte multilingue.
- La perplexity asentada (59,61) es un 19,7% peor que la variante emparejada con GPT-2 (49,81), por lo que no es adecuado para tareas de generacion de alta calidad en produccion.
- Los resultados de benchmarks declarados en el model-index tienen `verified: false`: son datos del autor, no verificados de forma independiente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es de investigacion y no se documentan garantias de calidad para aplicaciones en produccion.
- Las lecturas de eliminacion de pozos o direcciones sin reentrenamiento sobreestiman lo que perderia un modelo entrenado con el banco mas pequeno; deben interpretarse con cautela.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, cuantizaciones soportadas ni sobre el comportamiento fuera de la longitud de bloque evaluada (512 tokens).
- El modelo no incluye mecanismo de atencion ni tool calling, lo que limita su integracion en pipelines de agentes y en tareas que requieran contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K2-R6 (otro brazo del cribado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- Variante gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de cribado de pozos y precision: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
