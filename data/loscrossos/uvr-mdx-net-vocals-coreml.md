# loscrossos/uvr-mdx-net-vocals-coreml

## Resumen
uvr-mdx-net-vocals-coreml es una conversión a CoreML (formato `.mlpackage`, ML Program) del modelo de separación de fuentes y aislamiento de voz `UVR-MDX-NET-Voc_FT`, originalmente publicado en el ecosistema Ultimate Vocal Remover (UVR) bajo licencia MIT. El autor de la conversión es elcrossos, que publica dos variantes en precisión FP16 y FP32 optimizadas para ejecutarse en dispositivos Apple, incluyendo iPhone con 4 GB de RAM como el iPhone 13 mini, iPad y macOS con Apple Silicon.

El modelo resuelve un problema concreto: separar pistas vocales e instrumentales a partir de una mezcla musical en estéreo a 44,1 kHz, manteniendo compatibilidad exacta con el contrato tensorial y de STFT de UVR (n_fft = 7680, hop_length = 1024, chunks de 261.120 muestras). La relevancia actual reside en que permite llevar un separador de voz de calidad de estudio a entornos 100% locales y sin conexión en el ecosistema Apple, algo poco habitual dado que la mayoría de modelos de separación se despliegan solo vía ONNXRuntime o Python.

La arquitectura subyacente es MDX-Net (una red convolucional/transformer especializada en separación espectral) operando sobre espectrogramas STFT complejos de cuatro canales, no sobre la forma de onda bruta. El repositorio ocupa 0,2 GB y las variantes comprimidas pesan 30 MB (FP16) y 59 MB (FP32), lo que facilita su inclusión en apps iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDX-Net (separador espectral sobre STFT complejo, 4 canales [L_re, L_im, R_re, R_im]) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de chunk de 261.120 muestras (~5,92 s) |
| Tipos de cuantizacion | FP16 y FP32 (variantes .mlpackage) |
| Idiomas soportados | no aplica (modelo de audio; no disponible) |
| Licencia | MIT |
| Formato de pesos | CoreML ML Program (.mlpackage y .mlpackage.zip) |
| Muestreo | 44.100 Hz estéreo |
| STFT | n_fft = 7680, hop_length = 1024, ventana Hann periódica, center = True, pad_mode = "reflect", normalized = False |
| Entrada | `spectrogram` Float32 [1, 4, 3072, 256] (primeros 3.072 de 3.841 bins) |
| Salida | `vocals_spec` Float32 [1, 4, 3072, 256]; instrumental = mix - vocals; ganancia de compensación 1.021 |
| MD5 de referencia UVR | 77d07b2667ddf05b9e3175941b4454a0 |

## Arquitectura y entrenamiento
El modelo original `UVR-MDX-NET-Voc_FT` pertenece a la familia MDX-Net, diseñada específicamente para separación de fuentes musicales en el dominio de la frecuencia. El procesado no opera sobre la onda temporal, sino sobre una representación STFT compleja de cuatro canales que mantiene partes real e imaginaria por cada canal estéreo. Esta conversión preserva exactamente los parámetros de STFT del modelo original (n_fft = 7680, hop_length = 1024, ventana Hann periódica, `center = True`, `pad_mode = reflect`, sin normalización) para garantizar la compatibilidad numérica.

El flujo de inferencia trabaja por chunks de 261.120 muestras (256 - 1 multiplicado por 1024, aproximadamente 5,92 s): se fragmenta la mezcla, se calcula el STFT, se alimentan los primeros 3.072 bins al modelo, se reconstruye la pista vocal mediante iSTFT tras rellenar con ceros los bins restantes y aplicar un factor de ganancia de 1.021. La instrumental se obtiene por sustracción (`Mix - Vocals`). La conversión habilita la aceleración de Apple mediante `vDSP_DFT_zrop` para la STFT.

No se han publicado en la información disponible datos sobre composición del dataset de entrenamiento, número de tokens/audios, ni si hubo ajuste con RLHF o DPO (no aplica al tratarse de un modelo de separación, no de lenguaje). El autor documenta métricas de fidelidad de la conversión frente a ONNXRuntime: SNR de 43,42 dB para FP16 y 122,05 dB (bit-exacto) para FP32.

## Capacidades
- Separación de voz e instrumental a partir de mezclas musicales estéreo a 44,1 kHz.
- Aislamiento de pista vocal (output `vocals_spec`) y obtención de la instrumental por sustracción.
- Ejecución local en dispositivo, sin red, en iOS 18+ y macOS.
- Compatibilidad con Apple Silicon y aceleración de STFT mediante vDSP.
- Modelo de tamaño reducido: 30 MB (FP16) / 59 MB (FP32) en archivo zip.
- Funcionamiento predeterminado dentro de apps iOS (por ejemplo, mencionado el caso de SingerTunor).
- No incluye tool calling, agentes, capacidades multimodales, ni generación de texto.

## Casos de uso
- Aplicaciones de karaoke en iOS: el usuario carga una canción y la app ejecuta el modelo en el dispositivo para obtener la instrumental; la ventana de chunk de ~5,92 s permite procesar en streaming sin salir del dispositivo.
- Extracción de voz para edición en móvil: útil en apps de grabación o covers que necesitan limpiar o aislar la voz original antes de mezclarla con nuevas pistas.
- Herramientas de DJ en iPad: separación en tiempo casi real de voces e instrumentales para mashups y transiciones, aprovechando las variantes FP16 de bajo consumo.
- Procesado por lotes en macOS: bibliotecas musicales grandes se pueden procesar offline con la variante FP32 bit-exacta como referencia de estudio.
- Integración en pipelines de audio para podcasting: limpieza de fondos musicales en grabaciones de voz.
- Investigación sobre separación de fuentes: el contrato STFT exacto (MD5 de referencia) permite validar reproducibilidad frente al modelo UVR original en Python/ONNXRuntime.
- Aplicaciones de accesibilidad o transcripción previa: aislar la voz para mejorar la precisión de transcripción o subtitulado automático posterior.

## Benchmarks y rendimiento
El autor proporciona el SNR de la conversión CoreML frente a ONNXRuntime en audio real (STFT):

| Variante | Precisión | Tamaño sin comprimir | Tamaño zip | SNR vs ONNXRuntime |
|---|---|---|---|---|
| UVR_MDX_NET_Voc_FT_fp16.mlpackage | FP16 | 32 MB | 30 MB | 43,42 dB |
| UVR_MDX_NET_Voc_FT_fp32.mlpackage | FP32 | 64 MB | 59 MB | 122,05 dB (bit-exacto) |

No se han publicado resultados de benchmarks de calidad de separación (SDR, SIR, SAR) en la información disponible.

## Requisitos de hardware
- Ejecutable en iPhone con 4 GB de RAM (probado según el autor en iPhone 13 mini), iPad y macOS con Apple Silicon.
- Huella de memoria baja: la variante FP16 está pensada para telefonos de 4 GB de RAM; FP32 para iPad, iPhone Pro y Mac.
- No requiere GPU dedicada tipo NVIDIA; se ejecuta en la Neural Engine / GPU de Apple según disponibilidad.
- Despliegue: CoreML ML Program (`.mlpackage`), cargable directamente desde iOS 18+ / macOS; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplica).
- Latencia y throughput: no disponible. El chunk de ~5,92 s es la unidad natural de procesamiento; no se reportan cifras de tiempo por chunk.

## Comparativa con modelos similares
No se han publicado modelos comparables en la información disponible. El modelo es una reempaquetado del UVR-MDX-NET-Voc_FT original (ONNXRuntime) y no se ofrecen comparativas frente a Demucs, Spleeter u otros separadores en la model card. Como referencia de la misma familia:

| Modelo | Formato | Tamaño | Licencia | Plataforma objetivo |
|---|---|---|---|---|
| uvr-mdx-net-vocals-coreml (FP16) | CoreML | 30 MB (zip) | MIT | iOS / macOS / Apple Silicon |
| uvr-mdx-net-vocals-coreml (FP32) | CoreML | 59 MB (zip) | MIT | iPad / iPhone Pro / Mac |
| UVR-MDX-NET-Voc_FT original | ONNXRuntime | no disponible | MIT | Python / escritorio |

## Limitaciones y advertencias
- Modelo de separación de audio; no es un LLM ni un modelo multimodal, por lo que no genera texto, código ni puede hacer razonamiento simbólico.
- La conversión está restringida al ecosistema Apple (iOS 18+, macOS). No es ejecutable directamente en Linux/Windows sin herramientas adicionales.
- El SNR de la variante FP16 frente a ONNXRuntime es de 43,42 dB, no bit-exacto; para usos de referencia de estudio se recomienda FP32.
- Solo se procesa audio estéreo a 44,1 kHz con parámetros STFT fijos; material mono, a otra frecuencia de muestreo o con un contrato STFT distinto requiere remuestreo o preprocesado.
- No se han documentado sesgos, alucinaciones ni riesgos específicos en la información disponible; como todo separador de fuente, puede producir artefactos (voz residual en la instrumental o sangrado instrumental en la voz) en mezclas muy comprimidas o con coros densos.
- Licencia MIT: uso comercial permitido siempre que se mantenga la atribución a Ultimate Vocal Remover (Anjok07 / aufr33) y el aviso de copyright.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-28; la madurez y el mantenimiento de la conversión no están contrastados por la comunidad.
- El autor menciona integración con SingerTunor, pero no se detalla si el modelo se puede cargar tal cual en apps de terceros sin adaptación del pipeline de STFT.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/loscrossos/uvr-mdx-net-vocals-coreml
- Descarga FP16 (zip): https://huggingface.co/loscrossos/uvr-mdx-net-vocals-coreml/resolve/main/UVR_MDX_NET_Voc_FT_fp16.mlpackage.zip
- Descarga FP32 (zip): https://huggingface.co/loscrossos/uvr-mdx-net-vocals-coreml/resolve/main/UVR_MDX_NET_Voc_FT_fp32.mlpackage.zip
- Proyecto original Ultimate Vocal Remover (Anjok07 / aufr33): no se ha proporcionado URL en la información disponible.
- Otros enlaces (paper, blog, demo, repositorio del autor): no disponibles.
