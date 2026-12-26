# IAHispano/HSVC-Base-48k_v2_21M

## Resumen

HSVC-Base-48k v2 (21M) es un modelo de conversión de voz (voice conversion) y conversión de voz cantada (singing voice conversion) desarrollado por IAHispano. Se trata de un modelo universal, compacto y multihablante que opera a 48 kHz y está pensado para su uso en Applio y en la librería propia HSVC (`pip install hsvc`). Su objetivo es transformar una señal de voz o canto de un hablante origen al timbre de un hablante destino preservando el contenido fonético, la prosodia y las técnicas vocales.

El modelo tiene 21,33 millones de parámetros en el generador y se distribuye en FP32 (82 MB) y FP16 (41 MB), lo que permite inferencia y ajuste fino en GPUs de consumo. Incorpora un banco de timbres de 661 ranuras que permite adaptación multihablante con un único checkpoint y adaptación universal de frecuencia de muestreo entre 24k, 32k, 40k, 44,1k y 48k Hz.

Es relevante porque demuestra que un modelo de 21M puede alcanzar calidad competitiva en conversión de voz (claridad fonética CV 0,865) y en técnicas vocales (VocalSet 61,4) entrenándose con 755,97 horas de audio a 48 kHz en 15 idiomas y 597 hablantes. No obstante, esta versión v2 está archivada y el propio autor recomienda usar la v5 para proyectos nuevos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HSVC-Base (Harmonic-Spectral Voice Conversion), `use_spec_res=False` desde el paso 0; discriminador DualDomainDiscriminator para entrenamiento |
| Parámetros totales | 21,33 M en el generador (18,46 M núcleo + banco de timbres de 661 ranuras); 10,99 M en el discriminador |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio-audio; procesa fragmentos de audio, p. ej. chunks de streaming de 80 ms) |
| Tipos de cuantización | FP32 y FP16 en los pesos publicados; no se documentan cuantizaciones GGUF/int8/int4 |
| Idiomas soportados | 15 idiomas en el corpus de entrenamiento (no se listan individualmente); la model card indica "multilingual" |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch): `HSVC-Base-48k_v2_21M.pth` (FP32), `HSVC-Base-48k_v2_21M_fp16.pth` (FP16) y `HSVC-Base-48k_v2_21M_d.pth` (discriminador FP32) |

## Arquitectura y entrenamiento

HSVC-Base es una arquitectura de conversión de voz de tipo Harmonic-Spectral con `use_spec_res=False` desde el paso 0, lo que según el autor elimina artefactos de peine (comb artifacts) de STFT a 200 Hz y alcanza un suelo de silencio digital de -240,0 dBFS. El modelo emplea un banco de timbres de 661 ranuras para cubrir múltiples hablantes con un único checkpoint y permite adaptación universal de la frecuencia de muestreo entre 24k, 32k, 40k, 44,1k y 48k Hz sin checkpoints separados.

El entrenamiento se realizó sobre el corpus `IAHispano/hsvc-48k-flac-756h`, con 755,97 horas totales (729,80 h de entrenamiento, 566.463 clips, 597 hablantes y cantantes en 15 idiomas) más 21,81 h de 22 hablantes de holdout estrictamente disjuntos. La agenda fue de 156.000 pasos en una RTX 3060 Ti: 150.000 pasos con muestreo de idioma por temperatura XLS-R (α = 0,5), proporción 75 % habla / 25 % canto, anclaje fonético ContentVec con hinge `6.0 * ReLU(0.84 - cos)` y GRL = 0,25; seguidos de 6.000 pasos de pulido de banda completa con máscara de voz y F0 bajo sin desplazamiento. No se documenta RLHF ni DPO, al ser un modelo de audio-audio.

## Capacidades

- Conversión de voz (voice conversion) uno a uno y multihablante mediante banco de timbres de 661 ranuras.
- Conversión de voz cantada (singing voice conversion) con preservación de técnicas vocales (vibrato, respiraciones, tensión, etc. según los benchmarks VocalSet y GTSinger).
- Procesamiento audio-a-audio a 48 kHz con adaptación universal a 24k, 32k, 40k, 44,1k y 48k Hz.
- Soporte multilingüe (15 idiomas en el corpus de entrenamiento).
- Streaming en tiempo real: procesa chunks de 80 ms con latencia p50 de 8,9–11,7 ms en RTX 3060 Ti.
- Inferencia offline rápida: 75–97× tiempo real (RT) en RTX 3060 Ti.
- Ajuste fino rápido con pocos datos: con 3 minutos de audio y 400 pasos (~75 s) se adapta a hablantes no vistos (EARS Expressive y español femenino).
- No se documentan capacidades de generación de texto, tool calling, razonamiento o visión; es un modelo estrictamente de audio-audio.

## Casos de uso

- Doblaje y localización de voz: transformar la voz de un actor a un timbre de destino manteniendo prosodia y fonética, con claridad fonética CV de 0,865 y dinámica RMS Corr de 0,908 en condiciones limpias y degradadas.
- Producción musical y covers: conversión de voz cantada con preservación de técnicas vocales (VocalSet 61,4; GTSinger 79,4), útil para demos de covers o armonizaciones.
- Clonación de voz ética en doblaje de audiolibros: con 3 minutos de audio de un hablante nuevo y 400 pasos (~75 s) se obtiene un modelo adaptado (CV 0,938 en español femenino no visto) para narrar contenido con un timbre consistente.
- Asistentes de voz en tiempo real: el streaming con chunks de 80 ms y latencia p50 de 8,9–11,7 ms permite integrar el modelo en pipelines de TTS/VC con retardo inferior a 15 ms por fragmento en RTX 3060 Ti.
- Anonimización de voz en atención al cliente o entrevistas: convertir la voz del usuario a un timbre genérico manteniendo inteligibilidad (CV 0,865) y dinámica (RMS Corr 0,908), con 48 kHz de ancho de banda para no degradar la calidad percibida.
- Investigación en conversión de voz multilingüe: el banco de 661 timbres y 15 idiomas permite experimentar con transferencia entre idiomas y hablantes con un único checkpoint y adaptación de sample rate.
- Mejora de calidad vocal en postproducción: el modelo puede utilizarse como etapa de conversión hacia un timbre objetivo con suelo de silencio de -240 dBFS y ausencia de artefactos de peine a 200 Hz, útil para limpiar grabaciones problemáticas.

## Benchmarks y rendimiento

Resultados publicados por el autor en `vc-benchmark` (9 corpus no vistos × 5 condiciones acústicas = 2.430 evaluaciones; comparación con v1 100k):

| Métrica | v2 21M | v1 (100k) | Diferencia |
|---|---|---|---|
| Claridad fonética (CV Phonetic ↑) | 0,865 | 0,847 | +0,018 |
| Dinámica (RMS Corr ↑) | 0,908 | 0,906 | +0,002 |
| VocalSet (técnicas vocales) | 61,4 | 58,5 | +2,9 |
| GTSinger (canto) | 79,4 | 78,5 | +0,9 |
| EARS Whisper | 63,4 | 63,0 | +0,4 |
| EARS Expressive VC (fine-tune 3 min) | 80,5 | 79,5 | +1,0 |
| EARS Expressive CV | 0,954 | 0,945 | +0,009 |
| EARS Expressive Pitch F1 | 0,924 (6,0 cents) | 0,901 | +0,023 |
| EARS Expressive RMS | 0,961 | — | — |
| Español femenino no visto, SV Target | 0,814 | 0,805 | +0,009 |
| Español femenino no visto, RMS | 0,979 | 0,970 | +0,009 |
| Español femenino no visto, CV | 0,938 | — | — |

Rendimiento en RTX 3060 Ti: 75–97× RT en inferencia offline, 8,9–11,7 ms p50 por chunk de 80 ms en streaming, 982–1.413 MB de VRAM en inferencia y ~3,4 GB de VRAM para ajuste fino. Los intervalos de confianza bootstrap al 95 % están en `BENCHMARK.md` del repositorio.

## Requisitos de hardware

- VRAM de inferencia: 982–1.413 MB según configuración (RTX 3060 Ti, medido por el autor).
- VRAM de ajuste fino: aproximadamente 3,4 GB.
- GPU recomendadas: RTX 3060 Ti (referencia medida); al ser 21,33 M de parámetros, cabe con holgura en cualquier GPU de consumo con 4 GB o más, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- No requiere A100/H100 para inferencia; para entrenamiento prolongado sí se empleó una única RTX 3060 Ti.
- Opciones de despliegue: PyTorch directamente o mediante la librería `hsvc` (`pip install hsvc`); integración con Applio (`github.com/IAHispano/Applio`). No se documentan integraciones para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de texto.
- Latencia y throughput: 8,9–11,7 ms p50 por chunk de 80 ms en streaming y 75–97× RT en offline, medidos en RTX 3060 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Sample rate | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| HSVC-Base-48k v2 (21M) | 21,33 M + banco de 661 timbres | 48 kHz (adaptable a 24k/32k/40k/44,1k) | MIT | CV 0,865; VocalSet 61,4; GTSinger 79,4 | Hugging Face, `pip install hsvc` |
| HSVC-Base-48k v5 (21M) | 21,33 M (misma familia) | 48 kHz | MIT (presumible, según repositorio) | No disponible en la información proporcionada | Hugging Face, `pip install hsvc` (recomendado por el autor) |
| HSVC-Base-48k v1 (100k) | Familia HSVC | 48 kHz | MIT (familia HSVC) | CV 0,847; VocalSet 58,5; GTSinger 78,5 | Archivado, citado en el benchmark |
| Otros modelos de VC/Applio (RVC, etc.) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | No disponible |

La comparación se limita a la propia familia HSVC, ya que la información proporcionada no incluye datos de modelos externos comparables. La v5 se indica como reemplazo recomendado para proyectos nuevos.

## Limitaciones y advertencias

- Versión archivada: la model card indica que v2 es una generación anterior y recomienda HSVC-Base-48k v5 para proyectos nuevos.
- Riesgo de alucinación o artefactos: aunque el autor reporta CV 0,865 y suelo de silencio de -240 dBFS, no se documentan análisis de fallos en condiciones extremas (ruido severo, F0 extremo, hablantes fuera de distribución).
- Sesgos: el corpus tiene 597 hablantes y 15 idiomas; la representación de idiomas individuales no está detallada, por lo que puede degradarse en idiomas poco representados.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución siempre que se incluya el aviso de copyright y la licencia. No obstante, la conversión de voz implica consideraciones legales y éticas sobre consentimiento, suplantación y derechos de imagen/voz que la licencia no cubre.
- Uso en producción: al ser un modelo de 21,33 M con banco de timbres finito, la cobertura de timbres fuera de las 661 ranuras depende de ajuste fino previo (3 minutos de audio y 400 pasos).
- No es un modelo de texto: no dispone de capacidades de razonamiento, tool calling, visión ni generación de texto; no debe evaluarse con benchmarks de esas categorías.
- Idiomas individuales no listados en la información proporcionada; solo se indica "15 idiomas".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v2_21M
- Versión recomendada v5: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Dataset de entrenamiento: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h
- Repositorio HSVC: https://github.com/IAHispano/HSVC
- Repositorio Applio: https://github.com/IAHispano/Applio
- Benchmark: https://github.com/IAHispano/vc-benchmark
- Paper HSVC: https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper.pdf
- Paper compacto (5 páginas): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper_Compact_5p.pdf
- Paquete PyPI: https://pypi.org/project/hsvc/
