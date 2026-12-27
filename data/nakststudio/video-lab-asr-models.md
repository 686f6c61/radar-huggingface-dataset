# NAKSTStudio/video-lab-asr-models

## Resumen

`NAKSTStudio/video-lab-asr-models` es un repositorio empaquetado de modelos de reconocimiento automático del habla (ASR) publicado por NAKSTStudio el 24 de diciembre de 2026. No contiene un único modelo entrenado por el autor, sino una colección de paquetes ZIP con pesos de distintos modelos de terceros (NVIDIA Parakeet, AI4Bharat IndicConformer, FunASR SenseVoice y variantes de Whisper) preparados para ejecutarse mediante el runtime k2-fsa/sherpa-onnx, con licencia Apache 2.0.

El repositorio resuelve el problema de distribución y licenciamiento: agrupa modelos ASR heterogéneos con sus licencias individuales documentadas (MIT, Apache 2.0, CC-BY-4.0, NVIDIA Open Model License, FunASR License v1.1) y los entrega en formato consumible por sherpa-onnx, un runtime ONNX de bajo consumo pensado para despliegue en CPU y dispositivos edge.

Su relevancia es acotada pero práctica: cubre ocho casos de uso lingüísticos (inglés, 25 idiomas europeos, CJK y Este asiático, hindi, bengalí y tres variantes de hinglish en alfabeto romano) en un único lugar, aunque el repositorio tiene 0 descargas, 0 likes y no publica pipeline, idiomas ni licencia en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos ONNX de terceros: CTC, TDT y Encoder-Decoder tipo Conformer/Whisper, segun el paquete) |
| Parametros totales | no disponible (varia por paquete; la distribucion completa ocupa 5.5 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se trata de modelos ASR, no de LLM; segmentacion de audio segun runtime) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones int8/fp32 pueden existir dentro de los ZIP, no documentado) |
| Idiomas soportados | Ingles, hindi, bengali, hinglish (alfabeto romano), CJK y Este asiatico (multilingue) y 25 idiomas europeos |
| Licencia | Mixta por paquete: Apache-2.0 (hinglish base, tooling sherpa-onnx), MIT (AI4Bharat), CC-BY-4.0 (Parakeet europeo), NVIDIA Open Model License (ingles unificado), FunASR Model Open Source License v1.1 (multilingue CJK/EN), no detallada para hinglish small y large |
| Formato de pesos | ONNX dentro de archivos ZIP (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y orquesta pesos preexistentes. El runtime declarado es **k2-fsa/sherpa-onnx** (Apache 2.0), un motor de inferencia ONNX que soporta arquitecturas ASR como CTC, Transducer (RNN-T/TDT) y Encoder-Decoder. Los paquetes corresponden a modelos de terceros:

- **`sensevoice-cjk-en.zip`**: SenseVoice, de FunASR, modelo multilingüe para CJK, inglés y otros idiomas asiáticos.
- **`english-unified-tdt.zip`**: modelo unificado de alta precisión de NVIDIA, presumiblemente basado en Parakeet con decodificación TDT.
- **`parakeet-europe-25.zip`**: Parakeet de NVIDIA entrenado para 25 idiomas europeos.
- **`hindi-indic-ctc.zip`** y **`bengali-indic-ctc.zip`**: IndicConformer de AI4Bharat, basados en Conformer con salida CTC.
- **`hinglish-roman-swift.zip`**, **`hinglish-roman-small.zip`** y **`hinglish-roman-large.zip`**: tres variantes de transcripción de hinglish en alfabeto romano; la "large" incluye la licencia de OpenAI Whisper, lo que indica una base derivada de Whisper.

No se documentan en la información disponible los conjuntos de entrenamiento, el número de horas de audio, el uso de datos sintéticos, ni procesos de ajuste fino o destilación realizados por NAKSTStudio. Tampoco se describen innovaciones técnicas propias.

## Capacidades

- Transcripción de voz a texto (ASR) para audio en inglés, hindi, bengalí, hinglish y 25 idiomas europeos.
- Reconocimiento multilingüe CJK e inglés mediante SenseVoice.
- Transcripción de hinglish (mezcla hindi-inglés) en alfabeto romano en tres tamaños (swift, small, large) para equilibrios diferentes de precisión y velocidad.
- Decodificación TDT de alta precisión para inglés (paquete `english-unified-tdt`).
- Integración con el ecosistema sherpa-onnx, que permite inferencia en CPU sin GPU.
- No se documentan capacidades de traducción, detección de idioma explícita, diarización de hablantes, puntuación o marcas de tiempo, aunque algunas podrían estar disponibles según el modelo de origen y el runtime.
- No es un modelo conversacional: no ofrece tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Transcripción de vídeo para aplicaciones de subtitulado**: dado que el repositorio se llama "video-lab-asr-models", encaja en pipelines que generan subtítulos automáticos para contenido en inglés y varios idiomas europeos, ejecutando sherpa-onnx en CPU de servidor.
- **Soporte móvil y edge multilingüe**: sherpa-onnx está diseñado para inferencia en dispositivos sin GPU; las cuantizaciones ONNX de tamaños pequeño/swift permiten integrar ASR en apps de Android, iOS o Raspberry Pi.
- **Atención al cliente en India**: los paquetes `hindi-indic-ctc`, `bengali-indic-ctc` y las tres variantes de hinglish cubren los idiomas más usados en centros de contacto indios, incluido el habla mixta hindi-inglés en alfabeto romano.
- **Transcripción de reuniones en Europa**: el paquete `parakeet-europe-25` permite transcribir grabaciones en 25 idiomas europeos con un único modelo, ideal para despliegues corporativos con usuarios de varios países.
- **Procesado por lotes en servidor**: con el paquete TDT de NVIDIA (`english-unified-tdt`) se puede construir un servicio de transcripción inglés de alta precisión ejecutado sobre GPUs NVIDIA y gestionado con sherpa-onnx o frameworks ONNX.
- **Investigación comparativa de modelos ASR**: la inclusión de licencias explícitas por paquete facilita el análisis de cumplimiento (MIT, CC-BY, NVIDIA Open Model) y la experimentación comparativa entre arquitecturas CTC, TDT y Whisper.
- **Aplicaciones educativas con contenido en Asia Oriental**: `sensevoice-cjk-en` habilita transcripciones de material en chino, japonés, coreano o inglés para plataformas de e-learning o archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye WER, CER, latencia ni comparativas cuantitativas de sus paquetes.

## Requisitos de hardware

- El repositorio completo ocupa 5.5 GB en disco; cada ZIP individual contiene un modelo, con tamaño no especificado en la documentación.
- Al estar en formato ONNX y soportar sherpa-onnx, los modelos son ejecutables en CPU, GPU compatible con ONNX Runtime y dispositivos edge.
- VRAM: no disponible. Con sherpa-onnx en CPU no requiere VRAM; con GPU, las necesidades dependen del modelo y la cuantización, no documentadas.
- GPU recomendadas: no disponible. Cualquier GPU compatible con ONNX Runtime o CUDA puede servir; no se aporta lista recomendada.
- Modelos pequeños (swift, variantes indic de AI4Bharat) previsiblemente caben en CPU y dispositivos de gama baja; los paquetes más grandes (Parakeet, Whisper-based large) serían los más exigentes.
- Despliegue: sherpa-onnx es la opción soportada explícitamente; ONNX Runtime como runtime subyacente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (sherpa-onnx pack) | Paquete ASR ONNX (multiarquitectura) | Inglés, 25 europeos, CJK, hindi, bengalí, hinglish | Mixta por paquete | Hugging Face (0 descargas, 0 likes) |
| NVIDIA Parakeet (directo) | ASR TDT | Inglés y multilingüe | NVIDIA Open Model License / CC-BY-4.0 | Via NVIDIA y Hugging Face |
| AI4Bharat IndicConformer | ASR Conformer CTC | Hindi, bengalí y otros indic | MIT | GitHub de AI4Bharat |
| FunASR SenseVoice | ASR multilingüe | CJK, inglés y otros | FunASR Model Open Source License v1.1 | ModelScope / FunASR |
| OpenAI Whisper | ASR Encoder-Decoder | ~99 idiomas | MIT | OpenAI y Hugging Face |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks propios que permitan comparar este paquete frente a los modelos de origen. La ventaja diferencial es la integración con sherpa-onnx y la documentación de licencias; la desventaja es el empaquetado propio con escasa visibilidad (0 descargas, sin pipeline declarado).

## Limitaciones y advertencias

- Los metadatos de Hugging Face no indican licencia ni idiomas; la información real figura en la model card y en los LICENSE incluidos en cada ZIP. Es imprescindible revisar esos archivos antes del uso comercial.
- Las variantes `hinglish-roman-small` y `hinglish-roman-large` no declaran una licencia concreta más allá de "See bundled LICENSE file(s)" y la referencia a OpenAI Whisper; verificar el cumplimiento es responsabilidad del usuario.
- Los modelos son de terceros: NAKSTStudio no aporta benchmarks ni pruebas propias de calidad; la precisión depende de los modelos de origen.
- Repositorio con 0 descargas, 0 likes y creado días antes de esta ficha: no hay evidencia de pruebas en producción ni comunidad.
- No se documenta el formato exacto interno de cada ZIP (nombre de archivos ONNX, cuantizaciones); la integración debe validarse empíricamente.
- Todos los modelos son de reconocimiento de habla, no de lenguaje: no realizan razonamiento, traducción ni generación de texto.
- Riesgo de alucinación de texto en transcripciones de audio ruidoso es intrínseco a los modelos ASR; no se documenta un control de confianza.
- El soporte de español depende de qué modelo incluya el español; `parakeet-europe-25` cubre 25 idiomas europeos pero no se explicita la lista.

## Enlaces

- Hugging Face: https://huggingface.co/NAKSTStudio/video-lab-asr-models
- Licencia FunASR (SenseVoice): https://raw.githubusercontent.com/modelscope/FunASR/main/MODEL_LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Licencia AI4Bharat IndicConformer: https://raw.githubusercontent.com/AI4Bharat/IndicConformerASR/master/LICENSE
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.txt
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- FunASR: https://github.com/modelscope/FunASR
- AI4Bharat IndicConformerASR: https://github.com/AI4Bharat/IndicConformerASR
