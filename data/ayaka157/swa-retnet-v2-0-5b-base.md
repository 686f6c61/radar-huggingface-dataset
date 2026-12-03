# Ayaka157/SWA-RetNet-v2-0.5B-Base

## Resumen

SWA-RetNet-v2-0.5B-Base es un modelo de lenguaje base de 513 millones de parámetros entrenado desde cero por el desarrollador independiente Ayaka157. Se trata de un modelo híbrido lineal-recurrente que combina capas de retención delta con atención local por ventana deslizante (SWA), una arquitectura alternativa a los transformers clásicos que busca reducir el coste de memoria en inferencia a O(1) manteniendo una ventana de contexto de 4.096 tokens.

El modelo ha sido preentrenado sobre 5.450 millones de tokens únicos bilingües (chino e inglés) con una composición que incluye un 42% de material educativo en inglés, un 24% de educativo en chino, un 20% de chino de alta calidad y un 14% de matemáticas. Su relevancia actual radica en que es un ejemplo reproducible de arquitectura RetNet con modificación de retención delta y atención local, publicado con código fuente, scripts de entrenamiento y un informe técnico, lo que lo convierte en un banco de pruebas útil para investigar alternativas eficientes a la atención cuadrática.

Se distribuye como checkpoint base sin ajuste por instrucciones, con embeddings atados y licencia MIT. El repositorio incluye además un checkpoint de chat (SFT v3) bajo el nombre Tide, y su tamaño reducido permite experimentación en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida lineal-recurrente: 24 capas = 19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA (capas `[4, 9, 14, 19, 23]`, ventana `W=512`) |
| Parametros totales | 513.081.852 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32; se recomienda cargar en bf16 para inferencia) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, fp32) |

Otros parámetros técnicos: `d_model=1280`, 10 cabezas de atención (`head_dim=128`, `kv_heads=2`), SwiGLU con dimensión intermedia 3200, convolución depthwise con `k=4`, vocabulario BPE bilingüe de 32.768 tokens (`tokenizer_32k.json`).

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido en el que la mayoría de las capas (19 de 24) emplean retención delta multi-escala con compuertas, un mecanismo recurrente lineal que sustituye la atención completa. Las 5 capas restantes (índices 4, 9, 14, 19 y 23) utilizan atención GQA local con ventana deslizante de 512 tokens, intercaladas para aportar capacidad de atención local exacta. El modelo incorpora convolución depthwise con kernel 4 y SwiGLU en las capas feed-forward, y usa embeddings atados entre entrada y salida.

El preentrenamiento se realizó sobre 5.452.595.200 tokens únicos con la siguiente composición: 42% educativo en inglés, 24% educativo en chino, 20% chino de alta calidad y 14% matemáticas. El schedule de entrenamiento combinó una fase estable WSD (warmup-stable-decay) de 18.000 pasos con `lr=6e-4` sobre contexto de 2k, seguida de una fase de decaimiento coseno de 2.800 pasos adicionales con `lr` de `6e-4` a `6e-5` sobre contexto de 4k. Los pesos se almacenan en fp32 con SHA256 `8e4dcfe1cce0a91080195dc91f92b329353b8fb780f4c738d6469af263a64d4e`.

La innovación técnica principal es la combinación de retención delta con atención local SWA, que según el autor permite memoria de inferencia O(1) manteniendo ganancia de contexto más allá de la ventana SWA (medida en `Δ_marginal = +0.0480` en inglés y `+0.0332` en chino al comparar 512 vs 4096 tokens en los últimos 256 tokens).

## Capacidades

- Generación de texto y completado de secuencias en chino e inglés (checkpoint base, sin ajuste por instrucciones).
- Modelado de lenguaje bilingüe con vocabulario BPE compartido de 32.768 tokens.
- Razonamiento matemático básico (el 14% del corpus es de matemáticas, con CE de 1.9390 en el conjunto de validación de matemáticas).
- Procesamiento de contexto de hasta 4.096 tokens con memoria de inferencia constante.
- Capacidad de completar texto educativo y de alta calidad en ambos idiomas.
- No dispone de tool calling ni function calling (no documentado en la model card).
- No dispone de capacidades de agente ni razonamiento multi-paso (modelo base).
- No dispone de visión, audio ni modo de pensamiento.
- El checkpoint de chat SFT v3 (Tide) está disponible por separado para uso conversacional.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como referencia reproducible para estudiar retención delta y atención local SWA frente a transformers clásicos, con código y scripts de entrenamiento publicados en GitHub.
- Fine-tuning para dominios concretos: al ser un modelo base de 513M con licencia MIT, se puede ajustar con SFT o LoRA para tareas específicas de clasificación, extracción o generación en chino e inglés con recursos modestos.
- Completado de texto educativo: su entrenamiento con un 66% de corpus educativo (inglés y chino) lo hace adecuado para asistentes de redacción académica o generación de material didáctico.
- Generación de problemas y soluciones matemáticas: el 14% de corpus matemático y su CE de 1.9390 en ese dominio permiten usarlo como base para tutores automatizados de matemáticas tras un ajuste fino.
- Despliegue en entornos con memoria limitada: la inferencia con memoria O(1) y 513M de parámetros permite ejecutarlo en dispositivos con poca VRAM o incluso CPU para prototipos de generación de texto.
- Base para experimentos de destilación o comparación de tokenizadores: su tokenizador BPE bilingüe de 32k y su arquitectura híbrida lo convierten en un banco de pruebas para estudiar eficiencia de vocabulario y mecanismos de atención.
- Generación de texto bilingüe en producción de bajo coste: para aplicaciones que requieran completado de texto en chino o inglés con latencia baja y sin dependencia de GPUs de gama alta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CE medio en held-out 4k | 2.6035 |
| CE en `en_edu` | 2.8440 |
| CE en `zh_edu` | 2.8303 |
| CE en `zh_hq` | 2.8007 |
| CE en `math` | 1.9390 |
| Ganancia de contexto EN (`Δ_marginal`, 512 vs 4096, últimos 256 tokens) | +0.0480 |
| Ganancia de contexto ZH (`Δ_marginal`, 512 vs 4096, últimos 256 tokens) | +0.0332 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 (513M parámetros × 2 bytes), más overhead de activaciones y caché KV; en fp32 rondaría 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también es viable en CPU para prototipos.
- Opciones de despliegue: al requerir código personalizado (`custom-code`, `retnet_v2`), la integración con vLLM, llama.cpp u Ollama no está garantizada; el despliegue más directo es mediante los scripts del repositorio de GitHub del autor con PyTorch y transformers con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la arquitectura promete memoria de inferencia O(1), lo que reduce el coste de contexto largo frente a atención cuadrática.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-Base | 513M | 4.096 | Híbrida RetNet + SWA | MIT | zh, en |
| Qwen2.5-0.5B | ~494M | 32.768 | Transformer denso | Apache 2.0 | multilingüe |
| SmolLM2-360M | ~360M | 8.192 | Transformer denso | Apache 2.0 | inglés (principalmente) |
| TinyLlama-1.1B | ~1.1B | 2.048 | Transformer denso | Apache 2.0 | en, zh |

La comparación con modelos de la misma escala muestra que SWA-RetNet-v2 ofrece una ventana de contexto menor (4k frente a 32k de Qwen2.5-0.5B) y un corpus de entrenamiento mucho más reducido (5.45B tokens frente a los billones de tokens de los modelos comerciales), pero aporta una arquitectura alternativa con memoria de inferencia constante y licencia MIT permisiva. No se dispone de benchmarks comparativos directos publicados.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes sin un SFT previo.
- Entrenado con solo 5.45B tokens a escala 0.5B: el conocimiento del mundo y el razonamiento complejo son limitados, como reconoce el propio autor.
- Ventana de contexto de 4.096 tokens, inferior a la de modelos contemporáneos de tamaño similar.
- Solo soporta chino e inglés; no hay cobertura multilingüe más allá de estos dos idiomas.
- Riesgo de alucinación inherente a un modelo base de pequeño tamaño con corpus limitado.
- Requiere código personalizado (`trust_remote_code`), lo que implica revisar el código antes de ejecutarlo y puede dificultar la integración con herramientas estándar de despliegue.
- Sesgos conocidos: no documentados en la model card; al entrenarse con corpus educativo y de alta calidad en ZH/EN, puede reflejar sesgos de esas fuentes.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Los pesos se almacenan en fp32; es necesario convertirlos a bf16 para aprovechar la eficiencia de memoria recomendada.

## Enlaces

- Hugging Face del modelo base: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Checkpoint de chat SFT v3 (Tide): https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Código fuente y scripts de entrenamiento: https://github.com/Ayaka157/RetNet
- Informe técnico en inglés: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/resolve/main/SWA-RetNet-v2-Tide-Technical-Report-EN-US.pdf
- Informe técnico en chino: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/resolve/main/SWA-RetNet-v2-Tide-Technical-Report-ZH-CN.pdf
