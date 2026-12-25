# jesdga/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es una cuantización y repaquetado del modelo tencent/Hy4.1-flash, un modelo MoE de Tencent, preparada por el usuario jesdga para el motor de inferencia local Basalt. El artefacto es un único archivo `Hy4.1-flash-NVFP4.basalt` de 158,8 GB (147,9 GiB) que empaqueta pesos cuantizados, las tablas Engram, el codificador de visión, el tokenizador y el drafter especulativo DFly2.1, todo construido a partir del checkpoint BF16 original.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en GPUs Blackwell de consumo (sm_120) de 32 GB, como la RTX 5090, manteniendo en RAM del sistema los expertos que no caben en la tarjeta. La cuantización mixta combina NVFP4 para los expertos enrutados, E4M3 para las tablas Engram y Q8_0 para las proyecciones densas, con una ventana de contexto de hasta 1.048.576 tokens.

No es una versión oficial de Tencent y hereda la licencia Tencent Hy License 1.0, lo que impone restricciones que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 41 capas MoE de 512 expertos, 4 capas Engram, proyecciones latentes MoE, shared expert y dense MLP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (los benchmarks se miden a 131.072) |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos enrutados), E4M3 (Engram), Q8_0 (proyecciones densas), BF16 (output head y vision encoder), F32 (router, norms, hyper-connections, biases); drafter DFly2.1 en BF16 redondeado a Q4_0 y Q8_0 al cargar |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (licencia de terceros heredada del modelo base) |
| Formato de pesos | Basalt (`Hy4.1-flash-NVFP4.basalt`), monolítico, 158,8 GB (147,9 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Tencent con 41 capas MoE de 512 expertos cada una, más 4 capas Engram. La ficha no detalla el número de tokens de entrenamiento ni la composición del dataset, y no se indica si se aplicó RLHF o DPO.

La innovación del artefacto Basalt no es el entrenamiento sino la cuantización y empaquetado: cada componente se redondea una sola vez desde los pesos BF16 de Tencent, sin calibración con datos. Los expertos enrutados pasan a NVFP4 con códigos E2M1 y una escala UE4M3 por cada 16 valores elegida por mínimo error cuadrático, más una escala FP32 por proyección. Las tablas Engram van a E4M3 y las proyecciones densas a Q8_0. El drafter DFly2.1 se incluye en BF16 y se redondea a Q4_0 y Q8_0 al cargar. La decodificación especulativa está activada por defecto y el modelo principal verifica cada borrador, por lo que la salida es la del modelo principal.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`high` por defecto o `none`).
- Procesamiento de imágenes mediante `--vision dynamic`, con codificador de visión incluido en el archivo.
- Tool calling y salida JSON compatibles con la funcionalidad del modelo original.
- API compatible con OpenAI y Anthropic a través del motor Basalt.
- Decodificación especulativa automática con el drafter DFly2.1 (desactivable con `--spec 0`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto muy largo, hasta 1.048.576 tokens.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historial extenso sin truncar.
- Análisis de documentos extensos: procesar contratos, informes o repositorios completos en una sola pasada gracias a la ventana de contexto, con salida JSON estructurada.
- Despliegue local en estación de trabajo con GPU Blackwell: ejecutar el modelo en una única RTX 5090 de 32 GB con 128 GB de RAM, útil para entornos con requisitos de privacidad y sin acceso a la nube.
- Generación de código asistida: integración en herramientas de desarrollo locales mediante la API compatible con OpenAI, con tool calling para invocar funciones.
- Procesamiento de imágenes en flujo local: clasificación o descripción de imágenes mediante el codificador de visión incluido, sin llamadas a servicios externos.
- Razonamiento en dos modos: aplicar esfuerzo `high` para tareas de análisis complejas y `none` para respuestas rápidas en producción.
- Evaluación e investigación: comparar la calidad de cuantización NVFP4 frente a BF16 usando los datos de KLD disponibles en el repositorio.

## Benchmarks y rendimiento

Calidad frente a los pesos BF16 de Tencent, 25.500 predicciones sobre WikiText-2, `--kv fp16`, en una RTX 5090:

| Fichero | Top-1 | KLD media | KLD mediana |
|---|---:|---:|---:|
| NVFP4 | 85,98 % | 0,231 | 0,029 |

Velocidad con `basalt-bench`, `--kv fp16`, una petición a la vez, RTX 5090 a 400 W y con RTX 5060 Ti 16 GB como peer, 121 GiB de RAM, todos los expertos en RAM o en tarjeta (tok/s, media de dos ejecuciones):

| Tarjetas | Drafter | Conversación | Estructurado | Prosa |
|---|---|---:|---:|---:|
| 5090 | DFly2.1 | 54 | 95 | 63 |
| 5090 + 5060 Ti | DFly2.1 | 88 | 169 | 88 |

Lectura de prompt en la 5090: 3.679 tok/s a 16K tokens y 4.691 tok/s a 120K tokens.

## Requisitos de hardware

- Una tarjeta Blackwell de 32 GB (clase RTX 5090) más RAM del sistema: los expertos ocupan 78 GiB y, con una sola tarjeta, todos residen en RAM con copias de los más usados en la GPU. Se recomienda planificar 128 GB de RAM.
- Una segunda tarjeta aloja parte de los expertos, reduce el uso de RAM y aumenta la velocidad de decodificación (de 54 a 88 tok/s en conversación, de 95 a 169 en estructurado).
- Arquitectura target: NVIDIA Blackwell sm_120.
- Despliegue: motor Basalt (licencia MIT), servidor con API compatible con OpenAI y Anthropic; se requiere una build de `main` de 25 de diciembre de 2026 o posterior (Basalt 0.11.0 no lo soporta).
- No cabe en GPUs consumer de arquitecturas anteriores ni en tarjetas sin sm_120; el modelo está empaquetado específicamente para el motor Basalt y no se ofrece en GGUF ni safetensors.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para construir una comparativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- No es una versión oficial de Tencent; es una cuantización y repaquetado de terceros.
- La licencia Tencent Hy License 1.0 limita el uso comercial según sus términos; es obligatorio revisar el archivo `LICENSE` antes de desplegar.
- La cuantización NVFP4 introduce degradación medible (Top-1 85,98 % y KLD media 0,231 frente a BF16); para mayor precisión, el autor indica que pueden construirse formatos más cercanos al original desde el checkpoint de Tencent.
- No hay calibración en datos durante el empaquetado, por lo que la pérdida de precisión puede variar según el dominio.
- Es dependiente del motor Basalt y de una versión concreta; no es portable a vLLM, llama.cpp ni Ollama.
- Requiere hardware Blackwell; no funciona en GPUs Ampere o Ada.
- El archivo pesa 158,8 GB y necesita espacio en disco y RAM abundante (128 GB recomendados).
- Sesgos, idiomas y comportamiento de alucinación no están documentados en la ficha; deben evaluarse con pruebas propias.
- Repositorio recién publicado (0 descargas, 0 likes): no hay validación comunitaria ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Hy4.1-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (revisión `e08355106a4203e212bc512c809912a28d2509ff`)
- Web del motor: https://basaltllm.com
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Guía de Hy4.1-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy41-flash.md
- Guía de conversión desde BF16: https://github.com/jesdga95/basalt/blob/main/docs/models/hy41-flash.md#convert-from-bf16
- Documentación de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy41-flash.md
- Referencia BF16 de KLD: https://huggingface.co/datasets/jabbatheduck/basalt-kld
