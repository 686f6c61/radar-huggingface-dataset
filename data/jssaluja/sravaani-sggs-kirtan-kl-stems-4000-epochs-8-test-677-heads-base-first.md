# jssaluja/sravaani-sggs-kirtan-kl-stems-4000-epochs-8-test-677-heads-base-first

## Resumen

SraVaani Kirtan KL Stems es un modelo de reconocimiento automatico del habla (ASR) especializado en la transcripcion de kirtan, el canto devocional sij, y de paath (recitacion hablada de las escrituras sijs). Lo desarrolla el autor independiente `jssaluja` dentro del ecosistema SraVaani, una familia de modelos orientada al dominio del gurbani. El modelo parte de un FastConformer CTC ya entrenado sobre escrituras sijs y se refina para tolerar la presencia de instrumentacion musical (tabla, harmonio, tanpura) que degrada los sistemas ASR convencionales.

La innovacion principal es la combinacion de destilacion por divergencia KL a nivel de frame desde un profesor congelado sobre voces limpiadas con BS-RoFormer, junto con perdida CTC supervisada sobre kirtan con instrumentos remezclados. Esto permite al modelo aprender a ignorar la musica sin perder precision en el habla limpia. El resultado es un modelo de unos 433 millones de parametros entrenables que mantiene un WER del 0,62 % en paath hablado limpio y reduce a cero las falsas alarmas sobre musica pura.

Es relevante porque el ASR comercial apenas cubre el punyabi cantado con acompanamiento instrumental, y los repositorios publicos de este tipo son practicamente inexistentes. El modelo se distribuye como checkpoint PyTorch (`model.pt`) compatible con exportacion a ONNX y Core ML, pensado para despliegue on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza CTC principal y cabezas auxiliares (`base_head`, `first_head`) |
| Parametros totales | 433.489.503 parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 512 frames segun el artefacto `gurbani_512.model`) |
| Tipos de cuantizacion | no disponible (exportacion ONNX y Core ML mencionada, sin detalle de cuantizacion) |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`), exportacion ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo es un FastConformer (variante convolucional-aumentada de Conformer optimizada para ASR) con decodificacion CTC. Sobre el encoder se anaden tres cabezas: la cabeza CTC principal y dos cabezas auxiliares de letras (`base_head` y `first_head`), que actuan como supervisión complementaria sobre la salida. El entrenamiento combina cuatro senales: destilacion KL a nivel de frame desde un profesor congelado (el modelo padre) aplicada sobre voces limpiadas con BS-RoFormer, perdida CTC sobre kirtan con instrumentos remezclados, y dos perdidas auxiliares ponderadas a 0,3 cada una. Los pesos de perdida son `kl=0.1`, `ctc=1`, `enc=0.05`.

El conjunto de entrenamiento contiene 3.820 stems de kirtan core y 180 de Sukhpal no-raag, con batches balanceados 50/50 y ganancia instrumental `g` muestreada entre 0,0 y 1,8. Se anade un 25 % de replay de paath hablado limpio (3.000 clips, excluyendo paath cantado o instrumental) y un 2,5 % de musica pura (379 clips) para ensenar al modelo a producir salidas vacias ante audio no vocal. El optimizador es AdamW con `lr=3e-06`, warmup lineal del 10 % y decaimiento coseno, 8 epocas de 500 pasos con batch de 8. El checkpoint seleccionado es la epoca 1.

## Capacidades

- Transcripcion de kirtan cantado con acompanamiento instrumental (tabla, harmonio, tanpura) en punyabi.
- Transcripcion de paath hablado limpio con WER del 0,62 %.
- Rechazo de musica pura: 0 falsas alarmas sobre 179 clips held-out.
- Robusto a variaciones de ganancia instrumental entre 0,0 y 1,8.
- Salida CTC a nivel de caracter, adecuada para alineamiento y busqueda lexica posterior.
- Cabezas auxiliares de letras que pueden aprovecharse para post-procesado o rescoring.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidad multilingue limitada al punyabi.

## Casos de uso

- Subtitulado automatico de grabaciones de kirtan en gurdwaras: el modelo tolera la mezcla de voz cantada e instrumentos, por lo que puede generar transcripciones alineadas con el audio sin separacion previa de fuentes.
- Archivado y busqueda de grabaciones historicas: al producir transcripciones en punyabi, permite indexar horas de kirtan y habilitar busqueda por texto sobre la escritura recitada.
- Aplicaciones devocionales moviles: la exportacion a Core ML y ONNX permite integrar el modelo en apps iOS y Android para transcripcion on-device sin conexion.
- Transcripcion de paath en directo: con WER inferior al 1 % en habla limpia, es apto para generar texto sincronizado durante retransmisiones de recitacion.
- Investigacion en ASR de dominio religioso: sirve como linea base reproducible para experimentos de destilacion y aumento de datos con separacion de fuentes (BS-RoFormer).
- Filtrado y curaduria de datasets: la tasa nula de falsas alarmas sobre musica pura permite descartar automaticamente clips no vocales en pipelines de recoleccion de kirtan.
- Generacion de corpus alineados para entrenamiento de modelos TTS en punyabi: la salida CTC con timestamps facilita la segmentacion a nivel de caracter.

## Benchmarks y rendimiento

| Metrica | Epoca 1 | Epoca 2 |
|---|---:|---:|
| Perdida de entrenamiento | 0,1541 | 0,1073 |
| Kirtan WER (677 clips no vistos) | 18,97 % | 19,02 % |
| Kirtan nCER | 6,74 % | 6,78 % |
| Paath WER (validacion limpia) | 0,62 % | 0,54 % |
| Paath nCER | 0,05 % | 0,02 % |
| Falsas alarmas en musica pura | 0/179 | 0/179 |

No se han publicado comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,7 GB solo para pesos (433 M de parametros), mas activaciones y buffers de atencion; en la practica entre 2 y 3 GB.
- En FP16 o BF16 el peso baja a unos 0,87 GB; en INT8 a unos 0,43 GB, aunque no se documenta cuantizacion oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4). Para lotes grandes o baja latencia, A10G, L4 o A100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4070, RTX 4090, e incluso en Apple Silicon via Core ML.
- Opciones de despliegue: PyTorch nativo con `final/model.pt` y `final/gurbani_512.model`, exportacion ONNX (`export_sravaani_onnx.py`) y Core ML. No se menciona soporte para vLLM, llama.cpp ni Ollama (no aplican a ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani Kirtan KL Stems (este) | 433 M | ventana de 512 frames | kirtan y paath en punyabi | no disponible | Hugging Face |
| Modelo padre SraVaani SGGS NCER | no disponible | no disponible | escrituras sijs, sin robustez musical | no disponible | Hugging Face |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingue general | MIT | OpenAI / Hugging Face |
| IndicWhisper / modelos ASR indicos | variable | variable | lenguas indicas, habla general | variable | Hugging Face |

No se dispone de resultados comparativos publicados entre este modelo y las alternativas en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Dominio muy restringido: solo punyabi, orientado a kirtan y paath; el rendimiento fuera de ese registro no esta caracterizado.
- WER del 18,97 % en kirtan no visto: util para subtitulado asistido, pero insuficiente para transcripcion automatica sin revision humana.
- Licencia no especificada: no se puede asumir uso comercial; conviene contactar con el autor antes de desplegar en produccion.
- El checkpoint seleccionado es la epoca 1; la epoca 2 mejora ligeramente en paath pero empeora en kirtan, lo que sugiere sobreajuste temprano y sensibilidad al numero de pasos.
- Riesgo de alucinacion en pasajes instrumentales largos no cubiertos por el conjunto de replay de musica (solo 379 clips).
- Modelo de un unico autor sin proceso de revision por pares ni evaluacion externa; los numeros provienen de la propia model card.
- Sin informacion sobre sesgos demograficos, variedades dialectales del punyabi ni robustez ante ruido ambiental distinto de la musica.
- El repositorio pesa 12,3 GB, lo que incluye probablemente checkpoints intermedios; el artefacto de inferencia es solo `final/model.pt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-4000-epochs-8-test-677-heads-base-first
- Modelo padre: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Perfil del autor: https://huggingface.co/jssaluja
- BS-RoFormer (separacion de fuentes vocales): no disponible en la informacion proporcionada
- Script de exportacion ONNX (`export_sravaani_onnx.py`): incluido en el repositorio del modelo
- Paper o blog tecnico: no disponible
