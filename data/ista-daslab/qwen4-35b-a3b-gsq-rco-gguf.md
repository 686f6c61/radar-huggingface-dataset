# ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, publicado por ISTA-DASLab (Deep Algorithms and Systems Lab, Instituto de Ciencia y Tecnologia de Austria). El modelo base es un MoE disperso de 35.000 millones de parametros con 3.000 millones activos por token, 40 capas, 256 expertos enrutados por capa (8 activos) y una ventana de contexto de 1 millon de tokens. Ademas incorpora un embedding n-gram de 20.000 millones de parametros y una arquitectura hibrida de atencion: 30 capas de Gated DeltaNet (atencion lineal) y 10 de Qwen Sparse Attention.

La relevancia de este repositorio radica en el metodo de cuantizacion: en lugar de aplicar un unico tipo de cuantizacion a todos los tensores, GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) asignan un tipo de cuantizacion distinto a cada tensor mediante una busqueda basada en gradientes guiada por la sensibilidad por tensor y sujeta a un presupuesto total de tamano. Se ofrecen ocho builds en dos familias (IQ y K), desde 2,75 hasta 4,50 bits por peso, con el embedding de tokens mantenido en BF16 y la tabla n-gram almacenada como archivo separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atencion hibrida: 30 capas Gated DeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention, patron 3:1; 40 capas; 256 expertos enrutados por capa (8 activos) + 1 experto compartido |
| Parametros totales | 35B (34,5B medidos para el calculo de bit-width; 20,48B segun metadatos del Hub; incluye embedding n-gram de 20B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); tipos escalares Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0; embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por build: modelo + tabla n-gram compartida) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas que alterna dos mecanismos de atencion en un patron repetitivo de tres capas de Gated DeltaNet (atencion lineal) seguidas de una capa de Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. La ventana de contexto alcanza 1 millon de tokens. Los expertos enrutados concentran 32,2B de los 34,5B de pesos sobre los que se mide el bit-width, por lo que dominan el presupuesto de tamano.

La cuantizacion se realizo con dos metodos desarrollados en DASLab. GSQ (Gumbel-Softmax Quantization) es una cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando la mayor parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizacion basada en gradientes directamente sobre la funcion de perdida. La asignacion se realiza por capa (no por experto, ya que GGUF no lo permite), de forma separada para las proyecciones gate/up y para la proyeccion down. El embedding de tokens se mantiene en BF16 en todas las builds, y llama.cpp lo mantiene en memoria del sistema; la tabla n-gram se lee desde SSD, por lo que ninguno de los dos ocupa VRAM.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades del modelo original; la model card de esta cuantizacion no las detalla).
- Procesamiento multimodal de imagen y texto, segun el pipeline declarado `image-text-to-text`.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones extensas.
- Razonamiento multi-paso y tareas de codigo y matematicas, evaluadas en los benchmarks publicados (AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1, DeepSWE 1.1).
- Capacidad de ejecucion con llama.cpp mediante el soporte Qwen4, con embedding de tokens en RAM del sistema y tabla n-gram en SSD.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Despliegue en hardware con VRAM limitada: las builds IQ2_S (2,75 bpw) e IQ3_XXS (3,25 bpw) permiten ejecutar un MoE de 35B con solo 3B activos por token en GPUs de consumo, manteniendo el embedding de tokens en RAM del sistema y la tabla n-gram en SSD.
- Inferencia de alto rendimiento en servidores: la build recomendada Q3_K (3,50 bpw) ofrece el mejor equilibrio entre velocidad y calidad segun el autor, adecuada para servir el modelo con llama.cpp en produccion.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar contratos, informes o bases de codigo completas en una sola pasada sin chunking agresivo.
- Workloads con alta concurrencia: las builds escalares (Q3_K_XXS, Q3_K, Q3_K_XL, Q4_K_S) combinadas con el motor Strata estan recomendadas por el autor para escenarios de alta concurrencia.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio permite comparar directamente builds IQ frente a builds K sobre las mismas tareas (AIME25, GPQA-Diamond, LiveCodeBench v6, DeepSWE 1.1) para elegir el compromiso tamano/calidad adecuado.
- Investigacion en cuantizacion no uniforme: los papers y codigo de GSQ y RCO permiten reproducir y extender la asignacion de precision por tensor bajo presupuesto de tamano.
- Aplicaciones multimodal imagen-texto: el pipeline `image-text-to-text` habilita tareas de descripcion de imagenes y razonamiento visual, sujeto a las capacidades del modelo base.

## Benchmarks y rendimiento

El autor publica graficas comparativas (no tablas numericas en el texto disponible) entre el modelo base y las cuantizaciones GSQ-RCO:

| Tarea | Builds IQ evaluadas | Builds escalares evaluadas |
|---|---|---|
| AIME25 | Si | Si |
| GPQA-Diamond | Si | Si |
| LiveCodeBench v6 | Si | Si |
| Terminal-Bench 2.1 | Si | No |
| DeepSWE 1.1 | Si | Si |

Los valores numericos concretos no estan disponibles en la informacion proporcionada; solo se indica que las builds Q3_K, Q3_K_XL y Q4_K_S no muestran diferencias significativas entre si en los benchmarks del autor.

## Requisitos de hardware

- VRAM estimada: depende de la build; el bit-width se mide sobre 34,5B de pesos, por lo que IQ2_S (2,75 bpw) ronda ~12 GB de pesos, Q3_K (3,50 bpw) ~15 GB y Q4_K_S (4,50 bpw) ~19-20 GB, sin contar el embedding de tokens (BF16, en RAM del sistema) ni la tabla n-gram (en SSD).
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: las builds de menor bit-width (IQ2_S, IQ3_XXS, Q3_K_XXS) estan disenadas para caber en GPUs de consumo, aunque el autor no especifica modelos concretos.
- Opciones de despliegue: llama.cpp (soporte Qwen4 nativo, con layout de dos archivos), motor Strata para alta concurrencia con builds escalares. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Apache 2.0 | Pesos completos sin cuantizar; referencia de calidad |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (este) | 35B (3B activos) | 1M | Apache 2.0 | Cuantizacion no uniforme GSQ-RCO, 8 builds de 2,75 a 4,50 bpw |
| Otros modelos comparables | no disponible | no disponible | no disponible | No se proporcionan alternativas en la informacion |

## Limitaciones y advertencias

- Las cuantizaciones de 2-3 bits introducen perdida de calidad respecto al modelo base; el autor recomienda Q3_K como equilibrio y advierte que Q3_K_XL y Q4_K_S no aportan mejoras significativas en sus benchmarks.
- La asignacion de cuantizacion es por capa y no por experto, limitacion impuesta por el formato GGUF.
- El repositorio ocupa 254,9 GB en total por incluir las ocho builds y las dos variantes de la tabla n-gram; es necesario descargar solo la build deseada y el archivo n-gram correspondiente.
- La tabla n-gram debe colocarse junto al modelo con el nombre exacto `Qwen4-35B-A3B-GSQ-RCO-<ID>-00002-of-00002.gguf`; un error de nomenclatura impide la carga.
- Los idiomas soportados no estan declarados; no se puede garantizar cobertura multilingue.
- No hay datos publicados de sesgos, tasas de alucinacion ni latencia en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las capacidades y restricciones del modelo base Qwen4-35B-A3B deben consultarse en su model card original.
- El modelo base y los papers asociados tienen fechas de 2026; verificar la vigencia de los enlaces y del soporte en llama.cpp antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
