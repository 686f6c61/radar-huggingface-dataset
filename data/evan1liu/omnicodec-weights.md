# evan1liu/omnicodec-weights

## Resumen

OmniCodec (`v1.0.0`, extensión `.omni`) es un conjunto de pesos neuronales entrenados para compresión de imagen, audio y vídeo, publicados por el autor `evan1liu` bajo licencia MIT. No es un modelo de lenguaje: es un codec neural que combina redes neuronales de compresión con codificación entrópica rANS para reducir el tamaño de ficheros multimedia manteniendo calidad perceptual. El repositorio de Hugging Face ocupa 86,9 GB e incluye checkpoints separados para las tres modalidades (`OmniImage-V5.4`, `OmniAudio-V7`, `OmniVideo-V5.2`) junto con artefactos exportados a ONNX, WebGPU y CoreML.

La propuesta técnica se apoya en métricas perceptuales como guía de entrenamiento (`ColorVideoVDP`, `DeepGazeIII`, `DINOv2-S/14`) y en validación declarada sobre benchmarks no vistos (`TOPIQ-FR-PIPAL`, `Meta Audiobox Aesthetics`). El proyecto es relevante ahora porque propone un codec neural unificado, multiplataforma y de código abierto, con verificaciones de paridad SHA-256 para despliegue en dispositivos heterogéneos. La información pública disponible es escasa y procede casi exclusivamente de la model card y del repositorio GitHub enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por modalidad: imagen con encoder + modelo de entropía + decoder; audio con DAC-44k + RVQ + transformer jerárquico bidireccional + flow rectificado; vídeo con DCVC-UF HT-L + refiner temporal |
| Parametros totales | No disponible como cifra única; por componente: `OmniImage-V5.4` 17,74 M; `BiHierAudioPriorV7` 23,18 M + `OmniStereoFlowV7` 8,00 M; `DCVC-UF HT-L` 120,54 M + `TemporalStaticLockRefinerV5.2` 2,80 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 dinámico e INT8 estático en los artefactos ONNX exportados |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT (la model card menciona además Apache-2.0 para los checkpoints) |
| Formato de pesos | PyTorch (`.pt`), ONNX, WebGPU y CoreML |

## Arquitectura y entrenamiento

El componente de imagen (`OmniImage-V5.4`, 17,74 M de parámetros) se entrenó de extremo a extremo sin congelar encoder, modelo de entropía ni decoder, usando el optimizador MIT SOAP con `weight_decay=0.0` sobre 9.966 imágenes nativas de al menos 768 px. La supervisión combina `ColorVideoVDP` (`ppd=24`), seguimiento ocular humano de `DeepGazeIII`, sorpresa por parche denso con `DINOv2-S/14` a 518 px, recortes perceptuales locales de 128×128 muestreados por picos, un `DinoDiscriminator` sin escalado y bloqueo cruzado de color/contraste entre canales RGB. La model card afirma que no se emplean detectores de caras ni OCR y que no hay sobrecarga de VLM en tiempo de ejecución.

El componente de audio (`OmniAudio-V7`) usa `DAC-44k` con RVQ variable de Mid/Side adaptativo, enmascarado psicoacústico Bark de 4–16 kHz, un transformer jerárquico bidireccional de 8 pasadas (`BiHierAudioPriorV7`, 23,18 M) y rANS vectorizado en Rust con deriva cero. Las tasas declaradas son 9,9–12,0 kbps en música estéreo y 7,1 kbps en voz, ajustables entre 3,5 y 15 kbps, con un pico de VRAM de 1,87 GiB mediante solapamiento por bloques. Se acompaña de `OmniStereoFlowV7` (8,00 M), un flow condicional rectificado de 2 pasos a 48 kHz con crossover coseno de 0–6 kHz y puerta de energía Mid/Side por canal. El componente de vídeo (`OmniVideo-V5.2`) parte de `DCVC-UF HT-L` (120,54 M, bloques espacio-temporales conjuntos de 8 fotogramas), añade keyframes de `OmniImage`, pistas estéreo de `OmniAudio-V7` y un refinador no recursivo `TemporalStaticLockRefinerV5.2` (2,80 M) entrenado con `ColorVideoVDP` espacio-temporal a 30 fps.

## Capacidades

- Compresión neural de imágenes con codificación entrópica rANS y control de calidad perceptual.
- Compresión neural de audio estéreo a 48 kHz con tasas ajustables entre 3,5 y 15 kbps.
- Compresión neural de vídeo con bloques espacio-temporales de 8 fotogramas y pistas de audio integradas.
- Exportación multiplataforma verificada: 48/48 artefactos ONNX (FP32, FP16, INT8 dinámico, INT8 estático), WebGPU y CoreML, con manifiesto de paridad SHA-256 (`omni-runtime-v1.0.0`).
- Reconstrucción perceptual guiada por métricas humanas y de visión por computador durante el entrenamiento.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión semántica, tool calling, agentes, capacidades multilingües o modo de razonamiento. El modelo no es un LLM.

## Casos de uso

- Servicios de alojamiento de imágenes: sustituir la transcodificación WebP/AVIF por `OmniImage-V5.4` para reducir el peso de las imágenes servidas manteniendo calidad perceptual, con despliegue vía ONNX en el backend.
- Streaming de música de baja tasa: usar `OmniAudio-V7` a 9,9–12,0 kbps para emitir música estéreo en redes móviles congestionadas, ajustando la tasa entre 3,5 y 15 kbps según el ancho de banda disponible.
- Telefonía y voz sobre IP: emplear el modo de voz a 7,1 kbps con enmascarado psicoacústico Bark para llamadas con ancho de banda restringido.
- Archivado de vídeo 1080p: aplicar `OmniVideo-V5.2` con keyframes de `OmniImage` y audio de `OmniAudio-V7` para reducir el almacenamiento de grabaciones manteniendo pistas de sonido estéreo a 48 kHz.
- Despliegue en dispositivos de borde: usar los artefactos CoreML y WebGPU para compresión en navegador o en dispositivos Apple, con el manifiesto SHA-256 para verificar la integridad de los pesos.
- Pipelines de compresión en servidor con aceleración por GPU: integrar los checkpoints ONNX en servicios de transcodificación con cuantización INT8 para reducir el consumo de memoria.
- Investigación en codecs neuronales: reutilizar los checkpoints y el código del repositorio GitHub como línea base reproducible para experimentos de compresión perceptual.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (no se han verificado de forma independiente):

| Modalidad | Benchmark | Resultado declarado |
|---|---|---|
| Imagen | `TOPIQ-FR-PIPAL` (no visto) | -5,14 % BD-Rate frente a Stock MIT |
| Imagen | Prueba Turing ciega con humanos | 9/20 = 45 %, p = 0,748 (aprobado); 10/10, p = 0,001 frente a WebP del mismo tamaño |
| Audio | `Meta Audiobox Aesthetics` (no visto) | +0,081 PQ medio en 4/4 canciones |
| Audio | Prueba Turing ciega con humanos | 6/10 = 60 %, p = 0,377 |
| Vídeo | `TOPIQ-FR-PIPAL` 1080p por fotograma (no visto) | -5,36 % BD-Rate en los 4 QP frente a Stock MS `HT-L` |
| Vídeo | Prueba Turing ciega con humanos | 6/8 = 75 %, p = 0,145 |

La model card menciona además 110 criterios forenses de imagen y 116 de audio, y 110 de vídeo, sin detallar los resultados individuales.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra global; el componente de audio declara un pico de 1,87 GiB con procesamiento por bloques solapados. Los componentes de imagen (17,74 M) y vídeo (120,54 M + 2,80 M) son lo bastante pequeños para caber en GPU de consumo en FP16, aunque no se publican cifras de VRAM.
- GPU recomendadas: no disponibles. Por tamaño de parámetros, los checkpoints de imagen y audio caben en GPU de consumo (RTX 3060 o superiores); el de vídeo (120,54 M) también cabe en GPU de consumo en FP16, pero no hay datos de latencia.
- Cabe en GPU de consumo: sí, según el tamaño de los parámetros; sin cifras oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (FP32, FP16, INT8 dinámico y estático), WebGPU, CoreML y el runtime Rust con rANS incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codec.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniCodec v1.0.0 | Codec neural (imagen, audio, vídeo) | 17,74 M (imagen), 23,18 M + 8,00 M (audio), 120,54 M + 2,80 M (vídeo) | MIT | Hugging Face y GitHub |
| DCVC-UF HT-L (Microsoft, CVPR 2026) | Codec neural de vídeo | 120,54 M | No disponible | Referenciado como base de `OmniVideo-V5.2` |
| DAC-44k (Descript) | Codec neural de audio | No disponible | MIT (según la model card) | Usado como base de `OmniAudio-V7` |
| WebP / AVIF | Codecs de imagen clásicos | No aplica | BSD / Apache-2.0 (AVIF) | Estándar |

No se dispone de comparativas publicadas frente a otros codecs neuronales de imagen como HiFiC o Ballé et al. más allá de la referencia a "Stock MIT" en la model card.

## Limitaciones y advertencias

- La información pública es muy escasa: la model card no detalla composición completa de los datasets, hiperparámetros de entrenamiento ni resultados de benchmarks verificables de forma independiente.
- Los resultados de BD-Rate y de pruebas Turing proceden del propio autor; no hay replicación externa.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción prácticamente nula y ausencia de validación comunitaria.
- La model card menciona simultáneamente licencias MIT y Apache-2.0 para los checkpoints; conviene verificar la licencia aplicable a cada componente antes de uso comercial.
- El tamaño del repositorio (86,9 GB) implica un coste de almacenamiento y descarga considerable.
- No hay información sobre sesgos, alucinaciones ni limitaciones idiomáticas porque el modelo no procesa lenguaje natural.
- El despliegue en producción requiere integrar el runtime rANS en Rust y los artefactos ONNX/CoreML/WebGPU; no se documentan niveles de servicio, latencias ni pruebas de carga.
- La fecha de creación del repositorio (2026-12-12) y las referencias a un paper CVPR 2026 deben tratarse con cautela hasta confirmar su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/evan1liu/omnicodec-weights
- Repositorio GitHub y estudio interactivo: https://github.com/evan1liu/omnicodec
