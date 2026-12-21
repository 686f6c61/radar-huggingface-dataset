# Hooshaai/llava-qwen-0.5b-block-transformer-hiba-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-block-transformer-hiba-scienceqa` es un modelo de vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, formado por un codificador visual SigLIP congelado, un proyector MLP multimodal y un decodificador Qwen2 de 24 capas (D=1024, H=16). El autor, Hooshaai, lo publica dentro del proyecto NeuralOps como un experimento de "attention surgery": 18 de las 24 capas de atencion del decodificador se sustituyen por el mecanismo `block_transformer_hiba` y se destila sobre la parte con imagenes del dataset ScienceQA.

El modelo no busca competir en capacidad general, sino medir como un mecanismo de atencion jerarquico y subcuadratico (atencion densa intra-bloque combinada con atencion dispersa top-k inter-bloque bajo un unico softmax) se comporta en el enrutamiento multimodal vision-texto cuando la torre visual permanece congelada. Su relevancia es experimental: sirve como referencia reproducible para investigar atencion adaptativa en VLMs pequenos.

El tamano del repositorio es de 1,0 GB y los pesos publicados corresponden solo a las capas de atencion y layernorm transplantadas (459,16 MB en FP16), que se cargan sobre el modelo base congelado. La licencia es MIT y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP vision encoder congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64); 18/24 capas con `block_transformer_hiba` y 6 capas de ancla cuadraticas en [3, 7, 11, 15, 19, 23] |
| Parametros totales | no disponible (el nombre indica 0.5B; el repo empaqueta 459,16 MB de pesos de atencion y layernorm en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (enlace en el repositorio NeuralOps de GitHub) |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 459,16 MB, FP16); requiere cargar sobre `llava-hf/llava-interleave-qwen-0.5b-hf` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con anchuras potencia de dos (D=1024, H=16, d_h=64). La intervencion sustituye 18 de las 24 capas de atencion por `BlockTransformerHIBA`, que combina atencion densa dentro de cada bloque con atencion dispersa top-k hacia bloques no locales, todo bajo un unico softmax sobre las puntuaciones intra e inter-bloque. Se conservan 6 capas cuadraticas como anclas en los indices 3, 7, 11, 15, 19 y 23, siguiendo el patron `hybrid_3_1`.

El ajuste se realiza mediante destilacion de conocimiento sobre preguntas con imagen de `derek-thomas/ScienceQA`, en dos etapas (39 y 76 pasos, 115 en total), con una duracion de 120,9 s y un pico de VRAM de 17.321 MB en una NVIDIA RTX 3090 de 24 GB. No se indica el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO. La torre visual y el proyector permanecen completamente congelados para aislar el efecto del mecanismo de atencion en el enrutamiento cross-modal.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) y respuesta a preguntas visuales (VQA).
- Razonamiento visual basico sobre preguntas de ciencias, orientado al subconjunto con imagenes de ScienceQA.
- Conversacion multimodal en un solo turno o multi-turno segun el formato de LLaVA-Interleave.
- Capacidad multilingue: limitada al ingles declarado en la model card.
- No se documentan tool calling, function calling, modo de razonamiento con etiquetas think, soporte de audio ni capacidades de agente multi-paso.
- Capacidades de codigo y matematicas: no documentadas especificamente para este modelo.

## Casos de uso

- Evaluacion comparativa de mecanismos de atencion subcuadratica: el modelo permite medir, con el mismo backbone y datos, la diferencia entre atencion cuadratica y `block_transformer_hiba` en tareas VQA, gracias a que la torre visual y el proyector estan congelados y la unica variable es la atencion.
- Investigacion reproducible en destilacion multimodal: al publicar los pesos de atencion (459,16 MB) y las metricas de entrenamiento, se puede reproducir el ajuste sobre ScienceQA con un coste de 120,9 s en una RTX 3090.
- Prototipado de asistentes educativos de ciencias en ingles: responde preguntas con imagen sobre contenidos de ScienceQA, adecuado para demos internas de bajo coste aunque con precision limitada (42,50 %).
- Banco de pruebas de "attention surgery": sirve como caso de estudio para validar la API `load_surgeried_model` de NeuralOps y el flujo de carga de pesos parciales con `strict=False`.
- Analisis de degradacion por sustitucion de capas: la comparacion frente al teacher (63,75 % frente a 42,50 %) permite estudiar que capas conviene mantener como anclas cuadraticas en arquitecturas hibridas.
- Docencia y formacion en arquitecturas LLaVA: el modelo es un ejemplo pequeno (0,5B) y ligero para ilustrar el intercalado de tokens visuales y de texto dentro de las capas del decodificador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el subconjunto con imagenes de `derek-thomas/ScienceQA`, split de validacion:

| Metrica | Teacher baseline (`llava-interleave-qwen-0.5b`) | Zero-shot pre-KD (`block_transformer_hiba`) | Post-KD destilado (`block_transformer_hiba`) | Delta |
|---|---:|---:|---:|---:|
| Precision visual ScienceQA (%) | 63,75 | 41,25 | 42,50 | +1,25 |
| Perplejidad condicionada por imagen | 2,45 | 2,90 | 2,87 | -0,03 |

Telemetria del entrenamiento: 115 pasos de optimizacion (39 en etapa 1, 76 en etapa 2), 120,9 s de duracion y 17.321 MB de pico de VRAM en una RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumio un pico de 17.321 MB en FP16 sobre el modelo base de 0,5B; la inferencia en FP16 deberia situarse por debajo de esa cifra, aunque no se proporciona una medicion especifica.
- GPU recomendadas: NVIDIA RTX 3090 de 24 GB es la GPU usada y validada en el entrenamiento; cualquier GPU con al menos 16 GB de VRAM deberia ser suficiente en FP16.
- Cabe en GPU de consumo: si, en tarjetas de gama alta de consumo (RTX 3090 y superiores). No se documenta comportamiento en GPUs de 8-12 GB.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) aplicando antes `apply_qwen_attention_surgery` con `attn_key="block_transformer_hiba"` y `pattern="hybrid_3_1"`, o mediante la API `load_surgeried_model` de `neuralops.hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no esta disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA visual acc. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-block-transformer-hiba-scienceqa` | 0,5B (segun nombre) | no disponible | 42,50 % (autor, no verificado) | MIT | Hugging Face, pesos de atencion parciales |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | 0,5B | no disponible | 63,75 % (autor, no verificado) | no disponible en la informacion | Hugging Face, pesos completos |
| Otros VLMs de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base del que deriva: el teacher supera al modelo con atencion hibrida en 21,25 puntos de precision visual en ScienceQA, lo que cuantifica el coste de sustituir 18 de las 24 capas de atencion.

## Limitaciones y advertencias

- Precision visual baja: 42,50 % en ScienceQA frente al 63,75 % del teacher, una caida de 21,25 puntos; no es adecuado para tareas de VQA en produccion sin un ajuste adicional.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Solo ingles: no hay soporte multilingue declarado.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los pesos publicados son parciales (solo atencion y layernorm); es obligatorio cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion antes de cargar `attention_weights.safetensors`, por lo que no es un checkpoint autonomo.
- Requiere la libreria `neuralops` y codigo del repositorio NeuralOps (`scripts.benchmarks.qwen_zoo_train_mix`), lo que anade dependencias no estandar frente a un despliegue con `transformers` puro.
- Sesgos conocidos: no documentados; al estar ajustado solo sobre ScienceQA, el dominio y la distribucion de respuestas estan muy acotados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de 0,5B con precision reducida en VQA cabe esperar respuestas incorrectas o inventadas fuera del dominio de entrenamiento.
- Restricciones de licencia: MIT, permite uso comercial, pero el enlace de licencia apunta al repositorio NeuralOps de GitHub y no se detallan condiciones adicionales del modelo base.
- Caveat de produccion: el modelo esta pensado como experimento de investigacion sobre atencion adaptativa, no como un VLM listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-block-transformer-hiba-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `BlockTransformerHIBA`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Repositorio del autor citado en el quick start: https://huggingface.co/tahamajs/llava-qwen-0.5b-block-transformer-hiba-scienceqa
