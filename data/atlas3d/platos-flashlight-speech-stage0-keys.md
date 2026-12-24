# Atlas3D/platos-flashlight-speech-stage0-keys

## Resumen

`Atlas3D/platos-flashlight-speech-stage0-keys` no es un modelo de lenguaje ni un modelo TTS utilizable, sino un paquete de artefactos derivados de investigacion en interpretabilidad mecanica del habla. Lo publica Atlas 3D bajo licencia Apache-2.0 y contiene mapas de alineamiento ortogonal derivados (matrices `O(d_max)`, `O(16)`, bases de Stiefel y rotaciones de consenso Simultaneous-GPA), un adaptador SwiGLU de `61.448 B` en FP16 y tablas de auditoria CSV/JSON. El repositorio ocupa 0,0 GB porque no redistribuye ningun peso original de los modelos base.

El objetivo del paquete es publicar tanto resultados positivos de alineamiento rigido de prosodia entre habla y TTS (por ejemplo, la correspondencia `Whisper-L8 <-> Qwen3-TTS-Tok-L8` con `+0.3312` en portadora no vista y `+0.8431` en semilla no vista) como fronteras negativas falsificadas de forma explicita (alineamiento directo `Text -> TTS`, filogenia textual global y WALS sobre `26.796` lenguas, prueba de script en `Gemma-4 L24`). Todo ello con recibos verificables en CPU.

Su relevancia es de tipo metodologico: establece un patron de publicacion auditable para investigacion de interpretabilidad (pines SHA-256 de los 9 modelos upstream, manifiestos JSON, scripts de verificacion sin GPU), pero no ofrece capacidad generativa alguna por si mismo. Cualquier uso downstream exige descargar los modelos base fijados y el codigo del repositorio complementario en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de artefactos derivados (mapas ortogonales, bases de Stiefel, adaptador SwiGLU). Construido sobre Whisper-small.en, WavLM-base-plus-sv, Qwen3-TTS-12Hz (tokenizer y bases 0.6B/1.7B), Qwen3.5-4B, Qwen3-8B, BAAI/bge-small-en-v1.5 y Gemma-4-E4B-it (solo metricas) |
| Parametros totales | No aplica: `0 B` de pesos originales redistribuidos; adaptador derivado de `61.448 B` (FP16, 19 tensores) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica al paquete; depende del modelo upstream que se ejecute (`no disponible`) |
| Tipos de cuantizacion | No aplica: `float64`/`float32` en `keys/stage0_derived_rigid_keys.npz` y `FP16` en `keys/arm_c_swiglu_61kb_adapter.npz` |
| Idiomas soportados | No disponibles (el paquete no es multilingue por si mismo) |
| Licencia | Apache-2.0 (SHA-256 `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`) |
| Formato de pesos | NumPy `.npz` y manifiestos JSON; sin `.safetensors`, `.bin`, `.gguf`, `.pt`, `.onnx` ni `.ckpt` |

## Arquitectura y entrenamiento

El repositorio no entrena nada por si mismo: publica un checkpoint intermedio de una investigacion en curso, con `29` ficheros y `35.203.348` bytes (`33,57 MiB`). Los componentes son `keys/stage0_derived_rigid_keys.npz` (28 matrices derivadas: `O(d_max)`, `O(16)`, bases de Stiefel y rotaciones de consenso Simultaneous-GPA, `25,6 MB`, error maximo de ortogonalidad `5,52e-14`), `keys/arm_c_swiglu_61kb_adapter.npz` (19 tensores FP16, `61.448 B` de carga util / `67.192 B` en NPZ, con `0 B` de pesos donantes), 16 tablas de auditoria en `data/`, 3 figuras PNG a 300 DPI sin metadatos y `UPSTREAM_PINS.json` con 9 modelos fijados por ID, SHA de revision de 40 caracteres y SHA-256 de fichero.

La innovacion tecnica es el uso de alineamientos rigidos ortogonales (Procrustes ortogonal en variedad de Stiefel) para ligar representaciones de prosodia entre un encoder de habla y el tokenizer de un modelo TTS, junto con un pullback SwiGLU hacia la cabeza de escritura del host. Ademas, el paquete documenta trayectorias de investigacion falsificadas: el alineamiento directo a un salto `Text -> TTS` (`G_TEXT_TO_TTS_PROSODY`, `+0.1225 / +0.1407`, `BOTH_NULL`), las pruebas globales de filogenia textual `M1`, WALS `M4` y Dual-`H3` `M5/M6` sobre `26.796` lenguas (`p_holm = 1.0000`), y la prueba de script en `Gemma-4 L24` (`0.6386` AUROC). El campo `certifies_zero_unknowns` es `false`.

## Capacidades

- Publicacion de mapas de alineamiento ortogonal derivados entre encoders de habla y tokenizers de TTS, almacenados como matrices `.npz` verificables.
- Evaluacion de alineamiento rigido de prosodia habla-a-habla con resultados positivos cuantificados: `Whisper-L8 <-> Qwen3-TTS-Tok-L8` con `+0.3312` en portadora no vista, `+0.8431` en semilla no vista y `+0.3392` en doble retencion (`double-held-out`).
- Evaluacion de transferencia entre tamanos: Stiefel `0.6B <-> 1.7B` con `+0.8884` y `+0.9238`.
- Interruptores dispersos SwiGLU de habla: `17/17` switches con `+0.9159` frente a controles lineales.
- Adaptador de escritura `Arm C` de `61.448 B` que elimina la explosion en Edit400 (`+0,20 s`, `0,973x` RMS, WER `0.0091`).
- Verificacion completa en CPU con `scripts/verify_hf_bundle.py` (matrices, CSV, figuras, hash de licencia y `SHA256SUMS.txt`).
- NO incluye generacion de texto, codigo, vision, tool calling, agentes ni sintesis TTS: no hay pesos de modelo de esas categorias en el repositorio.

## Casos de uso

- Auditoria de reproducibilidad en interpretabilidad mecanica: un equipo de investigacion puede descargar el paquete de `33,57 MiB` y ejecutar la verificacion en CPU para comprobar que todas las matrices ortogonales, tablas y hashes coinciden con lo publicado, sin necesidad de GPU.
- Revision de fronteras negativas pre-registradas: el paquete permite inspeccionar directamente las hipotesis falsificadas (`Text -> TTS`, filogenia, WALS, script `Gemma-4 L24`) y reutilizar sus tests estadisticos como plantilla para disenar estudios propios con gates pre-registrados.
- Estudio de transferencia de representaciones de prosodia: con los modelos upstream fijados y descargados, se pueden reproducir las alineaciones `Whisper-L8 <-> Qwen3-TTS-Tok-L8` y `0.6B <-> 1.7B` para comprobar hasta que punto la prosodia queda capturada por rotaciones rigidas de baja dimension.
- Analisis de sesgo de modalidad en talker LM: el resultado de que `Whispering` permanece `87,5%` voiced ayuda a diagnosticar priors vocales dominantes en arquitecturas de habla, un fenomeno relevante al disenar controles de estilo en pipelines TTS.
- Base para experimentos de steering de lectores/escritores en transformers: el adaptador `Arm C` y su fallo en el gate `4/5` (`3/5`) sirven como referencia metodologica para evaluar adaptadores de bajo rango antes de declarar causalidad.
- Integracion en pipelines de CI para modelos derivados: `SHA256SUMS.txt`, `UPSTREAM_PINS.json` y el script de verificacion permiten montar checks automaticos que bloqueen publicaciones no reproducibles o con pesos pesados redistribuidos por accidente.
- Referencia para politica de publicacion de artefactos derivados: los repositorios complementarios (`platos-key-swiglu-pullback` y `frm-falsified-maybes`) muestran un patron de separacion entre codigo, artefactos derivados y registro de resultados falsificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible, porque el paquete no es un modelo de lenguaje evaluable con esas metricas. Los unicos resultados cuantitativos publicados son las cifras de alineamiento, SwiGLU y tests de falsificacion, resumidas a continuacion:

| Metrica | Resultado | Contexto |
|---|---|---|
| Alineamiento `Whisper-L8 <-> Qwen3-TTS-Tok-L8` (portadora no vista) | `+0.3312` | Transferencia de prosodia habla-habla |
| Alineamiento `Whisper-L8 <-> Qwen3-TTS-Tok-L8` (semilla no vista) | `+0.8431` | Transferencia de prosodia habla-habla |
| Alineamiento doble retencion | `+0.3392` | `double-held-out` |
| Stiefel `0.6B <-> 1.7B` | `+0.8884` / `+0.9238` | Transferencia entre tamanos |
| Switches SwiGLU de habla | `17/17`, `+0.9159` | Frente a controles lineales |
| `Arm C` con Edit400 | `+0,20 s`, `0,973x` RMS, WER `0.0091` | Elimina la explosion |
| `Arm C` gate de direccion | `3/5` (fallo) | Requisito pre-registrado `4/5`; `Whispering` al `87,5%` voiced |
| `G_TEXT_TO_TTS_PROSODY` | `+0.1225 / +0.1407` | `BOTH_NULL`, falsificado |
| Filogenia `M1`, WALS `M4`, Dual-`H3` `M5/M6` | `p_holm = 1.0000` | 26.796 lenguas, falsificado |
| `M3_PANPHON_PROSODY_4D` | `p_holm = 0.0519` | `n = 12` familias OOD, sin significancia tras Holm |
| Seam sin voz `F0=0` | `p = 0.1722` | No significativo |
| Prueba de script `Gemma-4 L24` | `0.6386` AUROC | Falsificada |
| Error maximo de ortogonalidad en las claves | `5,52e-14` | `keys/stage0_derived_rigid_keys.npz` |

## Requisitos de hardware

- Verificacion completa en CPU: cualquier equipo Linux, macOS o Windows con Python 3, `numpy` y unos `35 MB` (`33,57 MiB`) libres de disco; no requiere GPU.
- Reproduccion de los experimentos upstream (extraccion de caracteristicas, pruebas de `Arm C` y claves rigidas): requiere GPU, no especificada en la documentacion, ademas de descargar los modelos fijados en `UPSTREAM_PINS.json`.
- GPU recomendadas para los modelos base: `no disponible` en la informacion proporcionada; depende de si se ejecuta `Qwen3-TTS-12Hz-0.6B-Base`, `1.7B-Base`, `Qwen3.5-4B`, `Qwen3-8B`, `whisper-small.en` o `wavlm-base-plus-sv`.
- Encaje en GPU de consumo: `no disponible` para los experimentos upstream; el paquete de artefactos en si no necesita GPU.
- Opciones de despliegue: verificacion con `scripts/verify_hf_bundle.py`; los modelos base se sirven con sus propios mecanismos (`no disponible` en este repositorio para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: `no disponible`; solo se reporta la mejora de `+0,20 s` y `0,973x` RMS en Edit400 con `Arm C`.

## Comparativa con modelos similares

El paquete no tiene equivalentes directos como modelo, por lo que la comparativa se hace con los proyectos base y con el propio caracter de artefacto derivado.

| Proyecto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Atlas3D/platos-flashlight-speech-stage0-keys` | `0` pesos redistribuidos; adaptador `61.448 B` | No aplica | Alineamiento habla-habla `+0.3312` / `+0.8431`; `17/17` switches SwiGLU | Apache-2.0 | Hugging Face, `0` descargas, repo `0,0 GB` |
| `Qwen/Qwen3-TTS-12Hz-0.6B-Base` | `0,6B` | `no disponible` | Modelo TTS generativo; cifras no disponibles | `no disponible` aqui; consultar repo | Upstream fijado por SHA-256 |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | `1,7B` | `no disponible` | Modelo TTS generativo; cifras no disponibles | `no disponible` aqui; consultar repo | Upstream fijado por SHA-256 |
| `openai/whisper-small.en` | `~244M` (whisper-small) | `no disponible` | ASR en ingles | MIT (whisper-small) | Upstream fijado por SHA-256 |
| `microsoft/wavlm-base-plus-sv` | `~95M` | `no disponible` | Speaker verification | MIT (WavLM) | Upstream fijado por SHA-256 |
| `Qwen/Qwen3.5-4B` | `4B` | `no disponible` | LLM generalista | `no disponible` aqui | Upstream fijado por SHA-256 |

## Limitaciones y advertencias

- No es un modelo TTS ni de habla utilizable: contiene `0` ficheros de pesos originales (sin `.safetensors`, `.bin`, `.gguf`, `.pt`, `.pth`, `.onnx` ni `.ckpt`).
- `certifies_zero_unknowns: false`: el propio autor declara que no certifica la ausencia de factores de confusion no modelados.
- `Arm C` no supera el gate de direccion pre-registrado (`3/5` frente a `4/5`), con `Whispering` al `87,5%` voiced, atribuido al prior vocal del talker LM; no se certifica steering causal del lado de escritura.
- No valida arquitecturas TTS generativas mas alla del conjunto probado.
- Las fronteras negativas publicadas (texto-a-TTS, filogenia, WALS, Dual-`H3`, script `Gemma-4 L24`) implican que esas hipotesis no deben reutilizarse sin new pre-registration.
- Riesgo de alucinacion: no aplica como modelo generativo; el riesgo es de mala interpretacion de las cifras como resultados de rendimiento general.
- Idiomas soportados: no disponibles; el dataset de evaluacion cubre `26.796` lenguas solo en pruebas estadisticas, no como capacidad del modelo.
- Licencia Apache-2.0 para el paquete; los modelos upstream tienen licencias propias que deben verificarse (`no disponibles` en esta ficha).
- Checkpoint intermedio con investigacion activa sujeta a revision; los resultados pueden cambiar en futuras publicaciones.
- Dependencia fuerte de los SHA fijados: ejecutar los scripts con revisiones distintas de los modelos upstream invalida la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys
- Repositorio de codigo y figuras: https://github.com/Atlas3DSS/platos-key-swiglu-pullback
- Registro de resultados falsificados: https://github.com/Atlas3DSS/frm-falsified-maybes
- Pines upstream: `UPSTREAM_PINS.json` en el repositorio de Hugging Face
- Referencia citada: *Plato's Key* (Cheng, Liu, Yau & Ré, 2026)
- Referencia citada: `areu01or00/qwen-tts-neuron-mapping` (2026)
