# Hooshaai/llava-qwen-0.5b-hla-attention-scienceqa

## Resumen

`llava-qwen-0.5b-hla-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario Hooshaai dentro del ecosistema NeuralOps. El modelo sustituye parte de las capas de atencion del decodificador Qwen2 por un modulo de atencion lineal con compuerta denominado HLAAttention (Hadamard Linear Attention), aplicando una cirugia de atencion sobre 18 de las 24 capas del decodificador y manteniendo seis capas cuadraticas como anclas.

El checkpoint se ha ajustado mediante destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (tareas STEM de razonamiento visual) y se distribuye como un delta quirurgico de pesos en FP16 de 147,50 MB, frente a los 1,66 GB del modelo base completo. Es relevante como ejemplo reproducible de compresion agresiva de un VLM pequeno (0,5B) para investigacion en eficiencia de atencion y destilacion offline, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal HLA en 18 de 24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto delta pesa 147,50 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirurgico) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim de 64. La cirugia reemplaza el modulo de self-attention en 18 de las 24 capas del decodificador (esquema `hybrid_3_1`) por HLAAttention, un operador de atencion lineal con estado asociativo por cabeza S en R^{B×H×d×d} y vector normalizador Z, con decaimiento gamma aprendible por cabeza y funcion de caracteristica phi(x) = ELU(x) + 1. Las seis capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan atencion cuadratica como anclas. La torre de vision, el proyector, los MLP del decodificador y los embeddings permanecen congelados.

El ajuste se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 60 pasos de optimizacion (19 en la etapa 1 y 41 en la etapa 2), una duracion de 120,9 segundos y un pico de VRAM de 21.379 MB. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, entrenado especificamente sobre ScienceQA.
- Razonamiento multimodal basico sobre imagenes y texto intercalados, heredado de la arquitectura LLaVA interleaved.
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Investigacion en atencion lineal: el checkpoint sirve como referencia reproducible para comparar HLAAttention frente a atencion cuadratica en un VLM de 0,5B, gracias al manifiesto quirurgico que detalla que capas se sustituyeron.
- Experimentos de destilacion offline: el flujo de cache de representaciones con 0 MB de VRAM del profesor permite reproducir el pipeline en una unica GPU de consumo (RTX 3090).
- Evaluacion de compresion de modelos: el delta de 147,50 MB frente a 1,66 GB del base permite estudiar el impacto de reducir el artefacto un 91,3 % en tareas de razonamiento visual.
- Prototipado academico de VQA en STEM: util para validar pipelines de evaluacion sobre ScienceQA en entornos con recursos limitados, aceptando la precision reducida (30,63 %).
- Docencia y formacion: ejemplo didactico de cirugia de atencion y sustitucion de operadores en un transformer multimodal.
- Pruebas de integracion con la libreria NeuralOps: el checkpoint usa `load_surgeried_model` del hub de NeuralOps, por lo que sirve para validar esa API de carga de modelos quirurgicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Baseline profesor | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 43,75 | 30,63 | -13,12 |
| Perplexity en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 2.622,72 | 5,25 | -2.617,47 |

La destilacion reduce drasticamente la perplejidad respecto al estado pre-KD, pero la precision final queda 33,12 puntos por debajo del profesor y 13,12 puntos por debajo del estado previo a la destilacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 requiere aproximadamente 1,66 GB de pesos; el delta quirurgico de 147,50 MB debe combinarse con el base para la inferencia completa. Con cuantizacion a 8 bits o 4 bits el requisito baja por debajo de 1 GB, aunque no se distribuyen pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en FP16; el entrenamiento documentado se realizo en una RTX 3090 de 24 GB con un pico de 21.379 MB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de delta quirurgico complica el uso con esos motores sin fusionar previamente los pesos.
- Latencia y throughput: no disponibles; el unico dato temporal es la duracion de entrenamiento (120,9 s para 60 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-hla-attention-scienceqa` | 0,5B (base) | No disponible | 30,63 % accuracy (validacion, subconjunto con imagenes) | MIT | Hugging Face, libreria NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | No disponible | 63,75 % accuracy segun el autor | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La precision final (30,63 %) es sustancialmente inferior al baseline del profesor (63,75 %) y al estado pre-KD (43,75 %); el modelo no es adecuado para uso en produccion sin un ajuste adicional.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El checkpoint es un delta quirurgico: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto, por lo que no funciona como un repositorio autonomo en motores estandar.
- Depende de la libreria NeuralOps y de su API `load_surgeried_model`, lo que limita la portabilidad.
- Riesgo de alucinacion no cuantificado; el entrenamiento se limita a ScienceQA, por lo que la generalizacion fuera de ese dominio es incierta.
- El modelo tiene 41 descargas y 0 likes, sin verificacion independiente de los resultados declarados.
- La licencia MIT se aplica al repositorio, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-hla-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de HLAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/hla_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
