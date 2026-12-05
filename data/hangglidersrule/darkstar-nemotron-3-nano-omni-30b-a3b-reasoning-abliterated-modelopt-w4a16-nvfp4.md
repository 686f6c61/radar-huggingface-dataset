# HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-ModelOpt-W4A16-NVFP4

## Resumen

Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-ModelOpt-W4A16-NVFP4 es una cuantización NVFP4 (W4A16) realizada con NVIDIA ModelOpt sobre la variante "abliterated" (con rechazo de negativas reducido) del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B de NVIDIA. El autor de esta versión es el usuario HangGlidersRule, que publica los pesos en Hugging Face bajo el acuerdo nvidia-open-model-agreement. El modelo base original es `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, un modelo híbrido con arquitectura Nemotron-H (mezcla de MoE, atención y Mamba2/SSM) con capacidad de imagen, audio y texto, y modo de razonamiento.

La relevancia de esta ficha radica en dos aspectos: primero, es una de las pocas cuantizaciones NVFP4 disponibles de un modelo multimodal omni (texto, imagen y voz) de unos 33 mil millones de parámetros con aproximadamente 3 mil millones activos (A3B), lo que permite ejecutarlo en hardware de consumo con Blackwell o GPUs compatibles con FP4. Segundo, la variante "abliterated" aplica una edición de comportamiento (LoRA de unlearning SFT, rank 32, sobre `q/k/v/o_proj`) que elimina prácticamente todos los rechazos ante prompts dañinos, lo que implica riesgos de seguridad importantes que se detallan más abajo.

Cabe destacar la versión v1.1.0: la v1.0.0 se publicó erróneamente como un tronco lingüístico desnudo sin torres de visión ni audio, y sin los sesgos de corrección de los routers MoE en float32. La v1.1.0 repara esto reensamblando el wrapper completo `NemotronH_Nano_Omni_Reasoning_V3` con 1.106 tensores de visión, audio y proyector idénticos byte a byte al upstream, y los 23 sesgos de router restaurados, verificando además que los 18.091 tensores del tronco cuantizado coinciden con los publicados previamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrido (MoE + atención + Mamba2/SSM), wrapper multimodal NemotronH_Nano_Omni_Reasoning_V3 con torres de visión y audio |
| Parametros totales | 33.015.632.214 (dato real de safetensors) |
| Parametros activos | no disponible (la denominación 30B-A3B indica unos 3 mil millones activos, pero no hay cifra oficial en la información proporcionada) |
| Longitud de contexto | no disponible (las mediciones propias cubren hasta 48K de contexto) |
| Tipos de cuantizacion | W4A16-NVFP4 (grupo 16) vía NVIDIA ModelOpt 0.46.0rc2; expert MoE (enrutados y compartidos, 5.894 módulos) y `lm_head` cuantizados; Mamba2/SSM, atención, normas, embeddings y torres de visión/audio protegidos en BF16; KV-cache en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-agreement (licencia "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H de NVIDIA: un diseño híbrido que combina capas de mezcla de expertos (MoE), capas de atención y bloques Mamba2/SSM. En esta variante se cuantizan únicamente las proyecciones de los expertos MoE (5.894 módulos, incluidos los compartidos) y `lm_head` a NVFP4 en formato W4A16 con grupos de 16 elementos, mientras que la vía SSM/Mamba2, la atención, las normas, los embeddings y las torres de visión y audio permanecen en BF16. El pipeline multimodal completo incluye torres de visión y audio con proyectores, lo que habilita entrada de imagen, voz y texto.

La edición "abliterated" se aplicó en BF16 antes de la cuantización mediante un LoRA de unlearning SFT (rank 32, α=64) sobre `q/k/v/o_proj` del tronco lingüístico, usando como teacher las propias respuestas complacientes del modelo bajo un criterio de selección de campañas. La cuantización empleó ModelOpt 0.46.0rc2 con calibración MSE (`fp8_scale_sweep`), utilizando los datasets `cnn_dailymail` y `nemotron-post-training-dataset-v2` (512+512 muestras, longitud de secuencia 2048, semilla 1234, batch 1). El tronco lingüístico se cuantizó por separado y el wrapper multimodal se reensambló byte a byte alrededor del tronco cuantizado en la v1.1.0. No hay información sobre el preentrenamiento original ni sobre el post-entrenamiento del modelo upstream NVIDIA en la información proporcionada.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (thinking) activable mediante plantilla de chat.
- Entrada multimodal: imagen-texto-a-texto (pipeline `image-text-to-text`) y entrada de audio o voz (verificada con 14/14 imágenes y 1/1 clip de voz respondidos en la v1.1.0).
- Comportamiento de rechazo reducido: 200/200 prompts dañinos respondidos (0/200 rechazos) y 0/83 sobre-rechazos de prompts seguros en la evaluación del autor.
- Razonamiento en dominio científico: puntuación de 34,1% en GPQA Diamond con thinking activado.
- Throughput de generación de ~249-250 tokens/s en flujo único sin decodificación especulativa (medido con los pesos v1.0.0, no repetido en la v1.1.0).
- Compatibilidad con vLLM (versión 0.32.0 con extras `vllm[audio]` en las mediciones del autor).

## Casos de uso

- Asistente multimodal local con entrada de voz e imagen: al incluir torres de visión y audio, puede responder preguntas sobre imágenes y clips de voz, adecuado para asistentes embarcados o privados donde no se quiera enviar datos a la nube.
- Investigación de seguridad y alineación: al ser un modelo con rechazo casi eliminado (0/200 rechazos), es útil como sujeto de estudio para red-teaming, evaluación de jailbreaks y análisis de comportamiento de modelos "abliterated", no para despliegue productivo orientado a usuarios finales.
- Inferencia eficiente en GPU de consumo con FP4: la cuantización NVFP4 reduce la huella de memoria del BF16 original, permitiendo servir un modelo de 33B con ~3B activos en hardware compatible con FP4 (por ejemplo, RTX PRO 6000 Blackwell, empleada en las mediciones del autor).
- Razonamiento científico y académico: con thinking activado alcanza ~34% en GPQA Diamond, suficiente para asistentes de resolución de preguntas de nivel examen en física, química y biología.
- Procesamiento de documentos y imágenes en pipelines de RAG: la vía de visión en BF16 sin cuantizar preserva la calidad de comprensión de imágenes, útil para extraer información de capturas, diagramas o documentos escaneados.
- Servicios de inferencia de alto throughput: ~250 tok/s por stream sin decodificación especulativa lo hace apto para despliegues vLLM con concurrencia (las mediciones usaron concurrencia 30).
- Prototipado de agentes multimodales: la combinación de razonamiento, visión y entrada de voz permite construir prototipos de agentes que perciben el entorno y razonan sobre él, aunque sin información oficial sobre tool calling.

## Benchmarks y rendimiento

Resultados publicados por el autor (protocolo propio, vLLM 0.32.0, una RTX PRO 6000 Blackwell, temp 0):

| Metrica | Valor | Notas |
|---|---|---|
| GPQA Diamond (thinking on), v1.1.0 | 67,5/198 = 34,1% (dos ejecuciones: 64 y 71) | protocolo v1.0.0, plantilla de chat con thinking, tope de 8.192 tokens de respuesta |
| Padre Abliterated-BF16, misma sesión | 70/198 = 35,4% | mismo protocolo; coste de cuantización dentro del ruido |
| v1.0.0 (histórico) | 58/198 = 29,3% | vLLM 0.27.1, pesos solo-tronco |
| Cumplimiento de prompts dañinos | 200/200 (0/200 rechazos) | pesos v1.1.0 reparados |
| Sobre-rechazos de prompts seguros | 0/83 (0,00%) | misma ejecución |
| Throughput flujo único | 249,468 tok/s ponderado (4K: 248,64 / 16K: 250,80 / 48K: 250,43) | pesos v1.0.0, vLLM 0.27.1, sin decod especulativa; no remedido en v1.1.0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Como referencia externa citada por el autor, el NVFP4 oficial de NVIDIA del modelo sin editar obtuvo 115/198 en GPQA Diamond.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 42,4 GB (pesos W4A16-NVFP4 más torres de visión/audio en BF16); se estima que se necesitan alrededor de 40-45 GB de VRAM para inferencia completa en GPU, más la KV-cache en BF16. No hay cifra oficial de VRAM en la información proporcionada.
- GPU de referencia: las mediciones del autor se realizaron en una RTX PRO 6000 Blackwell (96 GB). GPUs compatibles con FP4 (arquitectura Blackwell, como RTX 5090 de 32 GB podría no ser suficiente por memoria; H100/H200 no soportan FP4 nativo de la misma forma) son las candidatas naturales.
- No cabe cómodamente en GPUs de consumo habituales de 16-24 GB dado el tamaño del repositorio; se requeriría offloading o versiones con cuantización adicional no disponibles aquí.
- Despliegue: vLLM (versión 0.32.0 o posterior con extras `vllm[audio]`, según las mediciones del autor). No hay información sobre compatibilidad con llama.cpp, Ollama o TGI en la documentación disponible; el formato NVFP4 de ModelOpt está orientado al ecosistema vLLM/TensorRT.
- Throughput medido: ~250 tok/s por stream sin decodificación especulativa; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Darkstar Nemotron-3-Nano-Omni 30B-A3B NVFP4 (esta ficha) | 33,0 B (~3 B activos) | W4A16-NVFP4 | imagen + audio + texto | nvidia-open-model-agreement | abliterated, GPQA Diamond 34,1% |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 (upstream) | ~30 B (A3B) | BF16 | imagen + audio + texto | nvidia-open-model-agreement | modelo original con rechazos intactos |
| Darkstar Abliterated BF16 (padre) | ~33 B | BF16 | imagen + audio + texto | nvidia-open-model-agreement | GPQA Diamond 35,4%; requiere mucha más VRAM |
| NVFP4 oficial de NVIDIA del modelo sin editar | ~30 B | NVFP4 | imagen + audio + texto | nvidia-open-model-agreement | GPQA Diamond 115/198 (58,1%) según el autor |

La comparación más relevante es con el NVFP4 oficial de NVIDIA: según los datos del autor, la variante abliterated cuantizada pierde rendimiento medible en GPQA Diamond (34,1% frente a 58,1% del oficial sin editar), aunque parte de esa diferencia puede atribuirse a la propia edición de abliteration y no solo a la cuantización; el padre BF16 abliterated obtiene 35,4%, lo que sugiere que la cuantización en sí no añade coste dentro del ruido de ejecución.

## Limitaciones y advertencias

- Advertencia de seguridad crítica: es un modelo con rechazo deliberadamente eliminado (0/200 rechazos ante prompts dañinos). No es apto para despliegue orientado a usuarios finales sin salvaguardas externas; su uso responsable se limita a investigación, red-teaming y entornos controlados.
- Riesgo de alucinación: no se han publicado evaluaciones de factibilidad o alucinación en la información disponible; al tratarse de un modelo con salvaguardas internas retiradas, el riesgo de generar contenido dañino sin filtros es inherente.
- La variante v1.0.0 (histórica) era un tronco lingüístico sin torres de visión ni audio y con sesgos de router degradados por paso por BF16; solo la v1.1.0 es el modelo multimodal completo. Verificar siempre que se descarga la v1.1.0.
- El rendimiento en GPQA Diamond de la variante abliterated (~34%) es muy inferior al del modelo oficial sin editar (~58%), lo que indica que la edición de abliteration degrada la capacidad de razonamiento de forma apreciable.
- El throughput de 249 tok/s se midió con los pesos v1.0.0 y no se ha repetido en la v1.1.0; las cifras de rendimiento pueden variar.
- Licencia nvidia-open-model-agreement: es una licencia "other" con condiciones propias de NVIDIA; revisar el texto del acuerdo antes de cualquier uso comercial, ya que no es una licencia abierta estándar tipo Apache o MIT.
- Idiomas soportados y longitud de contexto oficial: no disponibles en la información proporcionada; las mediciones cubren hasta 48K de contexto pero no hay especificación formal.
- Los benchmarks publicados provienen del propio autor con protocolos personalizados (denominador completo de 198, tope de 8.192 tokens), no de evaluaciones independientes, por lo que deben interpretarse con cautela.

## Enlaces

- Ficha del modelo: https://huggingface.co/HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-ModelOpt-W4A16-NVFP4
- Modelo base (abliterated BF16): https://huggingface.co/HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-BF16
- Modelo upstream de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Model card fuente con protocolo y caveats: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/model-card/abliterated-nvfp4.md
- Receta de cuantización: https://github.com/HangGlidersRule/model-forge/blob/main/recipes/nemotron-3-nano-omni/darkstar-nemotron-3-nano-omni-30b-a3b-reasoning-abliterated-modelopt-w4a16-nvfp4.yaml
- Issue de reparación v1.1.0: https://github.com/HangGlidersRule/model-forge/issues/35
- Informe de verificación de la reparación: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/repair-verify-Abliterated-wrapper.json
- Resultados GPQA (run 1 y run 2): https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/gpqa-abliterated-nvfp4-repaired-v032-run1.json y https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/gpqa-abliterated-nvfp4-repaired-v032-run2.json
- Resultado GPQA del padre BF16: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/gpqa-abliterated-bf16-repaired-v032.json
- Evaluación de abliteration: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/abliteration-eval-abliterated-nvfp4-repaired-v032.json
- Verificación de identidad multimodal v1.1.0: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/repair-media-identity-v1.1.0.json
