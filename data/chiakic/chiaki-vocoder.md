# chiakic/chiaki-vocoder

## Resumen

Chiaki-Vocoder es un vocoder NSF-HiFiGAN entrenado desde cero para síntesis de voz cantada, es decir, convierte representaciones mel con frecuencia fundamental (mel + f0) en forma de onda de audio. Lo desarrolla Chiaki.C, un autor individual, y su objetivo declarado es cubrir el hueco de vocoders de la comunidad de síntesis de canto que sean plenamente abiertos: muchos de los compartidos habitualmente tienen licencias solo para uso no comercial. Los pesos se publican bajo Apache-2.0, lo que permite uso comercial, ajuste fino y redistribución.

El modelo emplea la misma interfaz que los vocoders comunitarios de OpenVPI de 44,1 kHz y 128 bins, por lo que funciona como reemplazo directo en DiffSinger y OpenUtau sin cambios en el pipeline. La entrada es un tensor mel float32 de forma [1, T, 128] en magnitud logarítmica natural y un tensor f0 float32 de forma [1, T] en Hz; la salida es una forma de onda float32 de [1, T × 512]. El repositorio ocupa 1,6 GB y se distribuye en formato ONNX (además de checkpoints para entrenamiento).

La versión actual es 2026.12.1, un ajuste fino corto sobre 2026.11.1 que corrige el zumbido a la frecuencia de trama mel (86 Hz) que aparecía en las respiraciones. Es relevante ahora porque ofrece una alternativa con licencia permisiva en un ecosistema donde predominan los vocoders restringidos a uso no comercial, aunque su calidad está condicionada por unos datos de entrenamiento dominados por la propia voz femenina del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NSF-HiFiGAN (generador neuronal con fuente sinusoidal NSF + discriminadores HiFiGAN) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de conversión mel + f0 a waveform, trabaja por tramas) |
| Tipos de cuantización | no disponible (se distribuye en ONNX float32 y checkpoints) |
| Idiomas soportados | no disponible (depende del modelo acústico que lo alimente; entrenado con voces cantadas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx) y checkpoints PyTorch (.ckpt); paquete OpenUtau (.oudep) |

## Arquitectura y entrenamiento

Se trata de un vocoder NSF-HiFiGAN, un generador que combina una fuente sinusoidal (Neural Source Filter) con la frecuencia fundamental f0 para modelar el tono, seguido de un decodificador HiFiGAN que reconstruye la forma de onda a partir del mel. La configuración mel es de 44,1 kHz, hop 512, ventana y FFT de 2048, 128 bins, rango de 40 a 16.000 Hz y escala slaney, idéntica a la de los vocoders comunitarios de OpenVPI. El repositorio incluye el fichero de hiperparámetros del generador (config.json) y la configuración de entrenamiento de la etapa final (finetune/training_config.yaml).

El entrenamiento se realizó desde cero con unos 230 horas de GPU en la nube, financiadas por el propio autor. Los datos proceden de VocalSet (CC BY 4.0), NIT SONG070 F001 del Instituto de Tecnología de Nagoya (CC BY 3.0) y grabaciones propias de Chiaki.C, que constituyen la mayor parte del corpus. El código de entrenamiento se basa en openvpi/SingingVocoders (MIT) y el discriminador CQT se adaptó de Amphion (MIT). La versión 2026.12.1 es un ajuste fino corto sobre 2026.11.1 centrado en eliminar el zumbido de las respiraciones.

## Capacidades

- Conversión de mel + f0 a forma de onda de audio a 44,1 kHz, con salida de T × 512 muestras por cada T tramas de entrada.
- Compatibilidad directa con DiffSinger y OpenUtau como vocoder de reemplazo (misma interfaz que los vocoders OpenVPI de 128 bins).
- Soporte de tone shift (SHFC) en OpenUtau, con la advertencia de que suena menos natural que pc_nsf_hifigan y conviene mantenerlo por encima de −7 semitonos.
- Funciona como dependencia empaquetada en un voicebank (carpeta dsvocoder/) o como paquete .oudep independiente.
- No incluye generación de texto, razonamiento, código, visión ni tool calling: es un componente puramente acústico dentro de un pipeline de síntesis.
- No dispone de modo de razonamiento ni de capacidades multilingües propias; el idioma y la expresividad dependen del modelo acústico que genere el mel.

## Casos de uso

- Síntesis de voz cantada en OpenUtau: se instala el paquete .oudep y se referencia como vocoder en dsconfig.yaml del voicebank, sustituyendo a vocoders con licencia no comercial en proyectos que requieran uso comercial.
- Integración en DiffSinger: al compartir la interfaz ONNX de los vocoders OpenVPI, se puede intercambiar en pipelines existentes sin reentrenar el modelo acústico.
- Empaquetado con voicebanks distribuibles: al ser Apache-2.0, permite incluir los pesos dentro de un voicebank publicado y redistribuirlo legalmente.
- Ajuste fino sobre voces propias: el repo ofrece el checkpoint con generador y discriminadores (_GD.ckpt) y la configuración de entrenamiento para adaptar el vocoder a otras voces con SingingVocoders.
- Investigación en vocoders: sirve como referencia reproducible de entrenamiento desde cero de un NSF-HiFiGAN con receta y notas de evaluación publicadas.
- Prototipado de herramientas de canto: para desarrolladores que construyen editores o sintetizadores y necesitan un vocoder de licencia permisiva para pruebas y demos.
- Inferencia en producción ligera: el formato ONNX permite desplegarlo en runtimes de inferencia estándar sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks objetivos en la información disponible. El autor aporta pruebas A/B ciegas sobre salida de DiffSinger (nivel igualado, orden aleatorizado, con opción "iguales"), cuyos recuentos se recogen a continuación.

| Comparación | Resultado (A / B / iguales) |
|---|---|
| 2026.12.1 frente a su modelo padre en respiraciones | 6 / 1 / 3 |
| 2026.12.1 frente a su padre en notas agudas | 0 / 1 / 3 |
| 2026.12.1 frente a su padre en consonantes | 0 / 1 / 3 |
| Padre de 2026.12.1 frente a 2026.11.1 en respiraciones | 6 / 0 |
| Padre de 2026.12.1 frente a 2026.11.1 en notas agudas | 3 / 1 |
| Padre de 2026.12.1 frente a 2026.11.1 en consonantes | 2 / 0 / 2 |
| Padre de 2026.12.1 frente a 2026.11.1 en canto plano | 2 / 1 / 1 |
| 2026.11.1 frente a 2026.11 en voz masculina grave | 3 / 0 / 1 |
| 2026.11.1 frente a 2026.11 en canciones de DiffSinger | 3 / 3 / 2 |
| 2026.11.1 frente a 2026.11 en tone shift | 3 / 2 / 1 |
| 2026.11 frente a pc_nsf_hifigan 2025.02 en canción completa de OpenUtau | 8 / 3 / 1 |
| 2026.11 frente a pc_nsf_hifigan 2025.02 en líneas agudas | 4 / 0 |
| 2026.11 frente a pc_nsf_hifigan 2025.02 en tone shift | 1 / 11 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,6 GB y el modelo ONNX de inferencia es un componente del mismo, por lo que el consumo es moderado y apto para GPU de consumo.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, cualquier GPU consumer reciente (serie RTX 30/40, por ejemplo) debería poder ejecutar la inferencia ONNX; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del ONNX y la naturaleza del vocoder, aunque no se publican cifras de VRAM.
- Opciones de despliegue: ONNX Runtime (formato principal), OpenUtau (paquete .oudep o carpeta dsvocoder), DiffSinger (pipeline ONNX), y PyTorch para los checkpoints .ckpt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia / bins | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chiaki-Vocoder 2026.12.1 | NSF-HiFiGAN | 44,1 kHz / 128 | Apache-2.0 | Hugging Face, GitHub Releases |
| pc_nsf_hifigan 2025.02 | NSF-HiFiGAN | 44,1 kHz / 128 | no disponible en la información | Referencia en pruebas A/B del autor |
| Vocoders comunitarios OpenVPI | NSF-HiFiGAN | 44,1 kHz / 128 | mayoritariamente no comercial (según el autor) | Comunidad DiffSinger/OpenUtau |

En las pruebas A/B del autor, 2026.11 superó a pc_nsf_hifigan 2025.02 en canción completa de OpenUtau (8 / 3 / 1) y en líneas agudas (4 / 0), pero perdió claramente en tone shift (1 / 11). No se dispone de datos de parámetros ni de rendimiento objetivo para el resto de alternativas.

## Limitaciones y advertencias

- Sesgo de dominio: la mayor parte de los datos de entrenamiento es la voz femenina del autor, por lo que otras voces, especialmente masculinas o muy distintas, pueden sonar peor.
- Las respiraciones siguen sonando menos naturales que con pc_nsf_hifigan, pese a la mejora de 2026.12.1.
- El tone shift (SHFC) funciona pero suena menos natural que con pc_nsf_hifigan; se recomienda mantenerlo por encima de −7 semitonos.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es un error de uso.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir artefactos acústicos (zumbidos, ruido en respiraciones o inestabilidad en notas extremas).
- Licencia Apache-2.0 permite uso comercial y redistribución, pero conviene revisar NOTICE.txt por las licencias de los datos de entrenamiento (VocalSet CC BY 4.0, NIT SONG070 F001 CC BY 3.0) y del código base (MIT).
- Proyecto de una sola persona, sin garantías de mantenimiento ni soporte; la versión puede quedar obsoleta frente a alternativas comunitarias.
- No se especifican idiomas soportados ni cuantizaciones; la calidad multilingüe depende del modelo acústico que lo alimente.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-vocoder
- Repositorio GitHub: https://github.com/chiakich/chiaki-vocoder
- Releases (paquete OpenUtau): https://github.com/chiakich/chiaki-vocoder/releases/latest
- Notas técnicas y receta de entrenamiento: NOTES.md en el repositorio GitHub
- Código base de entrenamiento (openvpi/SingingVocoders): https://github.com/openvpi/SingingVocoders
- Amphion (discriminador CQT adaptado): https://github.com/open-mmlab/Amphion
- Apoyo al proyecto: https://ko-fi.com/A0A21UAIV9
