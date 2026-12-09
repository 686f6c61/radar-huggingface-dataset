# bambocher/Qwen3.5-0.8B-oQ2.5e-mtp

## Resumen

Qwen3.5-0.8B-oQ2.5e-mtp es una cuantizacion mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que aplica la herramienta oQ (oMLX v0.7.3) para reducir el peso del modelo original mediante cuantizacion de precision mixta con formato affine y distintos tamanos de grupo. El resultado ocupa 0.500 GiB en almacenamiento y emplea una media efectiva de 4.920 bits por peso.

El modelo conserva la arquitectura Qwen3.5 con 873.438.784 parametros totales, de los cuales 0.752B corresponden al modelo de lenguaje, 0.101B a la torre de vision y 0.020B a una cabeza MTP (multi-token prediction). Esto lo convierte en un modelo multimodal de muy baja huella, disenado para ejecutarse en entornos con recursos limitados, principalmente en hardware Apple Silicon a traves de MLX.

Su relevancia actual radica en que demuestra la viabilidad de comprimir modelos multimodales pequenos por debajo de 1 GB manteniendo componentes de vision y prediccion multi-token. La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; no hay informacion sobre el modelo base original, el entrenamiento ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (no se detalla variante interna) con torre de vision y cabeza MTP |
| Parametros totales | 873.438.784 (0.873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 2, 3, 4, 5 y 8 bits con grupos de 64 y 128; BF16 en una fraccion de pesos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Bits efectivos por peso | 4.920 |
| Tamano del repo | 1.1 GB |
| Tamano del checkpoint | 0.500 GiB (0.537 GB) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base ni los datos utilizados. Lo que si detalla es el proceso de cuantizacion: se aplico oQ (oMLX v0.7.3) con precision mixta, asignando distintos niveles de bits a diferentes tensores. La mayor parte de los pesos logicos (48.189%, 0.421B) se almacena en affine 3-bit con grupo 128, seguida de un 29.112% (0.254B) en affine 3-bit con grupo 64. Un 11.815% (0.103B) permanece en BF16, presumiblemente para preservar capas sensibles. El resto se reparte entre 2-bit (4.442%), 5-bit (4.327%), 4-bit (2.103%) y una fraccion minima en 8-bit (0.011%).

La estructura del checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (0.752B de pesos logicos, 0.299 GiB), la torre de vision (0.101B, 0.187 GiB) y la cabeza MTP (0.020B, 0.014 GiB). La presencia de una cabeza MTP sugiere soporte para decodificacion especulativa o prediccion de multiples tokens, aunque la model card no aporta detalles sobre su funcionamiento ni sobre el entrenamiento del modelo original.

## Capacidades

- Generacion de texto en el modelo de lenguaje subyacente (Qwen3.5-0.8B), aunque no se detallan capacidades concretas.
- Procesamiento de vision: el checkpoint incluye una torre de vision de 0.101B de parametros, lo que implica capacidad multimodal de entrada de imagenes.
- Prediccion multi-token mediante la cabeza MTP, potencialmente orientada a acelerar la decodificacion.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documentan capacidades de audio.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 0.500 GiB, por lo que puede ejecutarse en Macs con memoria unificada modesta usando la libreria mlx.
- Prototipado multimodal en entornos con poca memoria: la torre de vision integrada permite experimentar con tareas imagen-texto sin necesidad de GPUs dedicadas.
- Evaluacion de tecnicas de cuantizacion mixta: sirve como referencia practica para comparar la calidad de oQ frente a cuantizaciones uniformes de 4 bits en modelos pequenos.
- Despliegue en dispositivos edge o contenedores con limites estrictos de almacenamiento, dado el reducido tamano del repo (1.1 GB).
- Pruebas de decodificacion especulativa: la cabeza MTP permite investigar el impacto de la prediccion multi-token en la latencia de generacion.
- Educacion y experimentacion: modelo asequible para aprender a cargar y ejecutar modelos cuantizados con MLX sin requerir infraestructura costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0.5-1 GB para los pesos, mas overhead de activaciones y cache KV (no cuantificado en la model card).
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (series M1, M2, M3, M4).
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA requeriria conversion de formato, no soportada de forma nativa por MLX.
- Opciones de despliegue: libreria mlx y oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ2.5e-mtp | 0.873B | no disponible | safetensors MLX | no disponible | Cuantizacion mixta 4.920 bits, vision y MTP |
| Qwen3.5-0.8B (base) | 0.873B (presumible) | no disponible | no disponible | no disponible | Modelo original sin cuantizar; no se aportan datos |
| Otras cuantizaciones de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion comparativa |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2 y 3 bits en la mayoria de los pesos puede degradar la calidad respecto al modelo base; no se aportan metricas de perdida.
- No se especifica la licencia, por lo que el uso comercial queda sin garantias legales hasta confirmar los terminos del modelo original Qwen3.5-0.8B.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos no descritos, hereda los sesgos de este.
- Riesgo de alucinacion inherente a modelos de lenguaje pequenos y fuertemente cuantizados.
- No se detalla la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El formato MLX limita el despliegue a ecosistema Apple; no es directamente usable en CUDA sin conversion.
- El modelo tiene solo 18 descargas y 0 likes, sin validacion comunitaria ni evaluaciones independientes.
- La model card indica una re-cuantizacion el 2026-11-01 con oMLX v0.7.3; versiones anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ2.5e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
