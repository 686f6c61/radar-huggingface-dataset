# ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un Mixture-of-Experts (MoE) disperso de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, con una ventana de contexto de 1M de tokens. El repositorio lo mantiene el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA), y ofrece ocho builds en dos familias (IQ y K) con anchos de bits medios que van de 2,75 a 4,50 bits por peso.

El modelo base combina atencion lineal Gated DeltaNet (30 capas) con Qwen Sparse Attention (10 capas) en un patron repetido de tres capas lineales seguidas de una capa de atencion dispersa, y cada capa contiene 256 expertos enrutados (8 activos por token) mas un experto compartido. La contribucion principal del repositorio es el metodo de cuantizacion: GSQ (Gumbel-Softmax Quantization) para la cuantizacion escalar de baja precision por tensor y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantizacion distinto a cada tensor bajo una restriccion de tamano total.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con contexto de 1M en GPUs de consumo mediante llama.cpp, con pesos en GPU de entre 11,88 GB y 19,5 GB segun el build, manteniendo la ficha bajo licencia Apache 2.0 y en formato GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso hibrido: 40 capas (30 de Gated DeltaNet linear attention + 10 de Qwen Sparse Attention), 256 expertos enrutados por capa (8 activos) + 1 experto compartido, mas embedding n-gram de 20B parametros |
| Parametros totales | 35B en el modelo base (metadatos Hub: 20.480.458.752 pesos en el repo GGUF); 34,53B pesos sobre los que se mide el bpw |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); tipos escalares usados: Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0. Embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas archivo separado de tabla n-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso con 40 capas que alternan tres capas de Gated DeltaNet (atencion lineal) por cada capa de Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados, de los cuales 8 se activan por token, ademas de un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el ancho de bits, por lo que dominan el presupuesto de tamano. El modelo incorpora un embedding n-gram de 20B parametros y una capa MTP (multi-token prediction).

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la model card. La innovacion tecnica del repositorio es el pipeline de cuantizacion post-entrenamiento: GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits; RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo una restriccion de presupuesto de tamano, reformulada como una variedad riemanniana suave en espacio de logits que permite optimizacion por gradiente sobre la perdida de tarea sin hiperparametros especificos de restriccion. La asignacion es por capa (no por experto, que GGUF no puede expresar), separando proyecciones gate/up y down.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y tareas de ingenieria de software.
- Razonamiento matematico y cientifico (evaluado en AIME25, GPQA-Diamond).
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades de agente y razonamiento multi-paso, con soporte de terminal y entornos de ejecucion de codigo (evaluado en Terminal-Bench 2.1 y DeepSWE 1.1).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no se indica explicitamente en la model card; no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 1M tokens de ventana, manteniendo el historial completo sin truncar y con un coste de inferencia bajo porque solo 3B parametros se activan por token.
- Generacion de codigo en produccion: con pesos cuantizados a 3-4 bpw y soporte de llama.cpp, puede desplegarse en servidores con una sola GPU para autocompletado, revision de codigo y generacion de tests en pipelines de CI/CD.
- Agentes de terminal y automatizacion de tareas de software: los benchmarks de Terminal-Bench 2.1 y DeepSWE 1.1 indican capacidad para tareas agénticas multi-paso; se usaria como nucleo de un agente que ejecuta comandos y edita ficheros.
- Analisis de documentos largos con imagen: al ser image-text-to-text y tener 1M de contexto, puede procesar informes extensos con figuras, extraer datos y responder preguntas sobre ellos.
- Razonamiento matematico y cientifico asistido: los resultados en AIME25 y GPQA-Diamond lo hacen adecuado para tutoria o resolucion asistida de problemas, con modo thinking para problemas complejos.
- Despliegue en estacion de trabajo con GPU de consumo: los builds IQ2_S (11,88 GB en GPU) y Q2_K_XL (12,96 GB) caben en GPUs de 16 GB, permitiendo un asistente local de proposito general sin conexion.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran reproducir GSQ/RCO frente a cuantizacion uniforme en un MoE grande.

## Benchmarks y rendimiento

La model card menciona graficas comparativas entre el modelo base y las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1, pero no se proporcionan valores numericos en la informacion disponible.

| Benchmark | Modelo base | GSQ-RCO | Notas |
|---|---|---|---|
| AIME25 | No disponible | No disponible | Grafica en la model card sin cifras |
| GPQA-Diamond | No disponible | No disponible | Grafica en la model card sin cifras |
| LiveCodeBench v6 | No disponible | No disponible | Grafica en la model card sin cifras |
| Terminal-Bench 2.1 | No disponible | No disponible | Solo builds IQ |
| DeepSWE 1.1 | No disponible | No disponible | Grafica en la model card sin cifras |

## Requisitos de hardware

- VRAM estimada en GPU segun build: IQ2_S 11,88 GB; Q2_K_XL 12,96 GB; IQ3_XXS 14,03 GB; IQ3_S (no disponible en el extracto); Q3_K_XXS, Q3_K, Q3_K_XL y Q4_K_S no disponibles en el extracto, pero escalan con el bpw (entre 3,00 y 4,50 bits por peso sobre 34,53B pesos).
- El embedding de tokens (1,02 GB) y la tabla n-gram se mantienen en memoria de sistema / SSD segun llama.cpp, por lo que no consumen VRAM.
- Cabe en GPU de consumo: los builds IQ2_S, Q2_K_XL e IQ3_XXS caben en GPUs de 16 GB (RTX 4080/4090, RTX 5070 Ti); los builds de 3,5-4,5 bpw requieren 24 GB o mas.
- GPU recomendadas: RTX 4090 o RTX 5090 para builds medios; A100/H100 para despliegue de mayor throughput o builds de mayor precision.
- Opciones de despliegue: llama.cpp (soporte nativo Qwen4, con layout de dos ficheros incluyendo la tabla n-gram), y por extension cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO (este) | 35B (MoE) | 3B | 1M | Apache 2.0 | GGUF cuantizado no uniforme |
| Qwen4-35B-A3B (base) | 35B (MoE) | 3B | 1M | Apache 2.0 | Pesos completos |
| Cuantizaciones GGUF uniformes de Qwen4-35B-A3B | 35B (MoE) | 3B | 1M | Apache 2.0 | GGUF con un tipo por tensor |

No se dispone de datos de rendimiento numerico para comparar cuantitativamente con las alternativas; la model card indica que IQ3_XXS iguala en calidad a IQ3_S dentro del ruido y es 1,1 GB mas pequeno.

## Limitaciones y advertencias

- La cuantizacion a 2,75-3,25 bpw puede degradar tareas sensibles a precision; la propia model card solo afirma paridad de IQ3_XXS con IQ3_S "dentro del ruido".
- Los builds IQ y K difieren en los tipos escalares permitidos; algunos benchmarks (Terminal-Bench 2.1) solo se reportan para builds IQ.
- La asignacion de tipos es por capa y no por experto, limitacion impuesta por GGUF, lo que deja precision sobre la mesa en los expertos enrutados.
- El repositorio ocupa 254,9 GB por incluir ocho builds y dos versiones de la tabla n-gram; hay que descargar solo el build deseado y el fichero n-gram correspondiente.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben asumirse los del modelo base.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Requiere seguir el layout de dos ficheros de llama.cpp para Qwen4 (renombrar la tabla n-gram como `-00002-of-00002.gguf`); un despliegue incorrecto puede fallar al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- GitHub DASLab: https://github.com/IST-DASLab
