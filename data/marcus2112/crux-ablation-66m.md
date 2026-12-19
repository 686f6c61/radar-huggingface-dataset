# Marcus2112/crux-ablation-66m

## Resumen

CRUX (ablation) es un modelo de lenguaje de difusión discreta con arquitectura recursiva anidada, desarrollado por el usuario Marcus2112 y publicado en Hugging Face. Con 66,3 millones de parámetros y una longitud de contexto de 512 tokens, se trata de una variante de ablación de un proyecto de investigación más amplio (CRUX), entrenada sobre el dataset `codelion/sutra-1B` y utilizando el tokenizador de Qwen3-8B.

El modelo aborda la generación de texto mediante difusión discreta en lugar de la generación autorregresiva tradicional: parte de tokens enmascarados y los desenmascara iterativamente a lo largo de 32 pasos de difusión. Esta aproximación es relevante en el contexto actual de investigación en modelos de lenguaje no autorregresivos, donde se exploran alternativas a la decodificación secuencial para mejorar el paralelismo y el control sobre la generación.

Se trata de un modelo de investigación con un número muy reducido de descargas (2) y sin licencia especificada, orientado a experimentación académica más que a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion discreta recursiva anidada (nested recursive discrete-diffusion), variante `ablation` |
| Parametros totales | 66,3M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt), checkpoint `crux_ablation.pt` |
| Tokenizador | Qwen3-8B |
| Pasos de difusion | 32 |
| Token de mascara | Si (mask token habilitado) |
| Paso de entrenamiento | 96032 |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

CRUX emplea una arquitectura de difusion discreta con estructura recursiva anidada. En lugar de generar tokens de forma autorregresiva, el modelo parte de una secuencia con tokens enmascarados y los desenmascara progresivamente a lo largo de 32 pasos de difusion. La variante `ablation` hace referencia a un experimento de ablacion dentro del proyecto CRUX, cuyo codigo fuente esta disponible en el repositorio de GitHub del autor (MK2112/crux).

El modelo fue entrenado sobre el dataset `codelion/sutra-1B` hasta el paso de entrenamiento 96032. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El tokenizador utilizado es el de Qwen3-8B, lo que sugiere compatibilidad con el vocabulario de la familia Qwen3.

## Capacidades

- Generacion de texto en ingles mediante difusion discreta con 32 pasos de desenmascaramiento.
- Generacion no autorregresiva: permite en principio paralelismo en la decodificacion, aunque con la penalizacion de multiples pasos de difusion.
- Longitud de contexto limitada a 512 tokens.
- Soporte exclusivo de ingles.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: el modelo sirve como punto de partida para experimentar con generacion no autorregresiva y comparar la calidad frente a modelos autorregresivos de tamano similar (66M parametros).
- Experimentos de ablacion reproducibles: al ser una variante de ablacion con checkpoint y codigo publicos, permite reproducir y extender los resultados del proyecto CRUX.
- Prototipado de tecnicas de desenmascaramiento: los 32 pasos de difusion y el token de mascara configurable permiten estudiar estrategias de ordenacion y desenmascaramiento en un modelo pequeno y manejable.
- Educacion y divulgacion: un modelo de 66M parametros que cabe en cualquier GPU consumer permite ilustrar el funcionamiento de la difusion discreta en texto con coste computacional minimo.
- Generacion de texto de dominio muy acotado en ingles: con contexto de 512 tokens y entrenamiento sobre un dataset especifico, puede emplearse en tareas de continuacion de texto breve dentro de ese dominio.
- Base para fine-tuning experimental: el checkpoint en formato PyTorch y el tokenizador de Qwen3-8B facilitan adaptaciones posteriores en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (66,3M parametros en fp32 ocupan aproximadamente 265 MB; el repositorio pesa 0,8 GB incluyendo otros artefactos).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El autor proporciona un script `generate.py` en el repositorio de GitHub para generar texto a partir de un checkpoint.
- Latencia y throughput estimados: no disponible. La generacion requiere 32 pasos de difusion, lo que implica un coste mayor por token que la decodificacion autorregresiva de un modelo de tamano equivalente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRUX (ablation) 66M | 66,3M | 512 | Difusion discreta | no disponible | Hugging Face + GitHub |
| GPT-2 small | 124M | 1024 | Autorregresivo | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1024 | Autorregresivo | MIT | Hugging Face |
| SmolLM-135M | 135M | 2048 | Autorregresivo | Apache 2.0 | Hugging Face |

La comparativa con modelos autorregresivos de tamano similar es solo estructural: no hay datos que permitan comparar calidad de generacion.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido. Antes de cualquier uso en produccion habria que contactar con el autor.
- Modelo de investigacion con 2 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de uso en produccion.
- Contexto muy limitado (512 tokens), insuficiente para la mayoria de aplicaciones reales.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion: al ser un modelo de 66M parametros entrenado sobre un dataset especifico, la coherencia y factualidad seran limitadas.
- Sesgos: no hay informacion sobre sesgos conocidos; el dataset `codelion/sutra-1B` no ha sido auditado en la informacion disponible.
- Coste de inferencia: los 32 pasos de difusion implican mayor latencia por token que un modelo autorregresivo equivalente.
- Sin soporte documentado de cuantizacion ni de frameworks de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).
- El checkpoint se distribuye en formato `.pt` (PyTorch), no en safetensors ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Marcus2112/crux-ablation-66m
- GitHub del proyecto CRUX: https://github.com/MK2112/crux
- Dataset de entrenamiento: https://huggingface.co/datasets/codelion/sutra-1B
