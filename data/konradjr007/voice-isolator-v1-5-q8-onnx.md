# konradjr007/voice-isolator-v1.5-q8-ONNX

## Resumen

Voice Isolator v1.5 Q8 ONNX es una exportación comunitaria a ONNX Runtime del modelo Voice Isolator v1.5 de Inworld AI, un denoiser neuronal que opera en el dominio STFT para aislar voz en primer plano a 48 kHz de ancho de banda completo. Lo publica el usuario konradjr007 (no es una release oficial de Inworld) y su objetivo es ofrecer una versión ejecutable sin PyTorch, cuantizada a 8 bits, de 93 MB, pensada para inferencia en CPU mediante `onnxruntime`.

El modelo resuelve un problema concreto de ingeniería de audio: la supresión de ruido y la separación de voz en grabaciones reales, pero no como un simple filtro espectral, sino mediante una red neuronal que recibe el tensor de partes real e imaginaria de un STFT de 48 kHz (`[1, 1025, 201, 2]`, float32, ventana de 2,0 s) y devuelve el STFT limpio con la misma forma. La cuantización elegida es de 8 bits con `MatMulNBits-8bit-block32`, y no de 4 bits, porque el autor midió una distorsión severa de la fase STFT compleja con 4 bits (similitud coseno de 0,419 frente a FP32).

Su relevancia actual es de infraestructura: un modelo de 93 MB que cabe en CPU y puede integrarse en pipelines de audio sin GPU, con una fidelidad verificada frente al FP32 de 0,989 de similitud coseno y 16,64 dB de SNR en una ventana de 2,0 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser neuronal en dominio STFT (red de transformador de espectrograma complejo; arquitectura interna no disponible) |
| Parametros totales | No disponible (tamaño del fichero ONNX Q8: 93 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de proceso de 2,0 s a 48 kHz con solapamiento y suma (overlap-add) |
| Tipos de cuantizacion | 8 bits, `MatMulNBits-8bit-block32` (se descartó 4 bits por distorsión de fase) |
| Idiomas soportados | No disponible (procesa audio; independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q8.onnx`) + `stft_config.json` con parámetros STFT |

## Arquitectura y entrenamiento

El artefacto es un export a ONNX Runtime del checkpoint oficial en PyTorch de `inworld/voice-isolator-v1.5`. La operación es de audio a audio: se calula un STFT a 48 kHz (`n_fft`, `hop_length`, `win_length` definidos en `stft_config.json`), se ensambla el tensor `spec_ri` con partes real e imaginaria de forma `[1, 1025, 201, 2]` en float32 (201 tramas por 2,0 s de audio), se pasa por el grafo ONNX y se obtiene `clean_spec_ri` de idéntica forma, que se reconstruye con iSTFT. El procesamiento de audio largo requiere troceado con solapamiento y suma.

No hay información sobre el conjunto de entrenamiento, número de tokens de audio, composición del dataset ni uso de RLHF/DPO por parte del autor original en la información disponible. El detalle técnico relevante de esta publicación es la cuantización: el autor midió que 4 bits degrada la fase compleja del STFT hasta una similitud coseno de 0,419 respecto a FP32, por lo que fijó 8 bits con bloques de 32 (`MatMulNBits-8bit-block32`) para preservar la fase.

## Capacidades

- Supresión de ruido y aislamiento de voz en primer plano sobre audio de 48 kHz de ancho de banda completo.
- Procesamiento en el dominio frecuencial complejo (preserva información de fase, no solo magnitud), lo que evita artefactos típicos de máscaras de magnitud.
- Audio a audio con ventana de 2,0 s; admite audio más largo mediante solapamiento y suma.
- Ejecución en CPU con `onnxruntime` (`CPUExecutionProvider`), sin dependencia de PyTorch.
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multimodales más allá del audio de entrada/salida.
- No hay modo "thinking" ni modos de razonamiento; no aplica etiqueta think.

## Casos de uso

- Limpieza de audio para llamadas y videoconferencias: el denoiser opera sobre ventanas de 2,0 s y puede aplicarse en flujo continuo por solapamiento y suma, reduciendo ruido de fondo en grabaciones de 48 kHz.
- Postproducción de voz para pódcast y locuciones: se procesa una pista de voz completa a ancho de banda completo (48 kHz) para reactivar la voz en primer plano frente a ruido de sala o tráfico.
- Preprocesado para ASR: eliminar ruido antes de pasar el audio a sistemas de reconocimiento de voz reduce errores en entornos con reverberación o ruido de fondo.
- Transcripción y diarización en producción: integrar el grafo ONNX en un pipeline de ingestión que normaliza el audio de entrada antes de segmentar y transcribir.
- Procesado en el dispositivo o en servidor sin GPU: al ser un modelo de 93 MB ejecutable en CPU con `onnxruntime`, encaja en microservicios de audio de bajo coste o en equipos sin acelerador.
- Aplicaciones de accesibilidad y telecomunicaciones: aislar al hablante de un entorno ruidoso antes de la transmisión o de la activación por voz.
- Limpieza de grabaciones jurídicas o de investigación: mejorar la inteligibilidad de material grabado con ruido antes de su análisis o almacenamiento.

## Benchmarks y rendimiento

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. La única métrica de calidad publicada es la verificación de la cuantización frente al FP32:

| Metrica | Valor |
|---|---|
| Similitud coseno Q8 vs FP32 (forma de onda reconstruida) | 0,989354 |
| SNR Q8 vs FP32 | 16,64 dB |
| NaN/Inf en la salida | No |
| Similitud coseno de fase con cuantización 4 bits (descartada) | 0,419 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está validado sobre CPU con `onnxruntime`, lo que sugiere que la inferencia en memoria es de escala muy reducida (del orden del centenar de MB).
- Tamaño en disco: 93 MB para `onnx/model_q8.onnx` más `stft_config.json` (<1 KB); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no disponible en la información; el autor solo documenta ejecución en CPU.
- Consumer GPU: no aplica de forma específica; al ser un modelo de 93 MB, cabe en cualquier GPU, pero no hay datos de rendimiento en GPU publicados.
- Opciones de despliegue: `onnxruntime` (validado con `CPUExecutionProvider`); otros runtimes ONNX no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato / tamaño | Frecuencia y ventana | Licencia | Datos clave |
|---|---|---|---|---|---|
| konradjr007/voice-isolator-v1.5-q8-ONNX | Export Q8 ONNX de denoiser STFT | ONNX, 93 MB | 48 kHz, 2,0 s | Apache-2.0 | Similitud coseno 0,989 frente a FP32 |
| inworld/voice-isolator-v1.5 | Modelo original (PyTorch) | PyTorch, tamaño no disponible | 48 kHz, 2,0 s | Apache-2.0 | Referencia oficial; base de esta exportación |
| Alternativas de supresión de ruido ONNX (p. ej. modelos tipo denoiser espectral) | — | — | — | — | No disponible en la información proporcionada |

## Limitaciones y advertencias

- No es una release oficial de Inworld AI; es una exportación comunitaria y externalización de la cuantización realizada por konradjr007. Para producción conviene validarla frente al checkpoint PyTorch original.
- La cuantización introduce una pérdida medible: 0,989 de similitud coseno y 16,64 dB de SNR frente a FP32 en audio de prueba; no hay validación sobre dataset representativos más amplios.
- El 4 bits no debe usarse: distorsiona la fase compleja del STFT (similitud 0,419).
- El modelo está pensado para voz en primer plano; su comportamiento con música, múltiples hablantes o ruido extremo no está documentado.
- Requiere respetar exactamente los parámetros STFT de `stft_config.json`; usar otros valores de `n_fft`, `hop_length` o `win_length` invalida la entrada esperada.
- El procesamiento de audio mayor de 2,0 s exige una estrategia de solapamiento y suma propia; no se documenta configuración recomendada de solape.
- Limitaciones de idioma: no disponibles; el modelo no depende del idioma, pero no hay evaluación multilingüe.
- No se documentan sesgos ni análisis de robustez; riesgo de artefactos en condiciones fuera de distribución.
- Licencia Apache-2.0: permite uso comercial siempre que se mantengan los avisos de licencia y atribución a Inworld AI y al autor de la exportación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konradjr007/voice-isolator-v1.5-q8-ONNX
- Modelo base: https://huggingface.co/inworld/voice-isolator-v1.5
- GitHub del proyecto original: https://github.com/inworld-ai/voice-isolator
