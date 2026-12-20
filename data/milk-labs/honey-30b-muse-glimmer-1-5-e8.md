# milk-labs/Honey-30B-Muse-Glimmer-1.5-E8

## Resumen

Honey-30B-Muse-Glimmer-1.5-E8 es una build de solo texto derivada de meta-models/Muse-Glimmer-1.5-30B, publicada por milk-labs. Su rasgo diferencial no es una mejora de capacidad, sino un esquema de compresion de pesos propietario: transformadas de Hadamard aleatorizadas de 512 puntos, cuantizacion en retículo E8xE8 de 16 dimensiones y un formato empaquetado denominado honey-e8xe8-v1. El artefacto completo ocupa 12.50 GiB en disco, un 57 % menos que el artefacto E8 sin empaquetar (28.84 GiB).

El modelo conserva 27.855B parametros de texto en 52 capas de transformer, con 417 matrices lineales cuantizadas que suman 26.51B parametros. Sobre esa base se aplico un fine-tuning LoRA de rango 16 restringido a atencion, fusionado en 260 proyecciones y entrenado durante 40 pasos sobre HuggingFaceSwarms/FineSwarms-Math, lo que redujo la perplejidad de validacion de 1.5912 a 1.4521 (un 8.74 %).

Su relevancia actual es de investigacion en compresion de modelos: demuestra un pipeline de cuantizacion en reticulos con verificacion bit a bit de 417/417 matrices tras empaquetar y desempaquetar. No es un modelo listo para produccion sin el runtime del codec Honey, y la model card no documenta capacidades, idiomas ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, derivado de Muse-Glimmer-1.5-30B |
| Parametros totales | 27.855B (texto); 26.51B en 417 matrices lineales cuantizadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion en reticolo E8xE8 de 16 dimensiones con transformada de Hadamard aleatorizada de 512 puntos; indices de 50-56 bits por vector; escalas por fila en FP16; formato empaquetado honey-e8xe8-v1 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con atribucion obligatoria a FineSwarms-Math, incluidas muestras CC BY 4.0 de AoPS procedentes de NVIDIA Nemotron-SFT-Math-v4) |
| Formato de pesos | honey-e8xe8-v1 empaquetado en 12 shards (12.4060 GiB) + embeddings en BF16 (2.5049 GiB) + normas en BF16 (0.0026 GiB); release completa 12.5041 GiB |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B, un transformer de 52 capas y 27.855B parametros de texto. La intervencion principal es de compresion: 417 matrices lineales (26.51B parametros) se transforman mediante Hadamard aleatorizada de 512 puntos y se cuantizan sobre el reticolo E8xE8 en bloques de 16 dimensiones. El codec usa indices de longitud fija de 50 a 56 bits por vector de 16 dimensiones; dos familias de matrices requieren 52 bits porque su libro de codigos exacto excede la capacidad de 51 bits. Cada matriz empaquetada reconstruye exactamente las coordenadas cuantizadas originales, las ganancias y las escalas de fila FP16, con verificacion bit a bit de 417/417 matrices.

El fine-tuning es un LoRA de rango 16 aplicado solo a capas de atencion, fusionado en 260 proyecciones, entrenado durante 40 pasos sobre FineSwarms-Math. La perplejidad de validacion en held-out bajo de 1.5912 a 1.4521. La model card no documenta el numero de tokens de preentrenamiento, la composicion del dataset de la base ni si hubo RLHF o DPO. Las cifras de tamano descritas corresponden a almacenamiento en disco; el consumo de memoria en inferencia depende del runtime.

## Capacidades

- Generacion de texto: unica modalidad declarada (inputs y outputs de texto).
- Razonamiento y matematicas: el fine-tuning se realizo sobre un dataset de matematicas (FineSwarms-Math), aunque no se publican evaluaciones de capacidad.
- Codigo: no documentado en la informacion disponible.
- Vision y audio: no soportados; el modelo es explicitamente text-only.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el campo de idiomas no esta disponible.
- Modo de pensamiento (etiquetas think): no documentado.
- Decodificacion especulativa: no documentada.

## Casos de uso

- Investigacion en compresion de modelos: replicar el pipeline RHT-512 + E8xE8 + empaquetado para estudiar la relacion entre bits por vector (50-56 bits por 16 dimensiones) y calidad de reconstruccion, usando la verificacion bit a bit como criterio de correccion.
- Evaluacion de codecs de cuantizacion: comparar el formato honey-e8xe8-v1 frente a alternativas como GPTQ, AWQ o cuantizacion entera estandar en terminos de tamano en disco (12.50 GiB frente a 28.84 GiB del artefacto sin empaquetar) y fidelidad de pesos.
- Fine-tuning ligero sobre dominios matematicos: el LoRA de rango 16 en atencion, entrenado en 40 pasos, sirve como referencia de coste minimo de adaptacion y de su efecto medible en perplejidad (1.5912 a 1.4521).
- Distribucion de checkpoints en entornos con almacenamiento limitado: el empaquetado reduce el artefacto a 12.50 GiB, util para mover pesos entre nodos o archivar revisiones.
- Banco de pruebas de runtimes de inferencia: validar la integracion del runtime del codec Honey en motores de servicio y medir el coste de desempaquetado en memoria frente al almacenamiento en disco.
- Generacion de texto en experimentos academicos: uso como modelo de solo texto de 27.855B parametros en tareas internas de generacion, siempre que se disponga del runtime Honey y se acepte la ausencia de benchmarks publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la perplejidad de validacion en held-out sobre FineSwarms-Math:

| Metrica | Antes del fine-tuning | Despues del fine-tuning | Variacion |
|---|---|---|---|
| Perplejidad held-out (FineSwarms-Math) | 1.5912 | 1.4521 | -8.74 % |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con modelos de la misma categoria.

## Requisitos de hardware

- Almacenamiento en disco: 12.5041 GiB para la release completa (12 shards de pesos de 12.4060 GiB, embeddings BF16 de 2.5049 GiB y normas BF16 de 0.0026 GiB).
- VRAM estimada para inferencia: no disponible. La model card advierte que las cifras de 12.50 GiB describen almacenamiento en disco y que la memoria en inferencia depende del runtime; el desempaquetado de 417 matrices cuantizadas y los embeddings en BF16 (2.5049 GiB) implican una huella en memoria superior al tamano en disco.
- GPU recomendadas: no disponibles. Con 27.855B parametros, el despliegue en precision completa o BF16 excede con holgura GPUs de consumo; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: no disponible; no se documenta ningun camino de ejecucion en GPUs de consumo.
- Opciones de despliegue: requiere el runtime del codec Honey (repositorio milk-labs-ai/honey). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el formato honey-e8xe8-v1 no es GGUF ni safetensors estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones de los modelos base y alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Los unicos elementos comparables documentados son el tamano del artefacto y el formato:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Honey-30B-Muse-Glimmer-1.5-E8 | 27.855B (texto) | No disponible | Apache-2.0 | honey-e8xe8-v1 empaquetado (12.50 GiB) | Fine-tuning LoRA rango 16 en atencion; requiere runtime Honey |
| Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | No disponible | Revision base 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa |
| Artefacto E8 sin empaquetar | 27.855B (texto) | No disponible | Apache-2.0 | E8 sin empaquetar (28.84 GiB) | Referencia de tamano citada por el autor; un 57 % mayor |

## Limitaciones y advertencias

- Dependencia de runtime propietario: los pesos usan el formato honey-e8xe8-v1 y necesitan el codec Honey; no hay conversion documentada a GGUF, safetensors ni otros formatos de motores estandar.
- Ausencia total de benchmarks: no hay evaluaciones de MMLU, HumanEval, GSM8K ni de calidad multilingue, por lo que no se puede estimar su rendimiento frente a alternativas.
- Contexto e idiomas sin documentar: se desconoce la longitud de contexto maxima y el conjunto de idiomas soportados.
- Solo texto: no hay soporte de vision, audio ni otras modalidades.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de generacion de texto sin evaluaciones publicadas, el riesgo no puede acotarse.
- Sesgos: no documentados por el autor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero obliga a conservar los avisos upstream y la atribucion de FineSwarms-Math, incluidas las muestras CC BY 4.0 de AoPS procedentes de NVIDIA Nemotron-SFT-Math-v4.
- Fine-tuning muy corto: 40 pasos de LoRA de rango 16 solo en atencion; la mejora de perplejidad (8.74 %) es el unico indicador de calidad y se limita a un dominio matematico.
- Memoria en inferencia no acotada: el tamano en disco (12.50 GiB) no equivale al consumo de VRAM, que depende del runtime y del desempaquetado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-E8
- Repositorio del codec y runtime Honey: https://github.com/milk-labs-ai/honey
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa)
- Dataset de fine-tuning: HuggingFaceSwarms/FineSwarms-Math
- Dataset referenciado en la atribucion: NVIDIA Nemotron-SFT-Math-v4 (muestras AoPS, CC BY 4.0)
