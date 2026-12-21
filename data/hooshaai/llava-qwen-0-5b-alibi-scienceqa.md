# Hooshaai/llava-qwen-0.5b-alibi-scienceqa

## Resumen

`llava-qwen-0.5b-alibi-scienceqa` es un modelo de vision-lenguaje (VLM) multimodal publicado por Hooshaai, derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`. Combina un codificador visual SigLIP congelado, un proyector MLP multimodal de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64) al que se le han sustituido 18 de las 24 capas de atencion por atencion con sesgos lineales (ALiBi) mediante una cirugia de atencion con patron `hybrid_3_1` (18 capas transplantadas y 6 capas cuadraticas de anclaje en los indices 3, 7, 11, 15, 19 y 23).

El modelo se ha destilado sobre preguntas con imagen del conjunto ScienceQA (`derek-thomas/ScienceQA`) y esta pensado como banco de pruebas para estudiar como se comporta un mecanismo subcuadratico (ALiBi) en el enrutamiento multimodal denso vision-texto, manteniendo congelados el tower de vision y el proyector. Su relevancia actual es experimental: sirve para evaluar extrapolacion de longitud y eficiencia de atencion en VLMs pequenos, no como un asistente multimodal de proposito general.

El repositorio ocupa 1,0 GB y solo publica los pesos de atencion y layernorm transplantados (`attention_weights.safetensors`, 459,16 MB en FP16), que se cargan sobre el modelo base congelado. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP (vision encoder congelado) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atencion ALiBi en 18/24 bloques (`hybrid_3_1`) |
| Parametros totales | Aproximadamente 0,5B en el decodificador de lenguaje (segun el modelo base `llava-interleave-qwen-0.5b-hf`); total multimodal no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 459,16 MB, FP16) |

## Arquitectura y entrenamiento

El modelo parte de `LlavaForConditionalGeneration` de `llava-hf/llava-interleave-qwen-0.5b-hf`. Los tokens de parche visual extraidos por el tower SigLIP congelado se intercalan con los tokens de texto dentro de `language_model.model.layers`. Sobre el decodificador Qwen2 (24 capas, D=1024, H=16, d_h=64) se aplica una "cirugia de atencion" que reemplaza 18 bloques por `ALiBiAttention`, una atencion con sesgos lineales aditivos por cabeza (`bias[h, i, j] = -slope_h * (i - j)` en modo causal, `-slope_h * |i - j|` en bidireccional) sin embeddings posicionales, lo que favorece la extrapolacion de longitud. Se conservan 6 capas cuadraticas de anclaje en los indices 3, 7, 11, 15, 19 y 23.

El ajuste se realiza por destilacion de conocimiento (KD) en dos etapas sobre preguntas con imagen de ScienceQA: 388 pasos de optimizacion en total (130 en la etapa 1 y 258 en la etapa 2), con una duracion de 120,3 s y un pico de VRAM de 20.555 MB en una NVIDIA RTX 3090 de 24 GB. El tower de vision y el proyector multimodal permanecen completamente congelados, de modo que el experimento aisla la capacidad de ALiBi para manejar el enrutamiento cross-modal denso. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de pregunta-respuesta visual.
- Razonamiento visual sobre preguntas de ciencias con imagen (ScienceQA), con precision declarada del 51,25 % en el subconjunto visual.
- Conversacion multimodal basica (pipeline `image-text-to-text`, etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: atencion ALiBi en 18/24 capas del decodificador, orientada a extrapolacion de longitud; no se declaran modo thinking, audio ni video.

## Casos de uso

- Investigacion sobre atencion subcuadratica en VLMs: el modelo permite comparar directamente ALiBi frente a atencion cuadratica en un decodificador Qwen2 de 0,5B con el tower de vision congelado, aislando el efecto del mecanismo de atencion en el rendimiento multimodal.
- Banco de pruebas de "cirugia de atencion": util para validar pipelines de sustitucion de bloques de atencion (`apply_qwen_attention_surgery`) y medir la caida y recuperacion de precision antes y despues de la destilacion (39,38 % zero-shot frente a 51,25 % tras KD).
- Prototipado de VQA educativo en ingles: responde preguntas de ciencias sobre imagenes de ScienceQA, adecuado para experimentos de aula o demos de bajo coste dado su tamano de 0,5B.
- Evaluacion de extrapolacion de longitud: al usar ALiBi sin embeddings posicionales, sirve para estudiar el comportamiento del modelo con secuencias mas largas que las vistas en entrenamiento, aunque la longitud de contexto no esta documentada.
- Docencia y formacion en arquitecturas multimodales: el codigo de carga (pesos de atencion sobre el modelo base congelado) y la separacion entre vision tower y decodificador facilitan explicar el funcionamiento interno de un VLM.
- Experimentos de destilacion de conocimiento: el par de metricas antes/despues de KD y el registro de telemetria (pasos, VRAM, duracion) sirven como referencia reproducible para comparar recetas de destilacion en modelos pequenos.
- Integracion en pipelines de investigacion con `neuralops.hub.load_surgeried_model`, que carga modelo y procesador en una linea desde Hugging Face Hub.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline (`llava-interleave-qwen-0.5b`) | Zero-shot ALiBi (pre-KD) | ALiBi destilado (post-KD) | Delta |
|---|---:|---:|---:|---:|
| Precision visual en ScienceQA (%) | 63,75 | 39,38 | 51,25 | +11,87 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,29 | 2,99 | -0,30 |

Conjunto de evaluacion: `derek-thomas/ScienceQA`, subconjunto de imagen, split de validacion. Telemetria de entrenamiento: 388 pasos (130 en etapa 1, 258 en etapa 2), 120,3 s, pico de 20.555 MB de VRAM en RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 20.555 MB en una RTX 3090 de 24 GB. Al tratarse de un decodificador de aproximadamente 0,5B mas el tower SigLIP, la inferencia en FP16 deberia caber holgadamente en GPU de consumo, aunque no se publican cifras.
- GPU recomendadas: el autor reporta entrenamiento en NVIDIA RTX 3090 de 24 GB; no se especifican GPU recomendadas para inferencia.
- GPU de consumo: previsiblemente compatible con tarjetas de 8-16 GB en FP16, pero es una estimacion no confirmada por el autor.
- Opciones de despliegue: carga mediante `transformers` (`AutoProcessor` + `LlavaForConditionalGeneration`) aplicando la cirugia de atencion y cargando `attention_weights.safetensors`, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-alibi-scienceqa` (este) | ~0,5B (decodificador) | No disponible | 51,25 % precision visual; PPL 2,99 | MIT | Hugging Face (solo pesos de atencion) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B (decodificador) | No disponible | 63,75 % precision visual; PPL 2,45 | No disponible en la informacion | Hugging Face (modelo base completo) |
| `llava-qwen-0.5b-alibi-scienceqa` zero-shot (pre-KD) | ~0,5B (decodificador) | No disponible | 39,38 % precision visual; PPL 3,29 | MIT | Variante intermedia del mismo experimento |

No se dispone de datos de otros VLMs comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo rinde por debajo de su teacher (51,25 % frente a 63,75 % de precision visual en ScienceQA), por lo que no debe usarse como sustituto directo del modelo base en produccion.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con secuencias largas pese a la orientacion de ALiBi a la extrapolacion.
- Solo se publican los pesos de atencion y layernorm transplantados (`attention_weights.safetensors`); es obligatorio descargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion antes de cargarlos.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`); proceden del autor.
- Riesgo de alucinacion no evaluado en la informacion disponible; en un modelo de 0,5B destilado sobre un unico dataset (ScienceQA) es esperable un dominio muy limitado.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y el codigo de NeuralOps tienen sus propias condiciones (la licencia enlazada apunta al repositorio de GitHub de NeuralOps).
- El repositorio de la model card cita `tahamajs/llava-qwen-0.5b-alibi-scienceqa` en los ejemplos de codigo, mientras que el ID publicado es `Hooshaai/llava-qwen-0.5b-alibi-scienceqa`; conviene verificar el identificador correcto antes de ejecutar los scripts.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-alibi-scienceqa
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Implementacion de ALiBiAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/alibi.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
