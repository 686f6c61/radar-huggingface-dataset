# Atlas3D/JEV-27B-VL-GGUF

## Resumen

JEV-27B-VL-GGUF es la version cuantizada en formato GGUF de JEV-27B-VL, un modelo de vision-lenguaje de 27B parametros desarrollado por autotrust (bajo el alias AutoTrust-Decider-Pro-Vision-27B) y publicado en GGUF por Atlas3D. Su proposito no es la generacion libre de texto, sino actuar como "modelo de decision" (System 1): recibe un estado y una pregunta con opciones y devuelve probabilidades normalizadas, respuestas si/no, puntuaciones de 0 a 5 o elecciones entre alternativas, a traves de un endpoint especifico `/v1/systemone`.

El lote incluye cinco ficheros GGUF (BF16, Q8_0 y Q4_K_M del modelo principal, mas dos proyectores de vision en BF16 y Q8_0) y un parche fuera de arbol para `llama.cpp` contra el commit `bed0a85`. La relevancia practica reside en que permite servir las decisiones calibradas de JEV en GPUs que no soportan FP8/FP4, con una paridad del 99,0% respecto a BF16 usando Q8_0 (306/309 decisiones identicas). El modelo base deriva de Qwen/Qwen3.8-27B y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8, metadatos GGUF `qwen35`) con cabeza de decision JEV y proyector de vision `mmproj` |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados en GGUF; solo medido hasta 4.096 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (modelo); BF16 y Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (parche `llama.cpp` derivado de MIT) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.8-27B (denominada `qwen35` en los metadatos GGUF) con una modificacion clave: una cabeza de decision JEV que expone lecturas especializadas en lugar de texto libre. Los GGUF almacenan metadatos `decision.type=jev`, incluyendo el sesgo de la cabeza de decision y temperaturas calibradas, de modo que la inferencia reproduce el comportamiento del modelo original sin reentrenamiento.

La conversion parte de `autotrust/JEV-27B-VL` (redirigido a `autotrust/AutoTrust-Decider-Pro-Vision-27B`), aunque el commit exacto de origen no esta fijado en el repositorio. La paridad se evaluo contra el servidor BF16 de vLLM (`serve_decide.py`) sobre 309 peticiones de tipo `choice` solo texto. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades

- Decisiones binarias (`noul`/yes-no), puntuaciones calibradas de 0 a 5 (`score`) y elecciones entre opciones (`choice`) con probabilidades normalizadas.
- Entrada multimodal imagen-texto mediante proyectores `mmproj` (BF16 y Q8_0), aunque la paridad de la rama de vision no esta medida.
- Servicio HTTP mediante `llama-server` con el endpoint `/v1/systemone` que devuelve probabilidades normalizadas.
- Soporte de plantillas Jinja (`--jinja`) y modo conversacional segun las etiquetas del repositorio.
- Generacion de texto libre: el modelo base la soporta, pero la paridad en GGUF no esta medida.
- Tool calling y razonamiento multi-paso: no medidos en esta distribucion.

## Casos de uso

- Enrutado y clasificacion de decisiones en pipelines de agentes: el endpoint `/v1/systemone` devuelve probabilidades normalizadas para opciones discretas, lo que permite usar el modelo como arbitro de decisiones (que herramienta invocar, que rama seguir) sin parsear texto generado.
- Moderacion y filtrado binario: las preguntas de tipo `noul` con temperatura calibrada sirven para clasificar contenido como aceptable o no aceptable con una puntuacion de confianza utilizable como umbral.
- Evaluacion de calidad con escala ordinal: el tipo `score` (0-5) permite puntuar respuestas, imagenes o candidatos en pipelines de ranking, con la ventaja de que la calibracion viene incluida en los metadatos del GGUF.
- Despliegue en GPUs sin tensor cores FP8/FP4: al estar en GGUF y ejecutarse con `llama.cpp`, puede correr en tarjetas de 24 GB con Q4_K_M (22,7 GB de VRAM) o en GPUs mas antiguas compilando con CUDA 12.x para `sm_70`, donde vLLM con FP8/FP4 no es viable.
- Servicio local de bajo coste en una unica GPU: Q8_0 ocupa 33,6 GB de VRAM y ofrece ~80 ms por decision secuencial a 4k de contexto, adecuado para servicios internos de baja concurrencia que no justifican un cluster.
- Analisis de imagenes con decision estructurada: combinando el modelo con `mmproj-BF16.gguf` se puede plantear la clasificacion de capturas o documentos en categorias cerradas, siempre que se valide la paridad de la rama de vision (no medida por el autor).
- Auditoria de decisiones reproducibles: al fijar el commit `bed0a85` y el parche, el entorno es reproducible y permite auditar por que el modelo elige una opcion concreta en funcion de las probabilidades devueltas.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Paridad BF16 (top-choice) | 99,4% (307/309) | 309 peticiones `choice` solo texto |
| Paridad Q8_0 (top-choice) | 99,0% (306/309) | Recomendado; max prob change no indicado |
| Paridad Q4_K_M (top-choice) | 92,9% (287/309) | Max prob change 0,102; ~1 de cada 14 decisiones difiere |
| Latencia Q8_0 | ~80 ms/decision secuencial | RTX PRO 6000 Blackwell, 4k contexto, prompt caching desactivado |
| VRAM BF16 | 56,6 GB | 53,81 GB en disco |
| VRAM Q8_0 | 33,6 GB | 28,60 GB en disco; excede una V100 de 32 GB |
| VRAM Q4_K_M | 22,7 GB | 16,55 GB en disco; cabe en tarjetas de 24 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay mediciones de latencia para BF16/Q4_K_M, de throughput concurrente, de contextos superiores a 4096 tokens, ni de paridad en imagen, `noul`, `score` o generacion libre.

## Requisitos de hardware

- VRAM estimada: 56,6 GB (BF16), 33,6 GB (Q8_0) y 22,7 GB (Q4_K_M), medidos a 4k de contexto con todas las capas en GPU (`--n-gpu-layers 999`).
- GPU recomendadas: RTX PRO 6000 Blackwell (unica plataforma medida). Para Q8_0 se necesita una GPU de mas de 34 GB; para Q4_K_M basta una de 24 GB.
- GPU de consumo: Q4_K_M cabe en tarjetas de 24 GB (RTX 3090, RTX 4090). Q8_0 no cabe en ninguna GPU de consumo actual de 24 GB.
- V100 (`sm_70`): no hay mediciones fisicas; el autor advierte que Q8_0 (33,6 GB) no cabe en una V100 de 32 GB y que la compilacion requiere CUDA 12.x (CUDA 13 elimino `sm_70`).
- Despliegue: `llama-server` de `llama.cpp` parcheado (commit `bed0a85` + `llama.cpp-jev.patch`), compilado con `-DGGML_CUDA=ON`. No funciona en `llama.cpp` upstream sin el parche. No se mencionan vLLM, Ollama ni TGI para esta distribucion GGUF.
- Latencia y throughput: ~80 ms por decision secuencial en Q8_0 a 4k de contexto; el throughput por lotes y la concurrencia no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEV-27B-VL-GGUF (Q8_0) | ~26,9B | 262.144 declarados (4k medidos) | Decision estructurada + vision, GGUF | Apache-2.0 | Hugging Face, requiere parche |
| autotrust/JEV-27B-VL (BF16) | ~26,9B | no disponible | Decision estructurada + vision, vLLM | Apache-2.0 | Hugging Face (redirigido a AutoTrust-Decider-Pro-Vision-27B) |
| Qwen/Qwen3.8-27B | 27B | no disponible | LLM generativo base | no disponible en la informacion | Hugging Face |

No hay datos publicados para comparar el rendimiento de JEV-27B-VL-GGUF con modelos de decision alternativos; la unica comparacion disponible es interna (paridad frente a BF16 en vLLM).

## Limitaciones y advertencias

- No funciona con `llama.cpp` upstream sin aplicar `llama.cpp-jev.patch` contra el commit `bed0a85`; la aplicacion limpia en commits posteriores o en backends no CUDA no esta verificada.
- No existen mediciones fisicas en V100 (`sm_70`); todas las cifras de VRAM y latencia proceden de una RTX PRO 6000 Blackwell.
- Q4_K_M pierde precision: un 7,1% de las decisiones (287/309) difiere de BF16, con un cambio maximo de probabilidad de 0,102. No es adecuado si se exige paridad estricta.
- La paridad de la rama de vision (`mmproj`), del tipo `noul`, del tipo `score`, de contextos superiores a 4096 tokens, del throughput por lotes y de la generacion libre no esta medida.
- El commit exacto del modelo de origen convertido no esta fijado en el repositorio, lo que dificulta la reproducibilidad completa.
- El trace de evaluacion (`decisions-bf16.json`) y las salidas por peticion no se almacenan en el repositorio; la paridad del 99,0% no es verificable de forma independiente con los datos publicados.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al tratarse de un modelo de decision con probabilidades calibradas, el riesgo se traslada a la calibracion de los umbrales elegidos.
- Idiomas soportados no disponibles; no se puede asumir un rendimiento multilingue equivalente al del modelo base Qwen.
- La licencia Apache-2.0 permite uso comercial, pero el parche de `llama.cpp` es de origen MIT y su aplicacion sobre el codigo upstream debe revisarse por compatibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Atlas3D/JEV-27B-VL-GGUF
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Modelo base redirigido: https://huggingface.co/autotrust/AutoTrust-Decider-Pro-Vision-27B
- Modelo Qwen de origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Parche incluido en el repositorio: `llama.cpp-jev.patch` (contra commit `bed0a85`)
