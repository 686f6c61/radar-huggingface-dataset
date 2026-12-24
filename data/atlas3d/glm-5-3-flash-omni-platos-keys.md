# Atlas3D/GLM-5.3-Flash-Omni-Platos-Keys

## Resumen

GLM-5.3-Flash-Omni-Platos-Keys es un repositorio de artefactos publicado por Atlas3D bajo licencia MIT, no un modelo entrenado con pesos iniciales. Contiene siete matrices estáticas en formato `.safetensors` (más un manifiesto de integridad `MANIFEST.sha256.json` y dos controles negativos en cuarentena) que actúan como proyecciones lineales de clave-valor para conectar un tronco de lenguaje GLM-5.3-Flash congelado con encoders objetivo multimodales: MiniMax-H3 (tres variantes), Qwen3-TTS (estilo y prosodia de voz) y Qwen-Image-2.1.

El problema que resuelve es el acoplamiento entre un LLM congelado y modelos generativos de otros fabricantes (empresa "Meta/Cuota" en la nomenclatura del autor): en lugar de reentrenar el tronco o el encoder, las claves se ajustan en forma cerrada mediante regresión ridge en FP64, con cero actualizaciones de gradiente en el donante y en el destino. Es relevante porque propone un mecanismo de "grafting" multimodal reproducible y verificable por hash (SHA-256), con metadatos de checkpoints fijados por commit en las cabeceras de los tensores.

El tamaño del repositorio es de 1,1 GB; cada clave pesa entre 40,0 MiB y 448,1 MiB. La clave recomendada para MiniMax-H3 (`Small_single_tap`) es de 40,0 MiB. No contiene pesos base ni scripts de carga: los loaders y el documento `PAPER.md` viven en el repositorio externo `Atlas3DSS/atlas-ingine`. Las métricas de alineación (coseno, R², MSE) no demuestran equivalencia de extremo a extremo con los encoders de texto nativos de los modelos objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyección lineal cerrada (ridge en FP64) sobre tronco GLM-5.3-Flash congelado; no es un transformer completo |
| Parametros totales | No disponible (los artefactos ocupan de 40,0 MiB a 448,1 MiB por clave, en F16/F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del tronco GLM-5.3-Flash; no especificada) |
| Tipos de cuantizacion | Pesos en F16; sesgos y embeddings seleccionados en F32 (clave Qwen3-TTS); el donante GGUF usado para ajuste es `Maya-XS-IQ1_S` (IQ1_S) |
| Idiomas soportados | No disponibles (inglés y fuera de distribución sin probar según el autor) |
| Licencia | MIT |
| Formato de pesos | safetensors (más `MANIFEST.sha256.json` para verificación de integridad) |

Detalle de los artefactos incluidos:

| Clave | Destino | Tamano | Metrica |
|---|---|---|---|
| `small_single_tap.safetensors` | MiniMax-H3 | 40,0 MiB | cos = 0,91936 (recomendada) |
| `medium_concat2.safetensors` | MiniMax-H3 | 80,0 MiB | cos = 0,89603 |
| `best_concat4.safetensors` | MiniMax-H3 | 160,0 MiB | cos = 0,82726 (legado, sin normalizar) |
| `glm53_to_qwen3_tts_speech.safetensors` | Qwen3-TTS | 448,1 MiB | sin metrica Confirm-160 |
| clave Qwen-Image-2.1 | Qwen-Image-2.1 | 128,2 MiB | sin metrica detallada en la ficha |
| `research_controls_do_not_use/b0_shuffled_*` | controles negativos | no disponible | solo para investigacion |

## Arquitectura y entrenamiento

No hay entrenamiento por descenso de gradiente. Cada clave se deriva mediante ajuste cerrado en FP64 de una matriz de proyección ridge que mapea activaciones del tronco GLM-5.3-Flash congelado a las representaciones previstas por el encoder destino. Para MiniMax-H3 el ajuste usó `fit_prompts = 640`, `num_samples = 13872` y `fit_calls = 0` sobre el conjunto sellado Confirm-160. Para Qwen3-TTS el ajuste partió de `mouth_fit_256_clips_16_speakers` con `confirm_reserve_touched = 0`.

Los checkpoints quedan fijados por hash en las cabeceras de los tensores: donante `peasantsmith/GLM-5.3-Flash-Maya-GGUF:Maya-XS-IQ1_S@6f6c6a8394c3` hacia destino `qwen3vl_32b_minimax_h3_int8_convrot_layer50` en los cuatro ficheros de MiniMax-H3. Para Qwen-Image-2.1 el destino fijado es `Qwen/Qwen-Image-2.1@d26bb61231c349cf6b7896fa83353113880e1ba3` y `Comfy-Org/Qwen-Image-2.1@aacf31a6d48e707f352ecba714cee0680da3479b`. La transferencia al tronco GLM-5.3-Flash sin cuantizar (BF16/FP16) no está probada.

Innovación destacable: GLM-5.3 presenta una dispersión de RMS por profundidad de 35× entre capas (`[0,03855..1,3548]`), lo que degrada las ranuras tempranas en la variante concatenada sin normalizar; de ahí la recomendación de usar `small_single_tap` o `medium_concat2`.

## Capacidades

- Proyección de un tronco de lenguaje congelado hacia tres encoders generativos distintos (vídeo, imagen y voz) sin reentrenamiento.
- Maniobras propias multitap y concatenadas (`single_tap`, `concat2`, `concat4`) seleccionables por clave.
- Control de estilo y prosodia para Qwen3-TTS (no genera palabras: requiere tokens de texto discretos).
- Compatibilidad con el ecosistema `Comfy-Org` mediante la clave de imagen.
- Verificación de integridad mediante manifiesto SHA-256.
- Controles negativos `B0` barajados para auditoría experimental.
- No ofrece generación de texto, razonamiento ni tool calling por sí mismo: la capacidad lingüística reside en el tronco GLM-5.3-Flash.

## Casos de uso

- Evaluación de grafting multimodal en investigación: permite comparar la fidelidad de alineación (`cos`, R², MSE) entre variantes single-tap, concat2 y concat4 sin coste de entrenamiento de un extremo a otro.
- Prototipado de un generador de vídeo al vuelo (MiniMax-H3) dirigido por texto de un LLM congelado: la clave de 40,0 MiB se cargan en VRAM junto al modelo objetivo y reemplaza al encoder de texto nativo en el pipeline.
- Exploración de estilo/prosodia de voz con Qwen3-TTS: la clave de 448,1 MiB permite proyectar instrucciones de estilo y prosodia del tronco hacia la pila de voz, manteniendo la generación de texto discreta por separado.
- Condicionamiento de imagen con Qwen-Image-2.1 en flujos de ComfyUI: la clave de 128,2 MiB permite usar el tronco GLM-5.3-Flash como fuente de condicionamiento en lugar del encoder habitual.
- Auditoría reproducible de pipelines multimodales: la fijación por commit y el manifiesto SHA-256 permiten validar bit a bit las claves en entornos de producción o CI.
- Investigación sobre transferencia entre cuantizaciones: comparar el rendimiento de las claves ajustadas sobre `Maya-XS-IQ1_S` contra el tronco BF16/FP16 (terreno aún no probado por el autor) para estudiar sensibilidad a la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor publica únicamente métricas de alineación de las claves sobre un conjunto sellado Confirm-160 (no el rendimiento de un modelo completo):

| Clave MiniMax-H3 | Tamano | Coseno (Confirm-160) |
|---|---|---|
| `small_single_tap` | 40,0 MiB | 0,91936 |
| `medium_concat2` | 80,0 MiB | 0,89603 |
| `best_concat4` (legado) | 160,0 MiB | 0,82726 |

No hay valores de MMLU, HumanEval, GSM8K ni métricas de calidad visual/auditiva (MOS, WER, similitud de hablante) publicados en la ficha. El documento `PAPER.md` enlazado (v0.9.3) no incluye tabla Confirm-160 para GLM-5.3-Flash.

## Requisitos de hardware

- VRAM estimada para la inferencia: las claves suman 40–448 MiB adicionales de VRAM; el total depende de los modelos donante (GLM-5.3-Flash, bien en IQ1_S o BF16/FP16) y destino (MiniMax-H3, Qwen-Image-2.1, Qwen3-TTS) cargados simultáneamente.
- GPU recomendadas: no disponibles en la ficha; en la práctica el límite lo impone el modelo destino y el tronco, no las claves.
- Consumer GPU: las claves caben con holgura en cualquier GPU (de 40 a 448 MiB); no obstante, la viabilidad en una RTX 4090 depende del tamaño del tronco y del destino, no especificado.
- Despliegue: Python + PyTorch + `safetensors` con el loader externo de `Atlas3DSS/atlas-ingine`, emparejado con el checkpoint del donante y el modelo objetivo. No hay integración declarada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No hay modelos comparables publicados bajo la misma categoría (claves de proyección estática sin entrenamiento) en la información disponible. A título de referencia, la única línea de artefactos emparentados es la propia colección "Omni by Atlas" del autor, que comprende estas siete claves y los dos controles `B0`.

| Criterio | GLM-5.3-Flash-Omni-Platos-Keys | Alternativa | Alternativa |
|---|---|---|---|
| Categoría | Claves de proyección estática | No disponible | No disponible |
| Parametros | 40–448 MiB por clave | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Metrica coseno 0,91936 (máx) | No disponible | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Hugging Face | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos base, loaders, scripts de evaluación, prompts del conjunto Confirm-160 ni medios renderizados; solo matrices y el manifiesto.
- No usar `best_concat4` en producción con MiniMax-H3: su nombre legado induce a error y su métrica (0,82726) es peor que `small_single_tap` (0,91936) y `medium_concat2` (0,89603).
- Las métricas de alineación (`cos`, R², MSE) no demuestran equivalencia de extremo a extremo con los encoders de texto nativos.
- El ajuste del donante se hizo sobre una cuantización IQ1_S; la transferencia al tronco BF16/FP16 sin cuantizar está sin probar.
- `qwen3_tts_speech` cubre únicamente estilo/prosodia de voz: no genera palabras, no dispone de métricas Confirm-160 ni de control `B0` emparejado, ni de MOS/WER/similitud de hablante en el repositorio.
- No cargar `research_controls_do_not_use/b0_shuffled_*` como claves de producción.
- La dispersión de RMS por profundidad de 35× en GLM-5.3 penaliza las ranuras tempranas en la variante concatenada sin normalizar.
- Compatibilidad con `Qwen/Qwen-Image` (v1) no está establecida.
- Idiomas y prompts fuera de distribución sin probar; el autor declara que los prompts no ingleses no se han evaluado.
- El documento `PAPER.md` v0.9.3 no incluye tabla Confirm-160 para GLM-5.3-Flash, por lo que la evidencia principal para estas claves queda externa y no verificada en este repositorio.
- Licencia MIT sin restricciones declaradas para uso comercial, pero el uso comercial está condicionado por las licencias de los checkpoints donante y destino (GLM-5.3-Flash MIT, MiniMax-H3 y Qwen-Image-2.1 con sus propios términos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/GLM-5.3-Flash-Omni-Platos-Keys
- Repositorio de loaders y documentación: https://github.com/Atlas3DSS/atlas-ingine
- Guía de inicio: https://github.com/Atlas3DSS/atlas-ingine/blob/main/START_HERE.md
- Documento técnico: https://github.com/Atlas3DSS/atlas-ingine/blob/main/modules/zero_gradient_omni_modal_grafting/PAPER.md
- Colección "Omni by Atlas — Quick Start": https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección "Zhipu AI — GLM-5.3-Flash": https://huggingface.co/collections/Atlas3D/zhipu-ai-glm-53-flash-brain-omni-keys-6b0a3aa42bced32c00596e7d
- Tronco donante: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint donante cuantizado: https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF
- MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1 y https://huggingface.co/Comfy-Org/Qwen-Image-2.1
