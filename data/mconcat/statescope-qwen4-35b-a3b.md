# mconcat/statescope-qwen4-35b-a3b

## Resumen

StateScope-v2 Atlas para Qwen4-35B-A3B es un artefacto de interpretabilidad mecanística, no un modelo generativo. Lo publica el autor independiente mconcat bajo licencia MIT y contiene la descomposición geométrica completa de las 40 capas del modelo base Qwen/Qwen4-35B-A3B-FP8, un Mixture-of-Experts híbrido con atención recurrente GatedDeltaNet y atención completa dispersa. El paquete ocupa 6,85 GiB repartidos en 135 ficheros bf16 y se distribuye mediante la librería propia `statescope`.

El objetivo es descomponer el estado interno del MoE en tres conjuntos de tensores acoplados: gráficos de estado multidimensionales (state charts) en el punto de lectura del MoE, diccionarios de operadores locales multi-rango MOLT-v2 condicionados por el router nativo, y matrices de transporte causal de lag 1 y lag 2 entre capas. Esto permite estudiar cómo se escribe y se propaga la información por las 40 capas sin necesidad de decodificadores cruzados de coste cuadrático.

Es relevante ahora porque aplica interpretabilidad mecanística a una arquitectura híbrida real de tipo MoE con 257 slots de router, algo poco habitual en las herramientas de sparse autoencoders, que suelen asumir transformers densos. El modelo base Qwen4-35B-A3B tiene 40 capas, dimensión d=2048, proporción 3:1 entre GatedDeltaNet y atención completa con Lightning Indexer de 2048 tokens, y 256 expertos enrutados top-8 más 1 compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atlas de interpretabilidad sobre Qwen4-35B-A3B (MoE híbrido GatedDeltaNet/Full-Attention); state charts multidimensionales, operadores MOLT-v2 y transportes causales |
| Parametros totales | No disponible (el artefacto ocupa 6,85 GiB en 135 ficheros bf16; el modelo base es 35B-A3B) |
| Parametros activos | No disponible para el atlas; el modelo base activa 3B por token |
| Longitud de contexto | 2048 tokens de Lightning Indexer en el modelo base; no aplica al atlas |
| Tipos de cuantizacion | Pesos del atlas en bf16 (con SVD ortogonalizado en fp64 antes de bf16); el modelo base se distribuye en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` de PyTorch (charts, molt, transports), `MANIFEST.json` y `reader_v2.py` |

## Arquitectura y entrenamiento

StateScope-v2 descompone las 40 capas del modelo base en tres familias de tensores. La primera son los state charts `Mix468ChartSite` sobre el vector de lectura del MoE estabilizado por RMSNorm, con 1120 gráficos multidimensionales por capa (512 de 4D, 384 de 6D y 224 de 8D, intercalados de forma estratificada), lo que suma 44.800 gráficos en total y 6.144 escalares por capa. Se entrenan con NMSE Matryoshka de 4 prefijos, proyección de decodificador Riemanniana con norma unitaria por columna y KL sobre el subespacio del router nativo de 256 vías, y se calibran por cuantiles sobre 1,02M tokens de calibración, alcanzando 264,87 escalares realizados sobre 1,36M tokens de validación (desviación del -0,42 %) y un Jaccard de router top-8 de 0,6249.

La segunda familia son los operadores `NativeRoutedTieredMOLT`, que sustituyen la escritura del MoE de 257 expertos por 1728 operadores local-lineales por capa con rangos {4, 8, 16, 32} y 12.288 modos SVD ortonormales. La compuerta JumpReLU se condiciona conjuntamente al estado de lectura estandarizado y a los pesos del router nativo de 257 expertos, y se almacena en forma SVD bf16 ortogonalizada en fp64, con pulido de bucle cerrado en ventanas de 6 capas. La tercera familia son los transportes causales `CausalTransportLayer`, matrices bf16 de 2048x2048 para lag 1 y lag 2, ajustadas exclusivamente sobre 279.299 tokens de calibración y sin exposición a validación, que mapean perturbaciones normalizadas de escritura del MoE a desplazamientos de lectura aguas abajo.

## Capacidades

- Descomposición por capas del estado de lectura del MoE en gráficos multidimensionales de 4D, 6D y 8D, con 0 gráficos muertos en las 40 capas.
- Sustitución de la escritura del MoE por 1728 operadores locales multi-rango por capa, condicionados por el router nativo de 257 slots.
- Composición algebraica de pesos virtuales entre capas mediante transportes causales de lag 1 y lag 2, sin decodificadores cruzados de coste O(L²).
- Lectura en PyTorch puro con `reader_v2.py`, sin dependencias adicionales más allá de PyTorch.
- Descarga selectiva por capa (unos 170 MiB por capa con charts, MOLT, transporte, lector y manifiesto).
- Verificación de integridad SHA-256 mediante `MANIFEST.json`.
- No es un modelo generativo: no produce texto, código ni respuestas; es un artefacto de análisis.
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanística: analizar cómo se organiza la información en el punto de lectura del MoE de un modelo híbrido real, usando los 44.800 gráficos para localizar subespacios con estructura semántica.
- Estudio del enrutamiento en MoE: comparar el router nativo de 257 expertos con la compuerta JumpReLU condicionada, midiendo el Jaccard top-8 (0,6249) para evaluar la fidelidad de la aproximación.
- Análisis de propagación entre capas: usar las matrices de transporte de lag 1 y 2 para trazar cómo una perturbación en la escritura de una capa afecta a la lectura de capas posteriores, sin entrenar decodificadores nuevos.
- Edición de pesos virtual: componer operadores MOLT a lo largo de varias capas para simular intervenciones y observar su efecto algebraico sobre el estado, gracias a la composición sin coste cuadrático.
- Auditoría de modelos híbridos GatedDeltaNet/atención: estudiar las 30 capas recurrentes y las 10 de atención completa por separado, comparando la estructura de sus estados.
- Docencia y divulgación técnica: usar una capa suelta (unos 170 MiB) como ejemplo manejable de descomposición de un MoE de 257 expertos en un portátil con PyTorch.
- Reproducción de experimentos: el lector y el manifiesto permiten replicar la carga y verificar la integridad de los tensores en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí reporta métricas internas de fidelidad del atlas, que se recogen a continuación:

| Metrica | Valor |
|---|---|
| Escalares realizados por capa (objetivo 266,0) | 264,87 sobre 1,36M tokens de validación |
| Desviación respecto a calibración | -0,42 % |
| Jaccard de router top-8 nativo | 0,6249 |
| Jaccard de compuerta limpia frente a chart | 0,8256 |
| Filas realizadas en MOLT (objetivo 256,9) | 256,0 sobre validación |
| Graficos muertos en 40 capas | 0 |
| Tokens de calibración (charts) | 1,02M |
| Tokens de calibración (transportes) | 279.299 |

## Requisitos de hardware

- VRAM estimada: el atlas completo en bf16 ocupa 6,85 GiB; una sola capa ronda 170 MiB. Cabe en CPU para lectura y en GPU consumer de 8 GB o más para el atlas completo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el atlas completo (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para el atlas, solo para ejecutar el modelo base Qwen4-35B-A3B-FP8.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más para el conjunto completo y en cualquier GPU para una capa suelta.
- Opciones de despliegue: el lector `reader_v2.py` funciona en PyTorch puro; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque el artefacto no es un modelo generativo.
- Latencia y throughput: no disponibles. La carga por capa es inmediata y la verificación SHA-256 del conjunto completo depende del disco.

## Comparativa con modelos similares

| Artefacto | Modelo base | Capas | Enfoque | Licencia |
|---|---|---|---|---|
| statescope-qwen4-35b-a3b | Qwen4-35B-A3B-FP8 | 40 | State charts + MOLT-v2 + transportes causales | MIT |
| statescope-qwen3.5-4b | Qwen3.5-4B | No disponible | State charts sobre transformer denso-híbrido | MIT |
| statescope-qwen3.5-0.8b | Qwen3.5-0.8B | No disponible | State charts sobre transformer denso-híbrido | MIT |
| statescope-qwen3.8-flash-next (en curso) | Qwen3.8-Flash-Next | 48 | State charts + MOLT-v2, 512+1 expertos | MIT |

Los tres artefactos comparables son del mismo autor y familia, por lo que la comparación se limita a cobertura y arquitectura del modelo base. No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia de texto, código ni tareas de NLP; es exclusivamente un artefacto de análisis.
- Los gráficos y operadores son aproximaciones: el Jaccard de router top-8 de 0,6249 y el de compuerta de 0,8256 indican una fidelidad parcial, no exacta, respecto al modelo original.
- Los transportes causales se ajustan solo sobre 279.299 tokens de calibración y con lag máximo de 2 capas; no capturan dependencias de largo alcance entre capas lejanas.
- El atlas depende de la versión exacta del modelo base Qwen4-35B-A3B-FP8; cambios en el checkpoint invalidan la correspondencia.
- La model card no documenta sesgos del modelo base ni evaluación de idiomas; el artefacto hereda cualquier sesgo presente en Qwen4-35B-A3B.
- Licencia MIT permite uso comercial del artefacto, pero el uso del modelo base subyacente se rige por su propia licencia, que no se detalla en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad sobre los resultados.
- La documentación está mayoritariamente en inglés y coreano; no hay versión en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mconcat/statescope-qwen4-35b-a3b
- Monografía del proyecto y explorador interactivo: https://statescope.ai/
- Versión en coreano: https://statescope.ai/ko/
- Repositorio de código: https://github.com/mconcat/statescope
- Release anterior denso-híbrido (0.8B): https://huggingface.co/mconcat/statescope-qwen3.5-0.8b
- Release anterior denso-híbrido (4B): https://huggingface.co/mconcat/statescope-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
