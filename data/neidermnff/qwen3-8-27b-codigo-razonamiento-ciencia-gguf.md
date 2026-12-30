# neidermnff/Qwen3.8-27B-Codigo-Razonamiento-Ciencia-GGUF

## Resumen

Qwen3.8-27B-Codigo-Razonamiento-Ciencia-GGUF es un ajuste fino experimental (LoRA fusionado) del archivo RVN-Q3_K_S-multilingual.gguf del autor 0bserverx, publicado por el usuario neidermnff el 27 de diciembre de 2026. Se distribuye como un unico archivo GGUF ya cuantizado, por lo que no requiere aplicar ningun adaptador adicional: se carga directamente en llama.cpp.

El modelo parte de una base de 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y se ha ajustado con 459 ejemplos en espanol e ingles centrados en programacion, razonamiento aritmetico y logico, y ciencia. El ajuste se limita a un LoRA de rango 16 y alfa 32 (1.081.344 parametros) aplicado a las proyecciones gate, up y down del MLP del bloque 63, fusionado en FP16.

Su relevancia es acotada: es un experimento de bajo coste (entrenado en una T4 de Colab) que busca medir cuanto puede cambiar un modelo grande con un ajuste minimo en tres dominios concretos. Los resultados presentados por el autor en su evaluacion propia muestran mejoras de NLL en las tres areas, aunque la prueba es muy pequeña (12 respuestas de referencia, 4 por area) y no mide correccion de soluciones completas. El repo ocupa 12,5 GB y acumula 259 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen; tag `qwen35`); ajuste LoRA fusionado sobre el bloque 63 del MLP |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | El autor recomienda `-c 4096` en llama.cpp; la maxima nativa no se indica |
| Tipos de cuantizacion | Cuantizacion mixta basada en Q3_K_S (GGUF); las matrices ajustadas se fusionan en FP16 |
| Idiomas soportados | Espanol e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (unico archivo RVN-Q3_K_S-multilingual.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de la familia Qwen, distribuido ya en GGUF. El ajuste afecta unicamente a tres matrices del MLP del bloque 63 (proyecciones gate, up y down) mediante un LoRA de rango 16 y alfa 32, con 1.081.344 parametros entrenables. El resto de la red permanece congelado: los otros 848 tensores se copian sin modificacion. Las activaciones se extrajeron con llama.cpp build b13726 y las tres matrices ajustadas se fusionaron en FP16 para preservar cambios pequenos antes de generar la cuantizacion mixta Q3_K_S.

Datos de entrenamiento: 459 ejemplos con 27.141 tokens objetivo, divididos en programacion (145 ejemplos: problemas de MBPP adaptados con licencia CC BY 4.0 mas ejemplos originales en espanol), razonamiento (172 problemas de aritmetica y logica, con soluciones reformateadas de GSM8K bajo licencia MIT y ejercicios originales) y ciencia (142 ejercicios originales de fisica y quimica, predominantes los derivados de formulas). Se reservaron 6 ejemplos para seleccion de checkpoint, eligiendose el paso 213 por perdida de validacion. La optimizacion fue de prediccion de siguiente token con AdamW y tasa de aprendizaje maxima de 0,00018. No se menciona RLHF ni DPO. La plantilla de conversacion y el tokenizador son los originales del modelo base.

## Capacidades

- Generacion de texto conversacional a partir de turnos de usuario y asistente.
- Generacion de codigo y resolucion de problemas de programacion de tipo MBPP.
- Razonamiento aritmetico y logico, orientado a problemas de tipo GSM8K.
- Ejercicios y conceptos de ciencia, principalmente fisica y quimica basados en formulas.
- Capacidad bilingue: espanol e ingles.
- Uso directo desde llama.cpp en modo conversacional (`llama-cli -cnv`).
- No se describe soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente de codigo en local: el modelo puede resolver problemas de programacion breves en espanol e ingles y ejecutarse en llama.cpp con GPU consumer, adecuado para entornos sin acceso a API externa.
- Apoyo a estudiantes de matematicas basicas: los ejemplos de aritmetica y logica provenientes de GSM8K reformateado permiten usarlo como tutor conversacional para problemas de primaria y secundaria.
- Generacion de ejercicios de ciencia: los 142 ejemplos de fisica y quimica basados en formulas lo hacen util para producir problemas y explicaciones de refuerzo en espanol.
- Evaluacion de tecnicas de ajuste eficiente: con un LoRA de 1,08 M de parametros sobre un modelo de 26,9 B, sirve como caso de estudio reproducible para medir el efecto de ajustes minimos en dominios especificos.
- Prototipado de pipelines de inferencia GGUF: al ser un archivo unico sin adaptadores, encaja en flujos que validan `llama-cli`, `llama-server` o integraciones compatibles con llama.cpp.
- Investigacion sobre cuantizacion mixta y fusión de LoRA en FP16: el modelo documenta el procedimiento de extraccion de activaciones con llama.cpp b13726 y la fusion selectiva de matrices, util como referencia tecnica.
- Demostraciones academicas bilingues: permite conversar en espanol e ingles sobre programacion, matematicas y ciencia con un modelo de 27 B en hardware modesto (contexto recomendado 4096 tokens).

## Benchmarks y rendimiento

El autor publica una evaluacion acotada de 12 respuestas de referencia reservadas (4 por area), comparando base frente a ajuste mediante NLL media por token y tasa de acierto de token mas probable con prefijo correcto. La prueba es de elaboracion propia y no mide correccion de soluciones completas.

| Area | Tokens | NLL base | NLL ajuste | Acierto base | Acierto ajuste |
|---|---:|---:|---:|---:|---:|
| Programacion | 111 | 1,1872 | 0,9610 | 72,97 % | 80,18 % |
| Razonamiento | 153 | 0,9160 | 0,6472 | 80,39 % | 83,66 % |
| Ciencia | 129 | 1,3841 | 1,0907 | 70,54 % | 76,74 % |
| Global | 393 | 1,1462 | 0,8814 | 75,06 % | 80,41 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completos) en la informacion disponible. Los conjuntos MBPP y GSM8K se citan como origen de datos de entrenamiento, no como evaluaciones.

## Requisitos de hardware

- El repo ocupa 12,5 GB, correspondiente a la cuantizacion mixta Q3_K_S. La VRAM necesaria para inferencia completa no esta indicada por el autor; con esa cuantizacion se puede estimar carga de pesos en el orden de 12-13 GB, mas la cache KV, condicionada al contexto y al modelo base.
- GPU recomendadas: no indicadas. Por tamano de pesos, una GPU con 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, A100 40 GB, H100) permite cargar todas las capas (`-ngl 99`), parametro sugerido en la orden de ejemplo del autor.
- Cabe en GPU consumer si esta tiene al menos 16 GB de VRAM en la cuantizacion Q3_K_S publicada; para tarjetas de 8-12 GB habria que recurrir a offload parcial de capas a CPU, no documentado por el autor.
- Opciones de despliegue: llama.cpp (comando de ejemplo `llama-cli -m RVN-Q3_K_S-multilingual.gguf -cnv -c 4096 -ngl 99`). El entrenamiento se realizo con PyTorch y llama.cpp b13726 en una T4 de Colab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Codigo-Razonamiento-Ciencia-GGUF | 26,9 B | 4096 recomendado | Apache-2.0 | GGUF en Hugging Face |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (base) | 26,9 B (misma base declarada) | No disponible | No disponible en la informacion | GGUF en Hugging Face |
| Otros modelos de la familia Qwen 27 B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. El modelo base es el unico comparable directo identificable.

## Limitaciones y advertencias

- La evaluacion publicada es de 12 respuestas (393 tokens) y de elaboracion propia; no mide correccion de soluciones completas, ejecucion de programas ni precision cientifica general.
- El ajuste afecta solo a un bloque (el 63) del MLP y cuenta con 459 ejemplos; el autor advierte que no garantiza que desaparezcan conductas aprendidas previamente.
- El modelo base procede de un archivo etiquetado como "Heretic-Abliterated-Uncensored"; conviene revisar su procedencia y su licencia, no documentadas en la informacion disponible, antes de usar el modelo en produccion.
- Los ejemplos de entrenamiento no incluyen mensaje de sistema; el comportamiento con prompts de sistema puede ser imprevisible.
- La cuantizacion Q3_K_S implica perdida de precision frente a pesos completos; no hay datos de evaluacion para otras cuantizaciones.
- No se documentan sesgos conocidos, pero el corpus de entrenamiento (MBPP, GSM8K y ejercicios originales en espanol e ingles) esta sesgado hacia programacion y ciencias basicas, lo que limita su cobertura fuera de esos dominios.
- Riesgo de alucinacion inherente a un modelo autoregresivo de 27 B sin datos de evaluacion especificos; no se han publicado mediciones al respecto.
- El contexto de 4096 tokens es la recomendacion practica del autor y puede ser insuficiente para tareas con documentos largos.
- No se describe soporte de tool calling ni de vision, por lo que no deberia desplegarse en pipelines que los requieran.
- La licencia declarada es Apache-2.0, pero no consta la licencia original del modelo base ni de los derivados intermedios, lo que puede afectar el uso comercial en produccion.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/neidermnff/Qwen3.8-27B-Codigo-Razonamiento-Ciencia-GGUF
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Archivo base concreto: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF/blob/ab8d7bd81d03117501e4da60cccdff4c80f0eea0/RVN-Q3_K_S-multilingual.gguf
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp/tree/4bb6404fdc6cacfda99d4ac4205087b89d32030c/full
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866/main
- Licencia CC BY 4.0 (MBPP): https://creativecommons.org/licenses/by/4.0/
- Licencia MIT de GSM8K: https://github.com/openai/grade-school-math/blob/master/LICENSE
