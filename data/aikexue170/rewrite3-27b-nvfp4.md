# aikexue170/rewrite3-27b-nvfp4

## Resumen

rewrite3-27B NVFP4 es una versión cuantizada en formato NVFP4 (W4A4) de rewrite3-27B, un modelo de lenguaje de 27.000 millones de parámetros especializado en la reescritura de novelas web en chino. Está desarrollado por el usuario aikexue170 a partir del modelo base Qwen/Qwen3.8-27B y optimizado para una tarea muy concreta: reescribir textos degradados generados por IA (AIGC) para convertirlos en prosa coherente, con estilo de autor personal y sin copiar literalmente el original.

El modelo incorpora una cadena de pensamiento especializada para mejorar la generalización y se apoya en un discriminador externo (el sistema JEV, con un puntuador de 0,8B) que mide la probabilidad de que una frase tenga "sabor a IA" y puntúa las reescrituras por calidad. Además, el autor ha ajustado las capas de predicción multi-token (MTP) para aplicar decodificación especulativa y aumentar el rendimiento de tokens por segundo.

Es relevante porque muestra una tendencia creciente en el ecosistema open source: modelos altamente especializados y destilados para nichos concretos (aquí, novelas web chinas), empaquetados con cuantizaciones de última generación como NVFP4, que aprovechan los núcleos Tensor FP4 de las GPU Blackwell para reducir el peso a 19,7 GB manteniendo una calidad próxima a FP8 y GGUF IQ4_XS. Su licencia Apache 2.0 facilita su reutilización comercial, y el proyecto incluye un backend complementario listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 text (con capas GDN), con cabezas MTP para decodificación especulativa |
| Parametros totales | 27.000 millones (según nombre del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; la configuración de despliegue sugiere 16.384 tokens (`--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 (W4A4) para pesos y activaciones; KV cache en fp8 recomendado en despliegue |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La ficha original indica que el modelo está basado en Qwen/Qwen3.8-27B, una arquitectura transformer densa de la familia Qwen3.5 con módulos GDN (Gated Delta Network, una familia de recurrentes lineales híbridos). La cuantización NVFP4 (W4A4) se implementa mediante compressed-tensors, reduciendo los pesos a 19,7 GB (18,3 GiB). La versión catalogada como "v3" corrige un bug de empaquetado de escalas globales fusionadas en las capas GDN que afectaba a versiones anteriores de la cuantización.

El entrenamiento de rewrite3 está orientado específicamente a la reescritura de novelas web chinas. El autor describe dos refuerzos clave: una cadena de pensamiento específica de reescritura que mejora la generalización y un discriminador externo (JEVnovel) que puntúa frase a frase la probabilidad de "sabor a IA" y permite guiar la generación. Además, las cabezas MTP se han ajustado para soportar decodificación especulativa mediante el método `qwen3_5_mtp` en vLLM (con 3 tokens especulativos) o mediante `--spec-type draft-mtp` en llama.cpp. No se detallan en la información disponible los volúmenes de tokens de entrenamiento ni las técnicas concretas de alineamiento (RLHF/DPO).

## Capacidades

- Reescritura de textos en chino, en particular novelas web, para eliminar marcas de AIGC y acercar el texto a un estilo humano.
- Cadena de pensamiento especializada para mejorar la generalización entre distintos estilos y tipos de texto.
- Puntuación de calidad basada en el sistema JEVnovel (discriminador externo de "sabor a IA").
- Decodificación especulativa mediante cabezas MTP cuanto el motor la soporta (vLLM con `qwen3_5_mtp`, llama.cpp con `draft-mtp`).
- Generación de texto conversacional con pipeline de `text-generation`.
- Capacidad de control fino de la reescritura dentro de la ventana de contexto de la familia Qwen3.5.
- Idiomas soportados: solo chino.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- **Limpieza de novelas web generadas por IA**: el modelo puede recibir capítulos completos y reescribirlos eliminando fórmulas repetitivas y marcas típicas de AIGC, usando el backend `bei-leng/rewrite` con localización automática de párrafos y puntuación JEV.
- **Integración con SillyTavern**: el backend complementario permite conectar rewrite3-27B como backend de reescritura en chats de rol y narrativa, sustituyendo respuestas con fraseo poco natural.
- **Limpieza de catálogos editoriales**: editoriales o plataformas de ficción pueden aplicar el modelo para normalizar manuscritos que han pasado por generadores automáticos antes de revisión humana.
- **API de reescritura bajo demanda**: el proyecto expone un servidor HTTP para ofrecer reescritura de párrafos como servicio, gestionando el control de longitud con las instrucciones de prompt.
- **Evaluación de la calidad de reescritura en investigación**: el discriminador JEVnovel + la métrica de "脱稿度" (grado de reescritura) y "照抄度" (copia literal) permiten cuantificar sistemas de generación de texto en chino.
- **Generación de capítulos de continuaciones o variantes**: utilizable para producir variantes de un capítulo con estilo personalizado, con control del límite de copia literal (por defecto, el proyecto exige no superar 15 caracteres contiguos copiados).
- **Filtrado de contenido AIGC en plataformas**: combinado con el puntuador JEV, permite puntuar capítulos y decidir si requieren reescritura antes de publicarse.

## Benchmarks y rendimiento

El autor publica una comparativa interna entre formatos de cuantización del mismo modelo, evaluando con puntuación JEV (media, más bajo mejor), grado de reescritura, copia literal máxima y total, longitud de texto y tiempo medio por petición (6 muestras, misma máquina, KV cache bf16):

| Formato | JEV medio ↓ | Desapego a la obra ↑ | Copia máxima (car.) ↓ | Copia total ↓ | Longitud texto | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 41 s |
| NVFP4 (W4A4) v2 | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 43 s |

Notas del propio autor: la fila NVFP4 corresponde a la versión v2 anterior a la corrección del bug de empaquetado; v3 corrige el problema sin cambiar tamaño ni formato. Otros formatos (BF16, GGUF 3/4 bits) no están medidos en esta tabla.

## Requisitos de hardware

- **VRAM estimada**: ~19,7 GB (18,3 GiB) de pesos; con KV cache fp8 y ventana de 16k aprox. 2-4 GB adicionales, por lo que cabe en una GPU de 24 GB con holgura.
- **GPU recomendadas**: Blackwell (sm_120) imprescindible para el kernel FP4 nativo (B200, RTX 50xx). Con A100/H100 conviene usar las variantes FP8 (35,9 GB) o BF16 (54,7 GB).
- **Consumer GPU**: sí entra en GPUs de 24 GB o superiores en Blackwell (RTX 5090, RTX 5080), y en RTX 40xx con 24 GB solo si el motor admite emulación FP4 en hardware no Blackwell.
- **Opciones de despliegue**: vLLM ≥ 0.28 (con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'` y `--kv-cache-dtype fp8`); llama.cpp con la versión GGUF (IQ4_XS, 14,4 GB) y `--spec-type draft-mtp`.
- **Latencia y throughput**: los datos del autor muestran ~41-43 s por petición en NVFP4 e IQ4_XS frente a ~71 s en FP8 sobre 6 muestras, lo cual equivale aproximadamente a 1,6-1,7× de mejora de velocidad respecto a FP8.

## Comparativa con modelos similares

| Modelo | Params | Formato | Contexto | JEV/calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rewrite3-27b-nvfp4 (este) | 27B | NVFP4 | no disponible (16k sugerido) | 0,1016 (v2) | Apache 2.0 | Hugging Face |
| rewrite3-27b-fp8 | 27B | FP8 | no disponible | 0,0966 | Apache 2.0 | Hugging Face + ModelScope |
| rewrite3-27b-iq4xs | 27B | GGUF IQ4_XS | no disponible | 0,0982 | Apache 2.0 | Hugging Face + ModelScope |
| Qwen/Qwen3.8-27B (base) | 27B | BF16 | no disponible | base sin reescritura especializada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- **Especialización extrema**: el modelo solo es óptimo para reescritura de novelas web en chino; usarlo para código, matemáticas, inglés o tareas generales no está validado y probablemente rinda por debajo del modelo base.
- **Dependencia de kernel Blackwell**: NVFP4 requiere hardware Blackwell para rendimiento nativo; en GPUs no Blackwell la ejecución puede fallar o degradarse en precisión.
- **Sesgos**: el entrenamiento es específico sobre novelas chinas y un discriminador JEV concreto, por lo que puede penalizar estilos literarios legítimos etiquetándolos como "AIGC".
- **Alucinaciones**: la generación libre puede inventar contenido no presente en el texto original; el propio autor reporta casos de "alargar" el texto ("加料").
- **Control de copia literal**: el proyecto impone como restricción no copiar más de 15 caracteres contiguos; no obstante, no es un límite algorítmicamente garantizado y debe verificarse.
- **Notas del autor**: esta ficha es una reducción/versión "regional" (aikexue170 es el uploader, mientras que la documentación original referencia al usuario beileng y a ModelScope alkaid55555 como fuentes). Conviene verificar el repositorio original antes de desplegar en producción.
- **Cuadro de benchmarks incompleto**: las cifras NVFP4 en la tabla son de la versión v2 (previa a la corrección del bug GDN); v3 no tiene resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Modelo original del autor (referencia): https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Backend de reescritura complementario: https://github.com/bei-leng/rewrite
- Variantes en ModelScope (mencionadas en la ficha original): https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- Variante FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
- Variante IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
