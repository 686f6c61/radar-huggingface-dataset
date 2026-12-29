# liodon-ai/kitsune-qwen3-0.6b-general-FP8

## Resumen
`liodon-ai/kitsune-qwen3-0.6b-general-FP8` es una version cuantizada en FP8 del modelo `denjiharumi2/kitsune-qwen3-0.6b-general`, publicada por Liodon AI. Se trata de un modelo de generacion de texto de la familia Qwen3 con unos 596 millones de pesos, orientado a conversacion y despliegue ligero. La cuantizacion emplea el esquema `FP8_DYNAMIC` de `llm-compressor`, que reduce el repo de 1.2 GB a 0.8 GB sin necesidad de dataset de calibracion. Su relevancia practica reside en que permite servir el modelo con vLLM, TGI o SGLang en GPUs NVIDIA con compute capability ≥ 8.9 (Ada/Hopper/Blackwell), manteniendo un formato compatible con `compressed-tensors` y con endpoints de text-generation-inference. Esta pensado para desarrolladores que necesitan un modelo conversacional pequeno y de baja huella de memoria para tareas de produccion con requisitos acotados de contexto y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `qwen3`; transformer, no se detalla en la informacion proporcionada) |
| Parametros totales | 596.049.920 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`: pesos en FP8 E4M3 per-channel, activaciones FP8 per-token; `lm_head` sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compatible con `compressed-tensors`) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3, tal y como indican los tags (`qwen3`) y el nombre del checkpoint, pero la informacion disponible no documenta la arquitectura interna (numero de capas, attention heads, tipo de atencion ni contexto maximo), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Lo que si esta documentado es el proceso de cuantizacion: Liodon AI aplico `llm-compressor` con el esquema `FP8_DYNAMIC`, un metodo sin calibracion en el que los pesos se castean a FP8 E4M3 por canal a priori y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. Al no requerir dataset de calibracion, los pesos cuantizados son un casteo directo del original, lo que elimina el sesgo introducido por conjuntos de calibracion. La capa `lm_head` se mantiene sin cuantizar por su bajo peso en el total y su impacto desproporcionado en la calidad.

## Capacidades
- Generacion de texto en pipeline `text-generation` (etiqueta `conversational`).
- Conversacion multi-turno: el tag `conversational` indica uso en dialogos.
- Compatibilidad con inferencia acelerada en FP8 via vLLM, TGI y SGLang.
- Exportacion y carga con `compressed-tensors` en el ecosistema `transformers`.
- Soporte de endpoints compatibles (`endpoints_compatible`, `text-generation-inference`).
- No hay informacion sobre tool calling, function calling, modos de razonamiento, vision, audio ni capacidades multilingues concretas en la documentacion proporcionada.

## Casos de uso
- **Asistentes conversacionales ligeros en GPU de gama media**: el modelo ocupa ~0.8 GB en FP8, por lo que se puede servir en una RTX 4090, L4 o L40S con vLLM y atender multiples sesiones concurrentes en un unico dispositivo.
- **Prototipado rapido de chatbots**: su tamano reducido permite arrancar un servidor con `vllm serve liodon-ai/kitsune-qwen3-0.6b-general-FP8` en segundos y validar flujos conversacionales antes de escalar a modelos mayores.
- **Despliegues en edge con GPUs Ada/Hopper**: en dispositivos con compute capability ≥ 8.9 (por ejemplo, Jetson con arquitectura Blackwell) el modelo se ejecuta nativamente en FP8 sin dequantizacion, lo que reduce la latencia frente a BF16.
- **Generacion de texto en pipelines de TGI**: al ser compatible con `text-generation-inference`, encaja en infraestructuras ya basadas en TGI sin cambios en el cliente.
- **Servicios de resumen o reescritura de textos cortos**: para tareas de baja complejidad donde el contexto necesario es acotado, el modelo ofrece un coste de memoria bajo y una calidad razonable para su escala.
- **Aplicaciones de bajo presupuesto con SGLang**: se puede lanzar con `python -m sglang.launch_server --model-path liodon-ai/kitsune-qwen3-0.6b-general-FP8`, aprovechando el batching de SGLang para cargas moderadas.
- **Entornos de investigacion con requisitos de reproducibilidad**: al no usar dataset de calibracion, la cuantizacion es determinista y directa, lo que simplifica la comparacion frente al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia**: ~0.8 GB en pesos FP8; con overhead de activaciones y cache KV se situa tipicamente en el orden de 1-2 GB para contextos cortos (estimacion, no proporcionada por el autor).
- **GPU recomendadas**: NVIDIA con compute capability ≥ 8.9 — RTX 40-series, L4, L40S, H100, H200, B100, B200 y GB10, segun la model card.
- **Consumer GPU**: si, cabe en cualquier GPU consumer con al menos ~2-3 GB de VRAM; para ejecucion FP8 nativa se requiere RTX 40-series o superior. En GPUs anteriores vLLM/TGI dequantizan a un formato soportado, perdiendo la ventaja de velocidad y memoria.
- **Opciones de despliegue**: vLLM (`vllm serve`), Text Generation Inference (`ghcr.io/huggingface/text-generation-inference`), SGLang (`sglang.launch_server`) y `transformers` con `compressed-tensors`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `liodon-ai/kitsune-qwen3-0.6b-general-FP8` | 596 M | no disponible | sin benchmarks publicados | other | Hugging Face (0 descargas, 0 likes) |
| `denjiharumi2/kitsune-qwen3-0.6b-general` (modelo base) | ~596 M | no disponible | sin benchmarks publicados | other | Hugging Face (~1.2 GB) |
| Alternativas de ~0.5-0.6 B de la familia Qwen3 (p. ej. checkpoints Qwen3 pequenos) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base: la version FP8 reduce el repositorio de 1.2 GB a 0.8 GB (~33 % menos) y habilita inferencia FP8 en hardware Ada/Hopper/Blackwell. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias
- La licencia es `other` y no se detallan sus terminos en la informacion disponible; es imprescindible consultar el fichero de licencia antes de uso comercial.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni calidad multilingue; no se recomienda asumir cobertura fuera de los idiomas del modelo base.
- La ventana de contexto no esta documentada, lo que impide planificar cargas con conversaciones largas sin validacion previa.
- Riesgo de alucinacion inherente a modelos de ~0.6 B; no hay benchmarks publicados que avalen calidad en tareas de razonamiento, codigo o matematicas.
- La aceleracion FP8 nativa requiere compute capability ≥ 8.9; en GPUs anteriores la dequantizacion degrada el rendimiento y anula la ventaja de la cuantizacion.
- El modelo no tiene descargas ni likes en el Hub en el momento de la consulta, lo que limita la validacion comunitaria.
- La cuantizacion se aplico sin dataset de calibracion; aunque evita sesgos de calibracion, no garantiza ausencia de perdida de precision frente al modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-general-FP8
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-general
- Perfil del autor de la cuantizacion: https://huggingface.co/liodon-ai
- `llm-compressor`: https://github.com/vllm-project/llm-compressor
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
