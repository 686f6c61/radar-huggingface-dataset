# elemusic/elemusic-voicedetect-v1

## Resumen

Elemusic-voicedetect-v1 es un detector compacto de actividad vocal disenado para audio musical. Lo desarrolla eleMusic Labs, un proyecto centrado en herramientas de verificacion para musica generada por IA, y se publica en Hugging Face bajo el identificador `elemusic/elemusic-voicedetect-v1`. El modelo puntua ventanas de audio de 3,0 s y devuelve tres probabilidades independientes: presencia de voz humana (`voice`), habla (`speech`) y canto (`sing`).

Su principal valor reside en resolver un problema muy concreto de los modelos generativos de musica instrumental: la fuga de vocales sin letra, formantes corales o silabas habladas en salidas supuestamente instrumentales. Los clasificadores de eventos de audio preentrenados con AudioSet arrastran procedencias de datos ambiguas y confunden con frecuencia instrumentos solistas de lengueta, flauta o cuerda con voz cantada. Este modelo se entrena desde inicializacion aleatoria solo con audio auditable (CC BY 4.0, CC0 1.0 y sintetico), sin YouTube, AudioSet ni MUSDB18.

Con 1.668.659 parametros y un unico fichero `model.safetensors` de 6,38 MiB en FP32, es un modelo pensado para filtrar pipelines de generacion musical a muy bajo coste de computo. Requiere dos entradas sincronizadas a 16 kHz: un tallo vocal separado y la mezcla completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D con bloques Residual Squeeze-and-Excitation, colapso frecuencial aprendido de 8 bandas, convolucion de contexto temporal agrupada y attentive multi-scale temporal pooling (dual head de clip y frame) |
| Parametros totales | 1.668.659 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 3,0 s a 16 kHz (48.000 muestras); entrada tensorial `(B, 3, 64, 300)` |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32, 6,38 MiB) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (6,38 MiB en FP32), libreria PyTorch |

## Arquitectura y entrenamiento

La entrada del modelo es un tensor de forma `(B, 3, 64, 300)` por cada ventana de 3,0 s muestreada a 16 kHz. El canal 0 contiene el log-mel Slaney de 64 bins en dB del tallo vocal separado (calibrado para separacion de 4 tallos tipo Spleeter, normalizado RMS conjuntamente con la mezcla); el canal 1 contiene el mismo log-mel de la mezcla estereo convertida a mono; y el canal 2 mide la energia relativa tallo-mezcla por bin (`vocals_mel_db - mix_mel_db`).

El backbone aplica bloques residuales 2D con Squeeze-and-Excitation que escalan de 40 a 64, 112 y 160 canales manteniendo 38 frames temporales (~80 ms de resolucion). Despues colapsa las 64 bandas frecuenciales en 8 bandas aprendidas (224 canales) y aplica una convolucion de contexto temporal agrupada de ~240 ms, ventana suficiente para capturar silabas y vibrato. La salida combina un head de clip y otro de frame, con pooling de estadisticas atencionales y de los 4 picos mas altos (top-4 peak burst), que produce los tres logits `[voice, speech, sing]`.

El entrenamiento parte de inicializacion aleatoria y usa exclusivamente datos auditables: VocalSet v1.1 (CC BY 4.0, ejercicios de `scales`, `arpeggios` y `long_tones` de 20 cantantes particionados por ID de cantante), LibriSpeech ASR (`dev-clean-2`, CC BY 4.0, particionado por hablante), muestras CC0 de VSCO 2 CE, VCSL y Karoryfer Samples, y audio sintetico. No hubo destilacion de profesor ni uso de AudioSet, ImageNet, MUSDB18 ni YouTube. La implementacion (`voicedetect.py`) incluye un remuestreador polifasico Hann-sinc y un banco de filtros mel Slaney en PyTorch puro, con una diferencia maxima absoluta frente a librosa de 1,86e-9, y no necesita `librosa`, `scipy` ni `torchaudio` en inferencia.

## Capacidades

- Clasificacion de audio en ventanas de 3,0 s con tres salidas independientes: voz humana, habla y canto.
- Deteccion especifica de voz cantada en contenido musical mediante separacion de tallo vocal y calculo de energia relativa frente a la mezcla.
- Discriminacion de instrumentos solistas expresivos (saxofon, flauta, violin, violonchelo, metal apagado y leads de sintetizador con modulacion de formantes) frente a voz real: tasa de falsos positivos de 0,0000 en el conjunto documentado.
- Deteccion de habla enterrada bajo musica a -10 dB y -20 dB bajo piano y synthwave, con `voice_max` entre 0,966 y 0,994.
- Funcionamiento sin dependencias pesadas: inferencia en PyTorch puro con remuestreo y extraccion de caracteristicas integrados.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no procesa otros idiomas distintos del ingles.

## Casos de uso

- Control de calidad en generacion musical instrumental: tras generar una pista con un modelo de texto-a-musica, se separa el tallo vocal (Spleeter) y se evaluan ventanas de 3,0 s; cualquier ventana con probabilidad alta de `voice` o `sing` marca la pista como contaminada y dispara una regeneracion o un filtrado.
- Filtrado de coros y voces sin letra en librerias de produccion: el modelo detecta formantes vocales que un oyente humano podria pasar por alto en pads o coros sinteticos, permitiendo auditar lotes de miles de pistas con un coste inferior a 7 MiB de pesos.
- Verificacion previa a la distribucion de contenido "libre de voz" para sellos, bibliotecas de stock o plataformas de musica de fondo, donde la ausencia de derechos vocales debe demostrarse de forma automatica.
- Deteccion de habla en mezclas musicales para moderacion o cumplimiento: a -20 dB bajo piano o synthwave el modelo recupera la senal con `voice_max` de 0,966 a 0,994, lo que permite localizar locuciones insertadas sobre musica.
- Enrutado de catalogos musicales: clasificar automaticamente si una pista o un fragmento contiene voz cantada para decidir si entra en una playlist instrumental, en un flujo de karaoke o en un indice de temas vocales.
- Investigacion en MIR (music information retrieval): sirve como linea base ligera y reproducible de deteccion vocal, con particiones disjuntas por cantante y hablante y sin datos de procedencia opaca.
- Integracion como paso CI en repositorios de modelos generativos de audio: el reparto incluye workflows de GitHub Actions, de modo que cada nueva version del generador se valida contra el detector antes de publicarse.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a una evaluacion disjunta por hablante y cantante:

| Condicion | Metrica | Valor |
|---|---|---|
| Split de test retenido (`n = 500` clips de 3,0 s, SNR entre -22 dB y +8 dB) | ROC-AUC | 0,9467 |
| Split de test retenido | PR-AUC | 0,9600 |
| Split de test retenido | Precision | 97,09% |
| Recall en SNR >= -8 dB y voz solista | Recall | 93,21% |
| Recall en todos los SNR hasta -22 dB | Recall | 80,0% |
| Leads solistas dificiles (sax, flauta, violin, sintetizador) | Tasa de falsos positivos | 0,0000 (0/46 test, 0/52 validacion, 0/4 masters externos) |
| Habla bajo piano y synthwave a -10 dB y -20 dB | Deteccion | 100% (`voice_max` = 0,966-0,994) |
| Integridad de pesos | SHA-256 de `model.safetensors` | `3eec60ae739c4ab8efc53d91644b0fb6d0bbc964f23733c30e39e2f72b197661` |

No se han publicado resultados comparativos frente a MMLU, HumanEval u otros benchmarks de LLM, ni frente a clasificadores de audio de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MiB en FP32 para los 1,668 M de parametros (6,38 MiB de pesos) mas las activaciones de un batch pequeno de ventanas `(B, 3, 64, 300)`.
- GPU recomendadas: innecesarias. Cualquier GPU desde una GTX 10xx o superior acelera el proceso; el modelo esta pensado para ejecutarse en CPU.
- Cabe en GPU de consumo sin reservas: RTX 3060, RTX 4070, RTX 4090, Apple Silicon (MPS) y cualquier iGPU con PyTorch.
- Opciones de despliegue: inferencia directa con PyTorch mediante `from_pretrained`, instalable con `pip install git+https://github.com/eleMusicLabs/elemusic-voicedetect.git`. No se documentan exportaciones a ONNX, GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI, que son entornos orientados a LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste por ventana depende en gran medida del separador de tallos (Spleeter), no del detector en si.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elemusic-voicedetect-v1 | 1,67 M | Tallo vocal + mezcla, 3,0 s a 16 kHz | `voice`, `speech`, `sing` | Apache-2.0 | Hugging Face y GitHub (eleMusicLabs) |
| Clasificadores de audio entrenados con AudioSet (familia PANNs, AST y similares) | No disponible | Audio mono, normalmente 16 kHz | 527+ clases de eventos de audio | No disponible / procedencia de datos ambigua | Amplia en Hugging Face y repositorios academicos |
| Detectores de actividad de voz clasicos (Silero VAD, WebRTC VAD) | No disponible | Audio mono | Voz / no voz | No disponible | Muy extendida |
| Spleeter u otros separadores fuente | No disponible | Audio musical | Tallos separados | MIT | Hugging Face y GitHub |

La diferencia principal frente a los clasificadores genericos de AudioSet es la procedencia auditable de los datos y la calibracion especifica para instrumentos solistas, con tasas de falsos positivos nulas en los leads evaluados. Frente a los VAD clasicos, este modelo distingue canto de habla y tolera habla enterrada en musica. No hay datos publicados de comparacion directa con estas familias, por lo que la tabla recoge solo caracteristicas estructurales.

## Limitaciones y advertencias

- El diseno exige dos entradas: un tallo vocal separado y la mezcla completa a 16 kHz. Pasar audio sin separar por ambos canales degrada la precision, porque el canal 2 mide la energia relativa tallo-mezcla.
- Calibrado con separacion de 4 tallos tipo Spleeter; otros separadores con distinta definicion de tallo pueden alterar las caracteristicas de entrada.
- En senales de SNR muy bajo (por debajo de -18 dB) el recall cae al 80,0%, frente al 93,21% en SNR >= -8 dB.
- Solo hay etiqueta de idioma ingles (`en`); el comportamiento en otros idiomas no esta documentado.
- Ventana fija de 3,0 s: no es un detector de streaming continuo y requiere segmentacion previa.
- Riesgo de alucinacion no aplica en sentido estricto por ser un clasificador, pero puede haber errores de umbral en generos poco representados en VocalSet, LibriSpeech y las librerias CC0.
- Sesgos conocidos: no se documentan analisis de sesgo por genero, edad o acento de cantante o hablante.
- Licencia Apache-2.0 en codigo y pesos, con uso comercial permitido; las atribuciones de los datos de entrenamiento se listan en la model card, pero la licencia de los corpus se aplica a los datos, no a los pesos.
- No se publican latencias ni throughput, y el repo de Hugging Face figura con tamano 0,0 GB pese a los 6,38 MiB confirmados en la model card, por lo que conviene verificar la descarga tras `from_pretrained` usando el SHA-256 indicado.
- Uso en produccion: conviene fijar el SHA-256 del fichero de pesos y una version concreta del separador de tallos, ya que ambos afectan a las puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/elemusic/elemusic-voicedetect-v1
- Repositorio GitHub: https://github.com/eleMusicLabs/elemusic-voicedetect
- Perfil de la organizacion: https://github.com/eleMusicLabs
- Workflow CI: https://github.com/eleMusicLabs/elemusic-voicedetect/actions/workflows/ci.yml
- VocalSet v1.1 (Zenodo): https://zenodo.org/record/1203819
- LibriSpeech ASR Corpus (OpenSLR SLR31): https://www.openslr.org/12
- Spleeter (Deezer): https://github.com/deezer/spleeter
