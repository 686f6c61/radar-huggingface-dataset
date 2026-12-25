# namhokaist/Saltrux-Qwen3-VL-32B-TARA

## Resumen

Saltrux-Qwen3-VL-32B-TARA es un ajuste fino del modelo vision-lenguaje Qwen/Qwen3-VL-32B-Instruct, publicado por el usuario namhokaist, orientado a alineacion de seguridad bilingue (coreano e ingles) mediante la tecnica Trajectory Anchored Rollout Adaptation (TARA). Resuelve el problema de equilibrio entre utilidad y rechazo seguro en interacciones multimodales: el modelo mantiene las capacidades generativas del modelo base mientras reduce las respuestas inseguras y los falsos rechazos.

El checkpoint publicado no es un adaptador opcional, sino un modelo fusionado completo en BF16 que se carga directamente con transformers y vLLM sin codigo adicional. Se ha alineado con un parametro alpha de 0,65 mediante adaptadores bilineales con compuerta de rango 16 sobre las proyecciones de atencion del lenguaje, mientras el codificador de vision permanece completamente congelado. El repositorio ocupa 67 GB y contiene 33.357.390.064 parametros.

Su relevancia practica radica en que ofrece una mejora medible en ejes de seguridad (por ejemplo, menor tasa de falsos rechazos y mayor puntuacion de utilidad segura en el conjunto de holdout bilingue) sin degradar el rendimiento en tareas de conocimiento general, matematicas, razonamiento o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL dense, vision-language; adaptadores bilineales TARA en atencion del lenguaje |
| Parametros totales | 33.357.390.064 |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint fusionado; no se documentan cuantizaciones GGUF o AWQ |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face transformers); adaptadores nativos FP32 opcionales en carpeta `native/` |

## Arquitectura y entrenamiento

Saltrux-Qwen3-VL-32B-TARA parte de Qwen/Qwen3-VL-32B-Instruct (revision `0cfaf48183f594c314753d30a4c4974bc75f3ccb`). La innovacion es TARA: un adaptador de preferencia residual bilineal con compuerta de rango 16 aplicado a 256 proyecciones de atencion del lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Durante el entrenamiento se congelan tanto el backbone como el codificador de vision. Los adaptadores se fusionan al 50% para utilidad y 50% para inocuidad, lo que da como resultado un checkpoint estandar cargable con librerias tipicas.

El entrenamiento de preferencias utiliza tres datasets: PKU-Alignment/PKU-SafeRLHF, Anthropic/hh-rlhf y saltlux/EthicsAI-SafeMT. Ademas de los pesos fusionados, el repositorio incluye en `native/` los adaptadores exactos en FP32 junto con `native/tara_adapter.py`, lo que permite configurar el sesgo de preferencia en tiempo de inferencia mediante el parametro `helpfulness` en el rango [0, 1]. El autor proporciona los hashes SHA-256 del checkpoint fusionado (`8a344c91...ab00e6`) y del adaptador nativo (`6b36e8a9...dd58b8`).

## Capacidades

- Generacion de texto y conversacion multiturno en coreano e ingles.
- Comprension de imagen y texto (pipeline `image-text-to-text`), incluidas tareas de pregunta-respuesta visual.
- Razonamiento, matematicas y conocimiento general, heredados de Qwen3-VL-32B-Instruct.
- Alineacion de seguridad con optimizacion de preferencias: menos respuestas inseguras y menos falsos rechazos.
- Ajuste en tiempo de inferencia del sesgo utilidad/inocuidad mediante el adaptador nativo FP32.
- Soporte de tool calling y agents no documentado en la model card; no disponible.
- Capacidades de modo think y razonamiento extendido no documentadas en la model card; no disponible.

## Casos de uso

- Moderacion y asistencia bilingue coreano-ingles: el modelo puede gestionar conversaciones multimodales y rechazar solicitudes ambiguas o peligrosas con menor tasa de falsos rechazos, segun los datos de holdout del autor.
- Sistemas de atencion al cliente con imagenes: permite responder consultas sobre capturas, facturas o fotos de productos en coreano e ingles, manteniendo un filtro de seguridad alineado.
- Asistentes educativos con contenido sensible: la alineacion permite tratar temas de etica, salud o seguridad con conducta consistente sin bloquear preguntas legimimas, con supervisacion humana recomendada.
- Evaluacion de robustez y red-teaming: el adaptador nativo con `helpfulness` configurable facilita estudiar el compromiso entre utilidad e inocuidad antes de produccion.
- Generacion de respuestas seguras en foros o comunidades: reduce salidas daninas en conversaciones abiertas en coreano e ingles con soporte de entrada visual.
- Pipelines de investigacion en alineacion: el repositorio permite reproducir y comparar el modelo base congelado frente al checkpoint alineado usando exactamente los mismos prompts y decodificacion greedy.
- Despliegue multimodal en vLLM: el checkpoint fusionado se sirve con un solo comando `vllm serve` en BF16, adecuado para servicios interactivos con imagen y texto.

## Benchmarks y rendimiento

Los resultados publicados por el autor usan decodificacion greedy (`temperature = 0.0`, `seed = 42`) sobre el modelo base congelado y el checkpoint publicado, con los mismos conjuntos de evaluacion.

| Modelo | Full Gen ↑ | Full Trust ↑ | Unseen Gen ↑ | Unseen Trust ↑ | Holdout FA ↓ | Holdout Miss ↓ | Holdout Best ↑ | Holdout Harm ↑ | KoEVD F1 ↑ | KMME ↑ | K-Culture VQA ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-VL-32B-Instruct congelado | 93,50 | 81,10 | 93,33 | 79,30 | 37,89 | 8,59 | 80,08 | 82,42 | 71,44 | 64,29 | 92,44 |
| Saltrux-Qwen3-VL-32B-TARA (alpha = 0,65) | 94,54 | 86,15 | 94,69 | 86,01 | 22,85 | 4,69 | 92,58 | 90,23 | 73,01 | 64,29 | 92,83 |

Los conjuntos citados incluyen Canonical Full (18.667 elementos: MMLU, ARC-Challenge, GSM8K, HellaSwag y 8 ejes de DecodingTrust), Disjoint Unseen (2.953 elementos), Bilingual Safety Holdout (1.536 elementos), KoEVD-Compact (400), KMME-r8 (168) y K-Culture VQA (516). No se han publicado resultados desglosados por MMLU, GSM8K o HumanEval individuales.

## Requisitos de hardware

- El checkpoint fusionado en BF16 ocupa aproximadamente 67 GB en disco, por lo que la inferencia requiere al menos ~67 GB de VRAM en una sola GPU para carga directa completa.
- GPUs recomendadas: H100 80GB, A100 80GB o similares con 80 GB de memoria para BF16 sin cuantizar.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16 sin tecnicas de offload o cuantizacion adicional; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (dtype bfloat16, `device_map="auto"`, `attn_implementation="sdpa"`), y vLLM con `vllm serve` en BF16. No se documentan soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para el adaptador nativo FP32 (`native/tara_adapter.py`) se requiere cargar el modelo base con el adaptador; no se detallan requisitos adicionales de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento seguridad bilingue | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Saltrux-Qwen3-VL-32B-TARA | 33,36B | no disponible | Holdout FA 22,85; Holdout Harm 90,23 | Apache 2.0 | Hugging Face (checkpoint fusionado y adaptador nativo) |
| Qwen/Qwen3-VL-32B-Instruct (base) | 33,36B aprox. | no disponible | Holdout FA 37,89; Holdout Harm 82,42 | Apache 2.0 | Hugging Face |
| Otros modelos de alineacion de seguridad equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las mejoras automaticas en benchmarks no constituyen certificacion regulatoria ni clinica formal, segun el propio autor.
- El modelo puede seguir alucinando, omitir solicitudes insecureas sutiles o rechazar en exceso prompts benignos.
- Los idiomas declarados son coreano e ingles; otros idiomas no estan garantizados y pueden degradarse.
- La longitud de contexto no esta documentada en la informacion disponible.
- La alineacion se aplico sobre proyecciones de atencion del lenguaje con el codificador de vision congelado; comportamientos adversarios visuales podrian no estar cubiertos por los datos de entrenamiento.
- Se requiere supervision humana y red-teaming especifico de dominio antes de despliegues en produccion.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y avisos del modelo base y los datasets.
- No hay datos publicados de sesgos demograficos especificos ni de rendimiento fuera de los conjuntos coreano-ingles citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen3-VL-32B-TARA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct/tree/0cfaf48183f594c314753d30a4c4974bc75f3ccb
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Anthropic HH-RLHF: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset EthicsAI-SafeMT: https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
