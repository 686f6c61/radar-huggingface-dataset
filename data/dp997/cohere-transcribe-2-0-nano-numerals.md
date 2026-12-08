# dp997/cohere-transcribe-2.0-nano-numerals

## Resumen

Cohere transcribe 2.0 nano numerals es un ajuste fino del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado por el usuario dp997. Su proposito principal es la transcripcion de dictado en polaco con una particularidad: escribe los numeros como cifras ("o godzinie 23.35") en lugar de deletrearlos ("o godzinie dwudziestej trzeciej trzydziesci piec"), algo que el modelo base no hace de forma consistente. Ademas de esta funcion, mejora ligeramente la precision en polaco e ingles.

El modelo conserva exactamente la misma arquitectura, tamano, tokenizador y forma de uso que el modelo base Nano, con 456 millones de parametros y un peso de repositorio de 0,9 GB en formato safetensors. Se distribuye como un checkpoint completo y autonomo: el adaptador LoRA utilizado durante el entrenamiento esta fusionado en los pesos, por lo que no es necesario cargar el adaptador por separado.

Es relevante para desarrolladores que necesiten transcripcion de audio en polaco con normalizacion numerica adecuada para dictado, actas, subtitulado o extraccion de datos, y que quieran un modelo ligero (apto para CPU y GPU de consumo) con licencia Apache-2.0. Tambien mantiene intactas las capacidades del modelo base en otros idiomas, aunque solo se entreno explicitamente en polaco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para reconocimiento automatico del habla (familia Cohere Transcribe 2) |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M disponible en repo hermano; el checkpoint principal en safetensors (float32 en el ejemplo de uso) |
| Idiomas soportados | polaco (pl), ingles (en); otros idiomas se comportan como el modelo base segun mediciones limitadas (de, es, fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint completo); adaptador PEFT sin fusionar en `adapter/` (2,5 MB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura encoder-decoder de Cohere Transcribe 2.0 Nano, con un encoder de audio congelado durante el ajuste y un decoder autoregresivo. El ajuste fino se realizo mediante LoRA con rango 8, alpha 16 y dropout 0,05, aplicado exclusivamente al decoder (autoatencion q/k/v/o y MLP de todas las capas del decoder). La atencion cruzada no se modifico y el encoder permanecio congelado, lo que garantiza que los estados ocultos del encoder sean identicos bit a bit a los del modelo base. El adaptador se fusiono posteriormente en los pesos, alterando 28 tensores.

El entrenamiento uso una epoca con learning rate 5e-5, batch de 8 y sobremuestreo x3 de los clips que contienen digitos. Los datos provienen de FLEURS (train, 2.841 clips en polaco y 2.596 en ingles) y VoxPopuli (train, 7.990 clips en polaco y 3.997 en ingles). Para FLEURS se uso la referencia original cuando contenia un digito y, en caso contrario, una transcripcion destilada de CohereLabs/cohere-transcribe-2.0; VoxPopuli se etiqueto integramente con ese mismo modelo profesor. Las etiquetas se introducen en el turno del asistente mediante `processor.apply_chat_template` con `output_labels=True` y el prompt enmascarado. No se utilizo audio de validacion ni de test de FLEURS durante el entrenamiento.

## Capacidades

- Transcripcion de voz a texto en polaco e ingles, con salida en el turno del asistente.
- Normalizacion numerica: escribe cantidades, horas, anos y ordinales como cifras en lugar de palabras, con una tasa de acierto del 95,5 % en los clips de test polacos que contienen digitos.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps) y alineacion forzada, heredadas sin cambios del modelo base.
- Deteccion de idioma y opciones de alineacion disponibles a traves del procesador del modelo base.
- Soporte de inferencia en CPU mediante la ruta GGUF Q5_K_M en transcribe.cpp.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado profesional en polaco: el modelo transcribe directamente cifras en horas, importes, anos y numeros de telefono, lo que reduce la correccion manual posterior en actas, notas de reunion e informes.
- Subtitulado y transcripcion de reuniones: con marcas de tiempo a nivel de palabra y un modelo de 456 M de parametros, puede ejecutarse en CPU o GPU de consumo para generar subtitulos sincronizados.
- Extraccion de datos estructurados de audio: al emitir cifras en lugar de palabras, facilita el parseo automatico de cantidades, fechas y referencias numericas en pipelines de postprocesado.
- Transcripcion de llamadas de atencion al cliente en polaco e ingles: el modelo ligeramente mejorado en WER (5,82 en polaco y 3,78 en ingles) permite generar registros mas limpios para analitica.
- Procesamiento por lotes en servidores sin GPU: la version GGUF Q5_K_M con transcribe.cpp permite desplegar la transcripcion en infraestructura CPU, adecuada para volumenes moderados.
- Normalizacion de corpus de audio para investigacion: util para generar transcripciones con numeros en cifra que sirvan como etiquetas en experimentos de ASR o de analisis linguistico.
- Alineacion forzada de transcripciones existentes: al conservar el encoder y las cabezas de timestamps identicos al modelo base, puede usarse para alinear texto y audio sin perder las mejoras del decoder.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre FLEURS test a traves de la ruta GGUF Q5_K_M en transcribe.cpp (CPU) con el normalizador `BasicTextNormalizer` de Whisper. Las columnas de numeral cubren los 132 clips de test polacos cuya referencia contiene un digito; "spam" cuenta digitos escritos donde la referencia deletrea el numero.

| Modelo | pl WER | pl WER en clips con numeral | Tokens con digito (pl) | Spam (pl) | en WER | de WER | es WER | fr WER |
|---|---|---|---|---|---|---|---|---|
| Base Nano (Q5_K_M) | 6,27 | 9,52 | 137/177 (77 %) | 2 | 4,03 | 4,44 | 3,04 | 5,29 |
| Este modelo (Q5_K_M) | 5,82 | 7,42 | 169/177 (95,5 %) | 12 | 3,78 | 3,78 | 2,56 | 5,32 |

Los idiomas de, es y fr se midieron sobre los primeros 100 clips de test por identificador como comprobacion de regresion; no se entrenaron. El autor advierte que el checkpoint (paso 1400) se selecciono tras observar los resultados en test, por lo que las cifras son optimistas; una ejecucion hermana seleccionada solo con un conjunto de desarrollo retenido obtuvo pl 5,99 / WER en numeral 8,07 / 88 % de tokens con digito / spam 6.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,8 GB en float32 para los 456 M de parametros; aproximadamente 0,5-1 GB con cuantizacion de 8 bits o GGUF Q5_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema por tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo, e incluso en CPU mediante GGUF.
- Opciones de despliegue: transformers (version main con soporte de Cohere Transcribe 2, probado en el commit `4d3c8dcf`), transcribe.cpp con GGUF Q5_K_M, y potencialmente vLLM o TGI si soportan la arquitectura (no confirmado).
- Latencia y throughput: no se publican cifras concretas; las mediciones de benchmark se realizaron en CPU con la ruta GGUF, lo que indica viabilidad en entornos sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER pl (FLEURS test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (dp997) | 456 M | no disponible | 5,82 | Apache-2.0 | Hugging Face, GGUF |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456 M | no disponible | 6,27 | Apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Whisper (referencia de normalizacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con Whisper u otros modelos ASR no se ha publicado en la informacion disponible; solo se emplea su normalizador de texto como referencia metodologica.

## Limitaciones y advertencias

- El checkpoint se selecciono observando los resultados en el conjunto de test de FLEURS, por lo que las metricas publicadas son optimistas; la ejecucion hermana seleccionada con dev set muestra un rendimiento inferior.
- El aumento de digitos conlleva mas digitos espurios: el spam pasa de 2 a 12, incluyendo tanto escritura correcta que la referencia deletrea como errores reales (por ejemplo, ordinales sin punto).
- Las convenciones de referencia difieren: el modelo sigue el estilo de FLEURS train ("2000 roku", "100 metrów") y no abreviaturas como "r." o "m.".
- Solo se entreno en polaco e ingles; otros idiomas se comportan como el modelo base segun mediciones limitadas y no se evaluaron de forma exhaustiva.
- Riesgo de alucinacion inherente a los modelos generativos de ASR, especialmente en audio ruidoso o con habla solapada.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que es un ajuste independiente no afiliado ni respaldado por Cohere.
- Requiere una version de transformers con soporte de Cohere Transcribe 2 (probado en main en el commit indicado), lo que puede limitar su uso en entornos con versiones fijas.
- El encoder y las cabezas de timestamps son identicos al modelo base, por lo que los errores de alineacion del base persisten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dp997/cohere-transcribe-2.0-nano-numerals
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo profesor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- GGUF para transcribe.cpp: https://huggingface.co/dp997/cohere-transcribe-2.0-nano-numerals-gguf
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
