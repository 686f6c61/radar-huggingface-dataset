# Maximilian228/Geode-STT-indicconformer

## Resumen

Geode-STT-indicconformer es un paquete de reconocimiento automático del habla (ASR) en formato sherpa-onnx, derivado del modelo ai4bharat/indic-conformer-600m-multilingual de AI4Bharat. Lo publica el proyecto Geode (autor Maximilian228) para su aplicación Android homónima, que lo utiliza como motor de voz sin conexión. El modelo cubre nueve idiomas de la India y Pakistán: hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, panyabí y urdu.

Técnicamente es un transducer (RNN-T) NeMo convertido a sherpa-onnx: un encoder compartido, una red de predicción compartida y un joiner por idioma que toma su rebanada de 257 tokens de la cabeza compartida. Los pesos están cuantizados a int8 (QUInt8) y el repositorio ocupa 0,7 GB, lo que permite ejecución en CPU de portátil y en teléfonos de gama media: en un Redmi Note 9 Pro (Snapdragon 720G) carga en 5,5 s y alcanza un RTF de 0,161 con 4 hilos y 767 MB de RSS pico.

Su relevancia radica en ser un empaquetado listo para producción de un ASR multilingüe indio, con mediciones de WER publicadas por idioma y licencia MIT, pensado para despliegue offline en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (transducer RNN-T de NeMo) |
| Parametros totales | 600M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | int8 (QUInt8) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, pa, ur |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx por idioma) |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T basado en Conformer, el modelo base ai4bharat/indic-conformer-600m-multilingual (revisión 2a77d30503) de AI4Bharat. La conversión a sherpa-onnx reorganiza las partes ONNX de NeMo en un transducer NeMo de sherpa-onnx: un encoder compartido entre idiomas, una red de predicción compartida y un joiner independiente por idioma, cada uno correspondiente a su rebanada de 257 tokens de la cabeza compartida. Todos los pesos están cuantizados a int8 con el esquema QUInt8 habitual de sherpa-onnx.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO en la información proporcionada. La conversión se realizó con el script tools/stt/make_indic_sherpa.py del proyecto Geode.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en nueve idiomas: hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, panyabí y urdu.
- Ejecución en dispositivo (on-device) sin conexión a red, mediante sherpa-onnx.
- Inferencia en CPU, con soporte para múltiples hilos (medido con 4 hilos).
- Selección de idioma mediante el joiner correspondiente, sin recargar el encoder compartido.
- No se ha documentado soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo exclusivamente de transcripción de voz a texto.

## Casos de uso

- Dictado por voz en aplicaciones Android: integración como reconocedor en la app Geode para entrada de voz en el chat, conversación manos libres y lectura de respuestas, funcionando completamente offline gracias a los archivos ONNX int8 y al bajo consumo de memoria (767 MB pico medidos en un Snapdragon 720G).
- Transcripción de reuniones o notas de voz en dispositivos sin conectividad: el modelo procesa audio en local con un RTF de 0,161 en CPU de portátil, lo que permite transcribir clips de forma más rápida que en tiempo real sin depender de servicios en la nube.
- Subtitulado y accesibilidad en aplicaciones para usuarios de idiomas indios: al cubrir nueve idiomas con un único encoder compartido, una app puede ofrecer transcripción en hindi, tamil, telugu, etc. descargando solo el joiner y el vocabulario del idioma elegido.
- Procesamiento por lotes de audio en servidores con CPU: el formato sherpa-onnx y la cuantización int8 permiten desplegar transcripción masiva de grabaciones en máquinas sin GPU, con un footprint de 0,7 GB de disco.
- Investigación en ASR multilingüe de bajo recurso: el paquete sirve como punto de partida reproducible para evaluar el rendimiento del IndicConformer en los nueve idiomas con métricas de WER publicadas sobre FLEURS.
- Integración en asistentes de voz embebidos o dispositivos IoT: la combinación de ONNX int8, ejecución en CPU y carga en 5,5 s lo hace viable en hardware modesto donde no cabe un modelo mayor.

## Benchmarks y rendimiento

Error medido sobre el conjunto de test de FLEURS (normalizado: sin mayúsculas ni puntuación), con los archivos del paquete en sherpa-onnx sobre CPU de portátil, 30 enunciados por idioma:

| Idioma | Metrica | Error % | Enunciados |
|---|---|---|---|
| hi | WER | 10,26 | 30 |
| bn | WER | 14,52 | 30 |
| ta | WER | 28,57 | 30 |
| te | WER | 19,84 | 30 |
| mr | WER | 16,94 | 30 |
| gu | WER | 19,35 | 30 |
| kn | WER | 17,67 | 30 |
| pa | WER | 19,07 | 30 |
| ur | WER | 15,20 | 30 |

Rendimiento en teléfono (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 5,5 s |
| RTF (clip de 10 s) | 0,161 |
| RSS pico (VmHWM) | 767 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU con pesos int8. El repositorio completo ocupa 0,7 GB en disco.
- Memoria RAM: 767 MB de RSS pico medidos en un Snapdragon 720G con 4 hilos.
- GPU recomendadas: no disponibles; el despliegue documentado es en CPU (portátil y teléfono).
- Cabe en hardware consumer: sí, en teléfonos de gama media como el Redmi Note 9 Pro y en CPU de portátil; no se documenta ejecución en GPU.
- Opciones de despliegue: sherpa-onnx (formato nativo del paquete, CLI v2.0.1 documentada), integración en la app Android Geode. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF de 0,161 para clips de 10 s en Snapdragon 720G con 4 hilos; carga de 5,5 s. No se dispone de cifras de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-STT-indicconformer | 600M (base) | 9 idiomas indios | ONNX int8 (sherpa-onnx) | MIT | Hugging Face |
| ai4bharat/indic-conformer-600m-multilingual | 600M | Multilingüe indio | NeMo / ONNX | MIT | Hugging Face |
| Whisper (large-v3) | 1550M | Multilingüe amplio | safetensors / GGUF | MIT | Hugging Face |

El paquete Geode es un derivado cuantizado y empaquetado del IndicConformer de AI4Bharat; frente al original, añade la estructura de transducer sherpa-onnx con joiner por idioma y pesos int8 listos para móvil. Frente a Whisper large-v3, ofrece un tamaño menor (600M frente a 1550M), ejecución en CPU de móvil y cobertura específica de nueve idiomas indios, aunque no se dispone de comparación directa de WER entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de WER se midieron con solo 30 enunciados por idioma, por lo que la precisión real puede variar y la estimación tiene alta incertidumbre estadística.
- El tamil presenta el peor resultado (28,57 % de WER), notablemente superior al resto; conviene validar su calidad antes de usarlo en producción para ese idioma.
- No hay información sobre sesgos del modelo, datos de entrenamiento ni comportamiento ante acentos o ruido fuera del conjunto FLEURS.
- Riesgo de alucinación en transcripciones: como todo ASR, puede generar texto plausible en audio ruidoso o silencioso; no se han documentado mecanismos de mitigación.
- La cobertura lingüística se limita a los nueve idiomas listados; no se documenta soporte de otros idiomas ni de cambio de idioma dentro de una misma frase.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribución a AI4Bharat y al proyecto Geode indicada en la model card.
- El paquete está orientado a sherpa-onnx; su uso fuera de ese runtime requeriría adaptar los archivos ONNX.
- No se documentan requisitos de versión mínima de sherpa-onnx más allá de la v2.0.1 usada en las mediciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-indicconformer
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Aplicación Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
