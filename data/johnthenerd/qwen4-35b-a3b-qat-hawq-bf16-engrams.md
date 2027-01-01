# johnthenerd/Qwen4-35B-A3B-QAT-HAWQ-BF16-Engrams

## Resumen

Qwen4-35B-A3B-QAT-HAWQ-BF16-Engrams es una exportación de pesos publicada por el usuario johnthenerd (repositorio `johnthenerd/Qwen4-35B-A3B-QAT-HAWQ-BF16-Engrams`) que combina dos linajes: los pesos cuantizados QAT-HAWQ del modelo Qwen4-35B-A3B (repositorio `cyankiwi/Qwen4-35B-A3B-QAT-HAWQ`) con los 128 tensores de engrams en BF16 extraídos del modelo original `Qwen/Qwen4-35B-A3B`. El resultado es un checkpoint de arquitectura Qwen4 MoE (`qwen4_moe`) que conserva las proyecciones gate y up fusionadas, los expertos empaquetados en formato `compressed-tensors` con precisión mixta INT4/INT5 y la tabla completa de engrams en BF16 en lugar de FP8.

El modelo base Qwen4-35B-A3B es un modelo MoE de 35.000 millones de parámetros nominales y 3.000 millones activos por token, con soporte de texto, visión y predicción multi-token (MTP). Esta exportación suma 29.040.585.363 parámetros en el índice de pesos y ocupa 135,4 GB en disco en el Hub (la model card indica que los 15 shards safetensors requieren unos 68 GB de espacio local).

Su relevancia práctica es limitada pero específica: no es un modelo nuevo ni un fine-tuning, sino una conversión de formato pensada para ejecutarse con Cordite, el único runtime que el autor declara haber probado de extremo a extremo. La licencia es `cyankiwi-community-model-license-1.0`, que hay que revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`), transformer con mezcla de expertos, soporte de visión y predicción multi-token (MTP) |
| Parametros totales | 29.040.585.363 (según metadatos del Hub); el nombre del modelo indica un MoE de 35B nominales |
| Parametros activos | No disponible (el nombre del modelo sugiere 3B activos, sin confirmación en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos INT4 e INT5 en formato `compressed-tensors`; pesos QAT-HAWQ; tabla de engrams en BF16 |
| Idiomas soportados | No disponible |
| Licencia | `cyankiwi-community-model-license-1.0` (etiqueta `license: other`) |
| Formato de pesos | Safetensors (15 shards, 32.346 tensores verificados contra el índice) |
| Tamaño del repositorio | 135,4 GB en el Hub; ~68 GB de espacio local según la model card |
| Modelo base | `cyankiwi/Qwen4-35B-A3B-QAT-HAWQ` (revisión `dce1f6dfdeb8b257c01a8837997ad5f3343e9537`) y `Qwen/Qwen4-35B-A3B` (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) |
| Runtime probado | Cordite (SM86) |
| Fecha de publicación | 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4 MoE: un transformer con capas de mezcla de expertos que incluye, según los tensores presentes en el export, pesos de texto, proyección de visión y cabezales de predicción multi-token (MTP). Los expertos están empaquetados en el layout original de Cyankiwi, con proyecciones gate y up fusionadas, zero points empaquetados y escalas por grupo. La precisión de los expertos es mixta: algunos bloques en INT4 y otros en INT5, representados en `compressed-tensors`.

Sobre ese cuerpo cuantizado, la exportación incorpora un total de 128 tensores de engrams en BF16 en el archivo `engrams.bin`, sustituyendo la tabla original en FP8 del checkpoint `Qwen/Qwen4-35B-A3B`. La conversión elimina además la escala FP8 y la anulación de dtype, y reconstruye los shards y el índice. El resto de payloads de tensores conserva los bytes originales de QAT-HAWQ, es decir, los pesos no se han recuantizado ni reentrenado en esta publicación: es exclusivamente un cambio de formato y precisión de la tabla de engrams.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. El autor indica que Transformers 5.27.1 reconoce la configuración con `AutoConfig`, que Safetensors 0.8.0 abre los 15 shards y verifica los 32.346 nombres de tensor, y que se ejecutó una comprobación en CPU de un experto INT4 y otro INT5 tras desempaquetarlos explícitamente a BF16. La carga directa con `from_pretrained`, vLLM o SGLang no está verificada.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B, condicionados por la cuantización QAT-HAWQ de los expertos.
- Procesamiento de visión: el export conserva los pesos de visión del checkpoint original.
- Predicción multi-token (MTP) para acelerar la decodificación autoregresiva.
- Decodificación con tabla de engrams en BF16: el checkpoint incluye los 128 tensores de engram y un archivo `engrams.bin` dedicado.
- Ejecución de expertos INT4 e INT5 mezclados dentro de la misma arquitectura (comprobada en CPU tras desempaquetado a BF16).
- Soporte de tool calling, function calling, agentes o modo de razonamiento: no documentado en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local con Cordite: es el único escenario verificado por el autor (`cordite serve --model data/combined`). Adecuado si ya se dispone de un entorno con el runtime Cordite compilado para SM86 y se necesita ejecutar el modelo base sin las dependencias de FP8 del checkpoint original.
- Evaluación experimental de tablas de engram en BF16: investigadores que quieran medir el efecto de sustituir la tabla FP8 por BF16 sin alterar los pesos cuantizados del camino principal. El export mantiene intactos los payloads QAT-HAWQ, lo que aísla la variable experimental.
- Despliegue sobre hardware Ampere o anterior sin soporte FP8: al evitar la tabla en FP8 y sus escalas, el checkpoint puede cargarse en tarjetas SM86, que es precisamente el objetivo declarado del build de Cordite incluido en los ejemplos.
- Fuente para conversión a otros formatos: la disposición de 15 shards con 32.346 tensores verificados contra el índice facilita escribir adaptadores o scripts de conversión hacia GGUF u otros formatos, aunque el propio autor advierte que los runtimes alternativos necesitan trabajo previo.
- Reproducción de resultados de QAT-HAWQ en un entorno aislado: con las revisiones exactas de cada upstream documentadas en la model card, sirve como referencia reproducible para experimentos sobre cuantización de MoE.
- Base para acceder al modelo con Transformers: la configuración se carga con `AutoConfig` desde Transformers 5.27.1; tras desempaquetar los expertos a BF16 puede inspeccionarse o evaluarse el modelo capa por capa en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el Hub almacena 135,4 GB; la model card indica que los 15 shards ocupan unos 68 GB en disco local.
- RAM del sistema: necesaria para cargar los shards; el autor menciona que la caché RAM de Cordite puede ser menor que la tabla de engrams porque el checkpoint la lleva embebida.
- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Con 29.040.585.363 parámetros y expertos en INT4/INT5, la huella dependerá del peso efectivo de la tabla de engrams (128 tensores en BF16) y de la gestión de expertos específica del runtime.
- GPU recomendadas: no disponibles. El único dato concreto es la ruta de build `build/sm86/cordite`, orientada a GPUs SM86 (Ampere consumer o profesional).
- Compatibilidad con GPU de consumo: con arquitectura SM86 (RTX 30-series, A10, A40) es la plataforma de referencia; no hay confirmación para generaciones posteriores ni anteriores.
- Opciones de despliegue: Cordite (verificado). Transformers 5.27.1 reconoce la configuración y se validó una carga parcial en CPU. vLLM, SGLang, llama.cpp, Ollama y TGI no están verificados y pueden requerir adaptadores de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime verificado |
|---|---|---|---|---|---|
| johnthenerd/Qwen4-35B-A3B-QAT-HAWQ-BF16-Engrams | 29.040.585.363 en índice; MoE 35B nominales | No disponible | INT4/INT5 (`compressed-tensors`) + engrams BF16 | `cyankiwi-community-model-license-1.0` | Cordite |
| cyankiwi/Qwen4-35B-A3B-QAT-HAWQ (revisión `dce1f6df`) | 35B nominales / 3B activos (según nombre, no confirmado) | No disponible | QAT-HAWQ con engrams FP8 | No disponible | No disponible |
| cyankiwi/Qwen4-35B-A3B-QAT (release posterior `e11e2e06`) | 35B nominales / 3B activos (según nombre, no confirmado) | No disponible | QAT, expertos almacenados por separado | No disponible | No disponible |
| Qwen/Qwen4-35B-A3B | 35B nominales / 3B activos (según nombre, no confirmado) | No disponible | BF16 original | No disponible | No disponible |

La diferencia clave frente al resto es que este export mantiene los expertos fusionados del QAT-HAWQ original y sustituye únicamente la tabla de engrams FP8 por BF16, mientras que el release posterior de `cyankiwi` cambia los pesos y separa los expertos.

## Limitaciones y advertencias

- Licencia restrictiva: `cyankiwi-community-model-license-1.0` con etiqueta `license: other`; hay que leer `LICENSE` y `LICENSE-UPSTREAM` antes de cualquier uso comercial o redistribución.
- Carga no verificada en los runtimes habituales: `from_pretrained` directo, vLLM y SGLang no han sido probados. Solo Cordite está validado de extremo a extremo.
- Requiere un loader compatible simultáneamente con tres características: `qwen4_moe` con tabla de engrams BF16, expertos INT4/INT5 en `compressed-tensors` y proyecciones gate/up fusionadas con zero points empaquetados. Es un requisito poco común.
- El export sustituto de pesos no aporta mejoras de entrenamiento: no hay reentrenamiento ni reajuste; cualquier ganancia de calidad depende exclusivamente del cambio FP8 a BF16 en los engrams, cuyo efecto no está medido en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- Variables de estado del Hub ausentes: pipeline, idiomas soportados y longitud de contexto no están declarados.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no documentados específicamente para este export; heredados del modelo base Qwen4-35B-A3B, cuya documentación no se incluye.
- Mezcla de precisiones INT4/INT5: cualquier evaluación de calidad debe distinguir qué expertos se ejecutan en cada precisión, ya que el impacto de la cuantización no es uniforme.

## Enlaces

- [Hugging Face: johnthenerd/Qwen4-35B-A3B-QAT-HAWQ-BF16-Engrams](https://huggingface.co/johnthenerd/Qwen4-35B-A3B-QAT-HAWQ-BF16-Engrams)
- [Modelo base cuantizado: cyankiwi/Qwen4-35B-A3B-QAT-HAWQ (redirige a cyankiwi/Qwen4-35B-A3B-QAT)](https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT)
- [Modelo base original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- Repositorio del runtime Cordite: no disponible (en la model card se mencionan rutas locales `build/sm86/cordite serve` y un archivo TOML de configuración, sin URL pública).
- Paper, blog o demo: no disponibles en la información proporcionada.
