# changliu8541/Qwen4-35B-A3B-4bit-customized

## Resumen

Qwen4-35B-A3B-4bit-customized es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario changliu8541. No se trata de un modelo entrenado desde cero, sino de una adaptación del modelo base de Qwen (arquitectura MoE, según el tag `qwen4_moe`) optimizada para ejecutarse en Apple Silicon mediante la librería MLX. El paquete incluye los pesos cuantizados del modelo objetivo, el tokenizador, la plantilla de chat, la cabeza MTP, los pesos de visión y un draft BF16 DFlash2 para decodificación especulativa.

La relevancia de esta ficha radica en que demuestra un flujo de trabajo completo de cuantización y despliegue local en hardware de consumo Apple: el autor reporta 185,7 tokens/s de generación mediana en pruebas de código Python de 32K sobre un M4 Max de 64 GB con 40 núcleos GPU. El repositorio ocupa 32,5 GB, de los cuales 31,73 GB corresponden a los pesos del objetivo y 0,79 GB al draft.

Es importante subrayar que esta es una publicación de la comunidad con 0 descargas y 0 likes en el momento de la consulta, y que el autor no ha publicado evaluaciones de precisión más allá de generación de texto y pequeñas muestras de predicción del siguiente token. La licencia es Apache 2.0 tanto para el objetivo como para el draft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); detalles de capas no disponibles |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (las pruebas locales usaron 32K) |
| Tipos de cuantizacion | 4-bit affine con grupos de 128 (expertos enrutados y compartidos), grupos de 32 (capas densas y mezcladores hyper-connection), grupos de 64 (otras matrices); draft en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (objetivo y draft); MLX-LM dependencia con licencia MIT |
| Formato de pesos | safetensors (MLX), 7 shards del objetivo + draft DFlash2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), con 35B parámetros totales y 3B activos según la nomenclatura del nombre. Esta conversión no entrena el modelo: aplica cuantización affine de 4 bits con distintos tamaños de grupo según el tipo de matriz. Las proyecciones de expertos enrutados y compartidos usan grupos de 128; las capas densas y los mezcladores hyper-connection usan grupos de 32; el resto de matrices cuantizadas usan grupos de 64. Las proyecciones sensibles de enrutamiento, gate e indexer, así como la torre de visión, conservan las exclusiones de precisión de la conversión original.

La innovación principal del paquete es la inclusión de un draft BF16 DFlash2 (procedente del repositorio RadixArk) para decodificación especulativa en Apple Silicon, junto con una cabeza MTP retenida para generación muestreada. El autor incluye además un runner MLX independiente con kernels Metal personalizados opcionales y pruebas. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de código, con soporte de modo thinking (etiquetas think) desactivable mediante `--no-thinking` en el runner.
- Decodificación especulativa mediante draft DFlash2 en BF16, con verificación adaptativa y tamaño de bloque automático.
- Procesamiento de visión: el repositorio incluye pesos de la torre de visión, aunque su rendimiento no ha sido evaluado por el autor.
- Cabeza MTP (multi-token prediction) para generación muestreada cuando se omite el draft.
- Ejecución local en Apple Silicon mediante MLX y la aplicación oMLX.
- Soporte de contexto largo en pruebas (32K tokens de código Python).
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Generación de código Python en local sobre Mac: el modelo alcanza 185,7 tokens/s medianos en pruebas de 32K con decodificación especulativa, lo que lo hace adecuado para autocompletado y generación de funciones en un M4 Max sin conexión a la nube.
- Asistente de programación offline: gracias al runner MLX independiente y a los requisitos fijados, se puede desplegar en un portátil o sobremesa Apple Silicon para tareas de refactorización y explicación de código sin enviar datos a terceros.
- Prototipado de pipelines de generación con contexto largo: la ventana de 32K usada en las pruebas permite procesar archivos o repositorios de tamaño medio en una sola pasada.
- Evaluación de cuantización e inferencia especulativa: el repositorio incluye scripts de validación, benchmarks y reconstrucción, útil para investigadores que quieran reproducir o comparar esquemas de cuantización (grupos de 32/64/128 frente a grupos uniformes de 64).
- Experimentación con visión en local: los pesos de la torre de visión están incluidos, aunque el autor advierte que no ha evaluado su rendimiento, por lo que sirve para pruebas exploratorias más que para producción.
- Despliegue en oMLX para uso interactivo: la configuración probada (DFlash activado, draft en `dflash/`, verificación adaptativa) permite cargar el modelo en la app oMLX 0.8.6rc2 para chat y generación de texto con aceleración especulativa.
- Docencia y demostraciones de MoE cuantizado: el paquete completo con tokenizador, plantilla de chat y runner facilita explicar el funcionamiento de un MoE de 35B con 3B activos en hardware de consumo.

## Benchmarks y rendimiento

El autor reporta mediciones locales en oMLX sobre un M4 Max de 64 GB con 40 núcleos GPU, con contexto de código Python de 32K, 1 petición y 128 tokens de salida:

| Prueba (32K Python) | Generación en tres ensayos (tokens/s) | Mediana generación | Mediana procesamiento de prompt | Mediana tiempo total |
|---|---:|---:|---:|---:|
| Este modelo (customizado) | 188,3 / 166,2 / 185,7 | 185,7 | 1.211,3 | 27,73 s |
| Conversión MLX 4-bit con grupos uniformes de 64 | 126,3 / 119,1 / 91,3 | 119,1 | 1.355,8 | 25,57 s |

El autor indica que los nuevos pesos aumentaron el throughput de generación mediano un 55,9 %, a costa de un procesamiento de prompt más lento que dominó el tiempo total en esta completación de 128 tokens. Advierte que el código Python repetitivo es especialmente favorable a la decodificación especulativa y que chat, prosa y código mixto pueden ser considerablemente más lentos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 32,5 GB; los pesos del objetivo suman 31,73 GB y el draft 0,79 GB. El autor no infiere requisitos de memoria a partir del recuento de parámetros.
- Hardware probado: Apple Silicon M4 Max con 64 GB de memoria unificada y 40 núcleos GPU.
- GPU consumer: al ser formato MLX, está orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta conversión.
- Despliegue: oMLX 0.8.6rc2 (versión probada) y runner MLX independiente con Python 3.15; los kernels Metal personalizados del runner son opcionales.
- Latencia y throughput: 185,7 tokens/s medianos de generación y 1.211,3 tokens/s de procesamiento de prompt en el escenario de 32K descrito; el tiempo total mediano fue de 27,73 s para 128 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-customized (este) | 35B totales / 3B activos (sin verificar) | no disponible (probado a 32K) | 185,7 tok/s mediana en 32K Python (M4 Max) | Apache 2.0 | Hugging Face, MLX |
| Conversión MLX 4-bit con grupos uniformes de 64 | 35B totales / 3B activos (sin verificar) | no disponible (probado a 32K) | 119,1 tok/s mediana en 32K Python (M4 Max) | Apache 2.0 (según el autor) | Hugging Face, MLX |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparaciones con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede alterar las respuestas; el autor solo validó generación de texto y pequeñas muestras de predicción del siguiente token.
- El rendimiento de visión y la precisión en tareas amplias no han sido evaluados por el autor.
- Existe una diferencia numérica conocida respecto a MLX-LM estándar en una prueba sintética de contexto largo, descrita en la guía de configuración.
- El throughput de 185,7 tok/s corresponde a código Python repetitivo; chat, prosa y código mixto pueden ser considerablemente más lentos.
- El recuento de parámetros (35B totales / 3B activos) no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Publicación de la comunidad con 0 descargas y 0 likes; no hay evidencia de uso en producción ni revisión independiente.
- Los kernels Metal personalizados del runner independiente son opcionales y deben revisarse antes de ejecutarse, según el propio autor.
- Licencia Apache 2.0 para objetivo y draft, pero la dependencia MLX-LM tiene licencia MIT; conviene verificar el cumplimiento en uso comercial.
- No se documentan sesgos conocidos, soporte multilingüe ni capacidades de tool calling o agentes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- README del draft: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/dflash/README.md
- Guía de configuración del runner: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/README.md
- Configuración de cuantización: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/config.json
- Resultados oMLX customizados: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/results/omlx-customized.json
- Resultados oMLX con grupos uniformes de 64: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/results/omlx-original.json
- Licencia del objetivo: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/LICENSE
- Licencia del draft: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/dflash/LICENSE
- Licencia MLX-LM: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/MLX-LM-LICENSE
- oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
