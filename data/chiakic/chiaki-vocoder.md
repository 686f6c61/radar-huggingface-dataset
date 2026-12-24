# chiakic/chiaki-vocoder

## Resumen

Chiaki-Vocoder es un vocoder NSF-HiFiGAN entrenado desde cero por Chiaki.C (usuario chiakic) que convierte representaciones de mel y frecuencia fundamental (f0) en forma de onda de audio, orientado a síntesis de voz cantada. Implementa la misma interfaz que los vocoders comunitarios de OpenVPI a 44,1 kHz y 128 bins, por lo que funciona como reemplazo directo en DiffSinger y OpenUtau sin cambios en el pipeline.

Su relevancia principal es la licencia: muchos vocoders de la comunidad de síntesis cantada tienen licencias solo para uso no comercial, mientras que este se publica bajo Apache-2.0, permitiendo uso comercial, ajuste fino y redistribución. La versión actual es 2026.12.2 y el repositorio ocupa 2,1 GB con pesos en formato ONNX y checkpoints de PyTorch.

La limitación más importante es que la mayor parte de los datos de entrenamiento proviene de la propia voz femenina del autor, por lo que otras voicebanks, especialmente masculinas o con timbres muy distintos, pueden sonar peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSF-HiFiGAN (vocoder generativo neuronal con fuente sinusoidal, mel + f0 a waveform) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio frame a frame; entrada mel [1, T, 128]) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (es un vocoder independiente del idioma; la model card menciona canciones demo en 28 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (inferencia), CKPT (generador y discriminadores para fine-tuning) |

## Arquitectura y entrenamiento

El modelo es un vocoder NSF-HiFiGAN que toma como entrada un espectrograma mel en escala logarítmica natural de 128 bins (float32, [1, T, 128]) y una curva de f0 en Hz (float32, [1, T]), y produce una forma de onda float32 de longitud T × 512. La configuración mel es de 44,1 kHz, hop 512, ventana y FFT de 2048, rango 40–16000 Hz y escala slaney, idéntica a la de los vocoders comunitarios de OpenVPI a 44,1 kHz.

El entrenamiento se realizó desde cero con datos propios del autor (su voz femenina), VocalSet (CC BY 4.0) y NIT SONG070 F001 (CC BY 3.0). El coste de cómputo declarado es de aproximadamente 230 horas de GPU en la nube. El código de entrenamiento procede de openvpi/SingingVocoders (MIT) y el discriminador CQT está adaptado de Amphion (MIT). Se distribuyen checkpoints con generador y discriminadores (`_GD.ckpt`) para fine-tuning, además de la configuración de la etapa final de entrenamiento.

Las versiones 2026.12.1 y 2026.12.2 son ajustes finos sucesivos sobre 2026.11.1 orientados a reducir artefactos en las inhalaciones: un zumbido a la frecuencia de frame del mel (86 Hz) y una alternancia de volumen cada dos frames (aproximadamente 40 Hz).

## Capacidades

- Conversión de mel + f0 a forma de onda de audio a 44,1 kHz para síntesis de voz cantada.
- Compatibilidad directa con DiffSinger y OpenUtau mediante la interfaz estándar de vocoders OpenVPI (128 bins, 44,1 kHz).
- Soporte de desplazamiento de tono (tone shift / SHFC), aunque con calidad inferior a pc_nsf_hifigan; se recomienda mantenerlo por encima de −7 semitonos.
- Ejecución en inferencia mediante ONNX Runtime, sin dependencias de PyTorch en producción.
- Ajuste fino disponible con los checkpoints de generador y discriminadores y la configuración de entrenamiento incluida.
- No es un modelo de lenguaje: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de texto.

## Casos de uso

- Síntesis de voz cantada en OpenUtau: se instala el paquete `.oudep` desde GitHub Releases, se arrastra a la ventana de OpenUtau y se referencia en el `dsconfig.yaml` de la voicebank con `vocoder: chiaki_vocoder_2026.12.2`. Es el flujo principal previsto por el autor.
- Integración en voicebanks de DiffSinger: al compartir interfaz con los vocoders comunitarios de OpenVPI a 44,1 kHz y 128 bins, se puede sustituir el vocoder existente sin reentrenar el modelo acústico.
- Distribución comercial de voicebanks: al ser Apache-2.0, permite empaquetar el vocoder con una voicebank y distribuirla comercialmente, algo que las licencias no comerciales de otros vocoders impiden.
- Fine-tuning con voz propia: usando `chiaki_vocoder_2026.12.2_GD.ckpt` y `finetune/training_config.yaml` con SingingVocoders, un usuario puede adaptar el vocoder a su propio timbre para mejorar la calidad en su voicebank.
- Investigación en vocoders: el repositorio incluye NOTES.md con la receta de entrenamiento, el cómputo y la metodología de evaluación subjetiva (tests A/B ciegos), útil como referencia reproducible.
- Evaluación comparativa de vocoders: los tests A/B publicados frente a pc_nsf_hifigan 2025.02 (canción completa 8 / 3 / 1, líneas agudas 4 / 0, tone shift 1 / 11) sirven como punto de partida para comparar alternativas en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos estandar (tipo MCD, F0 RMSE o MOS) en la informacion disponible. La model card reporta unicamente tests A/B ciegos con nivel igualado y orden aleatorizado, con formato victorias / derrotas / empates:

| Comparacion | Inhales | Notas agudas | Consonantes | Cancion completa | Tone shift |
|---|---|---|---|---|---|
| 2026.12.2 vs 2026.12.1 | 6 / 0 / 2 | 0 / 0 / 4 | 0 / 0 / 4 | no disponible | no disponible |
| 2026.12.2 vs 2026.12.1 (17 ventanas de mayor diferencia) | no disponible | no disponible | no disponible | 9 / 0 / 8 | no disponible |
| 2026.12.1 (padre) vs 2026.11.1 | 6 / 0 | 3 / 1 | 2 / 0 / 2 | 2 / 1 / 1 (canto plano) | no disponible |
| 2026.12.1 vs padre | 6 / 1 / 3 | 0 / 1 / 3 | 0 / 1 / 3 | no disponible | no disponible |
| 2026.11.1 vs 2026.11 | no disponible | no disponible | no disponible | 3 / 3 / 2 (canciones DiffSinger) | 3 / 2 / 1 |
| 2026.11 vs pc_nsf_hifigan 2025.02 | no disponible | 4 / 0 (lineas agudas) | no disponible | 8 / 3 / 1 | 1 / 11 |

Ademas, 2026.11.1 frente a 2026.11 en voz masculina grave obtuvo 3 / 0 / 1. El autor indica que las inhalaciones siguen sonando menos naturales que con pc_nsf_hifigan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 2,1 GB, pero incluye checkpoints de entrenamiento y discriminadores; el ONNX de inferencia es un subconjunto de ese total.
- GPU recomendadas: no disponible. Al ser un vocoder HiFiGAN ejecutado en ONNX Runtime, es esperable que funcione en GPU de gama media y en CPU, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU de consumo: no hay confirmacion explicita en la model card, aunque el formato ONNX y el tipo de arquitectura lo hacen plausible.
- Opciones de despliegue: ONNX Runtime (formato principal distribuido), OpenUtau con el paquete `.oudep`, DiffSinger con el `.onnx` en `dsvocoder/` junto a `vocoder.yaml`, y entrenamiento o ajuste fino con PyTorch mediante SingingVocoders.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia / bins | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chiaki-Vocoder 2026.12.2 | NSF-HiFiGAN | 44,1 kHz / 128 bins | Apache-2.0 | ONNX, CKPT, `.oudep` en HF y GitHub | Entrenado desde cero; datos mayoritariamente de una voz femenina |
| pc_nsf_hifigan 2025.02 | NSF-HiFiGAN | 44,1 kHz / 128 bins (interfaz OpenVPI) | no disponible en la informacion proporcionada | vocoder comunitario de OpenVPI | Referencia de comparacion en los tests A/B del autor; gana en tone shift (11 a 1) y en inhalaciones |
| Vocoders comunitarios OpenVPI 44,1 kHz | NSF-HiFiGAN | 44,1 kHz / 128 bins | mayoritariamente solo no comercial segun la model card | comunidad de síntesis cantada | Misma interfaz, por lo que son intercambiables con Chiaki-Vocoder |

## Limitaciones y advertencias

- Sesgo de timbre: la mayor parte de los datos de entrenamiento es la voz femenina del autor, por lo que voicebanks masculinas o con timbres muy distintos pueden degradar la calidad.
- Las inhalaciones suenan menos naturales que con pc_nsf_hifigan, pese a las mejoras de 2026.12.1 y 2026.12.2.
- El desplazamiento de tono (SHFC) funciona pero suena menos natural que con pc_nsf_hifigan; se recomienda no bajar de −7 semitonos.
- Riesgo de artefactos en entradas fuera de distribucion (voces, estilos o rangos no representados en el entrenamiento); no hay metricas objetivas publicadas que acoten este riesgo.
- Es un proyecto de una sola persona: el soporte y la evolucion dependen de un unico mantenedor.
- La licencia Apache-2.0 cubre los pesos; los datos de entrenamiento tienen sus propias licencias (VocalSet CC BY 4.0, NIT SONG070 F001 CC BY 3.0) y el codigo base es MIT, con atribuciones en NOTICE.txt que conviene respetar.
- No es un modelo de texto: no debe evaluarse con criterios de LLM (razonamiento, tool calling, contexto largo).

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-vocoder
- Repositorio GitHub: https://github.com/chiakich/chiaki-vocoder
- Releases (paquete `.oudep`, ONNX y checkpoints): https://github.com/chiakich/chiaki-vocoder/releases/latest
- Issues: https://github.com/chiakich/chiaki-vocoder/issues
- Notas tecnicas y receta de entrenamiento: NOTES.md en el repositorio
- Codigo base de entrenamiento: openvpi/SingingVocoders (MIT)
- Discriminador CQT adaptado de: Amphion (MIT)
- Apoyo al autor: https://ko-fi.com/chiakic
