# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-fp16-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ (oMLX v0.8.5), que aplica cuantizacion de precision mixta para reducir el peso del modelo manteniendo partes criticas en mayor precision. El resultado ocupa 28,2 GB en disco, con un promedio efectivo de 8,298 bits por peso sobre el checkpoint completo.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con capacidades multimodales de imagen-texto a texto, segun la etiqueta de pipeline. El checkpoint cuantizado conserva la tabla de embeddings N-gram (20.480B parametros logicos, el 75,5% del total) a 4 bits con grupo 32, mientras que el modelo de lenguaje (5.357B) y la cabeza MTP (0.859B) se distribuyen en mezclas de 4, 8, 16 y 32 bits. La cabeza MTP (multi-token prediction) sugiere soporte para decodificacion especulativa.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE multimodal de ~27B parametros logicos en hardware Apple Silicon con un consumo de almacenamiento contenido, aunque a costa de una cuantizacion agresiva en la tabla de embeddings y de requerir Trust Remote Code por el tokenizador y el chat template incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabeza MTP |
| Parametros totales | 27.142.453.907 (27,142B logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, U32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con capacidades multimodales (pipeline image-text-to-text). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La presencia de una cabeza MTP (multi-token prediction) de 0.859B parametros es una innovacion destacable: permite predecir varios tokens por paso y habilita tecnicas de decodificacion especulativa para acelerar la inferencia.

La cuantizacion aplicada por oQ (oMLX v0.8.5) es de precision mixta. La tabla de embeddings N-gram concentra 20.480B parametros logicos almacenados a 4 bits con grupo 32 (5,00 bits/peso efectivos, 11,921 GiB), lo que reduce drasticamente su huella. El modelo de lenguaje (5.357B) ocupa 13.082 GB, la vision (0.447B) 1.786 GB y la cabeza MTP 0.485 GB. El promedio efectivo es de 18,437 bits/peso excluyendo la tabla N-gram, y de 8,298 bits/peso para el checkpoint completo. El repositorio incluye tokenizador y chat template en Python, por lo que exige activar Trust Remote Code al cargar.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de ~27B parametros logicos.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con salida de texto.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction), orientada a reducir latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX esta pensado para ejecutarse en Macs con chip Apple (M-series) mediante el ecosistema MLX, aprovechando la cuantizacion mixta para ajustar el consumo de memoria unificada a ~28 GB.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir una imagen y generar descripciones, resumenes o respuestas sobre su contenido en un flujo local.
- Prototipado de asistentes multimodales: util para validar pipelines de vision-lenguaje antes de desplegar el modelo base completo en infraestructura mayor.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en entornos MLX.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de mantener embeddings N-gram a 4 bits frente a capas en 8/16/32 bits.
- Desarrollo offline y privacidad: al ejecutarse en local, permite procesar texto e imagenes sensibles sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~28,2 GB de almacenamiento; en ejecucion se requiere memoria unificada suficiente para cargar el checkpoint completo, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada (36 GB o 48 GB para margen).
- GPU recomendadas: hardware Apple Silicon (M-series) con soporte MLX; no esta pensado para GPUs NVIDIA en este formato.
- Cabe en consumer GPU: no directamente, al ser un checkpoint MLX; para GPUs NVIDIA habria que recurrir al modelo base o a otras cuantizaciones.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), con Trust Remote Code activado por el tokenizador y chat template en Python. vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-fp16-mtp | 27,142B logicos (MoE) | no disponible | MLX safetensors | apache-2.0 | Hugging Face (133 descargas) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | apache-2.0 | no disponible |

La informacion disponible no permite comparar rendimiento con alternativas de la misma categoria; los datos de benchmarks y contexto del modelo base no se han proporcionado.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el chat template se ejecutan como codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se confia en el autor.
- Cuantizacion agresiva: la tabla de embeddings N-gram esta a 4 bits (grupo 32), lo que puede degradar la calidad en tareas que dependan de representaciones finas; el promedio efectivo de 8,298 bits/peso implica perdida respecto al modelo base en FP16/BF16.
- Formato exclusivo MLX: no es directamente utilizable en GPUs NVIDIA ni en stacks como vLLM o llama.cpp sin conversion.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue ni calidad por idioma.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen en este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la herramienta oQ.
- Sin benchmarks publicados: no hay evidencia empirica del impacto de la cuantizacion en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
