# Atlas3D/Qwen3.8-27B-Omni-Platos-Keys

## Resumen

Atlas3D/Qwen3.8-27B-Omni-Platos-Keys es un repositorio de artefactos derivados del modelo base Qwen/Qwen3.8-27B de Alibaba Qwen, publicado por el usuario Atlas3D bajo licencia Apache 2.0. No se trata de un modelo completo ni de un checkpoint ejecutable: contiene siete ficheros `.safetensors` de matrices de proyección lineal (cinco claves activas y dos controles negativos aleatorizados en cuarentena) junto con un manifiesto de integridad `MANIFEST.sha256.json`. El repositorio no incluye pesos donantes, pesos objetivo, cargadores ni scripts de evaluación; el código de carga y el artículo asociado residen externamente en `Atlas3DSS/atlas-ingine`.

El propósito declarado es la transferencia de representaciones desde el espacio latente de Qwen3.8-27B hacia encoders de modelos objetivo de otras modalidades (visión-imagen, audio musical y síntesis de voz), mediante matrices de proyección ajustadas con el procedimiento que el autor denomina "zero-gradient". El tamaño total del repositorio es de 0,9 GB, coherente con matrices de proyección en F16 de dimensiones como [20480, 5120] y [20480, 2048], y no con un modelo de 27 000 millones de parámetros.

La relevancia de este repositorio es metodológica más que práctica: propone un marco falsable de afirmaciones con condiciones binarias de refutación, y documenta explícitamente tanto los resultados reportados como los límites de su validez. Cualquier uso en producción exige evaluar los artefactos con el código externo y verificar la paridad con los checkpoints donantes y objetivo reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyección lineal (no es un modelo de lenguaje completo); artefactos derivados de Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (el repositorio contiene 7 ficheros `.safetensors` de proyecciones, no pesos de un modelo de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Matrices en F16; sesgos y embeddings auxiliares en F32 en las claves de YuE2 y Qwen3-TTS. El ajuste se realizó contra el donante Qwen3.8-27B-NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (el repositorio); los modelos objetivo pueden tener licencias distintas (p. ej. m-a-p/YuE2-3B es CC-BY-NC-4.0) |
| Formato de pesos | safetensors (7 ficheros) + MANIFEST.sha256.json |

## Arquitectura y entrenamiento

Los artefactos son matrices de proyección lineal que mapean representaciones del espacio latente de Qwen3.8-27B hacia los espacios de encoders objetivo. Según las cabeceras de los ficheros safetensors, las formas registradas incluyen `R` de [20480, 5120], [5120, 5120] y [20480, 4096], y `W_yue2`, `W_inst` y `W_text` de [20480, 2048], todas en F16, con sesgos y embeddings auxiliares en F32 en las claves de YuE2 y Qwen3-TTS.

El procedimiento de ajuste se etiqueta como "zero-gradient" y se realizó contra el checkpoint donante Qwen3.8-27B-NVFP4, según las cabeceras (`donor_model` / `donor_model_id`). El frontmatter, sin embargo, declara como modelo base Qwen/Qwen3.8-27B sin cuantizar, y la documentación menciona tres "Atlas Brains" cuantizados (17g, 14g, 11g); la fidelidad de las claves entre esas variantes y el BF16 sin cuantizar no está verificada en el repositorio. El alineamiento con los objetivos está fijado a revisiones concretas de los encoders: `qwen3vl_32b_minimax_h3_int8_convrot_layer50`, Qwen/Qwen-Image-2.1 en el commit `d26bb61231c349cf6b7896fa83353113880e1ba3` (capa 36) y YuE2-3B. La transferencia a otras revisiones (por ejemplo, Qwen/Qwen-Image) no está verificada.

## Capacidades

- Proyección de representaciones de Qwen3.8-27B hacia el encoder de imagen Qwen-Image-2.1 (capa 36), medida mediante alineamiento de spans de palabras (coseno y R²).
- Proyección hacia el encoder multimodal `qwen3vl_32b_minimax_h3_int8_convrot_layer50` para la suite MiniMax-H3, con dos variantes de extracción (`best_concat4` y `small_single_tap` en la capa 31).
- Proyección hacia el modelo de música simbólica YuE2-3B (`W_yue2`, `W_inst`, `W_text`).
- Proyección hacia Qwen3-TTS para inyección léxica: la inyección continua falla en `val_dev`; solo funciona con tokens de texto discretos suministrados por separado.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión ni audio por sí mismo: es un conjunto de matrices de proyección, no un modelo autónomo.
- No contiene código ejecutable, cargadores ni scripts de evaluación; el código de carga y el artículo están en el repositorio externo `Atlas3DSS/atlas-ingine`.

## Casos de uso

- Investigación en transferencia de representaciones entre modalidades: usar las matrices como punto de partida para estudiar hasta qué punto el espacio latente de un LLM de 27B es linealmente alineable con encoders de imagen, audio y voz, comparando contra los controles negativos aleatorizados B0.
- Reproducción de experimentos falsables: el repositorio define afirmaciones con condiciones binarias de refutación (integridad SHA-256, formas y dtypes de tensores, exclusión de controles en los globs de descarga, reproducción de las puntuaciones Confirm-160), lo que permite a un equipo independiente validar o refutar cada afirmación.
- Auditoría de integridad de artefactos: verificar con `MANIFEST.sha256.json` que los siete ficheros safetensors coinciden en tamaño y digest antes de integrarlos en cualquier pipeline, y comprobar que los globs `--include` de descarga excluyen `research_controls_do_not_use/`.
- Prototipado de condicionamiento de imagen con Qwen-Image-2.1: emplear la clave `qwen_image_2.1/qwen38_to_qwen_image_2.1.safetensors` para alinear spans de palabras con la capa 36 del encoder, siempre que se fije la revisión exacta del checkpoint objetivo y se validen métricas de calidad de imagen (FID, CLIP, preferencia humana) que el repositorio no reporta.
- Experimentos de generación musical simbólica con YuE2-3B: aplicar `W_yue2`, `W_inst` y `W_text` como proyecciones de condicionamiento, teniendo en cuenta que esta clave está marcada como `untested` frente a un control B0 emparejado y que la licencia de YuE2-3B es CC-BY-NC-4.0.
- Evaluación de síntesis de voz con Qwen3-TTS: usar la clave `qwen3_tts_speech/qwen38_to_qwen3_tts_speech.safetensors` únicamente con tokens de texto discretos, ya que la inyección léxica continua está documentada como fallida (`overall val_dev FAIL`); los 25/32 pases de estilo y 2/2 de roundtrip reportados requieren re-evaluación externa.
- Estudio de controles negativos en interpretabilidad: los dos ficheros `b0_shuffled_*` en cuarentena sirven como línea base aleatorizada para medir si las proyecciones ajustadas superan de forma significativa a una proyección aleatoria de la misma forma.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Contexto |
|---|---|---|
| Confirm-160, MiniMax-H3, `best_concat4` | 98,60 % | Suite externa contra `qwen3vl_32b_minimax_h3_int8_convrot_layer50` |
| Confirm-160, MiniMax-H3, `small_single_tap` (capa 31) | 98,90 % | Suite externa; supera al control B0 aleatorizado |
| Confirm-160, Qwen-Image-2.1, coseno / R² | 0,9372 / 0,7626 | Alineamiento de spans de palabras frente a la capa 36; el control B0 obtiene cos=0,7125 y R²=-0,0679 |
| val_dev, Qwen3-TTS, puertas de estilo | 25/32 | Con tokens de texto discretos suministrados por separado |
| val_dev, Qwen3-TTS, roundtrip exacto | 2/2 | Con tokens de texto discretos suministrados por separado |
| Inyección léxica continua en Qwen3-TTS | FAIL | Afirmación marcada como falsificada en el propio repositorio |
| YuE2-3B, música simbólica | Sin puntuación cuantitativa | Estado `untested`; sin control aleatorizado emparejado incluido |

Advertencias sobre estas cifras: las puntuaciones Confirm-160 no son re-ejecutables desde el repositorio (los tensores y el evaluador son externos, con hashes fijados `donor_confirm160_pt_sha256: 862a2aaa...` y `teacher_confirm160_bin_sha256: 736deae2...`); las métricas de Qwen-Image-2.1 miden alineamiento de representación, no calidad de imagen renderizada; y el campo `certifies_zero_unknowns` está a `false`.

## Requisitos de hardware

- El repositorio ocupa 0,9 GB; las matrices en F16 son pequeñas en comparación con el modelo donante.
- Para ejecutar cualquier evaluación se necesita además cargar el modelo donante Qwen3.8-27B (los pesos no están en este repositorio) y el encoder objetivo correspondiente. La VRAM depende por completo de esos checkpoints externos y no está documentada aquí.
- El ajuste se realizó contra Qwen3.8-27B-NVFP4; la documentación menciona variantes cuantizadas de 17g, 14g y 11g, pero no se especifica la VRAM requerida para ninguna de ellas.
- No se documentan GPUs recomendadas, latencia, throughput ni opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para estos artefactos.
- El cargador y los scripts de evaluación viven en `Atlas3DSS/atlas-ingine`; este repositorio no incluye código ejecutable.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-Omni-Platos-Keys | Matrices de proyección lineal | No aplica (0,9 GB de safetensors) | No disponible | Confirm-160: 98,60 % / 98,90 % (reportado, no re-ejecutable aquí) | Apache 2.0 | Hugging Face, sin descargas ni likes |
| Qwen/Qwen3.8-27B | Modelo base donante | 27B (según el nombre) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Qwen3.8-27B-NVFP4 | Checkpoint donante cuantizado | No disponible | No disponible | No disponible | No disponible | No disponible en la información |
| Qwen/Qwen-Image-2.1 | Modelo objetivo de imagen | No disponible | No disponible | No disponible | No disponible | Hugging Face (commit fijado) |
| m-a-p/YuE2-3B | Modelo objetivo de música simbólica | 3B (según el nombre) | No disponible | No disponible | CC-BY-NC-4.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | Modelo objetivo de voz | 1,7B (según el nombre) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autónomo: no contiene pesos donantes ni objetivo, ni cargadores, ni scripts de evaluación. Sin el código externo de `Atlas3DSS/atlas-ingine` los ficheros son matrices de proyección sin uso directo.
- Las puntuaciones Confirm-160, los resultados de `val_dev` y las banderas de cabecera (`confirm_reserve_touched: "0"`) no son re-ejecutables desde el repositorio; las definiciones exactas de las métricas de MiniMax-H3 y las salidas por muestra son externas.
- Las métricas de Qwen-Image-2.1 miden alineamiento de representación (coseno, R²) frente a la capa 36 del encoder, no calidad de imagen tras el denoising (no hay FID, CLIP ni preferencia humana).
- La inyección léxica continua en Qwen3-TTS está documentada como fallida; los llamadores deben suministrar tokens de texto discretos por separado.
- Ambigüedad de variante en Qwen3-TTS: la tabla enlaza `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` mientras las notas mencionan `VoiceDesign style`; la paridad entre ambos checkpoints no está evidenciada.
- Acoplamiento donante-objetivo: el ajuste se realizó contra Qwen3.8-27B-NVFP4, pero el frontmatter declara Qwen/Qwen3.8-27B sin cuantizar y la documentación cita tres variantes cuantizadas (17g, 14g, 11g). La fidelidad entre esas variantes y el BF16 no está verificada.
- El alineamiento está fijado a revisiones concretas de los encoders objetivo; la transferencia a otras revisiones (por ejemplo, Qwen/Qwen-Image) no está verificada.
- Sin garantías de seguridad, OOD ni licencias descendentes: las matrices de proyección no aplican filtros de seguridad, no previenen deriva de alineamiento fuera de las distribuciones de prompts probadas y no sustituyen las licencias de los modelos objetivo (YuE2-3B es CC-BY-NC-4.0, lo que restringe el uso comercial de ese flujo).
- La clave de YuE2-3B está marcada como `untested` y carece de control aleatorizado emparejado; no se reportan puntuaciones cuantitativas para música simbólica.
- El campo `certifies_zero_unknowns` está a `false` en la propia documentación del autor.
- El repositorio registra 0 descargas y 0 likes, y no declara idiomas soportados ni pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- Código de carga y artículo (repositorio externo citado): https://github.com/Atlas3DSS/atlas-ingine
- Modelo objetivo de imagen citado (commit d26bb61231c349cf6b7896fa83353113880e1ba3): https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo objetivo de música simbólica citado: https://huggingface.co/m-a-p/YuE2-3B
- Modelo objetivo de voz citado: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
