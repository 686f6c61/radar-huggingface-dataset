# Levia-AI/mistral-5-nano-saes

## Resumen
Levia-AI/mistral-5-nano-saes no es un modelo generativo, sino un paquete de artefactos de interpretabilidad y control para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano, 95B-A7B). Incluye siete sparse autoencoders (SAE) de tipo BatchTopK sobre el residual del modelo, con 32.768 características y 64 activas por token, entrenados durante 100M pasos sobre 8,2M tokens. A esto se suman cuatro SAE pequeños de 16.384 características específicos para conceptos concretos y vectores de control en formato GGUF para dirigir la generación (dial de francés, gatos, piratas, robots, dragones y océano).

El interés actual radica en que el paquete va acompañado de un catálogo exhaustivo por característica (`features.jsonl.gz`) con frecuencia de activación, los diez tokens que cada característica impulsa y sus ejemplos más representativos en texto, lo que permite buscar y manipular features desde un script. Otra particularidad es que sus SAE leen una combinación aditiva de tres corrientes residuales (`x = sum_i mix[i] * stream_i`, con `mix` en `cfg.json`), un detalle de arquitectura del modelo base que condiciona el punto exacto de lectura de cada SAE.

Con un repositorio de 3,8 GB, 216 descargas y 1 me gusta en el momento de la consulta, es un recurso de investigación más que de producción masiva. La licencia del modelo base es la Mistral 5 Ecosystem Open-Weight License, que arrastra obligaciones de atribución (2026 - Mistral).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoders BatchTopK sobre el residual del modelo base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | No disponible (el recuento de parámetros del repo no es verificable y no debe inferirse) |
| Parametros activos | No aplica al objeto principal (el modelo base es MoE 95B-A7B según su nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para los SAE; los vectores de control se distribuyen en GGUF |
| Idiomas soportados | No disponibles (los datos de entrenamiento de los SAE incluyen web, chat, código, matemáticas y otros idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (atribución: 2026 - Mistral) |
| Formato de pesos | safetensors (`sae.safetensors`), GGUF (vectores), JSON/JSONL para configuración y catálogo |

## Arquitectura y entrenamiento
Los siete SAE generales tienen 32.768 características con 64 activas por token y se entrenaron durante 100M pasos sobre 8,2M tokens de datos mixtos (web, chat, código, matemáticas y otros idiomas). Se sitúan en profundidades entre el 42% y el 79% del modelo (bloques 17, 20, 22, 26, 27, 30 y 32), en subcapas concretas que alternan entre atenciones sparse MQA y capas GDP, con y sin feed-forward. La varianza explicada en conjunto de retención (200k tokens fuera de entrenamiento) oscila entre 0,553 (bloque 22) y 0,707 (bloque 26, la única ubicación sin feed-forward). Por tipo de texto, las cifras de reconstrucción van de 0,51 (código y matemáticas en los bloques más superficiales) a 0,75 (chat en bloque 26); el número de características nunca activas es de 0 o 1 en todas las ubicaciones.

Un aspecto técnico destacable es que cada SAE solo es válido en el punto exacto de lectura posterior al bloque completo (mixer más feed-forward), tras combinar las tres corrientes residuales según `mix` definido en `cfg.json`. Por ejemplo, el bloque 26 corresponde únicamente a la subcapa 47 (dirección GDP), mientras que el bloque 27 agrupa las subcapas 48 (MQA) y 49 (MoE). Los cuatro SAE pequeños (16.384 características, 32 activas por token) se ubican en la dirección GDP del bloque 29, subcapa 52, entrenados con conjuntos específicos: 1M tokens con gatos y animales, textos multilingües (inglés, francés, español, alemán, italiano y mezclas), 1M tokens con 10% piratas y 10% robots, y 1M tokens con 10% dragones y 10% océano. No se documenta uso de RLHF, DPO ni procesos de alineación más allá del entrenamiento de los propios SAE.

## Capacidades
- Extracción de representaciones latentes de 32.768 características sobre las activaciones residuales del modelo base, con codificación (`sae.encode(x)`) y decodificación (`sae.decode(f)`).
- Catálogo por feature (`features.jsonl.gz`) con frecuencia de activación, los diez tokens que la característica hace más probables y sus mejores ejemplos en texto, consultable con `steerlab.py search`.
- Vectores de control en GGUF para modificar el estilo o el contenido de la generación: dial de francés, gatos, piratas, robots, dragones y océano.
- Entrenamiento de SAE a medida para conceptos específicos seleccionados manualmente, con 16.384 características y 32 activas por token.
- Integración con codigo Python mediante `sae.py` (requiere torch y safetensors), pensado para ejecutarse en una sola GPU RTX 3090.
- No dispone de capacidad generativa propia, tool calling, agentes, visión ni audio; el modelo subyacente tampoco está documentado aquí en esos aspectos.

## Casos de uso
- Auditoría de comportamiento de Mistral 5 Nano en producción: cargar un SAE del bloque 30 o 32 y analizar qué características se activan ante prompts problemáticos para detectar sesgos o contenido indeseado antes de desplegar.
- Steerong controlado de estilo: usar los vectores GGUF de dial de francés o de piratas para modular la salida del modelo sin reentrenar, útil en sistemas que deben adaptar tonalidad según la audiencia.
- Investigación de interpretabilidad: comparar la varianza explicada entre bloques (por ejemplo, el 0,707 del bloque 26 frente al 0,553 del bloque 22) para localizar qué capas concentran representaciones más limpias.
- Búsqueda semántica en el catálogo de características: emplear `steerlab.py search` con consultas en lenguaje natural para descubrir qué features impulsan tokens relacionados con conceptos como "dragones" o "océano".
- Experimentos de steerability con conceptos raros: entrenar un SAE pequeño (16.384 características) sobre un corpus domain-specific (por ejemplo, terminología médica) para tener una feature interpretable y controlable.
- Evaluación de robustez multilingüe: usar las métricas por idioma de los SAE (web, chat, code, maths, other languages) para cuantificar hasta qué punto las representaciones internas son estables entre inglés, francés, español, alemán e italiano.
- Enseñanza y divulgación: usar el bloque 26 (el de mayor varianza explicada y único sin feed-forward) como caso de estudio de cómo las corrientes residuales de un MoE híbrido se descomponen en características interpretables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre precisión del modelo base. La model card sí reporta cifras de reconstrucción de los SAE sobre 200k tokens de retención:

| SAE | Bloque | Varianza explicada (retención) | Web | Chat | Código | Matemáticas | Otros idiomas | Nunca activas |
|---|---|---|---|---|---|---|---|---|
| `block17_32k` | 17 | 0,559 | 0,56 | 0,60 | 0,53 | 0,51 | 0,56 | 0 |
| `block20_32k` | 20 | 0,601 | 0,59 | 0,66 | 0,58 | 0,56 | 0,59 | 0 |
| `block22_32k` | 22 | 0,553 | 0,54 | 0,61 | 0,52 | 0,51 | 0,55 | 0 |
| `block26_32k` | 26 | 0,707 | 0,71 | 0,75 | 0,67 | 0,67 | 0,70 | 1 |
| `block27_32k` | 27 | 0,660 | 0,67 | 0,70 | 0,63 | 0,61 | 0,66 | 0 |
| `block30_32k` | 30 | 0,662 | 0,67 | 0,70 | 0,63 | 0,62 | 0,66 | 0 |
| `block32_32k` | 32 | 0,655 | 0,66 | 0,69 | 0,62 | 0,61 | 0,66 | 0 |

La propia model card advierte que la varianza explicada mide qué tan bien se reconstruyen las activaciones, no lo limpias que sean las características. En la comparación por categoría de texto, las cifras del conjunto de retención y las del registro de entrenamiento (3M tokens, `quality.json`) difieren en menos de 0,005.

## Requisitos de hardware
- Los siete SAE generales y los cuatro específicos se entrenaron en una sola RTX 3090 (24 GB de VRAM), según la model card, así que caben cómodamente en GPUs de consumo con 24 GB o más.
- El repositorio completo ocupa 3,8 GB, cifra que incluye los safetensors de los once SAE, los ficheros JSON/JSONL y los vectores GGUF; una carga selectiva de uno o dos SAE requiere mucho menos espacio.
- Para inferir el modelo base (95B-A7B con MoE) se necesita VRAM proporcional al modelo completo; la model card no publica requisitos específicos, por lo que no es posible dar cifras concretas.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI para el objeto principal: los SAE se cargan desde Python (`sae.py` con torch y safetensors) y los vectores de control se distribuyen en GGUF, presumiblemente para aplicarse sobre el modelo base mediante llama.cpp u otra stack compatible con GGUF.
- Latencia y throughput no disponibles; el coste computacional dominante será la inferencia del modelo base, no la del SAE.

## Comparativa con modelos similares

No hay datos de comparación directa con otros paquetes de SAE en la información proporcionada. Como referencia estructural, se comparan los artefactos entre sí:

| Paquete | Características | Activas/token | Tokens de entrenamiento | Ubicación (bloques) |
|---|---|---|---|---|
| SAE generales (7) | 32.768 | 64 | 100M pasos / 8,2M tokens | 17, 20, 22, 26, 27, 30, 32 |
| SAE pequeños (4) | 16.384 | 32 | hasta 1M tokens | 29 |
| Vectores de control | no aplica | no aplica | no aplica | no disponible |

No disponible para comparar con otros SAE públicos (Gemma Scope, Llama Scope u otros) por ausencia de datos en la ficha.

## Limitaciones y advertencias
- Los SAE solo son válidos en el punto exacto posterior al bloque: aplicar `sae.encode` sobre activaciones de mitad de bloque produce resultados incorrectos.
- Un concepto raro en el texto general (por ejemplo, "gato") a menudo no tiene una feature propia; los autores recomiendan entrenar un SAE pequeño específico para ese concepto en lugar de reutilizar los generales.
- La varianza explicada mide reconstrucción de activaciones, no pureza ni interpretabilidad de las características; features con alta varianza explicada pueden estar mezclando conceptos.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other": impone atribución (2026 - Mistral) y obligaciones derivadas del modelo base; no se puede asumir uso comercial libre sin consultar el texto de la licencia original.
- El paquete no incluye el modelo base ni promete capacidades generativas, tool calling, visión o audio: cualquier aplicación práctica dependerá de combinar estos artefactos con el modelo NemoChonk-Nano-95B-A7B-Preview bajo su licencia.
- No hay cifras de benchmarks de precisión del modelo base en la información proporcionada, por lo que no se pueden comparar resultados de tareas downstream entre este modelo y alternativas.
- Al ser un repositorio con 216 descargas y 1 me gusta, el soporte de la comunidad y la trazabilidad de versiones son limitados; conviene fijar revisiones concretas en cualquier dependencia de producción.

## Enlaces
- Hugging Face: https://huggingface.co/Levia-AI/mistral-5-nano-saes
- Repositorio GitHub asociado: https://github.com/leviaai/nano-steerlab
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
