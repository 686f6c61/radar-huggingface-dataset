# ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo DeepSeek-V4.1-Flash-1214, un MoE disperso de 763,2B de parametros con 384 expertos enrutados por capa (6 activos por token), codificador de vision y una ventana de contexto de 1M de tokens. El repositorio lo publica ISTA-DASLab (Deep Algorithms and Systems Lab, Institute of Science and Technology Austria) y ofrece tres builds: IQ1_S (1,50 bits por peso), IQ1_M (1,75 bits por peso) e IQ2_XXS (2,00 bits por peso).

La particularidad frente a una cuantizacion uniforme es que cada tensor recibe su propio tipo de cuantizacion, asignado mediante una busqueda basada en gradientes que reparte precision segun la sensibilidad de cada tensor bajo una restriccion de tamano total. Para ello se combinan dos metodos propios: GSQ (Gumbel-Softmax Quantization) para la cuantizacion escalar de bajo bit y RCO (Riemannian Constrained Optimization) para asignar los tipos de cuantizacion. El resultado son archivos GGUF estandar, desplegables en llama.cpp, con un peso total de 214,44 GB a 249,40 GB segun el build.

Su relevancia practica es directa: permite ejecutar un modelo de 763B en un entorno con mucha menos memoria que el modelo original, y el autor afirma que, con el runtime Strata, cada build funciona en una unica GPU de 12 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso, con codificador de vision y tablas Engram de lookup |
| Parametros totales | 763,2B (551,9B en el backbone transformer + 196,6B en las tablas Engram) |
| Parametros activos | 6 expertos enrutados activos por token de 384 por capa (numero total de parametros activos no disponible) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GSQ-RCO no uniforme; builds IQ1_S (1,50 bpw), IQ1_M (1,75 bpw) e IQ2_XXS (2,00 bpw). Engram fijo en IQ4_NL (4,50 bpw). Vision projector en BF16 o Q8_0. Draft DSpark en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (backbone en 5 shards, mas archivo Engram, mmproj y draft DSpark) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 763,2B de parametros: 384 expertos enrutados por capa de los que 6 se activan por token, un codificador de vision para entrada de imagenes y una ventana de contexto de 1M de tokens. Los expertos enrutados dominan el recuento de parametros y, por tanto, el presupuesto de tamano; la busqueda de RCO concentra ahi la mayor parte de su libertad de asignacion, asignando un tipo de cuantizacion por capa (GGUF no permite expresarlo por experto).

El repositorio no contiene un modelo entrenado desde cero, sino cuantizaciones post-entrenamiento del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214. GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, y segun el autor cierra buena parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits manteniendo formatos escalares estandar como GGUF. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizar por gradientes sobre la perdida de tarea imponiendo el presupuesto de forma exacta.

Las tablas Engram (196,6B de parametros) son un lookup, no una matriz multiplicada, por lo que se mantienen a tipo fijo IQ4_NL en todos los builds y quedan excluidas de la busqueda. Se leen de forma dispersa (una fila por token), por lo que pueden permanecer mapeadas en disco sin ocupar VRAM ni RAM. El archivo Engram es identico para todos los builds y pertenece a esta release: el de DeepSeek-V4.1-Flash-1017 contiene valores distintos. El repositorio incluye ademas un draft DSpark en MXFP4 (8,51 GB) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en un modelo de escala 763B con ventana de 1M de tokens.
- Procesamiento de imagenes: pipeline image-text-to-text con codificador de vision y projector mmproj (BF16 o Q8_0).
- Razonamiento de varios pasos y tareas de codigo y matematicas, segun los benchmarks reportados por el autor (AIME25, GPQA-Diamond, LiveCodeBench v6).
- Decodificacion especulativa mediante el draft DSpark incluido en el repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 763B en hardware limitado: con el runtime Strata, cada build (IQ1_S, IQ1_M o IQ2_XXS) se ejecuta en una unica GPU de 12 GB de VRAM, lo que permite probar un MoE de esta escala en una estacion de trabajo consumer.
- Analisis de documentos e imagenes de gran extension: la ventana de 1M de tokens y el codificador de vision permiten pasar contratos, informes o capturas completas en una sola peticion sin trocear el contexto.
- Revision de codigo y generacion asistida en pipelines: el modelo base esta evaluado en LiveCodeBench v6 y puede integrarse en flujos de revision o generacion de codigo, con la cuantizacion elegida en funcion de la precision exigida.
- Razonamiento matematico y cientifico: los benchmarks AIME25 y GPQA-Diamond indican uso en resolucion de problemas de competicion y preguntas de nivel experto, donde la diferencia entre builds IQ1_S e IQ2_XXS marca el compromiso precision/memoria.
- Despliegue en llama.cpp: los archivos son GGUF estandar en 5 shards, cargables con llama.cpp pasando `--ple` para el archivo Engram, lo que facilita la integracion en infraestructura ya existente.
- Servicio conversacional multimodal: el pipeline image-text-to-text y la etiqueta conversational permiten atender turnos con imagenes adjuntas en atencion al cliente o soporte tecnico.
- Experimentacion academica con cuantizacion: el repositorio sirve como referencia reproducible de GSQ y RCO, con codigo publico de ambos metodos para comparar asignaciones por tensor frente a cuantizacion uniforme.

## Benchmarks y rendimiento

El autor publica una grafica comparativa del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero los valores numericos no aparecen en la informacion proporcionada.

| Benchmark | Base | GSQ-RCO | Notas |
|---|---|---|---|
| AIME25 | no disponible | no disponible | Solo se referencia la grafica del repositorio |
| GPQA-Diamond | no disponible | no disponible | Solo se referencia la grafica del repositorio |
| LiveCodeBench v6 | no disponible | no disponible | Solo se referencia la grafica del repositorio |

## Requisitos de hardware

- Tamano en disco por build (GB = 10^9 bytes): IQ1_S 214,44 GB (backbone 103,84 GB + Engram 110,60 GB); IQ1_M 231,64 GB (121,04 GB + 110,60 GB); IQ2_XXS 249,40 GB (138,81 GB + 110,60 GB).
- Archivos adicionales compartidos: mmproj BF16 0,97 GB, mmproj Q8_0 0,52 GB, draft DSpark MXFP4 8,51 GB.
- VRAM: el backbone es lo unico que ocupa pesos transformer; las tablas Engram se leen de forma dispersa y pueden quedar mapeadas en disco. Con Strata, el autor indica que cada build cabe en una unica GPU de 12 GB de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada (no se listan A100, H100 ni modelos consumer concretos).
- Despliegue: llama.cpp con soporte de `--ple` para el archivo Engram; runtime Strata para la ejecucion en 12 GB. Otras opciones (vLLM, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 763,2B (551,9B backbone + 196,6B Engram) | 1M tokens | GGUF no uniforme, 1,50-2,00 bpw | MIT | Hugging Face (ISTA-DASLab) |
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B | 1M tokens | Pesos originales | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 (Engram) | no disponible | no disponible | Engram IQ4_NL incompatible | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones de 1,50 y 1,75 bits por peso implican una perdida de precision frente al modelo base; la eleccion del build debe validarse en la tarea concreta.
- El archivo Engram de esta release no es intercambiable con el de DeepSeek-V4.1-Flash-1017: contiene valores distintos y usarlo con el modelo equivocado produce resultados incorrectos.
- El archivo Engram debe descargarse siempre junto al backbone y cargarse con `--ple`; sin el, el modelo no funciona.
- La decodificacion especulativa requiere el draft DSpark MXFP4 adicional (8,51 GB).
- El modelo es un MoE de 763B: aunque el autor reporta ejecucion en 12 GB de VRAM con Strata, el almacenamiento necesario es de 214-249 GB por build.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son esperables en un modelo de este tipo y deben evaluarse antes de produccion.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, cuya licencia no aparece en la informacion proporcionada.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta: es una publicacion reciente con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
- Runtime Strata: https://github.com/Niko1221/Strata
