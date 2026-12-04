# MarionAnge/moore-traduction-onnx

## Resumen

Mooré Traduction ONNX es un paquete de modelos convertidos a formato ONNX e int8 que da soporte a una aplicación Android de traducción vocal Mooré-francés que funciona sin conexión. El repositorio, publicado por MarionAnge, no contiene modelos originales: agrupa conversiones de cinco modelos de terceros (dos variantes de Whisper-small, NLLB-200 destilado de 600M con un adaptador LoRA, y MMS-TTS para mooré) junto con tres voces Piper para francés y datos de espeak-ng. El tamaño total del repositorio es de 1,7 GB.

El problema que resuelve es práctico: empaquetar un pipeline completo de reconocimiento de voz, traducción y síntesis de voz para un par de idiomas de bajos recursos (mooré, `mos`, y francés, `fr`) en un formato que pueda ejecutarse en un dispositivo móvil sin conexión. La conversión a ONNX con cuantización int8 reduce el peso y permite inferencia local, algo relevante para contextos con conectividad limitada.

La relevancia técnica es doble: por un lado, demuestra un patrón de despliegue de extremo a extremo (ASR → MT → TTS) sobre ONNX; por otro, expone las limitaciones reales de los modelos de origen, en particular la baja calidad de la dirección francés → mooré (BLEU 3,1; chrF++ 22) y la falta de validación por hablantes nativos de la voz sintética en mooré. La licencia es "otra" (`licences-par-dossier`), con varios componentes bajo CC BY-NC 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogéneo: Whisper-small (ASR, encoder-decoder transformer), NLLB-200 destilado 600M (traducción, transformer encoder-decoder) con LoRA fusionado, MMS-TTS (síntesis, VITS) y voces Piper |
| Parametros totales | Whisper-small: no disponible en la información; NLLB-200 destilado: 600M; MMS-TTS: no disponible; voces Piper: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX quantized) para Whisper y NLLB; voces Piper en formato sherpa-onnx |
| Idiomas soportados | Mooré (`mos`) y francés (`fr`) |
| Licencia | `other` / `licences-par-dossier`; componentes bajo CC BY-NC 4.0, Apache 2.0, CC BY 4.0, CC BY-SA 4.0 y GPL 3.0 |
| Formato de pesos | ONNX (int8); decodificadores, vocabularios y embeddings en formato propio de la aplicación; voces en formato sherpa-onnx |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos, sino que convierte y cuantiza artefactos existentes. Whisper-small se exporta con encoder y decodificador en ONNX int8, dejando los filtros mel y el vocabulario en archivos separados. NLLB-200 destilado de 600M se publica con el adaptador LoRA de mooré fusionado en los pesos, exportado a ONNX int8, con la tabla de embeddings separada y el vocabulario SentencePiece exportado aparte. La voz mooré de MMS se exporta a ONNX para sherpa-onnx, y las voces francesas (Siwis, Jessica y Pierre) junto con los datos de espeak-ng se toman de las distribuciones de sherpa-onnx.

No se documentan detalles de entrenamiento propios (número de tokens, composición del dataset, RLHF/DPO) porque el autor no entrena: hereda el entrenamiento de los modelos de origen. La innovación destacable es de ingeniería de despliegue: fusión de LoRA en pesos, cuantización int8 y separación de componentes (embeddings, vocabulario, filtros mel) para reducir el tamaño en dispositivo. Los archivos no se cargan directamente con `transformers` ni `optimum`, ya que siguen un formato propio de la aplicación.

## Capacidades

- Reconocimiento automático de voz en mooré (Whisper-small afinado).
- Reconocimiento automático de voz en francés (Whisper-small afinado sobre Common Voice 11).
- Traducción mooré → francés y francés → mooré con NLLB-200 destilado de 600M más LoRA.
- Síntesis de voz en mooré (MMS-TTS) y en francés (voces Piper Siwis, Jessica y Pierre).
- Funcionamiento completamente sin conexión tras la descarga inicial de los modelos.
- Procesamiento de fonemas para las voces francesas mediante datos de espeak-ng.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio de entrada más allá del ASR.

## Casos de uso

- Traducción de voz presencial mooré-francés: la aplicación captura audio en mooré, lo transcribe con Whisper y lo traduce con NLLB, permitiendo comunicación básica en entornos sin conectividad.
- Interpretación en puntos de atención sanitaria o administrativa en zonas rurales de Burkina Faso: el pipeline local evita depender de red, aunque el autor advierte que no sirve para uso médico ni jurídico.
- Educación y alfabetización: lectura en voz alta de textos franceses con las voces Piper y de textos en mooré con MMS-TTS para materiales didácticos.
- Investigación lingüística de bajos recursos: el paquete sirve como referencia reproducible de un pipeline ASR-MT-TTS para `mos`, útil para medir calidad y detectar carencias.
- Prototipado de aplicaciones móviles offline: el formato ONNX int8 y la separación de componentes facilitan integrar el pipeline en apps Android con recursos limitados.
- Evaluación de calidad de traducción automática en pares de bajos recursos: los datos de BLEU 3,1 y chrF++ 22 en francés → mooré permiten usarlo como línea base a superar.
- Demostración de conversión de modelos: sirve de ejemplo práctico de fusión de LoRA, exportación ONNX y cuantización int8 para otros equipos.

## Benchmarks y rendimiento

La model card solo aporta métricas de calidad de traducción para la dirección francés → mooré:

| Metrica | Valor | Direccion |
|---|---|---|
| BLEU | 3,1 | francés → mooré |
| chrF++ | 22 | francés → mooré |

No se han publicado resultados de benchmarks de ASR (WER), de TTS (MOS) ni de la dirección mooré → francés en la información disponible. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de componentes, Whisper-small int8 (~294 MB por variante) y NLLB-600M int8 (~895 MB) caben en GPUs de consumo con 4-6 GB, aunque el destino real es CPU móvil.
- GPU recomendadas: no disponibles; el diseño apunta a ejecución en dispositivo Android (CPU/NNAPI) más que a servidor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx; los archivos no se cargan con `transformers` ni `optimum` por su formato propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mooré Traduction ONNX (este) | NLLB 600M + Whisper-small + MMS-TTS | no disponible | mos, fr | `other` (CC BY-NC 4.0 y otras) | ONNX int8 |
| facebook/nllb-200-distilled-600M | 600M | no disponible en la información | 200 idiomas | CC BY-NC 4.0 | safetensors / PyTorch |
| Rekin226/nllb-600M-moore-lora-v0 | 600M + LoRA | no disponible | mos, fr (probable) | CC BY-NC 4.0 | safetensors / PyTorch |
| OpenAI Whisper-small | no disponible | no disponible | multilingüe | MIT (modelo original) | PyTorch / ONNX |

La comparativa se limita a los modelos de origen citados; no se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La dirección francés → mooré tiene calidad baja (BLEU 3,1; chrF++ 22) y un estilo a menudo religioso; requiere revisión por un hablante nativo.
- La voz mooré no ha sido validada por un hablante nativo y la letra `h`, ausente de su vocabulario, se ignora.
- No apto para uso médico, jurídico ni de seguridad.
- Uso no comercial únicamente: varios componentes están bajo CC BY-NC 4.0 y el conjunto no puede emplearse comercialmente.
- Licencias mixtas por carpeta (CC BY-NC 4.0, Apache 2.0, CC BY 4.0, CC BY-SA 4.0, GPL 3.0); es necesario revisar cada componente antes de redistribuir.
- Los autores de los modelos originales no están asociados a estas conversiones.
- Los archivos no se cargan directamente con `transformers` ni `optimum`; su formato es específico de la aplicación.
- Riesgo de alucinación y errores de transcripción inherentes a Whisper-small y NLLB, no cuantificados en la información disponible.
- Cobertura lingüística limitada a mooré y francés; no se documenta soporte de otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarionAnge/moore-traduction-onnx
- Licencias del repositorio: https://huggingface.co/MarionAnge/moore-traduction-onnx#licences
- Modelo base ASR mooré: https://huggingface.co/Rekin226/whisper-small-moore-v0
- Modelo base ASR francés: https://huggingface.co/bofenghuang/whisper-small-cv11-french
- Modelo base de traducción: https://huggingface.co/facebook/nllb-200-distilled-600M
- Adaptador LoRA mooré: https://huggingface.co/Rekin226/nllb-600M-moore-lora-v0
- Modelo base TTS mooré: https://huggingface.co/facebook/mms-tts-mos
- Voces Piper: https://github.com/rhasspy/piper
- Corpus SIWIS: https://datashare.is.ed.ac.uk/handle/10283/2353
- Corpus UPMC Pierre: https://github.com/marytts/upmc-pierre-data
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Voces sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
- Paper NLLB: NLLB Team et al., *No Language Left Behind: Scaling Human-Centered Machine Translation*, 2022
- Paper MMS: Pratap et al., *Scaling Speech Technology to 1,000+ Languages*, 2023
- Paper Whisper: Radford et al., *Robust Speech Recognition via Large-Scale Weak Supervision*, 2022
