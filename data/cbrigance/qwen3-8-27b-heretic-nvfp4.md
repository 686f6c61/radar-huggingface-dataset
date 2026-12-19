# cbrigance/Qwen3.8-27B-heretic-NVFP4

## Resumen

`cbrigance/Qwen3.8-27B-heretic-NVFP4` es una cuantizacion NVFP4 (formato de 4 bits con escala de bloque, W4A4) del modelo multimodal `cbrigance/Qwen3.8-27b-heretic`, una variante "abliterated" (eliminacion de direcciones de rechazo) de la familia Qwen3.8 de 27.000 millones de parametros. Lo publica el usuario cbrigance, no el equipo de Qwen, y se distribuye como un derivado de terceros con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face.

El modelo resuelve tareas de imagen-texto a texto (pipeline `image-text-to-text`) y conversacion, con soporte declarado de cuantizacion NVFP4 generada mediante NVIDIA ModelOpt, lo que reduce el peso del repositorio a 36,7 GB frente a los aproximadamente 54 GB que ocuparia en BF16. Su relevancia practica es acotada: se trata de una cuantizacion experimental de un modelo derivado, con cero descargas y cero likes en el momento de la consulta, y sin resultados de evaluacion publicados.

La informacion disponible es escasa: la model card no detalla arquitectura interna, datos de entrenamiento ni benchmarks, y la ficha se limita a los metadatos del repositorio y a las convenciones conocidas de la familia Qwen3.8 y del formato NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5`; familia Qwen3.8, transformer multimodal con vision) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, 4 bits en pesos y activaciones), generada con NVIDIA ModelOpt; etiqueta `8-bit` en el repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. Las etiquetas del repositorio apuntan a `qwen3_5` como tipo de modelo y a `image-text-to-text` como pipeline, lo que indica un transformer multimodal con codificador de vision y decodificador de lenguaje, coherente con la familia Qwen3.8 de 27B. El modelo base es `cbrigance/Qwen3.8-27b-heretic`, del que este repositorio es una cuantizacion (`base_model:quantized`).

No se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La unica innovacion tecnica verificable es la cuantizacion NVFP4 W4A4 mediante ModelOpt, un formato de 4 bits con escalas de bloque pensado para acelerar la inferencia en GPU Blackwell (B200, GB200) y, en menor medida, en arquitecturas Ada y Hopper con kernels compatibles. El sufijo "heretic" indica que el modelo base ha sido sometido a un proceso de abliteration, es decir, la supresion de direcciones de activacion asociadas al rechazo de peticiones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible, aunque es esperable en la familia Qwen3.8.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `en`.
- Modo "thinking": no disponible en la informacion proporcionada.
- Comportamiento sin rechazo (abliterated): el modelo base elimina mecanismos de negativa, lo que afecta a su perfil de seguridad.

## Casos de uso

- Analisis de imagenes en entornos de investigacion: el pipeline `image-text-to-text` permite describir, etiquetar o extraer informacion de imagenes en cuadernos de investigacion sobre seguridad de modelos, donde interesa evaluar el efecto de la abliteration.
- Evaluacion de cuantizacion NVFP4: util como referencia para medir la perdida de calidad de W4A4 frente a BF16 en tareas multimodales, comparando salidas del modelo cuantizado con las del base `Qwen3.8-27b-heretic`.
- Pruebas de despliegue en GPU Blackwell: el formato NVFP4 esta disenado para los tensor cores de cuarta generacion de NVIDIA, por lo que sirve para validar pipelines de inferencia con ModelOpt y TensorRT-LLM en B200 o GB200.
- Investigacion sobre alineacion y seguridad: al tratarse de un modelo abliterated, es adecuado para estudiar como la supresion de direcciones de rechazo afecta a la tasa de respuestas dañinas y a la utilidad general.
- Generacion de codigo asistida por imagen (capturas de interfaz, diagramas): el modelo puede recibir una imagen y producir texto o codigo, aunque la ausencia de benchmarks impide garantizar calidad en produccion.
- Prototipado conversacional en ingles: para demos internas de chat multimodal con requisitos de peso reducidos, siempre que se acepte la licencia y las condiciones de acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,7 GB en disco en NVFP4; se necesita al menos esa cifra de VRAM mas overhead de activaciones y cache KV, por lo que un despliegue realista parte de unos 40-48 GB.
- GPU recomendadas: NVIDIA B200 o GB200 para aprovechar los kernels NVFP4 nativos; H100 (80 GB) y A100 (80 GB) pueden ejecutar el modelo con soporte parcial o emulado de NVFP4.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en NVFP4 sin descarga a CPU; requeriria cuantizaciones adicionales como GGUF Q4 o Q3, no publicadas en este repositorio.
- Opciones de despliegue: `transformers` con ModelOpt; TensorRT-LLM y vLLM con soporte NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbrigance/Qwen3.8-27B-heretic-NVFP4 | 27B | No disponible | NVFP4 (safetensors) | Apache 2.0 | Gated, 0 descargas |
| cbrigance/Qwen3.8-27b-heretic | 27B | No disponible | No disponible | Apache 2.0 (heredada) | Modelo base |
| Qwen3.8-27B (familia oficial) | 27B | No disponible | BF16 safetensors | Apache 2.0 | Publico en Hugging Face |

La comparativa se limita a los derivados directos porque no hay datos de rendimiento publicados para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de direcciones de rechazo elimina barreras de seguridad, por lo que puede generar contenido dañino o inapropiado. La etiqueta `not-for-all-audiences` lo refleja explicitamente.
- Riesgo de alucinacion: no cuantificado; la cuantizacion NVFP4 W4A4 puede degradar la precision respecto a BF16, especialmente en tareas de razonamiento y matematicas.
- Idioma: solo ingles segun la etiqueta `en`; el rendimiento en castellano no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar si esas condiciones añaden restricciones adicionales.
- Soporte de hardware limitado: NVFP4 requiere GPU Blackwell para rendimiento nativo; en otras arquitecturas el soporte es parcial o emulado.
- Sin benchmarks ni model card detallada: no hay evidencia publicada de calidad, contexto maximo ni comportamiento en produccion.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de mantenimiento o soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/Qwen3.8-27B-heretic-NVFP4
- Modelo base: https://huggingface.co/cbrigance/Qwen3.8-27b-heretic
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Documentacion de NVIDIA ModelOpt: https://github.com/NVIDIA/Model-Optimizer
