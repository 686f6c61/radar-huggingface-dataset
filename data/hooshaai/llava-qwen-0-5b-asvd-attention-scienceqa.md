# Hooshaai/llava-qwen-0.5b-asvd-attention-scienceqa

## Resumen

`llava-qwen-0.5b-asvd-attention-scienceqa` es un modelo de vision-lenguaje (VLM) publicado por Hooshaai que parte de `llava-hf/llava-interleave-qwen-0.5b-hf` y aplica una cirugia de atencion sobre el decodificador: 18 de sus 24 bloques de atencion se sustituyen por el operador `asvd_attention` (ASVDAttention), una atencion ASVD con descomposicion matricial de bajo rango factorizada, GQA, RoPE y LoRA. El modelo se destila sobre preguntas con imagen del conjunto ScienceQA (`derek-thomas/ScienceQA`).

La propuesta es experimental y de investigacion: el modelo no busca competir en precision con el modelo base, sino medir como un mecanismo de atencion subcuadratico enruta informacion visual a texto cuando el codificador de vision (SigLIP) y el proyector multimodal permanecen congelados. El decodificador Qwen2 tiene 24 capas, dimension oculta D=1024 y 16 cabezas, con el patron hibrido `hybrid_3_1` (18 capas transplantadas y 6 capas cuadraticas de anclaje en los indices 3, 7, 11, 15, 19 y 23).

Es relevante ahora porque documenta de forma reproducible el coste en precision de sustituir atencion cuadratica por atencion de bajo rango en un VLM pequeno (0,5B), con telemetria de entrenamiento y pesos de atencion publicados por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: codificador SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64) con 18/24 bloques `asvd_attention` |
| Parametros totales | no disponible (modelo base de 0,5B en el decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 361,30 MB, FP16) |

## Arquitectura y entrenamiento

El modelo hereda la topologia `LlavaForConditionalGeneration`: los parches visuales extraidos por el codificador SigLIP se intercalan con tokens de texto dentro de `language_model.model.layers`. Sobre esa base se aplica `apply_qwen_attention_surgery` con la clave `asvd_attention` y el patron `hybrid_3_1`, que reemplaza 18 de las 24 capas de atencion por `ASVDAttention` y conserva 6 capas cuadraticas de anclaje. El operador ASVDAttention combina descomposicion SVD de bajo rango, GQA, RoPE y LoRA; su coste de proyecciones factorizadas es O(B·N·r·(d + d_all)) frente al coste cuadratico O(B·H·N²·d_k) del scoring de atencion.

El codificador de vision y el proyector multimodal se mantienen completamente congelados, de modo que el experimento aisla el efecto de la atencion subcuadratica en el enrutado multimodal. La destilacion se realiza sobre preguntas con imagen de `derek-thomas/ScienceQA` en dos etapas (88 + 144 = 232 pasos de optimizacion), con una duracion total de 120,1 s y un pico de VRAM de 17.071 MB en una NVIDIA RTX 3090 de 24 GB. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo multiple choice, orientada al dominio de ciencias de ScienceQA.
- Razonamiento multimodal basico imagen-texto con el decodificador Qwen2 de 0,5B.
- Soporte de conversacion multi-turno segun la etiqueta `conversational` del repositorio.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Evaluacion de mecanismos de atencion subcuadratica: el modelo sirve como banco de pruebas controlado para medir la perdida de precision al sustituir atencion cuadratica por `asvd_attention` en un VLM, comparando contra el profesor (`63,75%` de precision visual frente al `42,50%` destilado).
- Investigacion en cirugia de atencion y destilacion: permite reproducir el pipeline de sustitucion de capas y estudiar el efecto del patron `hybrid_3_1` con 6 capas de anclaje.
- Prototipado de VQA educativa en ciencias: responde preguntas visuales de ScienceQA en un entorno de bajo coste computacional, adecuado para experimentos academicos mas que para produccion.
- Docencia y formacion: ejemplo didactico de como se monta un VLM LLaVA con codificador congelado y pesos de atencion separados que se cargan sobre el modelo base.
- Experimentos de eficiencia en GPU de consumo: con 0,5B de decodificador y pesos FP16 de 361,30 MB, cabe en tarjetas de gama media para pruebas de latencia y memoria.
- Base para ablaciones de bajo rango: permite variar el rango r, el patron de sustitucion o la congelacion del proyector y medir el impacto en perplejidad y precision.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (`llava-interleave-qwen-0.5b`) | Zero-shot con `asvd_attention` | Destilado con `asvd_attention` | Delta |
|---|---:|---:|---:|---:|
| Precision visual ScienceQA (%) | 63,75 | 31,25 | 42,50 | +11,25 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 8,71 | 2,94 | -5,76 |

Los resultados corresponden al subconjunto de imagenes de `derek-thomas/ScienceQA`, split de validacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico durante el entrenamiento fue de 17.071 MB en una RTX 3090 de 24 GB, por lo que la inferencia en FP16 deberia quedar muy por debajo de esa cifra.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; el entrenamiento se ejecuto en NVIDIA RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores, dado el tamano de 0,5B del decodificador y los 361,30 MB de pesos de atencion.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) aplicando la cirugia de atencion, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (120,1 s para 232 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision visual ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-asvd-attention-scienceqa` | 0,5B (decodificador) | no disponible | 42,50% (destilado) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B (decodificador) | no disponible | 63,75% | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base del que deriva; no se proporcionan datos de otros VLM de 0,5B para contrastar.

## Limitaciones y advertencias

- Perdida de precision notable frente al profesor: 42,50% frente a 63,75% en ScienceQA visual, una caida de 21,25 puntos porcentuales.
- El modelo esta especializado en ScienceQA y en ingles; su comportamiento fuera de ese dominio no esta documentado.
- Los resultados del model-index estan marcados como no verificados (`verified: false`).
- La carga requiere aplicar la cirugia de atencion (`apply_qwen_attention_surgery`) antes de cargar `attention_weights.safetensors`; no es un checkpoint autonomo completo.
- Dependencia de la libreria `neuralops` y de scripts del repositorio del autor, lo que anade riesgo de mantenimiento.
- Riesgo de alucinacion inherente a un decodificador de 0,5B, agravado por la atencion de bajo rango.
- La licencia MIT se enlaza al repositorio NeuralOps; conviene revisar los terminos del modelo base `llava-interleave-qwen-0.5b-hf` antes de uso comercial.
- No se documentan sesgos conocidos, ni longitud de contexto, ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-asvd-attention-scienceqa
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ASVDAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/asvd_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
