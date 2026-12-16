# Atlas3D/GLM-5.3-Flash-Omni-Platos-Keys

## Resumen

GLM-5.3-Flash-Omni-Platos-Keys es un repositorio de artefactos publicado por Atlas3D bajo el identificador `Atlas3D/GLM-5.3-Flash-Omni-Platos-Keys`. No es un modelo de lenguaje completo: contiene siete ficheros `.safetensors` (1,1 GB en total) que actúan como claves de proyección ("Plato's Keys") para injertar las representaciones ocultas del codificador de texto de GLM-5.3-Flash de Zhipu AI en los codificadores de otros modelos multimodales: MiniMax-H3, Qwen-Image-2.1 y Qwen3-TTS. La técnica se etiqueta como `zero-gradient` y `omni-modal grafting`, y se apoya en un documento técnico externo alojado en el repositorio GitHub `Atlas3DSS/atlas-ingine`.

El problema que aborda es el coste de sustituir el codificador de texto de un modelo generativo multimodal por otro de distinta familia: en lugar de reentrenar el modelo completo, se ajustan matrices de transferencia que alinean el espacio latente del donante (GLM-5.3-Flash) con el del destino. El repositorio incluye métricas de alineación de estados ocultos (`cos`, `R^2`, `MSE`) sobre un conjunto sellado de 160 prompts, junto con controles aleatorizados `B0` para verificar que la transferencia no es trivial.

Su relevancia es metodológica más que de producto: el autor documenta explícitamente qué afirmaciones pueden falsarse y cuáles no, y reconoce que la alineación de estados ocultos no demuestra equivalencia de calidad en la generación final de imagen, vídeo o audio. Es, por tanto, un artefacto de investigación reproducible y auditable, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyección (claves de transferencia) entre espacios latentes de codificadores de texto; no es un transformer completo |
| Parametros totales | No disponible (el repo ocupa 1,1 GB en 7 ficheros safetensors; el reparto por fichero no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo donante y del destino; no se especifica) |
| Tipos de cuantizacion | Pesos serializados mayoritariamente en FP16; el fichero `qwen3_tts_speech/glm53_to_qwen3_tts_speech.safetensors` almacena `b_dig2`, `b_dig3`, `b_inst`, `b_text`, `inst_prefix_emb` y `inst_suffix_emb` en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT (para el repositorio de claves; las licencias de los modelos upstream siguen aplicando) |
| Formato de pesos | safetensors (7 ficheros), más `MANIFEST.sha256.json` y `.gitattributes` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de extremo a extremo, sino un conjunto de claves de proyección obtenidas mediante una técnica que el autor denomina `zero-gradient` y `omni-modal grafting`. Cada clave mapea activaciones del codificador de texto de GLM-5.3-Flash hacia el espacio de entrada de un codificador destino concreto. Los destinos documentados son tres: MiniMax-H3 (cuatro ficheros, con variantes `small_single_tap`, `medium_concat2`, `best_concat4` y un control aleatorizado `b0_shuffled_minimax_h3_control`), Qwen-Image-2.1 (una clave más su control `b0_shuffled_qwen_image_2.1_control`) y Qwen3-TTS (una clave de estilo y prosodia).

El ajuste se realizó sobre un conjunto de calibración y se evaluó sobre un conjunto sellado "Confirm-160" con `fit_calls = 0`, es decir, sin llamadas de ajuste durante la confirmación, y con digests de protocolo fijados (`protocol_sha256: 36ddfff840f5...`). Para MiniMax-H3, el donante está fijado a `peasantsmith/GLM-5.3-Flash-Maya-GGUF:Maya-XS-IQ1_S@6f6c6a8394c3` y el destino a `qwen3vl_32b_minimax_h3_int8_convrot_layer50`. Para Qwen-Image-2.1, el destino se fija a `Qwen/Qwen-Image-2.1` (commit `d26bb61231c349cf6b7896fa83353113880e1ba3`) y a la variante turbo de `Comfy-Org/Qwen-Image-2.1`. La clave de Qwen3-TTS se ajustó sobre `mouth_fit_256_clips_16_speakers` con `confirm_reserve_touched = 0`, sin métricas Confirm-160 publicadas.

Un detalle relevante de rigor: el propio autor marca como falsificada la afirmación de que la variante `best_concat4` sea la mejor, ya que su `cos = 0.82726` queda por debajo de `small_single_tap` (`0.91936`) y de `medium_concat2` (`0.89603`). También marca como falsificada la afirmación de que todos los tensores estén en FP16.

## Capacidades

- Transferencia de representaciones entre codificadores de texto de familias distintas (GLM-5.3-Flash hacia MiniMax-H3, Qwen-Image-2.1 y Qwen3-TTS).
- Alineación de estados ocultos medida con coseno, `R^2` y error cuadrático medio sobre 160 prompts sellados.
- Control experimental mediante artefactos `B0` aleatorizados que permiten descartar que la alineación se deba a la estructura estadística de los tensores.
- Integración en el pipeline de generación multimodal de MiniMax-H3 (vídeo y audio) y Qwen-Image-2.1 (imagen) sustituyendo al codificador de texto nativo.
- Transferencia de estilo y prosodia para Qwen3-TTS, orientada a voz y entonación; los tokens de texto discretos siguen siendo necesarios para las palabras.
- Verificación de integridad mediante `MANIFEST.sha256.json`, con longitudes en bytes y digests SHA-256 por fichero.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni uso como agente: no es un modelo de lenguaje desplegable.

## Casos de uso

- Auditoría de reproducibilidad de transferencias entre codificadores: un equipo puede descargar los siete safetensors, verificar los SHA-256 contra `MANIFEST.sha256.json` y reproducir la evaluación Confirm-160 con los donantes y destinos fijados por commit, lo que permite validar o refutar las métricas publicadas.
- Investigación en injerto multimodal sin reentrenamiento: sirve como referencia metodológica para quien quiera sustituir el codificador de texto de un modelo generativo por otro de distinta familia sin tocar los pesos del decodificador.
- Sustitución del codificador de texto en pipelines de generación de imagen con Qwen-Image-2.1: la clave `glm53_to_qwen_image_2.1.safetensors` permite alimentar el modelo de imagen con representaciones de GLM-5.3-Flash, siempre que se use la revisión exacta del destino fijada en el header.
- Experimentación en generación de vídeo y audio con MiniMax-H3: las cuatro variantes de clave permiten comparar configuraciones de muestreo (`single_tap`, `concat2`, `concat4`) frente al control aleatorizado y medir el efecto en la alineación latente.
- Control de estilo y prosodia en síntesis de voz con Qwen3-TTS: la clave `glm53_to_qwen3_tts_speech.safetensors` está pensada para transferir estilo y entonación en un conjunto de 16 hablantes y 256 clips, no para generar contenido léxico.
- Diseño de experimentos con controles negativos: el patrón de incluir un `B0` aleatorizado por cada clave es directamente reutilizable como plantilla para evaluar cualquier técnica de proyección entre espacios latentes.
- Validación de cabeceras safetensors en pipelines de CI: los headers declaran formas y dtypes de tensor, lo que permite escribir comprobaciones automáticas de integridad antes de cargar los pesos en un entorno de inferencia.

## Benchmarks y rendimiento

Las métricas publicadas son de alineación de estados ocultos sobre el conjunto sellado Confirm-160, no de calidad de generación final.

| Clave | cos | R^2 | MSE | Comparación con control B0 |
|---|---|---|---|---|
| `minimax_h3/glm53_to_minimax_h3_small_single_tap.safetensors` | 0,91936 | 0,99826 | 3,463 | B0: cos 0,77172, MSE 228,80 (66,1 veces menor MSE) |
| `minimax_h3/glm53_to_minimax_h3_medium_concat2.safetensors` | 0,89603 | No disponible | No disponible | No disponible |
| `minimax_h3/glm53_to_minimax_h3_best_concat4.safetensors` | 0,82726 | 0,99612 | No disponible | No disponible |
| `qwen_image_2.1/glm53_to_qwen_image_2.1.safetensors` | 0,9014 | 0,6361 | No disponible | B0: cos 0,7423, R^2 0,0428 |
| `qwen3_tts_speech/glm53_to_qwen3_tts_speech.safetensors` | No disponible | No disponible | No disponible | No disponible (sin control B0 en el repo) |

Condiciones de evaluación: `fit_calls = 0`, `protocol_sha256: 36ddfff840f5...`; para Qwen-Image-2.1, digests fijados `donor_confirm160_pt_sha256: f98e433d3509...` y `teacher_confirm160_bin_sha256: 736deae2f298...`. No hay tablas de MMLU, HumanEval, GSM8K ni métricas de calidad perceptual (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada. Las claves son matrices de proyección y su coste en memoria es pequeño frente al del modelo destino; el repo completo ocupa 1,1 GB en disco.
- El requisito real lo marca el modelo destino: MiniMax-H3 con destino `qwen3vl_32b_minimax_h3_int8_convrot_layer50` (32B en INT8) y Qwen-Image-2.1. No se especifican GPUs mínimas ni recomendadas en la documentación disponible.
- No cabe en GPU de consumo para el caso MiniMax-H3 de 32B en INT8; para Qwen-Image-2.1 y Qwen3-TTS el requisito depende del destino y no está documentado aquí.
- Opciones de despliegue: carga directa de safetensors en el pipeline del modelo destino. El donante de referencia se distribuye como GGUF (`Maya-XS-IQ1_S`), lo que sugiere uso con llama.cpp para el lado donante, aunque el repositorio no documenta un loader concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | GLM-5.3-Flash-Omni-Platos-Keys | Adaptadores LoRA / proyecciones entre modalidades | Sustitución completa del codificador de texto |
|---|---|---|---|
| Naturaleza | Claves de proyección entre codificadores | Adaptadores de bajo rango sobre un modelo fijo | Reentrenamiento del modelo destino |
| Tamano | 1,1 GB en 7 safetensors | Típicamente decenas o centenares de MB | Del orden del modelo completo |
| Necesita reentrenar el destino | No | No | Sí |
| Cambia de familia de codificador | Sí (GLM-5.3-Flash a MiniMax-H3, Qwen-Image-2.1, Qwen3-TTS) | Normalmente no | Sí |
| Métricas publicadas | Alineación de estados ocultos sobre 160 prompts con control B0 | Variables según el trabajo | Métricas de tarea final |
| Licencia | MIT para las claves; licencias upstream aparte | Según el autor | Según el modelo |
| Disponibilidad | Repositorio público en Hugging Face, 0 descargas, 1 like | No aplica | No aplica |

No se dispone de comparativas publicadas frente a modelos concretos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene scripts de evaluación, conjuntos de prompts Confirm-160, registros de residuales ni salidas multimedia renderizadas; la verificación independiente requiere reconstruir el protocolo a partir de `PAPER.md`, que en la versión `v0.9.3` de la rama `main` no incluye tabla Confirm-160 para GLM-5.3-Flash.
- La alineación de estados ocultos no demuestra equivalencia de extremo a extremo: no hay evidencia de fidelidad visual, de vídeo o de audio, ni de adherencia composicional a prompts, ni de preferencia humana frente a los codificadores nativos.
- Las métricas de MiniMax-H3 solo están establecidas para el donante cuantizado `Maya-XS-IQ1_S@6f6c6a8394c3` y el destino `qwen3vl_32b_minimax_h3_int8_convrot_layer50`; su transferencia a pesos BF16/FP16 sin cuantizar de `zai-org/GLM-5.3-Flash` u otras cuantizaciones está marcada como no probada.
- La clave de Qwen3-TTS no tiene métricas Confirm-160, ni control B0 emparejado, ni puntuaciones MOS, WER o similitud de hablante; su generalización más allá de 16 hablantes y 256 clips no está establecida y solo cubre estilo y prosodia.
- La clave de Qwen-Image-2.1 está fijada a `Qwen/Qwen-Image-2.1` y a la variante turbo de `Comfy-Org`; la compatibilidad con `Qwen/Qwen-Image` v1, con prompts fuera de distribución o no ingleses, o con loaders no verificados no está establecida.
- La afirmación de que `best_concat4` es la mejor variante está explícitamente falsificada por los propios datos del repositorio.
- La afirmación de que todos los tensores están serializados en FP16 está explícitamente falsificada: la clave de Qwen3-TTS contiene tensores en FP32.
- No hay datos de sesgos, idiomas soportados ni evaluación de alucinación, porque el artefacto no es un modelo generativo de texto.
- Riesgo de uso indebido: al ser claves de proyección sin evaluación de calidad final, incorporarlas a un pipeline de producción sin una comparativa pareada de renderizado puede degradar la calidad sin que las métricas latentes lo detecten.
- Licencia MIT para las claves, pero las licencias de los modelos upstream (GLM-5.3-Flash, MiniMax-H3, Qwen-Image-2.1, Qwen3-TTS) siguen siendo de aplicación y deben revisarse antes de cualquier uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/GLM-5.3-Flash-Omni-Platos-Keys
- Documento técnico `PAPER.md` del módulo `zero_gradient_omni_modal_grafting`: https://github.com/Atlas3DSS/atlas-ingine/blob/main/modules/zero_gradient_omni_modal_grafting/PAPER.md
- Repositorio GitHub del proyecto: https://github.com/Atlas3DSS/atlas-ingine
- Donante de referencia (GGUF): `peasantsmith/GLM-5.3-Flash-Maya-GGUF`, revisión `6f6c6a8394c3`, cuantización `Maya-XS-IQ1_S` (sin URL directa en la información disponible)
- Destino Qwen-Image-2.1: `Qwen/Qwen-Image-2.1`, commit `d26bb61231c349cf6b7896fa83353113880e1ba3` (sin URL directa en la información disponible)
- Destino turbo Qwen-Image-2.1: `Comfy-Org/Qwen-Image-2.1`, commit `aacf31a6d48e707f352ecba714cee0680da3479b` (sin URL directa en la información disponible)
- Modelo donante sin cuantizar: `zai-org/GLM-5.3-Flash` (sin URL directa en la información disponible)
