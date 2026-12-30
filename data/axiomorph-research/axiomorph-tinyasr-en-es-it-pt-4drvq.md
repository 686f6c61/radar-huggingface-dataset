# axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-4DRVQ

## Resumen

Axiomorph-TinyASR-en-es-it-pt-4DRVQ es un modelo de reconocimiento automático del habla (ASR) derivado de TelegramMessenger/TinyASR, desarrollado por Axiomorph Research y publicado bajo licencia Apache-2.0. Su objetivo es ofrecer un sistema de transcripción cuádruple (ingles, espanol, italiano y portugues) con un peso extremadamente reducido, orientado a despliegue en entornos edge y dispositivos con recursos muy limitados. Para ello, el modelo aplica esquemas de cuantizacion vectorial de cuarta dimension (4D-VQ y 4D-RVQ) sobre los pesos del modelo base, generando dos niveles de despliegue en ficheros `.safetensors.gz`.

La propuesta destaca por eliminar la dependencia de PyTorch en inferencia: los pesos pueden cargarse directamente desde NumPy puro con paridad bit-exacta (`0.000000` de diferencia maxima absoluta frente a PyTorch). El tier principal `parity_27m` ocupa 27,17 MiB (frente a los 252,62 MiB del FP32 oficial, unas 9,30 veces menos), y el tier `ultra_edge_19m` reduce el peso a 19,53 MiB (12,93 veces menos que FP32), con una trade-off declarada de entre 1,3 y 2,5 puntos porcentuales de WER.

La relevancia actual del modelo radica en su enfoque de cuantizacion agresiva con verificación estadistica rigurosa: el autor publica pruebas de paridad exacta de McNemar frente al modelo FP32 e INT4 oficiales, y documenta explicitamente las limitaciones en ingles (FLEURS en_us) y el compromiso de precision del tier sub-20 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (Zipformer2 segun la model card) con decodificador modified-RNN-T sin cabeza de duracion (TDT) |
| Parametros totales | no disponible (el modelo base TinyASR tiene 252,62 MiB en FP32; el numero exacto de parametros no se indica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4D-VQ y 4D-RVQ (dos tiers: `parity_27m` con 4D-RVQ y `ultra_edge_19m` con 4D-VQ) |
| Idiomas soportados | ingles (en), espanol (es), italiano (it), portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors.gz` (carga directa en NumPy puro o PyTorch; unpack a `.safetensors` en float16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del upstream TelegramMessenger/TinyASR: un encoder Zipformer2 combinado con un decodificador RNN-T modificado de tipo convolucional y sin estado (stateless), sin cabeza de duracion TDT. La decodificacion con `beam=4` requiere el `modified_beam_search` de Icefall con fusion de rutas mediante `logaddexp` y un simbolo por frame. Sobre ese backbone, Axiomorph aplica una cuantizacion vectorial de cuarta dimension (4D-VQ / 4D-RVQ) que comprime los pesos a ficheros `.safetensors.gz` verificables por SHA-256.

Los datos de entrenamiento del modelo base no se detallan en la model card. Lo que si se documenta es el protocolo de evaluacion: 600 enunciados reales (200 de `openslr/librispeech_asr test-clean` y 400 de `google/fleurs test`, 100 por cada variante en_us, es_419, it_it y pt_br), decodificados con `beam=4` y cargados en frio con verificacion SHA-256. El autor reporta paridad bit-exata (`max_abs_diff = 0.000000`) entre los cargadores de NumPy puro y PyTorch, tanto en CPU como en CUDA, y cero transcripciones vacias y cero fugas de tokens especiales en las 4.800 evaluaciones realizadas (4 brazos por 2 modos de decodificacion).

## Capacidades

- Reconocimiento automatico del habla multilingue en ingles, espanol, italiano y portugues.
- Transcripcion de audio con decodificacion beam search (beam=4 con `modified_beam_search` de Icefall).
- Inferencia sin PyTorch: carga de pesos y ejecucion mediante NumPy puro o PyTorch.
- Verificacion de integridad de pesos por SHA-256 y desempaquetado a `.safetensors` en float16.
- Despliegue en entornos edge con presupuesto de almacenamiento por debajo de 20 MiB (tier `ultra_edge_19m`).
- Ejecucion en CPU y GPU CUDA (verificada numericamente en ambos).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.

## Casos de uso

- Transcripcion en dispositivos edge con almacenamiento restringido: el tier `ultra_edge_19m` ocupa 19,53 MiB y permite integrar ASR cuatrilingue en dispositivos con poco espacio de almacenamiento o ancho de banda de distribucion bajo, manteniendo cero transcripciones vacias en las 600 utt. evaluadas.
- Subtitulado y transcripcion en tiempo real en aplicaciones de chat o voz sobre IP: el modelo base TinyASR esta disenado para ASR ultraligero y el tier `parity_27m` ofrece paridad estadistica con el INT4 oficial en cuatro de las cinco suites evaluadas.
- Procesamiento de voz en el navegador o en entornos sin PyTorch: la carga directa desde NumPy puro (sin dependencia de PyTorch) permite ejecutar inferencia en runtimes ligeros y contenedores minimos.
- Transcripcion multilingue de contenido audiovisual europeo: cubre ingles, espanol, italiano y portugues con un unico modelo, lo que simplifica pipelines que antes requerian modelos separados por idioma.
- Sistemas de dictado o comandos de voz en aplicaciones de escritorio: la reduccion de 9,30 veces respecto al FP32 oficial facilita distribuir el modelo empaquetado en instaladores de tamano contenido.
- Evaluacion de tecnicas de cuantizacion vectorial en investigacion: el modelo sirve como caso de estudio reproducible de 4D-VQ/4D-RVQ con verificacion SHA-256, paridad bit-exacta frente a FP32 e informes estadisticos de McNemar y de cotas Clopper-Pearson.

## Benchmarks y rendimiento

Resultados publicados en la model card con Icefall `modified_beam_search` (`beam=4`) sobre 600 enunciados reales. Valores en formato `WER% / CER%`.

| Modelo (`beam=4`) | Tamano (`.safetensors.gz`) | LibriSpeech (200 en) | FLEURS en_us (100 en) | FLEURS es_419 (100 es) | FLEURS it_it (100 it) | FLEURS pt_br (100 pt) | Blanks norm. | Fugas |
|---|---|---|---|---|---|---|---|---|
| Official FP32 | 252,62 MiB | 4,197 / 1,746 | 10,812 / 5,805 | 5,994 / 2,044 | 5,284 / 1,453 | 7,211 / 2,785 | 0 | 0 |
| Official Telegram INT4 g64 | 31,85 MiB | 4,472 / 1,799 | 9,995 / 5,243 | 5,692 / 1,924 | 5,479 / 1,565 | 7,020 / 2,678 | 0 | 0 |
| `parity_27m` (4D-RVQ) | 27,17 MiB | 5,046 / 2,217 | 11,581 / 6,277 | 6,468 / 2,157 | 5,871 / 1,565 | 7,545 / 2,859 | 0 | 0 |
| `ultra_edge_19m` (4D-VQ) | 19,53 MiB | 5,771 / 2,341 | 12,494 / 6,360 | 7,115 / 2,412 | 7,045 / 1,978 | 8,978 / 3,353 | 0 | 0 |

Resumen estadistico pareado para `parity_27m` (`beam=4`):
- Frente a INT4 oficial: paridad exacta de McNemar en cuatro de cinco suites (`LS p = 0,1934`, `es_419 p = 0,0730`, `it_it p = 0,8555` con empate exacto de CER en 1,565 % pasando Bonferroni, `pt_br p = 0,2005`).
- Frente a FP32 oficial: paridad McNemar en las tres suites romance (`es_419 +0,474 pp p = 0,1849`; `it_it +0,587 pp p = 0,4421`; `pt_br +0,334 pp p = 0,6636`), con colas `p95` por debajo de +10,0 pp en las cinco suites.
- Cero transcripciones vacias y cero fugas de tokens especiales en las 4.800 evaluaciones (4 brazos por 2 modos), con cota superior Clopper-Pearson al 95 % de 0,0624 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano de artefacto, `parity_27m` ocupa 27,17 MiB en disco (28,77 MiB sin comprimir) y `ultra_edge_19m` 19,53 MiB (22,50 MiB sin comprimir); con unpack a float16 el consumo de memoria es del orden de decenas de MiB, aunque el enunciado del autor no cifra la VRAM total de inferencia.
- GPU recomendadas: no se enumeran modelos concretos en la model card; se verifica ejecucion en CPU y CUDA.
- Cabe en GPU consumer: si, por el tamano de los pesos (por debajo de 30 MiB), cualquier GPU consumer moderna puede alojarlo; no se especifican modelos concretos.
- Opciones de despliegue: carga directa desde NumPy puro (sin PyTorch) o desde PyTorch, mediante el script `axiomorph_tinyasr_4dvq_cli.py` (subcomandos `verify` y `unpack`). No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI; la decodificacion `beam=4` requiere `modified_beam_search` de Icefall.
- Latencia y throughput: no disponibles. La model card indica verificacion numerica en CPU y CUDA pero no publica cifras de latencia ni de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano | Rendimiento (referencia) |
|---|---|---|---|---|---|---|
| Axiomorph-TinyASR-en-es-it-pt `parity_27m` | no disponible (derivado de TinyASR) | no disponible | en, es, it, pt | Apache-2.0 | 27,17 MiB (`.safetensors.gz`) | LS 5,046 / 2,217; FLEURS es_419 6,468 / 2,157; it_it 5,871 / 1,565; pt_br 7,545 / 2,859 |
| TelegramMessenger/TinyASR INT4 g64 | no disponible (FP32 252,62 MiB) | no disponible | en, es, it, pt | Apache-2.0 | 31,85 MiB | LS 4,472 / 1,799; FLEURS es_419 5,692 / 1,924; it_it 5,479 / 1,565; pt_br 7,020 / 2,678 |
| TelegramMessenger/TinyASR FP32 | no disponible | no disponible | en, es, it, pt | Apache-2.0 | 252,62 MiB | LS 4,197 / 1,746; FLEURS es_419 5,994 / 2,044; it_it 5,284 / 1,453; pt_br 7,211 / 2,785 |
| Axiomorph-TinyASR-en-es-it-pt `ultra_edge_19m` | no disponible | no disponible | en, es, it, pt | Apache-2.0 | 19,53 MiB (`.safetensors.gz`) | LS 5,771 / 2,341; FLEURS es_419 7,115 / 2,412; it_it 7,045 / 1,978; pt_br 8,978 / 3,353 |

No se dispone en la informacion proporcionada de comparativas con otros modelos ASR fuera de la familia TinyASR.

## Limitaciones y advertencias

- Brecha residual en ingles: en FLEURS en_us (`beam=4`), `parity_27m` empeora en +1,586 pp de WER frente a INT4 (`p = 0,00109`) y +0,769 pp frente a FP32 (`p = 0,0488`). En `beam=1`, la diferencia es de +0,913 pp de WER / +0,033 pp de CER frente a INT4, y LibriSpeech queda en +0,849 pp frente a FP32 (`p = 0,0079`). Para cargas solo en ingles, el autor recomienda la variante `en-ru-uk` (`4,771 %` LS / `9,515 %` en_us).
- Tamano muestral y colas de error: con 100 enunciados FLEURS por idioma y 200 de LibriSpeech, los intervalos bootstrap Bonferroni al 99,0 % (`alpha/5`) superan +0,50 pp de semiancho. Frente a INT4 con `beam=4`, las colas `p95` a nivel de enunciado alcanzan +13,33 pp en en_us y +10,53 pp en it_it.
- Decodificador sin cabeza TDT: la decodificacion con `beam=4` debe usar `modified_beam_search` de Icefall con fusion de rutas `logaddexp` y un simbolo por frame; no se debe asumir decodificacion TDT.
- Compromiso del tier sub-20 MiB: `ultra_edge_19m` sacrifica entre +1,30 y +2,50 pp de WER frente a INT4 a cambio de reducir 12,3 MiB, manteniendo cero transcripciones vacias en las 600 utt. evaluadas.
- Alcance de la verificacion: todas las cargas, comprobaciones SHA-256 y evaluaciones WER/CER se realizaron en CPU y CUDA; no se documentan resultados en dispositivos moviles reales ni en aceleradores dedicados (NPU, DSP).
- Sesgos: no se detallan analisis de sesgos por acento, genero o dominio en la model card.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con obligacion de atribucion al modelo base TelegramMessenger/TinyASR.
- No se documentan datos sobre alucinacion en ASR mas alla de las metricas de WER/CER, ni limites de longitud de contexto o de audio.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-4DRVQ
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Sitio del autor: https://www.axiomorph-research.org
- Datasets de evaluacion citados: `openslr/librispeech_asr` (test-clean) y `google/fleurs` (test: en_us, es_419, it_it, pt_br)
