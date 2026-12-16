# Atlas3D/platos-flashlight-speech-stage0-keys

## Resumen

`Atlas3D/platos-flashlight-speech-stage0-keys` no es un modelo generativo al uso, sino un repositorio de artefactos derivados de investigación en interpretabilidad mecanística sobre modelos de voz. Publica exclusivamente mapas de alineación ortogonal de "Stage 0" (bases de Stiefel, rotaciones de consenso Simultaneous-GPA y matrices `Q_ambient`/`Q_subspace`) junto con un adaptador SwiGLU de 61.448 bytes en FP16, tablas auditadas en CSV/JSON y scripts de verificación para CPU. No redistribuye ningún peso de los modelos base: todos quedan fijados por ID de repositorio, revisión SHA y SHA-256 en `UPSTREAM_PINS.json`.

El trabajo se apoya en la línea de investigación de "Plato's Key" (Cheng, Liu, Yau y Ré, 2026) sobre mapas lineales en forma cerrada entre modelos fundacionales congelados, y en el catálogo de 417 neuronas de voz de `Qwen3-TTS-12Hz-0.6B-Base`. El repositorio documenta tanto resultados que sobreviven a la falsificación (mosaico rígido `O(d)` de prosodia voz-a-voz, anclaje de talker entre 0.6B y 1.7B, conmutadores SwiGLU dispersos 17/17) como límites negativos explícitos (transferencia directa texto-a-TTS, filogenia global de texto, tipología WALS).

Su relevancia es metodológica: separa de forma auditable lo que se sostiene empíricamente de lo que queda falsificado, con controles nulos, corrección de Holm y errores de ortogonalidad por debajo de `1e-12`. El tamaño del repositorio es de 0.0 GB y no tiene descargas ni likes registrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo: artefactos derivados (mapas ortogonales de Stiefel, rotaciones GPA, adaptador SwiGLU) sobre modelos base congelados |
| Parámetros totales | No disponible (0 B de pesos propios; artefacto principal de 61.448 B en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en FP16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (NumPy): `keys/stage0_derived_rigid_keys.npz`, `keys/arm_c_swiglu_61kb_adapter.npz`; tablas CSV/JSON en `data/` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: deriva transformaciones lineales rígidas en el grupo ortogonal `O(d)` y en variedades de Stiefel a partir de representaciones internas de modelos congelados. Los modelos base referenciados son `openai/whisper-small.en`, `microsoft/wavlm-base-plus-sv`, `Qwen/Qwen3-TTS-Tokenizer-12Hz`, `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, `Qwen/Qwen3-TTS-12Hz-1.7B-Base` y `Qwen/Qwen3.5-4B`. El protocolo experimental incluye centrado solo en FIT, puntuación de Frobenius centrada en FIT e independiente de pares, controles aleatorios máximos, corrección de Holm y validación cruzada por exclusión (LOO).

Los artefactos principales son 38 arrays de claves derivadas con error máximo de ortogonalidad de `5.52e-14` y error de reproducción sin pérdida de `0.00e+00`; un adaptador de cabeza de escritura SwiGLU de 61.448 B en FP16 (`67.192 B` en NPZ) con 0 B de pesos donantes en evaluación; y tablas de auditoría que reconciliaron contra los CSV/JSON locales con 0 hallazgos críticos en la re-auditoría Priority 2 v2. El experimento de conmutadores dispersos evalúa 417 neuronas de voz sobre 896 clips no vistos a 12.5 Hz (24.000 / 1.920 frames) con el donante expulsado.

## Capacidades

- Publicación de mapas de alineación ortogonal rígida `O(d)` entre espacios de representación de modelos de voz y texto.
- Bases de Stiefel y rotaciones de consenso Simultaneous-GPA con verificación de ortogonalidad y replay sin pérdida.
- Adaptador SwiGLU de escritura de 61 KB que sustituye ediciones de gran magnitud (Arm A/B) por una intervención de bajo coste.
- Análisis de conmutadores dispersos: 17/17 neuronas nombradas superan a todos los controles lineales (`+0.9159` frente a `+0.6007` en DirectRidge, Holm `p = 4.58e-05`, 8.200 B/neurona).
- Evaluación de anclaje de talker entre `Qwen3-TTS-12Hz-0.6B-Base` y `1.7B`: Stiefel `+0.8884`/`+0.9238`, RSA `+0.9748`, CKA `0.9830`, impuesto de sesgo `+0.0009`.
- Documentación explícita de resultados falsificados como control negativo reproducible.
- Scripts de verificación ejecutables en CPU.
- No ofrece generación de texto, código, visión, tool calling ni capacidades de agente: no es un modelo de inferencia.

## Casos de uso

- Auditoría de interpretabilidad en modelos TTS: usar los mapas de Stiefel y las rotaciones GPA para comprobar si dos modelos de voz comparten subespacios de prosodia, replicando el protocolo de centrado en FIT y puntuación de Frobenius independiente de pares.
- Intervención quirúrgica sobre la cabeza de escritura SwiGLU: cargar `arm_c_swiglu_61kb_adapter.npz` (61.448 B, FP16) sobre `Qwen3-TTS-12Hz-0.6B-Base` para modular prosodia con un coste de latencia de `+0.20 s` y RMS `0.973x`, frente a los `+7.80 s` y `3.45x` de las ediciones Arm A/B.
- Estudio de neuronas de voz dispersas: localizar y validar conmutadores como `Whispering L26#1854` (`+0.9200` frente a `+0.0843`) o `Laughing L26#2805` (`+0.9275` frente a `+0.1096`) usando 8.200 B por neurona y controles lineales como referencia.
- Reproducción de resultados negativos: emplear las tablas de `data/` para verificar la falsificación de la transferencia directa texto-a-TTS (`r = +0.1225`/`+0.1407`, ambos nulos) y evitar repetir hipótesis ya descartadas.
- Validación de pipelines de alineación entre modelos: comprobar con los scripts de CPU que la ortogonalidad máxima (`5.52e-14`) y el replay (`0.00e+00`) cumplen el umbral `< 1e-12` antes de integrar transformaciones en un estudio mayor.
- Docencia y revisión metodológica: usar el repositorio como ejemplo de pre-registro de puertas de aceptación (por ejemplo, la puerta `4/5` de direcciones que el adaptador no supera, quedando en `3/5`) y de separación entre resultados supervivientes y falsificados.
- Integración en estudios de transferencia entre familias de modelos: combinar `whisper-small.en`, `wavlm-base-plus-sv` y el tokenizador de Qwen3-TTS con las claves fijadas por SHA-256 para garantizar reproducibilidad exacta.

## Benchmarks y rendimiento

Resultados publicados en la model card (reconciliados con los CSV/JSON de `data/`):

| Prueba | Par / mosaico | `O(d)` ambiente `r` | Máximo aleatorio | Holm `p` | Subespacio `O(16)` `r` | Estado |
|---|---|---:|---:|---:|---:|---|
| Nulo de texto 0 bits (`Qwen3.5-4B`) | Varianza intra-portador | `0.00e+00` | — | — | — | Cero exacto |
| Portador no visto (`n=24`) | `Whisper-L8` vs `Qwen3-TTS-Tok-L8` | `+0.3312` | `+0.0329` | `0.0042` | `+0.7313` | Sobrevive |
| Semilla no vista (`n=24`) | `Whisper-L8` vs `Qwen3-TTS-Tok-L8` | `+0.8431` | `+0.0317` | `0.0030` | `+0.8928` | Sobrevive |
| Doble retención (`n=6`) | `Whisper-L8` vs `Qwen3-TTS-Tok-L8` | `+0.3392` | `+0.0363` | `0.0042` | `+0.7282` | Sobrevive |
| Simultaneous-GPA (portador no visto) | Multicapa ampliado / 3 familias neuronales | `+0.6423` / `+0.7248` | — | — | `100%` LOO | Sobrevive |
| Costura sin voz `F0=0` (`n=24`) | `WavLM-L8` vs `Qwen3-TTS-Tok-L8` | `+0.2105` | `+0.0453` | `0.1722` | `+0.4993` | Límite físico |

Otros resultados destacados:

| Experimento | Métrica | Valor |
|---|---|---|
| Anclaje de talker 0.6B ↔ 1.7B | Stiefel / RSA / CKA | `+0.8884` y `+0.9238` / `+0.9748` / `0.9830` |
| Conmutadores dispersos (17/17) | Frente a DirectRidge / TwoLayerNorm / DualSum | `+0.9159` vs `+0.6007` / `+0.5910` / `+0.0785` |
| Adaptador SwiGLU 61 KB | WER global / RMS / latencia | `0.0091` (sin editar `0.0074`) / `0.973x` / `+0.20 s` |
| Transferencia directa texto-a-TTS | Stiefel OOD 0.6B / 1.7B | `+0.1225` / `+0.1407` (ambos nulos) |
| Filogenia de texto, WALS, Dual-`H3` | Mantel parcial Holm | `p_holm = 1.0000` (falsificado) |
| `M3_PANPHON_PROSODY_4D` | Stiefel vs Ridge sesgado | `+0.5983..+0.8070`, gana en `6/6` bancos, `p_holm = 0.0519` |

## Requisitos de hardware

- VRAM para inferencia: no aplica al repositorio en sí (0 B de pesos propios); los scripts de verificación se ejecutan en CPU.
- Para reproducir los experimentos completos es necesario cargar los modelos base referenciados (`whisper-small.en`, `wavlm-base-plus-sv`, `Qwen3-TTS-12Hz-0.6B-Base`, `Qwen3-TTS-12Hz-1.7B-Base`, `Qwen3.5-4B`), cuyos requisitos de VRAM no están documentados en la información disponible.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica (no hay servidor de inferencia); verificación mediante scripts de CPU incluidos en el repositorio.
- Latencia y throughput: el adaptador añade `+0.20 s` por edición frente a `+7.80 s`/`+7.27 s` de Arm A/B; no se publican cifras de throughput.

## Comparativa con modelos similares

| Repositorio | Naturaleza | Pesos propios | Licencia | Descargas / likes |
|---|---|---|---|---|
| `Atlas3D/platos-flashlight-speech-stage0-keys` | Artefactos de interpretabilidad y adaptador de 61 KB | 0 B (solo derivados) | Apache 2.0 | 0 / 0 |
| `areu01or00/qwen-tts-neuron-mapping` | Catálogo de 417 neuronas de voz sobre `Qwen3-TTS-12Hz-0.6B-Base` | No disponible | No disponible | No disponible |
| `Qwen/Qwen3-TTS-12Hz-0.6B-Base` | Modelo TTS base | Pesos completos | No disponible en la información | No disponible |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | Modelo TTS base de mayor tamaño | Pesos completos | No disponible en la información | No disponible |

No se dispone de otros repositorios comparables de la misma categoría (mapas ortogonales auditados con resultados falsificados) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia directa: sin los modelos base fijados por SHA-256, los artefactos no producen salida alguna.
- El adaptador SwiGLU no supera su puerta pre-registrada de `4/5` direcciones (obtiene `3/5`): la dirección `Whispering` permanece al `87.5%` voiced, y el fallo se aísla al prior voiced del LM talker (`1980s LPC` con `0% F0` y Reverse `Tokenizer-12Hz` con `0.0%` voicing y `0.0` WER).
- El WER global con adaptador (`0.0091`) es ligeramente superior al del modelo sin editar (`0.0074`), aunque pasa ambas puertas de WER.
- La costura sin voz (`F0=0`) no alcanza significación tras corrección de Holm (`p = 0.1722`), por lo que la transferencia en ese régimen no está establecida.
- `M3_PANPHON_PROSODY_4D` es un casi-acierto: gana en `6/6` bancos pero con `p_holm = 0.0519`.
- La transferencia directa texto-a-TTS y los experimentos de filogenia, WALS y Dual-`H3` están falsificados; no deben citarse como capacidades del modelo.
- Los resultados provienen de un número reducido de clips en algunas particiones (`n=6` en doble retención), lo que limita la potencia estadística.
- No hay información sobre sesgos, idiomas soportados ni evaluación en producción; el repositorio es un checkpoint intermedio de una investigación en curso.
- La licencia Apache 2.0 cubre los artefactos derivados, pero el uso de los modelos base queda sujeto a sus licencias respectivas, no detalladas aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys
- `UPSTREAM_PINS.json` (fijado de revisiones y SHA-256): https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys/blob/main/UPSTREAM_PINS.json
- Claves derivadas de Stage 0: https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys/blob/main/keys/stage0_derived_rigid_keys.npz
- Adaptador SwiGLU de 61 KB: https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys/blob/main/keys/arm_c_swiglu_61kb_adapter.npz
- Modelo base TTS 0.6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base TTS 1.7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Tokenizador TTS 12 Hz: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Catálogo de neuronas de voz: https://huggingface.co/areu01or00/qwen-tts-neuron-mapping
- Referencia "Plato's Key" (Cheng, Liu, Yau y Ré, 2026): no disponible como enlace directo en la información proporcionada.
