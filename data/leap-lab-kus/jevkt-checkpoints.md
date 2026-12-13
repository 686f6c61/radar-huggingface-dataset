# LEAP-LAB-KUS/jevkt-checkpoints

## Resumen

jevkt-checkpoints es un repositorio de adaptadores LoRA y cabezas de decisión tipadas para el modelo base autotrust/JEV-9B (cuyo backbone es Qwen/Qwen3.5-9B), desarrollado por LEAP-LAB-KUS en el marco del proyecto Jev-KT. El objetivo del proyecto es el knowledge tracing (KT): estimar el estado de conocimiento de un estudiante a partir de su historial de respuestas y predecir su probabilidad de acierto en el siguiente ítem. El modelo se presenta como un sistema "System-One" de razonamiento rápido, con decisiones tipadas y calibración explícita, complementado con líneas base clásicas de KT (pyKT y modelos clásicos).

El repositorio no contiene un modelo único, sino una colección de brazos experimentales (e15, e16, e33, e34, e35, e36, e37, e40, e41, e42, e43, e44, e45) con distintos orígenes de datos, configuraciones de entrenamiento y restricciones de licencia. Incluye adaptadores sobre JEV-9B, fine-tunes de modelos Kev (4B y 9B) en formato Kev, tablas de embeddings AKT y modelos pyKT preentrenados sobre estudiantes sintéticos. Esta heterogeneidad es relevante porque permite reproducir y comparar distintas estrategias de KT, pero obliga a revisar arm por arm las condiciones de uso.

El modelo base JEV-9B parte de Qwen3.5-9B, por lo que hereda una arquitectura transformer de aproximadamente 9.000 millones de parámetros y una ventana de contexto amplia (el dato exacto no está disponible en la información proporcionada). El interés actual del repositorio radica en su enfoque híbrido: combina adaptación paramétrica eficiente (LoRA), una cabeza de decisión tipada y calibración, con datos sintéticos de estudiantes simulados y líneas base de KT clásicas, lo que lo convierte en un banco de pruebas para investigación en modelado de estudiantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen/Qwen3.5-9B) con adaptadores LoRA y cabeza de decisión tipada; incluye también checkpoints Kev (4B/9B), tablas AKT y modelos pyKT |
| Parametros totales | 9B en el modelo base JEV-9B; brazos Kev de 4B y 9B; adaptadores LoRA de rango bajo (tamaño no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA nf4 en los brazos E40; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (el backbone Qwen3.5-9B es multilingüe, pero el repositorio no declara idiomas) |
| Licencia | Apache-2.0 para adaptadores, cabezas y calibración; el modelo combinado hereda la licencia del base (Apache-2.0); varios brazos con restricciones adicionales (uso solo de investigación y licencias de origen) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), `head.pt`, `akt_tables.pt`, checkpoints pyKT; sin GGUF |

## Arquitectura y entrenamiento

El repositorio se organiza en torno a dos componentes: por un lado, adaptadores LoRA entrenados sobre autotrust/JEV-9B (backbone Qwen3.5-9B) junto con una cabeza de decisión tipada y ficheros de calibración; por otro, líneas base de KT clásico (pyKT con dkt, simplekt, akt y cskt, y modelos clásicos) y una reimplementación LLM-KT con tablas de embeddings AKT. El entrenamiento se articula en brazos experimentales con drivers propios (`jevkt.jev9b_ft` para E15 y `jevkt.e16_rl` para E16, que incluye S1, S2 RL y variantes LODO). Los brazos E41 parten del backbone Qwen3.5-9B "limpio" (verificado bit a bit idéntico a los tensores de texto de Qwen3.5-9B) con un LoRA y cabeza nuevos, sin cargar el adaptador JEV-9B publicado.

Los datos de entrenamiento combinan estudiantes simulados (respuestas generadas por Llama 3.1/3.2, Gemma 3, Qwen 2.5 y hasta 30 modelos instructivos abiertos de ≤ 9B), etiquetas del profesor comercial Jev (API de TypeSafe vía OpenRouter, versiones 1.13 y 1.14), un 5 % de filas de replay del corpus SargeDev/jev-distill-corpus-v3 y benchmarks públicos de KT (ASSISTments 2009/2017, Eedi NIPS 2020, XES3G5M, DBE-KT22, KDD Cup 2010 Algebra 2005, Junyi). Los brazos Kev se entrenaron con el trainer propio de Kev sobre las filas E18 α 1 del simulador paramétrico, sin etiquetas Jev. La innovación destacable es la combinación de decisiones tipadas con calibración explícita y la separación entre brazos con etiquetas comerciales y brazos sin ellas (por ejemplo, los `-a100` o `E41-FRESH-A100NR`).

## Capacidades

- Knowledge tracing: predicción de la probabilidad de acierto del siguiente ítem a partir del historial de interacciones del estudiante.
- Decisiones tipadas: la cabeza de decisión produce salidas estructuradas por tipo, no solo una probabilidad escalar.
- Calibración: ficheros de calibración asociados a los adaptadores para ajustar las probabilidades emitidas.
- Razonamiento "System-One": modo de respuesta rápida y directa, sin cadena de razonamiento extendida.
- Líneas base de KT clásico: modelos pyKT (dkt, simplekt, akt, cskt) y modelos clásicos incluidos en el repositorio.
- Reimplementación LLM-KT con tablas de embeddings AKT por celda.
- Fine-tunes Kev en formato Kev (LoRA + `head.pt`) sobre 4B y 9B.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no declaradas en el repositorio.

## Casos de uso

- Investigación en knowledge tracing: comparar adaptadores LoRA sobre JEV-9B con líneas base pyKT y modelos clásicos sobre los mismos benchmarks públicos (ASSISTments, Eedi, XES3G5M), usando los brazos E15/E16 y los checkpoints pyKT incluidos.
- Sistemas de tutoría adaptativa: usar la cabeza de decisión tipada y la calibración para estimar el dominio del estudiante y decidir el siguiente ejercicio, con probabilidades calibradas en lugar de puntuaciones brutas.
- Evaluación de estudiantes simulados: emplear los brazos entrenados con estudiantes sintéticos (E19/E28, E33/E35/E36) para estudiar cómo se comporta el KT cuando los datos de entrenamiento provienen de simulaciones en lugar de interacciones reales.
- Reproducción de experimentos LODO (leave-one-dataset-out): los brazos `e16/S1-ABCLODO16-*` y `e15/F1-LODO-*` permiten medir la generalización entre conjuntos de datos de KT.
- Estudio de calibración: analizar los ficheros de calibración de cada brazo para evaluar la fiabilidad de las probabilidades predichas en distintos regímenes de datos.
- Comparación de arquitecturas de KT: contrastar los adaptadores LoRA sobre JEV-9B con los fine-tunes Kev (4B/9B) y con la reimplementación AKT para determinar qué enfoque rinde mejor con presupuestos de cómputo distintos.
- Destilación y etiquetado con profesores comerciales: los brazos con etiquetas Jev 1.13/1.14 sirven para estudiar el efecto de usar un profesor propietario en el entrenamiento, siempre con uso restringido a investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un transformer de 9B en fp16 requiere del orden de 18 GB de VRAM solo para pesos, y en cuantización de 4 bits en torno a 5-6 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles; los brazos E40 usan QLoRA nf4, lo que sugiere entrenamiento viable en GPU de gama alta con cuantización, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (133,6 GB) incluye múltiples brazos y checkpoints, no un único modelo desplegable.
- Opciones de despliegue: los adaptadores son PEFT/LoRA en safetensors, por lo que se cargarían con la librería `peft` sobre el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevkt-checkpoints (JEV-9B + LoRA) | 9B | No disponible | KT con decisiones tipadas y calibración | Apache-2.0 con restricciones por brazo | Hugging Face (LEAP-LAB-KUS) |
| Kev 4B / 9B (jaredpalmer) | 4B / 9B | No disponible | KT (fine-tunes incluidos en E44) | Apache-2.0 | Hugging Face |
| pyKT (dkt, simplekt, akt, cskt) | Del orden de 10^5-10^6 | No aplica | KT clásico | Según implementación original | Incluido en el repositorio |
| Qwen3.5-9B (backbone) | 9B | No disponible | LLM generalista | Apache-2.0 | Hugging Face |

La comparación con modelos de KT basados en LLM de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Heterogeneidad de licencias: aunque los adaptadores propios son Apache-2.0, varios brazos incorporan datos con licencias restrictivas (Duolingo HLR y ChaosNLI bajo CC BY-NC 4.0, XES3G5M con términos de redistribución poco claros, KuaiRec CC BY-SA 4.0, y condiciones de Llama Community Licence y Gemma Terms of Use por modelos entrenados con sus salidas). Para esos brazos la regla es uso exclusivamente de investigación y respeto a las licencias de origen.
- Etiquetas de un profesor comercial: muchos brazos se entrenaron con etiquetas de la API Jev de TypeSafe vía OpenRouter, lo que puede limitar su uso comercial y ata su comportamiento a las políticas del proveedor.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de KT, el riesgo principal es una calibración deficiente de las probabilidades, no la generación de texto libre.
- Sesgos: no documentados; los datos sintéticos de estudiantes simulados pueden introducir sesgos de los modelos que los generaron (Llama, Gemma, Qwen y otros).
- Idiomas: no se declaran idiomas soportados; el backbone es multilingüe, pero los datos de KT son mayoritariamente en inglés.
- Contexto: la longitud de contexto no está publicada, lo que impide garantizar el manejo de historiales de interacción muy largos.
- Producción: el repositorio contiene checkpoints experimentales (muchos solo en `ckpt-16000` o `ckpt-STEP`), no un modelo final validado; algunos brazos solo suben configuraciones y logs (`meta_only`), sin pesos.
- Los brazos E44 con base Llama-3.1-8B no están incluidos por la Llama 3.1 Community Licence y se mantienen privados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LEAP-LAB-KUS/jevkt-checkpoints
- Dataset sintético: https://huggingface.co/datasets/LEAP-LAB-KUS/jevkt-synthetic
- Modelo base: https://huggingface.co/autotrust/JEV-9B
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Kev 4B: https://huggingface.co/jaredpalmer/kev-4b
- Kev 9B: https://huggingface.co/jaredpalmer/kev-9b
