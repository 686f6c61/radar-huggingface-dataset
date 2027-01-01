# IAHispano/HSVC-Base-48k_v3_21M

## Resumen

HSVC-Base-48k v3 (`HSVC-Base-48k_v3_21M`) es un modelo preentrenado de conversión de voz (voice conversion) y conversión de voz cantada (singing voice conversion) a 48 kHz, desarrollado por IAHispano. Se distribuye como checkpoint universal multi-hablante y multilingüe para los proyectos Applio y HSVC, con el objetivo de transformar el timbre de una grabación de voz hacia el de un hablante o cantante objetivo preservando el contenido fonético y el contorno de tono.

El modelo tiene 21,33 millones de parámetros en el generador (18,46 M en el núcleo más un banco de timbre de 661 posiciones) y se entrenó sobre 755,97 horas de audio a 48 kHz procedentes de 597 hablantes y cantantes en 15 idiomas. Su interés actual radica en que combina un tamaño muy reducido (81,5 MB en FP32) con una velocidad de 84,5× tiempo real en una RTX 3060 Ti, lo que permite tanto procesado offline como streaming en vivo con chunks de 80 ms.

Esta versión v3 se conserva como checkpoint archivado emparejado con `HSTTS-Base-48k_v3_31M`; el propio autor recomienda usar la v5 para proyectos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HSVC-Base (Harmonic-Spectral Voice Conversion), `use_spec_res=False`; generador + `DualDomainDiscriminator` en entrenamiento |
| Parametros totales | 21,33 M (generador: 18,46 M de núcleo + banco de timbre de 661 posiciones); discriminador aparte de 10,99 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio-audio, no de texto; opera sobre ventanas de audio de 80 ms en streaming) |
| Tipos de cuantizacion | No disponible; se ofrecen pesos FP32 y FP16 |
| Idiomas soportados | No disponible en la model card; el corpus de entrenamiento cubre 15 idiomas |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch): `HSVC-Base-48k_v3_21M.pth` (FP32, 81,5 MB), `HSVC-Base-48k_v3_21M_fp16.pth` (FP16, 40,8 MB), `HSVC-Base-48k_v3_21M_d.pth` (discriminador, 42,0 MB) |

## Arquitectura y entrenamiento

HSVC-Base es una arquitectura de conversión de voz de dominio armónico-espectral con adaptación universal de frecuencia de muestreo entre 16 kHz y 48 kHz desde un único checkpoint. Incorpora un banco de timbre de 661 posiciones para condicionar la identidad del hablante objetivo y un anclaje fonético basado en ContentVec. El entrenamiento utiliza extracción de tono híbrida calibrada (RMVPE + SwiftF0), filtro paso alto de 45 Hz de fase cero y calibración RMS activa sobre el corpus.

El corpus de preentrenamiento es `IAHispano/hsvc-48k-flac-756h`, con 755,97 horas en FLAC a 48 kHz (729,80 h de entrenamiento repartidas en 597 hablantes y cantantes de 15 idiomas, más 21,81 h de hablantes de retención estrictamente disjuntos). El entrenamiento se estructuró en Stage 1 (250k pasos) y Stage 2 (250k → 350k) con supervisión de un `DualDomainDiscriminator` de banda completa sobre intercambios entre hablantes desconectados (`y_swap`), guardas de inclinación espectral en 4–8 kHz y 8–20 kHz, supresión del suelo de silencio en intercambios con factor 25,0 y preservación por frame del F0 fundamental. Sobre esa base se aplicó un pulido `v3.1` de 5.000 pasos adicionales con anclaje fonético ContentVec reforzado (peso 14,0, hinge 0,89), recuperación de clips suaves o susurrados, aumento asimétrico de ganancia en `[-12, +4] dB` y robustez frente al arrastre temporal de ContentVec.

## Capacidades

- Conversión de voz (voice conversion) de audio a audio a 48 kHz, preservando el contenido fonético y el contorno de tono.
- Conversión de voz cantada (singing voice conversion), entrenada sobre un corpus que incluye cantantes.
- Cambio de timbre multi-hablante mediante banco de timbre de 661 posiciones, con identidad objetivo seleccionable.
- Adaptación de frecuencia de muestreo desde un único checkpoint entre 16 kHz y 48 kHz.
- Streaming en vivo por chunks de 80 ms, además de procesado offline.
- Extracción y preservación de pitch (F0) con extracción híbrida RMVPE + SwiftF0.
- Capacidades multilingües: el corpus cubre 15 idiomas, aunque la model card no detalla la lista.
- Integración con Applio y la librería `hsvc` instalable por PyPI.
- No es un modelo de texto: no ofrece generación de texto, razonamiento, código, tool calling ni capacidades de agentes.

## Casos de uso

- **Producción musical y covers de voz cantada:** el modelo convierte una pista vocal cantada a la voz de otro cantante preservando afinación y letra, apoyándose en el entrenamiento específico de singing voice conversion y en la preservación por frame del F0.
- **Doblaje y localización con voz de actor consistente:** permite reutilizar el timbre de un actor en múltiples tomas o idiomas manteniendo su identidad vocal; el banco de timbre de 661 posiciones facilita fijar una voz objetivo concreta.
- **Streaming en vivo para avatares y VTubers:** con 9,8–9,9 ms p50 por chunk de 80 ms en una RTX 3060 Ti, el modelo encaja en tuberías de audio en tiempo real con latencia de un chunk.
- **Anonimización o transformación de voz en plataformas:** al ser multi-hablante y llegar a 16 kHz desde el mismo checkpoint, puede aplicarse como paso de privatización sobre audio de baja calidad sin reentrenar.
- **Ajuste fino con pocos datos para voces nuevas:** el autor reporta resultados de fine-tuning de 30 épocas sobre un hablante no visto de VCTK (p225) con VC Score 74,84, CV Phonetic 0,9323 y Pitch F1 0,8531, lo que lo hace viable para personalización rápida.
- **Investigación en conversión de voz:** al publicarse paper, código, checksums y benchmarks reproducibles bajo licencia MIT, sirve como línea base compacta para comparar técnicas de conversión armónico-espectral.

## Benchmarks y rendimiento

Los datos provienen del resumen de benchmarks del autor (810 conversiones por modelo × 9 corpus no vistos × 5 condiciones):

| Metrica | HSVC v3 | HSVC v2 | Diferencia |
|---|---|---|---|
| Pitch F1@50c | 0,797 (13,8 cents de error mediano) | 0,780 (15,5 cents) | +0,017 (-1,7 cents) |
| Pitch F1@50c en streaming | 0,803 (13,7 cents) | No disponible | No disponible |
| Speaker Identity Shift (WavLM-SV) | +0,076 (SV Target 0,817) | +0,066 (SV Target 0,811) | +15 % de conversión |
| Comb prominence en barrido a 200 Hz | 0,41 dB | 1,41 dB | 3,4× más limpio |
| Suelo de silencio digital | -240,0 dBFS | No disponible | No disponible |
| Fine-tuning 30 épocas, VCTK p225: VC Score | 74,84 | 74,07 | +0,77 |
| Fine-tuning 30 épocas, VCTK p225: CV Phonetic | 0,9323 | No disponible | No disponible |
| Fine-tuning 30 épocas, VCTK p225: Pitch F1 | 0,8531 (9,70 cents) | No disponible | No disponible |
| Fine-tuning 30 épocas, VCTK p225: RMS | 0,9257 | No disponible | No disponible |
| Clicks en alta frecuencia | 1 | 5 | -80 % |

El autor remite a `BENCHMARK.md` para el ranking completo de 9 modelos, intervalos de confianza bootstrap al 95 % y tests de Wilcoxon con corrección Holm-Bonferroni.

## Requisitos de hardware

- **VRAM estimada:** 1.000 MB en modo streaming y 1.639 MB en modo offline (medido en RTX 3060 Ti, FP32).
- **GPU recomendadas:** corre en RTX 3060 Ti; no se reportan requisitos para A100, H100 ni RTX 4090, pero por tamaño de pesos (81,5 MB en FP32, 40,8 MB en FP16) cualquier GPU consumer con 2 GB de VRAM es suficiente.
- **Consumer GPU:** sí, cabe en GPUs de gama media y baja; el límite práctico es la VRAM de 1.639 MB en offline.
- **Opciones de despliegue:** librería `hsvc` vía `pip install hsvc`, repositorio HSVC y Applio; no se menciona integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio-audio.
- **Latencia y throughput:** 84,5× tiempo real en offline; 9,8–9,9 ms p50 por chunk de 80 ms en streaming con RTX 3060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| HSVC-Base-48k v3 (este) | 21,33 M | 16–48 kHz | MIT | Hugging Face, `pip install hsvc` |
| HSVC-Base-48k v5 | No disponible | No disponible | MIT (mismo autor) | Hugging Face, `pip install hsvc` |
| HSTTS-Base-48k v3 | 31 M | 48 kHz | No disponible | Hugging Face |
| HSTTS-Base-48k v5 | 31 M | 48 kHz | No disponible | Hugging Face |

No hay datos de benchmarks comparativos con modelos de terceros en la información disponible; el ranking completo de 9 modelos está en `BENCHMARK.md` del repositorio, que no se ha podido consultar en esta ficha.

## Limitaciones y advertencias

- **Versión archivada:** el propio autor recomienda usar `HSVC-Base-48k_v5_21M` y `HSTTS-Base-48k_v5_31M` para proyectos nuevos; v3 solo se conserva emparejada con `HSTTS-Base-48k_v3_31M`.
- **Dependencia del checkpoint TTS:** se describe como "paired" con `HSTTS-Base-48k_v3_31M`, por lo que la integración con versiones distintas no está garantizada.
- **Idiomas no documentados:** la model card no lista los 15 idiomas del corpus ni sus niveles de calidad por idioma; no se puede asumir cobertura uniforme.
- **Riesgo de artefactos:** el propio autor reporta 1 click en alta frecuencia tras fine-tuning, y recomienda usar `y_swap` y guardas de inclinación; sin esas precauciones pueden aparecer artefactos en audio no visto.
- **No es un modelo de texto ni de razonamiento:** no tiene tool calling, agentes ni capacidad multilingüe de texto; su ámbito es exclusivamente audio-audio.
- **Licencia MIT:** permite uso comercial y modificación con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- **Alucinación:** no aplica a generación de texto, pero la conversión puede introducir cambios de timbre no deseados o pérdida de contenido fonético en hablantes fuera de dominio.
- **Sesgos:** no se documentan análisis de sesgo por género, acento o edad; el corpus de 597 hablantes puede no representar todas las variedades.
- **Pocos datos de evaluación social:** 0 descargas y 0 likes en Hugging Face, por lo que no hay validación independiente de terceros documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v3_21M
- Versión recomendada v5: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- HSTTS emparejado v3: https://huggingface.co/IAHispano/HSTTS-Base-48k_v3_31M
- HSTTS v5: https://huggingface.co/IAHispano/HSTTS-Base-48k_v5_31M
- Dataset de entrenamiento: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h
- Repositorio HSVC: https://github.com/IAHispano/HSVC
- Repositorio Applio: https://github.com/IAHispano/Applio
- Paquete PyPI: https://pypi.org/project/hsvc/
- Paper: https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper.pdf
- Paper compacto: https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper_Compact_5p.pdf
- Benchmarks: `BENCHMARK.md` en el repositorio del modelo
