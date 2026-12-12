# Majipa/K2-Horizon-3.7B-GGUF

## Resumen

K2-Horizon-3.7B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base IFM/K2-Horizon-3.7B, publicadas por el usuario Majipa para su ejecución local con llama.cpp. El repositorio cubre un rango excepcionalmente amplio de precisiones, desde 1 bit (IQ1_S, Q1_0) hasta 8 bits (Q8_0), con 31 ficheros distintos que incluyen variantes IQ con imatrix, K-quants, TQ y Q clásicos. Su propósito es hacer accesible un modelo de aproximadamente 5.000 millones de parámetros en hardware de consumo modesto.

La relevancia de esta publicación es doble. Por un lado, democratiza el acceso al modelo original de IFM a equipos con tan solo 4 GiB de VRAM, como demuestra el autor con sus pruebas en una GTX 1650. Por otro lado, el repositorio incluye una caracterización muy detallada de calidad (entropía cruzada y divergencia KL frente a BF16 en WikiText-2) y de rendimiento (tokens por segundo en prompt y generación) para cada cuantización, lo que permite elegir el compromiso tamaño/calidad con datos objetivos en lugar de estimaciones.

El modelo base se presenta como un modelo conversacional orientado a matemáticas, código y uso de herramientas, según los benchmarks publicados por IFM. La licencia Apache 2.0 del conjunto GGUF facilita su uso comercial, aunque conviene verificar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el pipeline de text-generation y el formato GGUF) |
| Parametros totales | 5.058.255.360 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor ejecuta pruebas con 2048 tokens) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, Q1_0, TQ1_0, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base IFM/K2-Horizon-3.7B en la documentacion proporcionada. El pipeline declarado es text-generation y el modelo se distribuye originalmente en safetensors con 5.058.255.360 parametros, lo que sugiere un transformer denso de aproximadamente 5.000 millones de parametros (el nombre comercial "3.7B" no coincide con el recuento real de safetensors). No se especifican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en el proceso de cuantizacion: se emplean matrices de importancia (imatrix) generadas por bartowski y por el propio autor sobre WikiText-2 para las variantes IQ, lo que mejora la fidelidad de las cuantizaciones de baja precision. El autor documenta la construccion de las cuantizaciones a partir de BF16 y proporciona mediciones de divergencia KL frente a la referencia BF16, una practica poco habitual que aporta rigor al conjunto.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio y el pipeline de text-generation.
- Razonamiento matematico: el modelo base se evalua en benchmarks de matematicas segun la comparativa publicada por IFM.
- Generacion de codigo: incluido en los benchmarks del editor del modelo base.
- Uso de herramientas (tool-use): el modelo base reporta resultados en benchmarks de tool-use segun la model card de IFM.
- Modo de razonamiento de alto esfuerzo ("high reasoning effort") empleado por IFM en sus mediciones de benchmarks.
- Capacidades multilingues: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Vision o audio: no disponible (no se mencionan).

## Casos de uso

- Asistente conversacional local en equipos modestos: con la cuantizacion Q4_K_M (2,94 GiB) el modelo cabe en GPUs de 4 GiB de VRAM como la GTX 1650, permitiendo desplegar un chatbot privado sin conexion a servicios en la nube.
- Prototipado rapido en portatiles sin GPU dedicada: las variantes IQ2 o Q2_K_S (en torno a 1,9-2,0 GiB) permiten ejecutar el modelo integramente en CPU con llama.cpp, con velocidades de generacion de 30-50 tok/s segun las pruebas del autor.
- Resolucion de problemas matematicos paso a paso: dado que el modelo base se evalua en benchmarks de matematicas y admite modo de razonamiento de alto esfuerzo, es adecuado para tutorizacion o verificacion de calculos en entornos educativos.
- Generacion y revision de codigo en local: el modelo base reporta resultados en benchmarks de codigo; con Q4_K_M o Q5_K_M se obtiene un equilibrio razonable entre calidad y velocidad (30,67 y 19,35 tok/s respectivamente en el hardware de prueba) para autocompletado o explicacion de fragmentos.
- Integracion en pipelines de agentes con tool calling: si el modelo base conserva sus capacidades de tool-use tras la cuantizacion, puede emplearse como motor de un agente local que invoque APIs o funciones del sistema, aunque conviene validar el comportamiento tras cuantizar a 4 bits o menos.
- Evaluacion y experimentacion con cuantizaciones: el repositorio incluye metricas de entropia cruzada y KL para 31 variantes, lo que lo convierte en un banco de pruebas ideal para estudiar el impacto de la cuantizacion en la calidad de un modelo de ~5B en tareas de lenguaje.
- Despliegue en entornos con restricciones de memoria: en dispositivos embebidos o contenedores con poca RAM, las variantes de 1-2 bits (aunque con degradacion severa de calidad, ver tabla de KL) permiten mantener el modelo cargado donde otras opciones no caben.

## Benchmarks y rendimiento

El autor no reproduce los benchmarks de tareas del modelo base; solo enlaza la comparativa de IFM (matematicas, codigo y tool-use) sin cifras numericas en el texto. Los datos medidos que si se aportan son de rendimiento en llama.cpp y de calidad de cuantizacion.

Rendimiento en hardware de prueba (Intel i5-9300H, 4 hilos de CPU, GTX 1650 4 GiB, Vulkan, contexto de 2048 tokens, 32 tokens de prompt y 16 generados):

| Formato | Tamano (GiB) | Prompt (tok/s) | Generacion (tok/s) | Generacion vs Q8_0 |
|---|---:|---:|---:|---:|
| IQ1_S | 1,37 | 231,28 | 46,90 | 7,63x |
| Q1_0 | 1,08 | 284,28 | 48,79 | 7,94x |
| IQ2_M | 1,88 | 193,33 | 31,04 | 5,05x |
| Q2_K_S | 1,89 | 213,50 | 49,20 | 8,00x |
| IQ3_XS | 2,20 | 183,82 | 27,71 | 4,51x |
| Q3_K_M | 2,45 | 181,53 | 29,03 | 4,72x |
| IQ4_XS | 2,70 | 194,21 | 26,40 | 4,29x |
| Q4_K_M | 2,94 | 165,61 | 30,67 | 4,99x |
| Q5_K_M | 3,39 | 104,02 | 19,35 | 3,15x |
| Q6_K | 3,88 | 21,43 | 13,70 | 2,23x |
| Q8_0 (referencia) | 5,02 | 29,49 | 6,15 | 1,00x |

Calidad de cuantizacion (WikiText-2, 1.020 tokens evaluados, nats/token, menor es mejor):

| Formato | Entropia cruzada | KL vs BF16 |
|---|---:|---:|
| BF16 (referencia) | 2,3609 | 0,0000 |
| IQ1_S | 5,1748 | 2,8958 |
| Q1_0 | 11,3801 | 9,0795 |
| IQ2_M | 2,7900 | 0,4454 |
| Q2_K_S | 2,7496 | 0,3769 |
| IQ3_XS | 2,6259 | 0,2367 |
| Q3_K_M | 2,5974 | 0,2108 |
| IQ4_XS | 2,4143 | 0,0548 |
| Q4_K_M | 2,4301 | 0,0632 |
| Q5_K_M | 2,4046 | 0,0195 |
| Q6_K | 2,3824 | 0,0079 |
| Q8_0 | 2,3699 | 0,0017 |

Nota: TQ1_0, Q2_0 y TQ2_0 presentan valores de entropia cruzada cercanos a 21, lo que indica degradacion practicamente total de la calidad en estas variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,1 GiB (Q1_0) hasta ~5,0 GiB (Q8_0) para los pesos; anadir espacio para el contexto KV (a 2048 tokens el autor reserva 512 MiB de margen en GPU).
- GPU recomendadas: cualquier GPU con 4-6 GiB de VRAM es suficiente para Q4_K_M o Q5_K_M con offload parcial; una RTX 3060 12 GiB, RTX 4090 o A100 permiten cargar Q8_0 completo en VRAM con contexto amplio.
- Cabe en GPU de consumo: si. Verificado por el autor en una GTX 1650 (4 GiB) con Vulkan auto-offload; tambien cabe en GPUs integradas o en CPU pura para las variantes de 1-3 bits.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: en el hardware de prueba, 30,67 tok/s de generacion con Q4_K_M y 165,61 tok/s de prompt; en Q8_0 baja a 6,15 tok/s de generacion. En GPUs modernas con mayor ancho de banda se espera un throughput considerablemente superior, aunque no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base en la informacion proporcionada, por lo que no es posible comparar su rendimiento con alternativas. A nivel de formato y tamano, el conjunto es comparable a otras publicaciones GGUF de modelos de ~5B (por ejemplo, cuantizaciones de Qwen2.5-3B o Llama-3.2-3B), pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| K2-Horizon-3.7B (este) | 5.058.255.360 | no disponible | apache-2.0 | GGUF |
| Alternativas de ~3-5B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (Q1_0, TQ1_0, Q2_0, TQ2_0, IQ1_S) presentan una degradacion de calidad severa segun las metricas del propio autor: entropia cruzada de 5 a 21 nats/token frente a 2,36 de BF16. No son aptas para uso en produccion.
- Incluso IQ2_M y Q2_K_S, las mejores variantes de 2 bits, multiplican por mas de 5 la divergencia KL respecto a Q8_0; para tareas sensibles a la fidelidad se recomienda Q4_K_M o superior.
- El modelo base es de procedencia poco documentada en la informacion disponible; no se conocen los datos de entrenamiento, los sesgos ni las capacidades multilingues reales.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones de veracidad.
- No se especifica la longitud de contexto nativa del modelo; el autor solo prueba con 2048 tokens, por lo que contextos mayores no estan validados.
- La licencia Apache 2.0 se declara para el repositorio GGUF, pero conviene verificar la licencia del modelo base IFM/K2-Horizon-3.7B antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- El rendimiento medido corresponde a un hardware muy modesto (i5-9300H + GTX 1650); las cifras no son extrapolables a otros equipos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Majipa/K2-Horizon-3.7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Model card del modelo base (benchmarks): https://huggingface.co/IFM/K2-Horizon-3.7B/blob/364e884e27fad049a325b9246902a28d25f2da11/README.md#benchmark-results
- Imagen de benchmarks de IFM: https://huggingface.co/IFM/K2-Horizon-3.7B/resolve/364e884e27fad049a325b9246902a28d25f2da11/assets/k2-horizon-3.7b-benchmarks.png
- Cuantizaciones de referencia de bartowski: https://huggingface.co/bartowski/K2-Horizon-3.7B-GGUF
- CSV de benchmarks de rendimiento: benchmarks.csv (en el repositorio)
- CSV de calidad de cuantizacion: quality.csv (en el repositorio)
