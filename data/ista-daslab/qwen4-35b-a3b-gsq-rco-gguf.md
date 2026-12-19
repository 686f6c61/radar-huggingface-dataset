# ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un MoE disperso de 35.000 millones de parametros (3B activos por token) con una ventana de contexto de 1M de tokens. La publica ISTA-DASLab (Deep Algorithms and Systems Lab del Institute of Science and Technology Austria), un grupo de investigacion especializado en cuantizacion de modelos, y el modelo base es Qwen/Qwen4-35B-A3B con licencia Apache 2.0.

El repositorio ofrece ocho builds GGUF en dos familias (IQ y K) que van de 2,75 a 4,50 bits por peso. A diferencia de la cuantizacion uniforme, cada tensor recibe un tipo de cuantizacion distinto asignado mediante un busqueda basada en gradientes (RCO) y cuantizado con GSQ (Gumbel-Softmax Quantization). El modelo base es multimodal (pipeline image-text-to-text), combina atencion lineal Gated DeltaNet con Qwen Sparse Attention y contiene 256 expertos enrutados por capa, de los que 8 estan activos por token.

Su relevancia actual radica en que permite ejecutar un modelo de 35B con contexto de 1M en hardware de consumo, manteniendo un rendimiento cercano al modelo original segun los benchmarks publicados por el autor, y con el respaldo de dos papers tecnicos (GSQ y RCO) desarrollados en DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida (30 capas Gated DeltaNet de atencion lineal + 10 capas Qwen Sparse Attention, patron 3:1) |
| Parametros totales | 35B (34,53B en pesos medidos por bpw; 20,48B en metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ: IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50). K: Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50). Mezcla de Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por build; el segundo es la tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso de 40 capas con 256 expertos enrutados por capa (8 activos por token mas un experto compartido) y un embedding n-gram de 20B parametros. La atencion combina dos mecanismos en patron repetitivo de tres capas de atencion lineal Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, lo que reduce el coste computacional del contexto largo y permite la ventana de 1M tokens. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el bit-width, por lo que el presupuesto de cuantizacion se invierte principalmente ahi.

Sobre el checkpoint original se aplican dos tecnicas desarrolladas en DASLab. GSQ (Gumbel-Softmax Quantization) es una cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando la mayor parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantizacion a cada uno de los N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en espacio de logits que permite optimizar directamente sobre la perdida de tarea imponiendo el presupuesto exactamente. El resultado es un GGUF no uniforme en el que cada tensor tiene su propio tipo, asignado por capa (no por experto, que GGUF no puede expresar) y separado para las proyecciones gate, up y down. El embedding de tokens se mantiene en BF16 en todos los builds y el embedding n-gram se distribuye como archivo separado compartido (BF16 o Q8_0).

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text: imagen y texto como entrada).
- Razonamiento de multiples pasos y resolucion de problemas complejos con contexto de hasta 1M tokens.
- Generacion de codigo y tareas de ingenieria de software (evaluado en LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1).
- Matematicas de competicion (evaluado en AIME25) y conocimiento cientifico (GPQA-Diamond).
- Capacidades multilingues: no disponible (los idiomas no estan listados en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible (no se menciona explicitamente en la model card).
- Soporte de agentes: implicito por las evaluaciones en Terminal-Bench y DeepSWE, aunque no se detalla en la model card.
- Atencion lineal Gated DeltaNet combinada con atencion dispersa, adecuada para contextos largos.
- Cuantizacion dinamica no uniforme por tensor: el usuario puede elegir el build segun el equilibrio tamano/calidad que necesite.

## Casos de uso

- Razonamiento de contexto largo en local: el modelo mantiene 1M tokens de ventana con atencion lineal Gated DeltaNet, lo que permite analizar documentos extensos, libros o bases de codigo completas en una sola pasada sin trocear el contexto.
- Generacion de codigo en produccion: los benchmarks de LiveCodeBench v6 y Terminal-Bench 2.1 indican buen rendimiento en tareas de programacion; el build Q3_K (recomendado por el autor) cabe en hardware de consumo y puede integrarse en pipelines de CI/CD o asistentes de IDE.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraer informacion estructurada.
- Atencion al cliente automatizada: con 1M tokens de contexto y capacidad multimodal, puede gestionar conversaciones multi-turno con historial extenso y adjuntos de imagen.
- Agentes autonomos y automatizacion de tareas: las evaluaciones en Terminal-Bench 2.1 y DeepSWE 1.1 sugieren capacidad para tareas de ingenieria de software de varios pasos; los builds escalares con el motor Strata estan recomendados para cargas con alta concurrencia.
- Despliegue en hardware limitado: los builds IQ (hasta IQ2_S con 2,75 bpw) permiten ejecutar un modelo de 35B en GPUs de consumo o incluso en configuraciones con poca VRAM, gracias a que llama.cpp mantiene el embedding de tokens en memoria del sistema y lee la tabla n-gram del SSD.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible de GSQ y RCO, con codigo abierto en GitHub, para estudiar cuantizacion escalar de baja precision en MoE.

## Benchmarks y rendimiento

La model card incluye graficas comparativas entre el modelo base y los builds GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1, pero no se proporcionan los valores numericos en la informacion disponible. El autor afirma que no hay diferencias significativas entre Q3_K, Q3_K_XL y Q4_K_S en sus benchmarks.

| Benchmark | Modelo base | GSQ-RCO (valores) |
|---|---|---|
| AIME25 | no disponible | no disponible (grafica sin valores) |
| GPQA-Diamond | no disponible | no disponible (grafica sin valores) |
| LiveCodeBench v6 | no disponible | no disponible (grafica sin valores) |
| Terminal-Bench 2.1 | no disponible | no disponible (grafica sin valores) |
| DeepSWE 1.1 | no disponible | no disponible (grafica sin valores) |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del build. Con 34,53B pesos medidos por bpw, IQ2_S (2,75 bpw) ocupa aproximadamente 12 GB, Q3_K (3,50 bpw) unos 15 GB y Q4_K_S (4,50 bpw) unos 19-20 GB, sin contar el embedding de tokens (BF16, en RAM del sistema) ni la tabla n-gram (en SSD).
- GPU recomendadas: no especificadas por el autor. Por tamano, los builds Q3_K caben en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) y los IQ2_S en GPUs de 16 GB. Para mayor precision o concurrencia, A100/H100 de 40-80 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q3_K o inferiores; IQ2_S en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (soporte nativo de Qwen4, con el embedding de tokens en RAM del sistema y la tabla n-gram en SSD), y el motor Strata recomendado por el autor para cargas con alta concurrencia en los builds escalares. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda Q3_K por su equilibrio velocidad/calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (este) | 35B totales, 3B activos | 1M | Apache 2.0 | Hugging Face, 8 builds GGUF |
| Alternativas de cuantizacion GGUF del mismo base | 35B totales, 3B activos | 1M | Apache 2.0 | no disponible en la informacion proporcionada |
| Otros modelos MoE de ~35B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (no se documentan en la model card).
- Riesgo de alucinacion: no se documenta; como todo LLM, el modelo puede generar contenido incorrecto, especialmente en builds de baja precision.
- Limitaciones de idioma: los idiomas soportados no estan listados; no se puede confirmar el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Caveats para produccion: el autor recomienda Q3_K como equilibrio; los builds IQ (hasta IQ2_S) son los mas pequenos pero de menor calidad. Los builds K usan solo tipos escalares y los IQ usan tipos IQ para los expertos enrutados. La asignacion de cuantizacion es por capa, no por experto, porque GGUF no puede expresar precision por experto. El embedding de tokens se mantiene en BF16 en todos los builds y la tabla n-gram se distribuye como archivo separado que debe colocarse junto al modelo. La cuantizacion no uniforme implica que el rendimiento puede variar segun la carga de trabajo; el autor sugiere probar Q3_K_XL o Q4_K_S si se necesita mas precision.
- El repositorio ocupa 254,9 GB en total por contener ocho builds mas la tabla n-gram compartida; descargar solo el build deseado.

## Enlaces

- Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- GitHub DASLab: https://github.com/IST-DASLab
