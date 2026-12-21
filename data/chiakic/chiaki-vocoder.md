# chiakic/chiaki-vocoder

## Resumen

Chiaki-Vocoder es un vocoder NSF-HiFiGAN (convierte mel + f0 en forma de onda) para síntesis de voz cantada, entrenado desde cero por el desarrollador independiente Chiaki.C. Emplea la misma interfaz que los vocoders comunitarios de OpenVPI a 44,1 kHz y 128 bins, por lo que funciona como reemplazo directo en DiffSinger y OpenUtau sin cambios en el pipeline. Se distribuye en formato ONNX (inferencia) y como checkpoints PyTorch (reentrenamiento y fine-tuning).

Su relevancia radica en la licencia: muchos vocoders de la comunidad de síntesis de canto tienen licencias solo para uso no comercial, mientras que Chiaki-Vocoder se publica bajo Apache-2.0, permitiendo uso comercial, fine-tuning y redistribución. La versión actual es la 2026.12.1, un fine-tune corto de la 2026.11.1 que corrige el "tongue trill" (zumbido a la frecuencia de frame de mel, 86 Hz) que aparecía en las respiraciones.

El modelo no es un LLM: es un componente de audio que opera sobre representaciones mel y contorno de tono, con una ventana de salida de T × 512 muestras a 44,1 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSF-HiFiGAN (vocoder neuronal con fuente sinusoidal y generador HiFiGAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada mel [1, T, 128] y f0 [1, T], salida [1, T × 512] |
| Tipos de cuantizacion | no disponible (se distribuye en float32 ONNX y checkpoints PyTorch) |
| Idiomas soportados | no aplica (modelo de audio; entrenado principalmente con voz cantada femenina) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx) para inferencia; .ckpt PyTorch para generador y para fine-tuning con discriminadores |

## Arquitectura y entrenamiento

NSF-HiFiGAN combina una fuente neuronal sinusoidal (NSF) que modela la excitación a partir de la frecuencia fundamental f0 con un generador HiFiGAN que sintetiza la forma de onda a partir de la mel. La interfaz de entrada es mel de 128 bins en escala logarítmica natural, 44,1 kHz, hop 512, ventana y FFT de 2048, rango 40–16000 Hz con escala slaney; la salida es waveform float32 de longitud T × 512.

El entrenamiento se realizó desde cero con código de openvpi/SingingVocoders (MIT) y un discriminador CQT adaptado de Amphion (MIT). Los datos de entrenamiento son VocalSet (CC BY 4.0), NIT SONG070 F001 (CC BY 3.0) y grabaciones propias de Chiaki.C; la mayor parte de los datos es su propia voz femenina. El coste de cómputo declarado es de aproximadamente 230 horas de GPU en la nube. Se distribuye además un checkpoint con generador y discriminadores (`_GD.ckpt`) y la configuración de la etapa final de entrenamiento para fine-tuning. No se indica el número de tokens ni pasos de entrenamiento.

## Capacidades

- Síntesis de voz cantada a partir de mel y f0 (vocoder mel + f0 a waveform).
- Compatibilidad directa con DiffSinger y OpenUtau como vocoder comunitario de 44,1 kHz y 128 bins.
- Soporte de tone shift (SHFC), aunque con menor naturalidad que pc_nsf_hifigan; se recomienda mantenerlo por encima de −7 semitonos.
- Paquete de dependencia `.oudep` para instalación en OpenUtau y opción de empaquetado dentro de un voicebank (`dsvocoder/`).
- Fine-tuning disponible mediante SingingVocoders con el checkpoint `_GD.ckpt`.
- No dispone de tool calling, razonamiento, visión, audio de entrada ni capacidades multilingües propias de un LLM.

## Casos de uso

- Producción musical con OpenUtau: el vocoder se instala como dependencia `.oudep` y se referencia en `dsconfig.yaml` (`vocoder: chiaki_vocoder_2026.12.1`), permitiendo renderizar pistas cantadas con voicebanks DiffSinger sin cambiar el pipeline.
- Voicebanks DiffSinger de uso comercial: al ser Apache-2.0, se puede empaquetar dentro de un voicebank (`dsvocoder/` con `.onnx` y `vocoder.yaml`) y distribuir el conjunto sin restricciones no comerciales.
- Fine-tuning con voces propias: el checkpoint con generador y discriminadores permite reentrenar con grabaciones de un cantante concreto para mejorar la fidelidad tímbrica en ese registro.
- Investigación en síntesis de canto: sirve como línea base reproducible y abierta para comparar vocoders, con receta de entrenamiento y notas de evaluación publicadas en el repositorio.
- Integración en pipelines ONNX: al distribuirse en ONNX, puede ejecutarse en entornos de inferencia sin PyTorch, por ejemplo en herramientas de escritorio o servicios de renderizado por lotes.
- Evaluación de calidad perceptual: el repositorio documenta pruebas A/B ciegas y métricas objetivas, útil como referencia metodológica para evaluar otros vocoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica pruebas A/B ciegas sobre salida de DiffSinger (nivel igualado, orden aleatorizado, con opción "same"):

| Comparación | Respiraciones | Notas altas | Consonantes | Canto plano | Canción completa | Tone shift |
|---|---|---|---|---|---|---|
| 2026.12.1 vs padre (2026.11.1 fine-tune) | 6 / 1 / 3 | 0 / 1 / 3 | 0 / 1 / 3 | no disponible | no disponible | no disponible |
| Padre vs 2026.11.1 | 6 / 0 | 3 / 1 | 2 / 0 / 2 | 2 / 1 / 1 | no disponible | no disponible |
| 2026.11.1 vs 2026.11 | no disponible | no disponible | no disponible | no disponible | 3 / 3 / 2 | 3 / 2 / 1 |
| 2026.11 vs pc_nsf_hifigan 2025.02 | no disponible | 4 / 0 | no disponible | no disponible | 8 / 3 / 1 | 1 / 11 |

Además, en voz masculina grave, 2026.11.1 frente a 2026.11 obtuvo 3 / 0 / 1. Las respiraciones siguen sonando menos naturales que con pc_nsf_hifigan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,6 GB, lo que da una cota superior del tamaño de los artefactos.
- GPU recomendadas: no disponible. Al ser un vocoder HiFiGAN de tamaño moderado y ejecutarse en ONNX, es plausible su ejecución en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato principal), OpenUtau (paquete `.oudep`), DiffSinger ONNX, y PyTorch para fine-tuning con SingingVocoders.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chiaki-Vocoder 2026.12.1 | NSF-HiFiGAN | 44,1 kHz, 128 bins, mel + f0 | Apache-2.0 | Hugging Face, GitHub Releases |
| pc_nsf_hifigan 2025.02 | NSF-HiFiGAN | 44,1 kHz, 128 bins (comunidad OpenVPI) | no disponible en la información | distribución comunitaria |
| Vocoders comunitarios OpenVPI (varios) | HiFiGAN/NSF-HiFiGAN | 44,1 kHz, 128 bins | mayoritariamente solo no comercial según el autor | distribución comunitaria |

En las pruebas del autor, Chiaki-Vocoder 2026.11 superó a pc_nsf_hifigan 2025.02 en canción completa de OpenUtau (8 / 3 / 1) y en notas altas (4 / 0), pero perdió claramente en tone shift (1 / 11). En respiraciones, pc_nsf_hifigan sigue siendo más natural.

## Limitaciones y advertencias

- Sesgo de datos: la mayor parte del entrenamiento es la voz femenina del autor; otras voces, especialmente masculinas o muy distintas, pueden sonar peor (el autor lo advierte explícitamente).
- Respiraciones menos naturales que pc_nsf_hifigan; la versión 2026.12.1 reduce el zumbido a 86 Hz pero no lo elimina del todo.
- Tone shift (SHFC) funciona pero con menor naturalidad; mantener por encima de −7 semitonos.
- Proyecto unipersonal: soporte y evolución dependen de un único desarrollador.
- Licencia Apache-2.0 en pesos, pero los datos de entrenamiento tienen sus propias licencias (VocalSet CC BY 4.0, NIT SONG070 F001 CC BY 3.0); revisar `NOTICE.txt` antes de redistribuir derivados.
- No es un modelo de propósito general: no genera texto, código ni razonamiento; solo sintetiza audio a partir de mel y f0.
- No hay datos publicados de latencia, throughput ni requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-vocoder
- Repositorio GitHub: https://github.com/chiakich/chiaki-vocoder
- Releases (paquete `.oudep` y checkpoints): https://github.com/chiakich/chiaki-vocoder/releases/latest
- Issues: https://github.com/chiakich/chiaki-vocoder/issues
- Ko-fi del autor: https://ko-fi.com/A0A21UAIV9
- Notas técnicas y receta de entrenamiento: `NOTES.md` en el repositorio
- Código base: openvpi/SingingVocoders (MIT) y Amphion (MIT)
