# greg-gajda/Riva-Translate-4B-Instruct-v2-GGUF

## Resumen

Riva-Translate-4B-Instruct-v2-GGUF es una conversión comunitaria a formato GGUF del modelo de traducción neuronal `nvidia/Riva-Translate-4B-Instruct-v2`, publicada por el usuario greg-gajda. No se trata de un lanzamiento de NVIDIA, sino de una cuantización preparada para su uso con llama.cpp y con NeMo-Speech.cpp, el runtime de NVIDIA para pipelines de voz. El modelo base es un transformer de 4.179.704.832 parámetros (aproximadamente 4,18 mil millones) orientado a traducción automática con instrucciones, y esta conversión incluye una matriz de importancia (imatrix) calibrada específicamente para el par inglés-polaco.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización consciente de la tarea: en lugar de aplicar un Q4_K_M genérico, el autor calculó una importance matrix con 2.000 pares de frases inglés-polaco extraídos de ParaCrawl y del dataset `eaddario/imatrix-calibration`, en el prompt exacto que utiliza NeMo-Speech.cpp. El resultado es un archivo de 2,76 GB que, según las mediciones del autor, se mantiene más cerca de la salida de q8_0 que un Q4_K_M plano, con menor latencia en GPUs limitadas por ancho de banda.

El repositorio ofrece tres archivos: q8_0 (4,45 GB) como referencia de alta fidelidad para cualquier par de idiomas, Q4_K_M con imatrix en-pl (2,76 GB) optimizado para inglés-polaco y baja latencia, y la propia imatrix (7,7 MB) para que otros puedan reproducir la cuantización. La licencia es la NVIDIA Open Model License, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NVIDIA Riva-Translate-4B-Instruct-v2); conversión GGUF para llama.cpp / NeMo-Speech.cpp |
| Parametros totales | 4.179.704.832 (aproximadamente 4,18 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion uso `-c 512`) |
| Tipos de cuantizacion | q8_0; Q4_K_M con imatrix (34 de 308 tensores en q5_0/q8_0 por incompatibilidad de `ffn_down` con K-quants); imatrix en formato GGUF |
| Idiomas soportados | en, pl (pares con ingles en un lado: en↔pl, en↔de, etc. segun el modelo base) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License, version 24 de octubre de 2025) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 4,18 mil millones de parámetros especializado en traducción automática neuronal con formato de instrucciones. Esta conversión concreta no entrena el modelo: parte de los pesos bf16 de `nvidia/Riva-Translate-4B-Instruct-v2`, los convierte con `convert_model.py` de NeMo-Speech.cpp (llama.cpp b11151) a bf16 sin pérdida y a q8_0, y a partir de ahí genera la cuantización de 4 bits.

La innovación técnica de esta ficha es el uso de una importance matrix para el Q4_K_M. El autor construyó un corpus de calibración de 376.000 tokens combinando 2.000 pares de frases de ParaCrawl release 9 en-pl (1.500 en→pl y 500 pl→en, filtrados por longitud de 30-300 caracteres, ratio de longitud plausible, presencia de letras polacas y ausencia de URLs, spam y tablas) con los archivos `calibration_en_micro.txt` y `calibration_pl_micro.txt` del dataset `eaddario/imatrix-calibration` (MIT, revisión `887b353`). Cada par se formateó en el prompt exacto de NeMo-Speech.cpp (`src/nmt/langpairs.cc`) con la traducción humana como respuesta. La imatrix se calculó con `llama-imatrix` (llama.cpp b12723) sobre el modelo bf16 con `--parse-special -c 512`, obteniendo una perplejidad de 16,51 sobre el texto de calibración. La cuantización final se hizo con `llama-quantize --imatrix … Q4_K_M` en la misma build.

## Capacidades

- Traducción automática de texto entre pares de idiomas con inglés en un lado (en↔pl, en↔de y otros pares soportados por el modelo base).
- Generación de texto con formato de instrucciones (system/user/assistant) mediante el prompt documentado.
- Integración con NeMo-Speech.cpp a través del endpoint `/v1/translations`, con parámetros `source_language` y `target_language`.
- Uso como GGUF estándar en llama.cpp con el prompt manual documentado.
- Reproducibilidad de cuantizaciones propias gracias al archivo de imatrix incluido.
- Capacidades multilingües limitadas a los pares declarados (en, pl en esta ficha; el modelo base puede cubrir más pares).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción en pipelines de voz a voz: el modelo se integra en NeMo-Speech.cpp como backend NMT, de modo que un sistema de reconocimiento de voz puede enviar la transcripción al endpoint `/v1/translations` y obtener la traducción en el idioma destino con baja latencia (1,18-1,66 s p50 en una iGPU Radeon 890M con Q4_K_M).
- Subtitulado y localización de contenido en inglés y polaco: la ventana de contexto y el formato de instrucciones permiten traducir frases completas manteniendo el orden y la puntuación, lo que encaja en flujos de generación de subtítulos automáticos.
- Atención al cliente multilingüe en tiempo real: con Q4_K_M en una GPU de consumo o iGPU, el modelo puede traducir mensajes de chat entre inglés y polaco con latencia inferior a 2 segundos, suficiente para conversaciones interactivas.
- Despliegue en hardware modesto: el archivo Q4_K_M de 2,76 GB cabe en GPUs de consumo con 4 GB o más de VRAM y en iGPUs con memoria unificada, lo que permite traducción local sin depender de la nube.
- Traducción por lotes de documentación técnica: el q8_0 (4,45 GB) sirve como referencia de alta fidelidad para procesar grandes volúmenes de texto en cualquier par soportado, con la máxima calidad dentro de esta conversión.
- Investigación en cuantización: la imatrix y los scripts descritos permiten reproducir el proceso y estudiar el impacto de la calibración por tarea en la calidad de la traducción, comparando chrF/BLEU frente a cuantizaciones planas.
- Prototipado de asistentes de traducción en aplicaciones de escritorio: al ser un GGUF estándar, se puede cargar con llama.cpp en herramientas locales sin infraestructura adicional.

## Benchmarks y rendimiento

El autor publica métricas de calidad de traducción en 200 pares de frases reservadas (en→pl) extraídas de ParaCrawl con semilla distinta a la de calibración, comparando la salida de cada cuantización contra la salida de q8_0 y contra la referencia humana.

| Comparacion | chrF | BLEU | Frases identicas palabra por palabra |
|---|---|---|---|
| Q4_K_M plano vs q8_0 | 89,6 | 80,2 | 67 de 200 |
| Q4_K_M con imatrix vs q8_0 | 90,8 | 82,4 | 77 de 200 |

| Contra referencia humana | chrF | p frente a q8_0 |
|---|---|---|
| q8_0 | 57,6 | — |
| Q4_K_M plano | 57,2 | 0,058 (limite) |
| Q4_K_M con imatrix | 57,5 | 0,26 (sin diferencia significativa) |

Metodología: sacreBLEU 2.6.0, bootstrap emparejado con 1.000 remuestreos, intervalo de confianza del 95 % de ±2,3 chrF.

Rendimiento de velocidad en Radeon 890M (iGPU, Vulkan) con NeMo-Speech.cpp (llama.cpp b11151), una frase por petición:

| Modelo | p50 / p90 (10 frases × 5) | p50 / p90 (200 frases) |
|---|---|---|
| q8_0 | 2,68 / 4,70 s | 2,89 / 5,52 s |
| Q4_K_M con imatrix en-pl | 1,66 / 2,62 s | 1,18 / 2,31 s |

En una RTX 5090 con q8_0, una frase larga tarda aproximadamente 0,4 s. El autor estima una reducción de latencia del 30-50 % con Q4_K_M en GPUs limitadas por ancho de banda.

## Requisitos de hardware

- VRAM estimada para inferencia: q8_0 requiere aproximadamente 4,5-5 GB; Q4_K_M con imatrix requiere aproximadamente 3-3,5 GB (tamaño de archivo 4,45 GB y 2,76 GB respectivamente, más overhead de contexto).
- GPU recomendadas: RTX 5090 para la máxima velocidad (0,4 s por frase larga con q8_0); GPUs de consumo con 6-8 GB de VRAM para q8_0; GPUs con 4 GB o iGPUs con memoria unificada para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 4 GB o más (por ejemplo, RTX 3050, GTX 1650 con 4 GB) y en iGPUs como la Radeon 890M; q8_0 requiere al menos 6 GB.
- Opciones de despliegue: NeMo-Speech.cpp (versión probada 0.3.0, build llama.cpp b11151) mediante `nemo-speech serve` y endpoint `/v1/translations`; llama.cpp estándar con el prompt manual documentado.
- Latencia y throughput: en Radeon 890M, p50 de 1,18 s y p90 de 2,31 s con Q4_K_M en lotes de 200 frases; p50 de 2,89 s y p90 de 5,52 s con q8_0. En RTX 5090, aproximadamente 0,4 s por frase larga con q8_0. No se documenta throughput agregado (frases por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Riva-Translate-4B-Instruct-v2-GGUF (esta ficha) | 4,18 B | no disponible | NVIDIA Open Model License | GGUF q8_0 / Q4_K_M + imatrix | Conversion comunitaria con imatrix en-pl; latencia medida en iGPU |
| nvidia/Riva-Translate-4B-Instruct-v2 | 4,18 B | no disponible | NVIDIA Open Model License | safetensors | Modelo base oficial de NVIDIA; sin cuantizar |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se han publicado en la información disponible comparaciones con otros modelos de traducción de la misma categoría (por ejemplo, NLLB, M2M-100 o SeamlessM4T) que permitan una tabla rigurosa.

## Limitaciones y advertencias

- La imatrix está ajustada a inglés-polaco; para otros pares de idiomas el autor recomienda usar el archivo q8_0, que es la opción segura.
- La cuantización a 4 bits introduce errores: en una revisión manual de 10 frases, apareció un error de significado ("a terrible job" traducido como "an average match") en ambos archivos Q4 y no en q8_0.
- Los números escritos con palabras en la entrada ("one hundred and eighty four") suelen corromperse en todas las precisiones; se recomienda proporcionar dígitos.
- Se aplican las limitaciones del modelo original de NVIDIA, documentadas en su model card.
- La licencia NVIDIA Open Model License condiciona el uso comercial; es necesario revisar el acuerdo (versión del 24 de octubre de 2025, incluida como `LICENSE.pdf`) y el aviso de atribución en `NOTICE`.
- Es una conversión comunitaria, no una versión oficial de NVIDIA; no hay garantía de soporte ni de actualizaciones.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible; deben asumirse los del modelo base.
- El contexto máximo no está documentado en la información proporcionada; la calibración se hizo con `-c 512`, lo que no implica que el modelo no soporte ventanas mayores, pero no hay dato confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/greg-gajda/Riva-Translate-4B-Instruct-v2-GGUF
- Modelo base: https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- ParaCrawl: https://paracrawl.eu/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
