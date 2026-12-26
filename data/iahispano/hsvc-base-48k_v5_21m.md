# IAHispano/HSVC-Base-48k_v5_21M

## Resumen
HSVC-Base-48k V5 (`HSVC-Base-48k_v5_21M`) es un modelo fundacional de conversion de voz y de voz cantada (Harmonic-Spectral Voice Conversion, HSVC) desarrollado por IAHispano. Se trata de un modelo causal de 21,80 millones de parametros que opera de forma nativa a 48 kHz y esta disenado para conversion de audio a audio, tanto de habla como de canto, con capacidad de inferencia en tiempo real y conversion zero-shot a partir de una referencia de 3 a 10 segundos.

El modelo se entrena desde cero sobre un corpus de 756 horas con 597 hablantes y 15 idiomas, y su arquitectura incorpora un cuello de botella linguistico desacoplado del hablante (`SpIn v2`), un indice de caracteristicas embebido en tensor puro dentro del checkpoint y una causalidad exacta a nivel de bit que permite ventanas de sintesis de 40, 80 y 160 ms. A diferencia de los enfoques RVC/Applio clasicos, evita artefactos armonico-espectrales y silencios residuales, llegando a un suelo digital de -240,0 dBFS.

Su relevancia actual radica en que alcanza estado del arte en el benchmark `vc-benchmark` (VC Score de 67,8 ± 1,8 en modo multi-hablante y 67,6 ± 1,8 en one-shot) con un coste computacional muy bajo: se entreno en una unica GPU de consumo de 8 GB (RTX 3060 Ti) y la inferencia en streaming ocupa 185,7 MiB de VRAM con una latencia p50 de 9,9 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal de conversion armonico-espectral (HSVC), con cuello de botella linguistico `SpIn v2` (768 a 256 dimensiones con GRL) y sintesis iSTFT polar de medio salto |
| Parametros totales | 21,80 M (generador base); el codificador de referencia `HSVCReferenceEncoder` anade 2,64 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de audio a audio en streaming; ventanas de sintesis de 40, 80 y 160 ms) |
| Tipos de cuantizacion | FP32 y FP16 en los checkpoints publicados |
| Idiomas soportados | en, es, zh, ru, ta, hi, tr, vi, ar, ko, pt, fr, it, de, ja |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), con checkpoints FP32 y FP16 |

## Arquitectura y entrenamiento
El modelo es un generador causal de conversion armonico-espectral con un cuello de botella linguistico `SpIn v2` que separa el contenido linguistico del timbre del hablante mediante una capa de gradiente invertido (GRL) de 768 a 256 dimensiones, acompanada de un ancla fonetica ContentVec entre hablantes durante la etapa de desencapsulado (Stage-3 uncaging). La sintesis se realiza con una excitacion Dirichlet de complejidad O(C) con tapering de coseno elevado, filtros Slaney-Mel de 256 bandas con liftering y fase minima, iSTFT polar de medio salto y un limitador de headroom lineal exacto de ±0,85, ademas de un gating de silencio duro que produce -240,0 dBFS en pausas y silencios.

La causalidad es bit-exacta gracias a `CausalFreqGroupNorm`, con fuga futura de 0,00e+00 mas alla del horizonte de sintesis de 50 ms. El modelo incorpora ademas deteccion automatica de frecuencia de muestreo efectiva y adaptacion nativa a 16, 24, 32, 40, 44,1 y 48 kHz mediante recorte de prefijo STFT a frecuencia constante. Para el modo one-shot y TTS zero-shot se usa un `HSVCReferenceEncoder` independiente de 5,06 MiB en FP16 que procesa clips de referencia de 3 a 10 segundos.

El entrenamiento se realizo desde cero sobre el dataset `IAHispano/hsvc-48k-flac-756h` (756 horas, 597 hablantes, 15 idiomas, audio de estudio en FLAC a 48 kHz), en una unica GPU de consumo de 8 GB. La model card no detalla el numero total de tokens ni el uso de RLHF o DPO; si documenta un procedimiento de fine-tuning de 100 epocas en 13 minutos sobre el hablante no visto `p225` de VCTK y la insercion de un banco de centroides k-means en FP16 (2.048 a 4.096 centroides, aproximadamente 3 a 6 MiB) dentro del propio `.pth`, con 0,985 de recall coseno frente a un indice FAISS IVFFlat externo de 237 MB.

## Capacidades
- Conversion de voz (voice conversion) de audio a audio en habla y en canto, con preservacion de melodia y de prosodia.
- Conversion one-shot y zero-shot a partir de una referencia de 3 a 10 segundos, con 0,995 de preservacion de melodia en cambios de color vocal dentro del mismo cantante.
- Transposicion de octava (probado a +12 semitonos) con Pitch F1 de 0,918 a 0,922 y error de octava del 4,1% al 4,2%.
- Inferencia causal en streaming con ventanas de 40, 80 y 160 ms y latencia p50 de 9,9 a 10,9 ms.
- Soporte multi-rate nativo de 16 a 48 kHz con un unico checkpoint y deteccion automatica de frecuencia de muestreo.
- Emparejamiento con el modelo de sintesis `HSTTS-Base-48k_v5_31M` para TTS zero-shot a 48 kHz.
- Soporte multilingue en 15 idiomas, incluidos espanol, ingles, chino, ruso, tamil, hindi, turco, vietnamita, arabe, coreano, portugues, frances, italiano, aleman y japones.
- Gating de silencio digital exacto (-240,0 dBFS) en pausas inter-frase.
- No dispone de capacidades de vision, tool calling, function calling ni razonamiento multi-paso; es un modelo puramente de audio a audio.

## Casos de uso
- Produccion musical y doblaje de voz cantada: el modelo permite cambiar el timbre de una pista vocal manteniendo melodia y prosodia, con 0,944 a 0,958 de Pitch F1 en canto y 0,995 de preservacion melodica en one-shot, por lo que sirve para demos y maquetas sin regrabar.
- Clonacion de voz para audiolibros y locuciones: con una referencia de 3 a 10 segundos y el `HSVCReferenceEncoder` de 5,06 MiB se puede transferir el color vocal de un locutor a un texto ya sintetizado por `HSTTS-Base-48k_v5_31M`, con un WER en espanol de 13,58% en modo one-shot.
- Conversion en tiempo real para comunicacion: la causalidad exacta y las ventanas de 80 ms con 9,9 ms de latencia p50 permiten integrar el modelo en pipelines de voz de baja latencia (VoIP, avatares o asistentes) con 185,7 MiB de VRAM.
- Localizacion y adaptacion multilingue de contenido: al cubrir 15 idiomas, permite adaptar voces de un idioma a otro estilo vocal manteniendo el contenido linguistico gracias al cuello de botella `SpIn v2` desacoplado del hablante.
- Fine-tuning de voces propias con recursos modestos: el procedimiento documentado entrena 100 epocas en 13 minutos con el discriminador `MultiDomainSANDiscriminator` de 5,06 M incluido en el repo, lo que permite ajustar el modelo a un hablante nuevo con una GPU de consumo.
- Despliegue en produccion con checkpoints ligeros: el generador FP16 de 41,66 MiB y el codificador de referencia FP16 de 5,06 MiB caben en el repo de 0,2 GB, lo que facilita el empaquetado en contenedores y la inferencia con 73,9x tiempo real en modo one-shot.
- Postproduccion de audio y limpieza de silencios: el gating duro a -240,0 dBFS y el limitador de headroom de ±0,85 permiten eliminar ruido residual y regular niveles en cadenas de postproduccion.

## Benchmarks y rendimiento

| Prueba | Resultado HSVC V5 |
|---|---|
| Suite 1: VC Score (multi-hablante, 4.320 evaluaciones, 16 modelos x 9 dominios x 5 condiciones) | 67,8 ± 1,8 (puesto #1 empatado, 14-0 Holm-Bonferroni, alfa=0,05) |
| Suite 1: VC Score (one-shot) | 67,6 ± 1,8 |
| Suite 1: VC-NoF0 (agnostico de tono) | 64,2 ± 2,0 |
| Suite 1: velocidad offline | 79,1x tiempo real |
| Suite 1: streaming 80 ms | 9,9 ms p50, 185,7 MiB de VRAM |
| Suite 1: silencio y pausas inter-frase | -240,0 dBFS |
| Suite 2: transposicion +12 semitonos | Pitch F1 de 0,918 a 0,922; error de octava del 4,1% al 4,2% |
| Suite 3: fine-tune 100 epocas en VCTK p225 | WER espanol 14,99% (ir=0,0) y 16,71% (ir=0,30); WER ingles 10,02%; Pitch F1 en canto 0,944; correlacion RMS espanol 0,973; comb de 200 Hz -1,79 dB |
| Suite 3: one-shot (RefEnc de 5,06 MiB) | WER ingles 7,56%; WER espanol 13,58%; Pitch F1 en canto 0,958; 73,9x tiempo real; 0,995 de preservacion de melodia |
| Suite 3: indice embebido FP16 de 4.096 centroides | 0,985 de recall coseno frente a FAISS IVFFlat de 237 MB; recuperacion en 0,25 ms en GPU; delta de WER en ingles 0,00% y en espanol +0,17% |

Comparacion con modelos externos recogida en la model card: en transposicion de octava el error de octava de HSVC V5 (4,1% a 4,2%) se compara con el 17,0% a 50,5% de modelos externos condicionados por F0; en fine-tuning sobre `p225` el WER espanol de 14,99% se compara con el 21,22% de RVC v2 entrenado 200 epocas durante 44 minutos.

## Requisitos de hardware
- Generador en FP32: 83,24 MiB de checkpoint; en FP16: 41,66 MiB.
- Codificador de referencia en FP32: 10,10 MiB; en FP16: 5,06 MiB.
- Discriminador para fine-tuning (`MultiDomainSANDiscriminator`, 5,06 M): 19,42 MiB.
- VRAM en streaming segun la model card: 174 a 186 MiB para el generador, medido en RTX 3060 Ti.
- Entrenamiento base realizado en una unica GPU de consumo de 8 GB (RTX 3060 Ti); el modelo cabe por tanto en GPUs de consumo como RTX 3060 Ti, RTX 4060 u 8 GB o superiores, y tambien en CPU aunque sin las cifras de latencia publicadas.
- No se han publicado cifras especificas para A100, H100 o RTX 4090.
- Opciones de despliegue: paquete PyPI `hsvc` (>=5.1.0) con `HSVCPipeline`, integracion con Applio; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de audio a audio.
- Latencia y throughput: 79,1x tiempo real en offline, 73,9x tiempo real en one-shot, 9,9 a 10,9 ms de p50 en streaming de 40 a 160 ms, y 0,25 ms para la recuperacion en el indice embebido.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / ventana | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HSVC-Base-48k V5 (IAHispano) | HSVC causal, 48 kHz, one-shot | 21,80 M (+2,64 M RefEnc) | Streaming 40/80/160 ms | VC Score 67,8 ± 1,8; Pitch F1 0,918-0,922 | MIT | `.pth` en Hugging Face, PyPI `hsvc` |
| RVC v2 (referencia citada en la model card) | Voice conversion en dos etapas | no disponible | no disponible | WER espanol 21,22% tras 200 epocas y 44 minutos en p225 | MIT segun el proyecto original (no verificado en esta ficha) | Ecosistema amplio alrededor de Applio |
| Modelos externos condicionados por F0 (referencia en Suite 2) | Voice conversion con F0 explicito | no disponible | no disponible | Error de octava del 17,0% al 50,5% | no disponible | no disponible |
| HSTTS-Base-48k V5 (IAHispano) | TTS, no conversion | 31 M | no disponible | no disponible | MIT | Hugging Face, companion del modelo |

## Limitaciones y advertencias
- La model card no publica un analisis de sesgos demograficos ni de comportamiento por acento o variedad dialectal; el corpus cubre 15 idiomas, pero no se detalla su composicion por genero, edad o acento.
- Al ser un modelo de conversion de voz generativa, existe riesgo de uso indebido para suplantacion de identidad o clonacion no consentida; la licencia MIT no impone restricciones de uso, por lo que el control debe aplicarse en la aplicacion.
- El modelo es de audio a audio y no procesa texto, imagenes ni herramientas; no debe emplearse como asistente general ni como modelo de razonamiento.
- La ventana de sintesis causal es de 50 ms y admite 40, 80 o 160 ms en streaming; para material no causal o de muy larga duracion no se documenta comportamiento.
- Las referencias one-shot se limitan a clips de 3 a 10 segundos; fuera de ese rango no se documenta calidad.
- El indice embebido k-means en FP16 pierde un 1,5% de recall coseno frente a FAISS IVFFlat y anade +0,17% de WER en espanol, segun los datos de la model card.
- No hay resultados de benchmarks en la model card para idiomas distintos del espanol y el ingles en la suite de inteligibilidad; para el resto de idiomas declarados no se aportan WER.
- Las cifras de rendimiento (79,1x tiempo real, 9,9 ms p50) se midieron en una RTX 3060 Ti; en otras GPU o en CPU no se han publicado mediciones.
- El repo ocupa 0,2 GB e incluye GPUs y discriminador; en produccion conviene verificar los checksums SHA-256 publicados antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Dataset: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h
- Codigo en GitHub: https://github.com/IAHispano/HSVC
- Paper completo (20 paginas, PDF): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper.pdf
- Paper compacto (5 paginas, PDF): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper_Compact_5p.pdf
- Paper de `vc-benchmark` (PDF): https://github.com/IAHispano/vc-benchmark/blob/main/paper/VC_Benchmark_Paper.pdf
- Paquete PyPI: https://pypi.org/project/hsvc/
- Modelo TTS complementario: https://huggingface.co/IAHispano/HSTTS-Base-48k_v5_31M
- Aplicacion Applio: https://github.com/IAHispano/Applio
- Demo en Hugging Face Space: https://huggingface.co/spaces/blaise-tk/Applio
