# auukjkjk/SmolLM2-360M-MBPP-GRPO

## Resumen

SmolLM2-360M-MBPP-GRPO es un ajuste fino del modelo base SmolLM2-360M de Hugging Face, publicado por el usuario auukjkjk en el Hub. El nombre del repositorio indica que se ha aplicado entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos MBPP (Mostly Basic Python Problems), una coleccion de problemas de programacion en Python utilizada habitualmente para evaluar capacidades de generacion de codigo. Se trata, por tanto, de un modelo pequeno orientado a generacion de codigo Python tras un proceso de alineamiento mediante aprendizaje por refuerzo.

El modelo cuenta con 361.821.120 parametros (aproximadamente 362 millones) en formato safetensors, con arquitectura Llama y pipeline de text-generation. El repositorio ocupa 1,4 GB, lo que sugiere pesos en precision completa o mixta (fp32/bf16) para ese numero de parametros. La model card es la plantilla autogenerada por Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni idiomas.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el patron tipico de un experimento de ajuste fino con RL sobre un modelo pequeno para una tarea concreta. Al no haber documentacion del autor ni resultados publicados, cualquier evaluacion debe hacerse con cautela y verificacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de SmolLM2-360M) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-360M soporta 8.192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-360M, un transformer decoder-only de tipo Llama con 362 millones de parametros. Sobre esa base, el autor ha aplicado un ajuste fino con GRPO, un algoritmo de optimizacion de politica proximal relativa a grupos que se usa habitualmente para entrenamiento con recompensas verificables (por ejemplo, tests unitarios en tareas de codigo). El nombre del repositorio sugiere que la senal de recompensa proviene de MBPP, un benchmark de problemas de programacion en Python con soluciones verificables mediante ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros, duracion del entrenamiento ni si se aplicaron etapas previas de SFT. La model card es la plantilla por defecto y no contiene ningun dato tecnico adicional. Tampoco se documenta ninguna innovacion arquitectonica propia: el modelo hereda la estructura del base y solo cambia los pesos finales.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base SmolLM2-360M.
- Generacion de codigo Python, presumiblemente reforzada por el ajuste con GRPO sobre MBPP.
- Razonamiento de un solo paso sobre problemas de programacion acotados.
- Soporte de tool calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable en un modelo de este tamano.
- Capacidades multilingues: no disponibles; el modelo base SmolLM2 tiene cobertura multilingue limitada, pero no se confirma para este ajuste.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Generacion de funciones Python sencillas en entornos de prototipado: el ajuste sobre MBPP lo hace adecuado para completar funciones cortas con firmas claras, siempre que se validen con tests.
- Asistente de autocompletado en editores para snippets de Python: su tamano reducido permite ejecucion local con latencia baja en CPU o GPU de gama baja.
- Generacion de tests unitarios a partir de enunciados: puede producir casos de prueba preliminares que el desarrollador revisa y ejecuta.
- Educacion y ensenanza de programacion: util como generador de ejemplos en cuadernos interactivos, con supervision humana.
- Filtrado o aumentacion de datasets de codigo: puede generar variantes de soluciones para pipelines de datos, marcandolas como sinteticas.
- Evaluacion comparativa de tecnicas de RL: sirve como referencia reproducible para estudiar el efecto de GRPO sobre un modelo pequeno en tareas verificables.
- Despliegue en dispositivos con recursos limitados: al tener 362 M de parametros, cabe en GPUs consumer modestas y en CPU para inferencia por lotes pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,8-1,0 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,4-0,5 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0,25-0,35 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en GPUs de portatil con 4 GB o mas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos anos, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el repo incluye la etiqueta endpoints_compatible), llama.cpp y Ollama tras conversion a GGUF, y vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-MBPP-GRPO (este) | 362 M | no disponible | Ajuste GRPO sobre MBPP | no disponible | Hugging Face |
| SmolLM2-360M (base) | 362 M | 8.192 tokens | Modelo generalista | Apache 2.0 (segun el modelo base original) | Hugging Face |
| Qwen2.5-Coder-0.5B | ~494 M | 32.768 tokens | Especializado en codigo | Apache 2.0 | Hugging Face |
| CodeGemma-2B | ~2.000 M | 8.192 tokens | Especializado en codigo | Gemma Terms of Use | Hugging Face |

La comparativa es orientativa: no hay datos de rendimiento publicados para este ajuste, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe datos, hiperparametros ni evaluacion, lo que impide reproducir el entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor o verificar la licencia del modelo base.
- Riesgo de sobreajuste a MBPP: el ajuste con GRPO sobre un unico benchmark puede degradar el rendimiento general del modelo base fuera de esa distribucion.
- Riesgo de alucinacion: como cualquier modelo de 362 M, tiende a inventar APIs, imports y firmas de funciones.
- Limitaciones de contexto: el modelo base tiene 8.192 tokens, pero no se confirma que este ajuste los mantenga; conviene verificar empiricamente.
- Idiomas: no se declara cobertura; probablemente el ingles domine y el castellano sea limitado.
- Seguridad: no se documenta ningun proceso de alineamiento de seguridad; puede generar codigo inseguro o con vulnerabilidades.
- Uso en produccion: no recomendado sin una evaluacion propia exhaustiva y sin validacion automatica del codigo generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auukjkjk/SmolLM2-360M-MBPP-GRPO
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper de referencia sobre GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Libreria TRL (usada para el ajuste): https://github.com/huggingface/trl
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
