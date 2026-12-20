# Hooshaai/llava-qwen-0.5b-bam-umoe-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-bam-umoe-scienceqa` es un modelo de vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por Hooshaai dentro del proyecto NeuralOps. Se trata de un experimento de "cirugia de atencion" (attention surgery): de las 24 capas del decodificador Qwen2 se han sustituido 18 por bloques `BAMUMoEBlock` (BAM-UMoE, un bloque de atencion disperso con mezcla de expertos unificada y consciente de la activacion), manteniendo 6 capas cuadraticas originales como anclas en los indices [3, 7, 11, 15, 19, 23] bajo el patron `hybrid_3_1`.

El modelo parte de un encoder visual SigLIP congelado y un proyector MLP de dos capas, tambien congelados, y ha sido destilado sobre preguntas con imagen del dataset ScienceQA. El objetivo no es competir en calidad con VLMs de gran escala, sino aislar como de bien un mecanismo subcuadratico disperso gestiona el enrutamiento multimodal denso vision-texto en un decodificador pequeno de 0,5B parametros (D=1024, H=16, d_h=64).

Es relevante ahora como pieza reproducible de investigacion en atencion dispersa aplicada a VLMs: el repositorio empaqueta unicamente los pesos de atencion y layernorm transplantados (378,19 MB en FP16) que se cargan sobre el modelo base congelado, lo que permite reproducir el experimento y auditar el compromiso entre eficiencia y precision (31,25% de accuracy frente al 63,75% del profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA (SigLIP vision encoder congelado + MLP projector de 2 capas + decodificador Qwen2 de 24 capas); 18/24 capas de atencion sustituidas por `BAMUMoEBlock` (sparse, MoE unificada) con patron `hybrid_3_1` |
| Parametros totales | no disponible (modelo base de 0,5B; artefacto de pesos de atencion de 378,19 MB en FP16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en FP16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 378,19 MB, FP16) sobre el base `llava-hf/llava-interleave-qwen-0.5b-hf` |

Geometria del decodificador: 24 capas, D=1024, H=16 cabezas, d_h=64. Capas cuadraticas ancla conservadas: [3, 7, 11, 15, 19, 23].

## Arquitectura y entrenamiento

El modelo sigue el patron `LlavaForConditionalGeneration`: los tokens de parche visual extraidos por el tower SigLIP se intercalan con los tokens de texto dentro de `language_model.model.layers`. La intervencion NeuralOps reemplaza 18 de las 24 capas de atencion por el operador `bam_umoe` (`BAMUMoEBlock`, familia `sparse`, registro `ATTENTION_REGISTRY`), dejando 6 capas cuadraticas como anclas en el patron `hybrid_3_1`. Tanto `vision_tower` como `multi_modal_projector` permanecen completamente congelados, de modo que el experimento aisla el efecto del mecanismo subcuadratico en el enrutamiento cross-modal vision-texto.

El entrenamiento consistio en una destilacion de conocimiento (KD) sobre preguntas con imagen de `derek-thomas/ScienceQA`, en dos etapas: 238 pasos de optimizacion en total (92 en etapa 1 y 146 en etapa 2), con una duracion de 120,3 s y un pico de VRAM de 17.280 MB sobre una NVIDIA RTX 3090 de 24 GB. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO. La innovacion tecnica destacable es precisamente el bloque `BAMUMoEBlock` y el contrato de vision congelada que permite comparar directamente el profesor frente al estudiante con y sin destilacion.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) y respuesta a preguntas visuales de tipo multiple-choice sobre contenido cientifico de ScienceQA.
- Razonamiento visual elemental en el dominio de ciencias escolares (preguntas de ScienceQA con imagen).
- Capacidad conversacional declarada en los tags del repositorio, si bien no se documentan plantillas de chat especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`en`).
- Capacidades especiales (modo de razonamiento, audio, vision adicional): no disponible; la unica modalidad documentada es imagen + texto.

## Casos de uso

- Investigacion en atencion dispersa para VLMs: el modelo sirve como banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por `BAMUMoEBlock` en un decodificador Qwen2 de 24 capas, comparando directamente contra el profesor `llava-interleave-qwen-0.5b-hf` con el mismo pipeline.
- Evaluacion de tecnicas de destilacion de conocimiento: al publicarse las metricas pre-KD (PPL 5,62) y post-KD (PPL 3,02) sobre ScienceQA, permite estudiar cuanto recupera la KD tras la cirugia de atencion y donde se queda el techo de accuracy (31,25% frente a 63,75% del profesor).
- Prototipado de VQA educativa en ciencias: para experimentos academicos de pregunta-respuesta visual sobre el subconjunto con imagen de ScienceQA, siempre que se acepte la precision reducida del estudiante.
- Validacion de contratos de vision congelada: util para comprobar que mantener `vision_tower` y `multi_modal_projector` congelados es viable al transplantar pesos de atencion sobre el modelo base, mediante la carga con `strict=False` de `attention_weights.safetensors`.
- Integracion en el ecosistema NeuralOps: el modelo se carga en una linea con `neuralops.hub.load_surgeried_model`, por lo que sirve como ejemplo funcional de la API de hub de pesos quirurgicos para desarrolladores que quieran replicar el flujo con otros operadores del registro.
- Analisis de eficiencia en hardware consumer: con un pico de entrenamiento de 17.280 MB en RTX 3090 y un artefacto de 378,19 MB en FP16, es adecuado para experimentos de inferencia y ajuste en GPUs de gama alta consumer sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `derek-thomas/ScienceQA`, subconjunto con imagen, split de validacion:

| Metrica | Profesor (`llava-interleave-qwen-0.5b`) | Pre-KD zero-shot (`bam_umoe`) | Post-KD destilado (`bam_umoe`) | Delta |
|---|---:|---:|---:|---:|
| ScienceQA Visual Accuracy (%) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 5,62 | 3,02 | -2,60 |

Telemetria del entrenamiento: 238 pasos de optimizacion (etapa 1: 92; etapa 2: 146), 120,3 s de duracion, pico de 17.280 MB de VRAM en una NVIDIA RTX 3090 de 24 GB, marca temporal 2026-11-11T05:03:29.279973Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta un pico de 17.280 MB durante el entrenamiento en una RTX 3090 de 24 GB. Al ser un modelo base de 0,5B con pesos de atencion de 378,19 MB en FP16, la inferencia deberia quedar muy por debajo de esa cifra.
- GPU recomendadas: NVIDIA RTX 3090 de 24 GB es la unica GPU documentada por el autor; por tamano del modelo, GPUs consumer de gama media-alta deberian ser suficientes, aunque no hay datos publicados.
- Cabe en GPU consumer: si, segun el pico de entrenamiento reportado en RTX 3090; no se documentan pruebas en GPUs de menor VRAM.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) aplicando `apply_qwen_attention_surgery` del repositorio NeuralOps, o mediante `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-bam-umoe-scienceqa` | base 0,5B (pesos de atencion 378,19 MB) | no disponible | 31,25% accuracy; PPL 3,02 | MIT | Hugging Face (79 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75% accuracy; PPL 2,45 | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es contra el modelo base profesor, que supera al estudiante en accuracy (63,75% frente a 31,25%) y en perplejidad (2,45 frente a 3,02). No se han proporcionado datos de otros VLMs comparables.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 31,25% frente a 63,75% en ScienceQA visual; la destilacion mejora la perplejidad (de 5,62 a 3,02) pero no recupera accuracy.
- Dominio muy acotado: entrenado exclusivamente sobre preguntas con imagen de ScienceQA, por lo que no hay garantias fuera de ese dominio.
- Solo ingles: el campo `language` declara unicamente `en`.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad fuera de ScienceQA; en un VLM de 0,5B con atencion dispersa el riesgo es relevante.
- Pesos parciales: el repositorio no contiene un modelo autonomo completo, sino pesos de atencion y layernorm transplantados que requieren cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion; la carga usa `strict=False`, lo que puede ocultar claves no mapeadas.
- Licencia MIT, pero el `license_link` apunta al repositorio NeuralOps; conviene verificar la licencia del modelo base antes de uso comercial.
- Metricas no verificadas: el `model-index` marca los resultados como `verified: false` y proceden del propio autor.
- Dependencia de codigo externo: la carga requiere `scripts.benchmarks.qwen_zoo_train_mix.apply_qwen_attention_surgery` o el paquete `neuralops`, no incluidos en el repositorio de Hugging Face.
- Sin datos de longitud de contexto, cuantizacion ni soporte de tool calling, lo que limita su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-bam-umoe-scienceqa
- Organizacion Hooshaai en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hooshaai: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del bloque `bam_umoe`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia MIT referenciada: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Blog de investigacion: https://hooshaai.substack.com
