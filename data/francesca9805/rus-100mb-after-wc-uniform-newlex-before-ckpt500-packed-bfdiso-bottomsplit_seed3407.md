# francesca9805/rus-100mb-after-wc-uniform-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed3407

## Resumen

El modelo `rus-100mb-after-wc-uniform-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed3407` es un ajuste fino (SFT) de un modelo base de la misma autora, publicado por el usuario francesca9805 en Hugging Face. Se trata de un modelo de generación de texto de arquitectura GPT-2 con 124.770.816 parámetros (aproximadamente 125 millones), entrenado mediante la librería TRL sobre el checkpoint base `ppt-wc-uniform-newlex-rus-before-100mb-packed-bfdiso_seed3407`. El nombre del repositorio sugiere un experimento de tokenización y preentrenamiento sobre un corpus ruso de 100 MB, con variantes de tokenizador ("newlex", "uniform") y estrategias de empaquetado ("packed") y división ("bottomsplit").

Por su tamaño y su naturaleza experimental, no es un modelo orientado a producción ni a competición con modelos frontera, sino una pieza de investigación dentro de una línea de trabajo sobre tokenizadores y preentrenamiento a pequeña escala. La relevancia actual es limitada fuera de ese contexto: sirve como referencia reproducible para estudiar el efecto de decisiones de tokenización y empaquetado en modelos de ~125 M de parámetros, y como ejemplo de pipeline SFT con TRL.

La model card es mínima: no documenta composición del dataset, hiperparámetros, licencia efectiva ni idiomas soportados más allá de lo que sugiere el nombre ("rus"). Cualquier evaluación de sus capacidades reales requiere probarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), según tag `gpt2` |
| Parametros totales | 124.770.816 (~125 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizable a GGUF/8-bit/4-bit por herramientas externas) |
| Idiomas soportados | no disponible (el nombre sugiere ruso; no confirmado en la model card) |
| Licencia | no disponible (la model card indica `licence: license`, sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2 con ~125 M de parámetros, el tamaño clásico de GPT-2 small. No se documenta en la model card ninguna innovación arquitectónica: no hay MoE, ni atención lineal, ni decodificación especulativa. El tag `gpt2` y el tamaño de los pesos son coherentes con una configuración estándar de 12 capas, 12 cabezas y dimensión oculta 768, aunque estos detalles no se confirman explícitamente en la información disponible.

El entrenamiento es un ajuste fino supervisado (SFT) realizado con TRL 0.23.0 sobre el modelo base `ppt-wc-uniform-newlex-rus-before-100mb-packed-bfdiso_seed3407`. Las versiones de framework reportadas son Transformers 4.56.2, PyTorch 2.11.0, Datasets 4.8.4 y Tokenizers 0.22.1. Existe un run de Weights & Biases asociado (`new_tokenizers/runs/omw7rg42`). No se especifican número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros de SFT.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Formato de chat: la model card muestra un ejemplo con mensajes `{"role": "user", "content": ...}`, lo que indica que el tokenizador o la plantilla esperan un formato conversacional, aunque no se detalla la plantilla exacta.
- Capacidad multilingüe: no confirmada; el nombre sugiere ruso, pero no hay declaración explícita.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible; por tamaño, improbable que sea fiable.
- Modo thinking, visión o audio: no disponible; no soportado.
- Razonamiento matemático o generación de código: no documentado; por escala, muy limitado.

## Casos de uso

- Investigación sobre tokenizadores: comparar el efecto de variantes de tokenización ("newlex", "uniform") frente al modelo base en tareas de perplejidad y generación, dado que el nombre del checkpoint codifica esas decisiones experimentales.
- Reproducibilidad de pipelines SFT con TRL: usar el checkpoint como referencia para validar configuraciones de entrenamiento con TRL 0.23.0 y Transformers 4.56.2 en modelos pequeños.
- Generación de texto de dominio ruso a pequeña escala: si se confirma el idioma, emplearlo para completar frases o párrafos cortos en ruso en entornos de prueba, no en producción.
- Baseline para ablaciones: servir como punto de comparación en experimentos de empaquetado ("packed") y división de datos ("bottomsplit") sobre corpus de 100 MB.
- Docencia y prototipado: ejecutable en CPU o GPU de consumo para demostrar pipelines de generación con `transformers.pipeline` sin coste de infraestructura.
- Pruebas de integración con text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en Hugging Face Inference Endpoints para validar flujos de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp32: ~500 MB; en fp16/bf16: ~250 MB; en 8-bit: ~125 MB; en 4-bit: ~65 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline), `text-generation-inference` (tag presente), vLLM (compatible con GPT-2), llama.cpp/Ollama previa conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles; por tamaño, se espera muy baja latencia en GPU moderna y throughput alto en batch, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo | ~125 M | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Hugging Face |

La comparación se limita a arquitectura y tamaño; no hay datos de rendimiento publicados para este checkpoint que permitan contrastarlo con las alternativas.

## Limitaciones y advertencias

- Model card mínima: sin información sobre dataset, hiperparámetros, evaluación ni licencia efectiva.
- Licencia no especificada: no se puede garantizar uso comercial; contactar con la autora antes de cualquier despliegue productivo.
- Idiomas no declarados: el nombre sugiere ruso, pero no hay confirmación oficial.
- Riesgo alto de alucinación y de generación incoherente por el tamaño reducido (~125 M) y la falta de evaluación.
- Sin datos de sesgos; al ser un modelo pequeño entrenado sobre corpus de 100 MB, es probable que reproduzca sesgos del corpus de forma acentuada.
- Contexto no documentado: no se conoce la ventana máxima; asumir la de GPT-2 (1024) es una suposición, no un dato.
- No apto para tool calling, agentes ni razonamiento multi-paso fiable.
- Modelo experimental de investigación: no usar en producción sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/francesca9805/rus-100mb-after-wc-uniform-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed3407
- Modelo base: https://huggingface.co/francesca9805/ppt-wc-uniform-newlex-rus-before-100mb-packed-bfdiso_seed3407
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/omw7rg42
- Repositorio TRL: https://github.com/huggingface/trl
