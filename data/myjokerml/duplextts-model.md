# MYJOKERML/DuplexTTS-model

## Resumen

DuplexTTS-model es un conjunto de overlays de adaptacion para el modelo base `nvidia/personaplex-7b-v1`, desarrollado por el usuario MYJOKERML en el marco del proyecto DuplexTTS (DuplexTTS: A Scalable Framework for Full-Duplex Conversational Speech Synthesis and Evaluation). Su proposito es habilitar la generacion autonoma nativa de dialogos hablados en modo full-duplex, donde un unico modelo PersonaPlex de 7.000 millones de parametros genera simultaneamente a ambos interlocutores (Speaker A y Speaker B) con estados causales independientes y un flujo de retroalimentacion acustica compartido.

El repositorio no contiene los pesos base de NVIDIA, sino dos overlays de inferencia: `policy_overlay.pt` (etapa 1, adaptacion del backbone temporal/texto mediante GRPO a nivel de dialogo) y `acoustic_overlay.pt` (etapa 2, destilacion de profundidad acustica con backbone congelado). Juntos reproducen las condiciones de produccion usadas para generar 58.985 dialogos en ingles (983,1 horas) del dataset `MYJOKERML/DuplexTTS`.

Es relevante ahora porque propone un enfoque de sintesis conversacional full-duplex sin turnos explicitos, con evaluacion cuantitativa publicada en OpenReview y un pipeline reproducible, aunque su licencia restringe el uso a investigacion no comercial y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PersonaPlex 7B (backbone transformer temporal/texto + modulos acusticos Depth/depformer, con codificador Mimi a 12,5 Hz) |
| Parametros totales | ~7.000 millones (modelo base PersonaPlex 7B); tamano de repo 16,5 GB (overlays: ~12,74 GiB policy + ~2,60 GiB acoustic) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (dialogos autonomos de 60 segundos) |
| Tipos de cuantizacion | no disponible (overlays en `bfloat16`; tensores 1D de norma en `float32`) |
| Idiomas soportados | ingles (en) |
| Licencia | duplextts-model-research-only (licencia de investigacion no comercial; cumple aviso de NVIDIA PersonaPlex upstream) |
| Formato de pesos | PyTorch (`.pt`); el modelo base usa `safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/personaplex-7b-v1` (revision `fdaf4090a61cb315c138a1faee287ffd6c716309`) y aplica una adaptacion en dos etapas. En la etapa 1 (`policy_overlay.pt`), se actualiza el backbone temporal y de texto de PersonaPlex (`transformer`, `out_norm`, `text_emb`, `text_linear`; 195 tensores) mediante GRPO con recorte sobre tokens de texto, aplicado a dialogos autonomos completos de 60 segundos con recompensas semanticas de seis dimensiones y regularizacion KL de referencia (`step=64`). El overlay se empaqueta en `bfloat16` solo para inferencia, sin estados de optimizador ni RNG.

En la etapa 2 (`acoustic_overlay.pt`), con el backbone de la etapa 1 congelado, se destilan los modulos acusticos Depth (`depformer`, `depformer_in`, `depformer_emb`, `depformer_text_emb`, `linears`; 264 tensores) frente a la posterior acustica del PersonaPlex original (`step=768`, KL de desarrollo de 0,0678 a 0,0390). El overlay acustico queda vinculado criptograficamente al de politica, de modo que `duplex_omni.generation.personaplex_backend` carga ambos sin modificar codigo. La generacion usa un reloj de tramas Mimi a 12,5 Hz con retroalimentacion acustica compartida calculada como `0,5 * (x_A + x_B)`.

## Capacidades

- Sintesis de dialogo hablado full-duplex nativo: un modelo genera a ambos interlocutores con estados causales independientes.
- Generacion autonoma de dialogos completos de 60 segundos sin cambios de turno explicitos.
- Flujo de retroalimentacion acustica compartido a 12,5 Hz (codificacion Mimi), con salida de audio sincronizado a 24 kHz en doble pista `FLOAT32`.
- Conversacion multi-turno con progresion de dialogo y adherencia de rol evaluables (recompensas semanticas de seis dimensiones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: pipeline de ordenes precompilado con verificacion de hashes (preflight) y configuracion de backend lista para usar.

## Casos de uso

- Generacion de datos sinteticos de dialogo conversacional: el pipeline de ordenes y el backend R79 permiten sintetizar dialogos en ingles con verificacion criptografica de assets, util para construir datasets de entrenamiento a escala similar a las 983,1 horas del dataset DuplexTTS.
- Investigacion en interaccion full-duplex: evaluar modelos de escucha y habla simultaneas en escenarios de desarrollo compartidos (20 escenarios en la Tabla 1 del paper) con metricas de coherencia, turn-taking y adherencia de rol.
- Benchmarking acustico y de calidad de voz: comparar SCOREQ y naturalidad frente al PersonaPlex original en las mismas condiciones de inferencia.
- Prototipado de agentes conversacionales por voz en entornos de laboratorio: integrar el backend en el codebase DuplexTTS para demostraciones academicas y demos de audio.
- Ablaciones de adaptacion (politica frente a destilacion): reutilizar los dos overlays por separado para estudiar el efecto de GRPO en backbone y de la destilacion acustica, ya documentado en la tabla de etapas.
- Reproducibilidad de experimentos: los archivos `checksums.json`, `backend-r79.example.json` y el toml de contrato permiten reproducir exactamente la generacion de produccion en infraestructura de investigacion con GPU.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper (20 escenarios de desarrollo compartidos):

| Etapa del modelo | SCOREQ (↑) | Role Adherence | Dialogue Progression | Turn-Taking | Naturalness | Coherence | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| PersonaPlex-7B sin adaptar | 3,749 | 2,40 | 1,90 | 3,00 | 2,65 | 3,15 | 2,65 |
| + Etapa 1: GRPO de backbone (policy_overlay.pt) | 3,571 | 3,30 | 2,40 | 3,90 | 3,00 | 4,10 | 3,60 |
| + Etapa 2: KD acustica (policy + acoustic, R79) | 3,765 | 3,05 | 2,20 | 3,45 | 3,00 | 3,70 | 3,10 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible; las metricas corresponden a evaluacion semantica y acustica de dialogo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los overlays suman ~15,34 GiB en `bfloat16`, por lo que el modelo cargado con pesos base de PersonaPlex 7B supera los 14 GiB en `bfloat16` y previsiblemente los 16-24 GiB de VRAM.
- GPUs recomendadas: no disponibles; la generacion se ejecuta descrita como "synchronized 24 kHz FLOAT32 dual-track dialogues on GPU" en el codebase DuplexTTS.
- Encaje en GPU de consumo: no disponible como dato confirmado; por el tamano (~7B y repo de 16,5 GB) es probable que no encaje en tarjetas de 8-12 GiB sin cuantizacion adicional.
- Opciones de despliegue: runtime fijado de PersonaPlex dentro del codebase DuplexTTS (`duplex_omni.generation.personaplex_backend`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuplexTTS-model (R79 sobre PersonaPlex-7B) | ~7B (overlays sobre base PersonaPlex 7B) | no disponible | Overall 3,10; SCOREQ 3,765 (Tabla 1) | duplextts-model-research-only (no comercial) | Overlays en HF + base NVIDIA aparte |
| nvidia/personaplex-7b-v1 (sin adaptar) | 7B | no disponible | Overall 2,65; SCOREQ 3,749 | NVIDIA Open Model License (via NVIDIA) | En HF por NVIDIA |
| Alternativas de sintesis full-duplex: no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporte de ingles; la model card no documenta otros idiomas.
- Licencia `duplextts-model-research-only` de investigacion no comercial: no apta para uso comercial y sujeta al aviso de cumplimiento de NVIDIA PersonaPlex upstream.
- No incluye los pesos base: requiere descargar `nvidia/personaplex-7b-v1` aceptando su licencia y preparar el runtime fijado; la generacion depende del codebase DuplexTTS (en preparacion) y de hashes exactos.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser dialogos generados autonomamente en ingles, la calidad depende de los escenarios del plan de ordenes.
- La tabla muestra que la etapa 1 mejora coherencia y rigor de rol pero degrada SCOREQ (3,749 a 3,571); la etapa 2 restaura SCOREQ a 3,765 a costa de reduzir algunos indicadores semanticos (Overall 3,60 a 3,10).
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, publicado el mismo dia (2026-12-29); no hay evidencia publica de uso en produccion.
- Requiere GPU con VRAM considerable y precision `bfloat16`; no se documentan rutas de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/MYJOKERML/DuplexTTS-model
- Modelo base: https://huggingface.co/nvidia/personaplex-7b-v1
- Dataset: https://huggingface.co/datasets/MYJOKERML/DuplexTTS
- Paper (OpenReview): https://openreview.net/forum?id=I2GBplEVHX
- Demo de audio: https://duplextts.github.io
- Repositorio de codigo (pendiente de publicacion): https://github.com/MM-Speech/DuplexTTS
