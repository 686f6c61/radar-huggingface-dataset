# antirez/mistral-5-nano-gguf

## Resumen

`antirez/mistral-5-nano-gguf` es un repositorio de cuantizaciones GGUF del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Mistral. El repositorio lo mantiene antirez y publica conversiones empaquetadas en un único archivo que incluye el modelo de lenguaje, un predictor MTP (multi-token prediction) y el codificador de imagen en BF16, sin necesidad de un proyector separado.

La relevancia de estas cuantizaciones radica en el formato propietario de empaquetado y los tipos tensoriales de DwarfStar (`ds4`), que permiten ejecutar el modelo en equipos de consumo con 64 GB y 128 GB de memoria unificada. El nombre sugiere una arquitectura MoE de unos 95B de parámetros totales con 7B activos, si bien el recuento de parámetros no está verificado en la información disponible y no debe inferirse tamaño de pesos o VRAM a partir de él. El repositorio ocupa 219,6 GB y acumula 77.162 descargas y 23 likes.

Los archivos están pensados para DwarfStar y el soporte en otros lectores GGUF no ha sido probado, por lo que su interés practico queda limitado al ecosistema específico para el que fueron generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (indicada en el nombre del modelo base; detalles no disponibles) |
| Parametros totales | Segun el identificador del modelo base, 95B (recuento sin verificar; no disponible como dato confirmado) |
| Parametros activos | Segun el identificador del modelo base, 7B (sin verificar; no disponible como dato confirmado) |
| Longitud de contexto | No disponible; el ejemplo de ejecución emplea `--ctx 8192` |
| Tipos de cuantizacion | Q8_0 (proyecciones densas), MXFP4, MXFP4-Q2_K, TQ2-TQ2_5-block, IQ2_XXS-Q2_K, Q2_K (expertos enrutados); codificador de imagen en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other" en Hugging Face) |
| Formato de pesos | GGUF, con diseño de archivo único que incluye modelo de lenguaje, predictor MTP y codificador de imagen |

Tamaños de archivo publicados:

| Archivo | Tamano con vision |
|---|---:|
| `NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf` | 54,49 GiB |
| `NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-Q2_K.gguf` | 45,66 GiB |
| `NemoChonk-Nano-95B-A7B-Preview-Q8_0-TQ2-TQ2_5-block.gguf` | 33,76 GiB |
| `NemoChonk-Nano-95B-A7B-Preview-Q8_0-IQ2_XXS-Q2_K.gguf` | 33,76 GiB |
| `NemoChonk-Nano-95B-A7B-Preview-Q8_0-Q2_K.gguf` | 36,82 GiB |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a un modelo MoE multimodal de Mistral con soporte de imagen y texto, según se deduce del identificador `NemoChonk-Nano-95B-A7B-Preview` y de la etiqueta `image-text-to-text`. El repositorio no documenta detalles sobre capas, número de expertos, dimensiones ni datos de entrenamiento (tokens, composición del dataset, RLHF o DPO), por lo que esa información debe considerarse no disponible.

Lo especifico de estas conversiones es la cuantización: las proyecciones densas se mantienen en Q8_0 y los expertos enrutados se cuantizan con distintos formatos, donde las dos indicaciones sucesivas a Q8_0 se refieren a las proyecciones up y down respectivamente. Las proyecciones up de dos bits se calibraron sobre texto y código, y el archivo TQ2 añade un ajuste adicional a las escalas de la proyección down por bloque. El autor indica que TQ2 obtuvo una perplejidad menor que IQ2_XXS-Q2_K con el mismo tamaño y que el archivo TQ2 emplea los tipos tensoriales 128 y 129 de DwarfStar. También advierte de que las proyecciones up de dos bits perjudican más a Nano que a Flash.

Cada archivo incluye además el predictor MTP, activable con `--mtp`, y el codificador de imagen BF16 con un diseño de visión en archivo único. No se publica información sobre el entrenamiento del predictor ni sobre su tasa de aceptación en decodificación especulativa.

## Capacidades

- Generación de texto en modelo de lenguaje, con soporte de ventana de contexto configurable mediante `--ctx`.
- Entrada de imagen y texto: el pipeline declarado es `image-text-to-text` y el archivo incorpora el codificador de imagen, invocable con `--image`.
- Predictor MTP para decodificación multi-token, activable con `--mtp`.
- Conversión a través de cuantizaciones que priorizan ahorro de memoria en expertos enrutados.
- Soporte de tool calling o function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Idiomas soportados: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local en Mac con 128 GB de memoria unificada: usar `NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf` (54,49 GiB) con DwarfStar es la configuración recomendada por el autor para ese tipo de máquina.
- Despliegue local en Mac con 64 GB: el archivo mixto MXFP4-Q2_K (45,66 GiB) mantiene las proyecciones up en MXFP4 y ahorra casi 9 GiB, lo que hace viable el modelo en ese perfil de memoria, con el coste de perplejidad asociado.
- Servicios de razonamiento sobre imágenes en entornos con 32-40 GB de memoria: los archivos de 33,76 GiB (TQ2 o IQ2_XXS-Q2_K) permiten ejecutar el modelo multimodal con codificador de imagen incluido en un solo archivo, evitando gestionar un proyector aparte.
- Experimentación en investigación con decodificación especulativa: la activación del predictor MTP con `--mtp` permite evaluar el impacto del multi-token prediction sobre latencia frente a la generación autoregresiva estándar.
- Integración en flujos de inferencia con cliente HTTP compatible con endpoints: la etiqueta `endpoints_compatible` sugiere que los archivos pueden servirse mediante ese tipo de interfaz, útil para prototipado de aplicaciones web.
- Evaluación comparativa de cuantizaciones: los cinco archivos permiten medir en la misma máquina el compromiso entre tamaño (33,76 GiB frente a 54,49 GiB) y calidad, ya que el autor documenta comparaciones de perplejidad entre TQ2 e IQ2_XXS-Q2_K.
- Procesamiento multimodal de bajo coste en estaciones de trabajo individuales: el uso de `--image photo.jpg` junto con una pregunta de texto permite tareas de descripción o respuesta sobre imagen sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento documentado por el autor es una comparación cualitativa de perplejidad: TQ2 obtiene menor perplejidad que IQ2_XXS-Q2_K con el mismo tamaño de archivo (33,76 GiB). No se publican cifras concretas de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/ memoria requerida según archivo: 54,49 GiB (MXFP4), 45,66 GiB (MXFP4-Q2_K), 36,82 GiB (Q2_K) y 33,76 GiB (TQ2 y IQ2_XXS-Q2_K). Hay que añadir la memoria del contexto y de las capas de visión.
- El propio autor recomienda MXFP4 para una máquina con 128 GB y señala que el archivo mixto de 45,66 GiB resulta interesante en una Mac de 64 GB.
- Para el archivo de 33,76 GiB, la orden indicada es `./download_model.sh mistral5-nano-tq2`, que usa los tipos tensoriales 128 y 129 de DwarfStar; si `./download_model.sh --help` no lista `mistral5-nano-tq2`, hay que actualizar y recompilar DwarfStar o usar IQ2_XXS-Q2_K.
- GPU concretas recomendadas (A100, H100, RTX 4090 y otras): no disponible en la información publicada.
- Compatibilidad con GPU de consumo tipo RTX 4090: no disponible; el único perfil de hardware mencionado por el autor son máquinas Mac con 64 GB y 128 GB de memoria unificada.
- Opciones de despliegue: DwarfStar (`ds4`) con soporte de visión Mistral 5 integrado, compilado para la GPU del equipo. La compatibilidad con otros lectores GGUF no ha sido probada, por lo que vLLM, llama.cpp, Ollama y TGI no están confirmados.
- Latencia y throughput: no disponibles.

Flujo de ejecución de referencia:

```sh
hf download antirez/mistral-5-nano-gguf NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf --local-dir gguf
./ds4 -m gguf/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf --ctx 8192 -p 'Explain a radix tree.'
```

Opciones adicionales: `--image photo.jpg` para imagen y `--mtp` para el predictor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antirez/mistral-5-nano-gguf | Según identificador del base: 95B totales / 7B activos (sin verificar) | No disponible (`--ctx 8192` en el ejemplo) | GGUF para DwarfStar, 33,76 a 54,49 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, 77.162 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Según identificador: 95B / 7B A | No disponible | Pesos originales Mistral | No disponible en esta ficha | Hugging Face (modelo base) |
| Mistral 5 Flash (mencionado por el autor) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada por el autor es frente a Mistral 5 Flash en el contexto de cuantización de las proyecciones up a dos bits, señalando que perjudica más a Nano que a Flash. No se dispone de más modelos comparables con datos verificables.

## Limitaciones y advertencias

- Compatibilidad: los archivos usan el diseño de archivo único y los tipos tensoriales propietarios de DwarfStar; el soporte en otros lectores GGUF no ha sido probado. El uso de TQ2 exige una versión reciente de DwarfStar (tipos 128 y 129).
- Degradación por cuantización: las proyecciones up a dos bits reducen la calidad del modelo; el propio autor indica que este efecto es más acusado en Nano que en Flash. Las cuantizaciones de 33,76 GiB implican un compromiso de calidad frente al archivo MXFP4 de 54,49 GiB.
- Parámetros sin verificar: el número de parámetros no está confirmado en la información disponible y no debe usarse para inferir tamaño de pesos ni VRAM.
- Idiomas: no se publica la lista de idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Alucinación: no hay datos publicados sobre tasas de alucinación ni evaluaciones de fiabilidad.
- Licencia: `mistral-5-ecosystem-open-weight-license` (categoría "other" en Hugging Face). Se deben consultar los términos en `LICENSE.md` antes de cualquier uso comercial; las condiciones concretas no están detalladas en la información disponible.
- Modelo en estado preview: el identificador del modelo base indica "Preview", por lo que caben cambios de comportamiento o de formato entre versiones.
- Rendimiento no documentado: no hay cifras de latencia, throughput ni benchmarks publicados.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/antirez/mistral-5-nano-gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio DwarfStar: https://github.com/antirez/ds4
- Licencia: `LICENSE.md` en el repositorio de Hugging Face (enlace relativo en la model card: https://huggingface.co/antirez/mistral-5-nano-gguf/blob/main/LICENSE.md)
