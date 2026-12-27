# ChromaticaHPCV/Chromatica-Michael

## Resumen
Chromatica-Michael es un modelo de conversion de voz (voice conversion) basado en RVC v2, desarrollado por el usuario ChromaticaHPCV para su uso en el sistema Chromatica HPCV RT. No es un modelo de lenguaje, sino un modelo de sintesis/transformacion de voz que toma audio de entrada y lo convierte a la voz "Michael" a 48 kHz.

El modelo se obtiene por fine-tuning del modelo base Kokoro-82M de hexgrad (un TTS ligero de 82 millones de parametros), pero el artefacto publicado no contiene los pesos de Kokoro: contiene nuevos pesos RVC v2 (generador HiFi-GAN + indexado ContentVec) entrenados durante 250 epocas con Applio sobre 200 frases sinteticas generadas por Kokoro con la voz oficial `am_michael`.

Su relevancia es limitada y muy especifica: se trata de un fine-tune de nicho, sin descargas ni likes en el momento de la consulta, orientado a integrarse en el runtime Chromatica HPCV. Los datos de entrenamiento son 100 % sinteticos, lo que evita problemas de consentimiento de voz real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (generador HiFi-GAN + encoder ContentVec + indexado KMeans), derivada de Kokoro-82M |
| Parametros totales | No disponible (pesos publicados: 57.529.102 bytes en `Michael.pth`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible |
| Frecuencia de muestreo | 48 kHz |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) + `.index` (indice KMeans, 31.588.619 bytes) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | hexgrad/Kokoro-82M |
| Entrenamiento | 250 epocas con Applio, RVC v2 48 kHz pretrained |
| Index | 10.000 vectores (Applio, KMeans) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura estandar de RVC v2 a 48 kHz: un encoder de contenido ContentVec extrae representaciones foneticas del audio de entrada, un generador HiFi-GAN reconstruye la forma de onda objetivo y un indice KMeans (`Michael.index`, 10.000 vectores) ayuda a recuperar el timbre. El checkpoint `Michael.pth` ocupa unos 57,5 MB.

El entrenamiento parte de los pesos preentrenados RVC v2 de 48 kHz de Applio y se ejecuta durante 250 epocas. Los datos son exclusivamente 200 frases en ingles (15 minutos y 36 segundos) sintetizadas con Kokoro-82M y su voz `am_michael`, ambas publicadas por hexgrad bajo Apache 2.0. No se ha usado ninguna grabacion de persona real. No se documenta RLHF, DPO ni otros ajustes por preferencia.

## Capacidades
- Conversion de voz hacia el timbre "Michael" a 48 kHz.
- Funciona como modelo de voice conversion, no como TTS: requiere audio de entrada.
- Extraccion de contenido fonetico mediante ContentVec (preserva el contenido del habla original, cambia el timbre).
- Uso previsto con el runtime Chromatica HPCV RT.
- Solo ingles.
- No dispone de tool calling, agentes, razonamiento, vision, audio multitarea ni modo thinking.
- Soporte multilingue: no disponible (solo `en`).

## Casos de uso
- Integracion en Chromatica HPCV RT: sustituir o ampliar las voces disponibles del runtime usando los pesos `Michael.pth` y `Michael.index`.
- Prototipado de voice conversion en local: probar la voz en pipelines RVC v2 sin depender de voz humana grabada ni implicaciones de consentimiento.
- Investigacion sobre modelos de voz sintetica: comparar la calidad de un RVC entrenado solo con audio TTS frente a uno entrenado con grabaciones reales.
- Experimentos de clonacion de timbre controlada: usar el modelo como referencia de hasta donde llega un fine-tune con 15 minutos de audio sintetico y 250 epocas.
- Telefonia/doblaje interno en pruebas de laboratorio con la licencia permisiva Apache 2.0.
- Demo de fine-tuning reproducible: replicar el pipeline Kokoro-82M + Applio con la misma configuracion, ya que el autor documenta la receta completa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentacion; el checkpoint pesa ~57 MB, por lo que la huella en inferencia RVC v2 suele ser reducida.
- GPU recomendadas: no disponibles en la documentacion; para RVC v2 a 48 kHz conviene una GPU con soporte CUDA, aunque no se especifica un modelo concreto.
- Cabe en GPU de consumo: previsiblemente si, pero no confirmado en la documentacion.
- Opciones de despliegue: no disponibles; se menciona Chromatica HPCV RT y el entrenamiento con Applio, pero no se listan backends de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de voz RVC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Tamano | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Chromatica-Michael | RVC v2 voice conversion | ~57 MB de pesos | Ingles | Apache 2.0 | Entrenado solo con audio sintetico de Kokoro `am_michael` |
| Kokoro-82M (hexgrad) | TTS | 82 M parametros | Multiidioma (segun el modelo original) | Apache 2.0 | Modelo base del que se sintetizo el audio de entrenamiento; no es voice conversion |
| Otros checkpoints RVC v2 en Hugging Face | RVC voice conversion | Variable | Variable | Variable | No disponible informacion fiable en la consulta |
| Applio RVC v2 pretrained | RVC v2 base | No disponible | Multiidioma | Segun Applio | Pesos preentrenados usados como punto de partida |

## Limitaciones y advertencias
- Es un modelo de conversion de voz, no de lenguaje: no genera texto, no razona y no tiene contexto linguistico.
- Solo trabaja con ingles; el rendimiento en otros idiomas no esta documentado.
- El timbre se entreno sobre 15 minutos de voz sintetica; puede presentar artefactos o menor naturalidad que modelos entrenados con voz real.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si puede producir contenido hablado mal reconstruido o artefactos de audio.
- Momento de la consulta con 0 descargas y 0 likes: no existe validacion comunitaria ni evaluaciones independientes disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el uso del runtime Chromatica HPCV RT sea compatible.
- El autor declara explicitamente que no esta afiliado a hexgrad ni al proyecto Kokoro.
- No hay garantias de latencia, calidad percibida ni compatibilidad fuera del ecosistema RVC/Applio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ChromaticaHPCV/Chromatica-Michael
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Applio: https://github.com/IAHispano/Applio
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
