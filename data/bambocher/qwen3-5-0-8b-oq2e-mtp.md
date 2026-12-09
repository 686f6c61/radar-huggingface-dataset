# bambocher/Qwen3.5-0.8B-oQ2e-mtp

## Resumen

Qwen3.5-0.8B-oQ2e-mtp es una cuantizacion mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado: el autor ha aplicado la herramienta oQ (oMLX v0.7.3) para comprimir los pesos del modelo original de Qwen con una mezcla de precisiones que va desde 2 bits hasta BF16, logrando un promedio efectivo de 4,685 bits por peso. El resultado ocupa aproximadamente 0,476 GiB en disco, lo que lo hace especialmente atractivo para ejecucion en hardware Apple Silicon mediante MLX.

El checkpoint conserva tres componentes diferenciados: el modelo de lenguaje (0,752B parametros logicos), un modulo de vision (0,101B) y una cabeza MTP (multi-token prediction, 0,020B). Esto indica que el modelo base Qwen3.5-0.8B es multimodal y que incorpora prediccion multi-token, una tecnica orientada a acelerar la decodificacion. La cuantizacion es agresiva: el 35,7% de los pesos logicos se almacena a 2 bits, mientras que solo el 11,8% permanece en BF16.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta poco habitual (oQ con asignacion por capas); por otro, advierte de que se trata de un artefacto de terceros, sin model card detallada del modelo base, sin benchmarks publicados y sin licencia declarada en el repositorio. Es un checkpoint para experimentacion en entornos MLX, no para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal con modulo de vision y cabeza MTP; pesos cuantizados con oQ (oMLX v0.7.3) |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, 3-bit grupo 128, 3-bit grupo 64, 4-bit grupo 64, 5-bit grupo 64 y BF16; promedio 4,685 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria mlx |
| Tamano del repo | 1,0 GB (pesos logicos 0,512 GB / 0,476 GiB) |
| Componentes | LM 0,752B (0,275 GiB), vision 0,101B (0,187 GiB), MTP head 0,020B (0,014 GiB) |
| Fecha de creacion / actualizacion | 2026-10-20 / 2026-11-01 |
| Descargas / likes | 21 / 0 |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-0.8B, un transformer de la familia Qwen3.5. La model card del repositorio no describe el entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset, fases de RLHF o DPO, ni innovaciones de atencion. Lo que si documenta es la estructura del checkpoint cuantizado: un tronco de lenguaje de 0,752B parametros, un modulo de vision de 0,101B y una cabeza MTP de 0,020B. La presencia de esta ultima sugiere que el modelo base fue entrenado con prediccion multi-token, una tecnica que permite proponer varios tokens por paso y acelerar la generacion.

La innovacion tecnica del artefacto es la cuantizacion mixta con oQ. En lugar de aplicar una precision uniforme, el algoritmo asigna distintos esquemas por tensor: los pesos mas sensibles se mantienen en BF16 (11,8% de los parametros logicos) o 5 bits (4,3%), mientras que el grueso se comprime a 3 bits (46,1% entre grupo 64 y 128) y 2 bits (35,7%). El almacenamiento real es de 0,476 GiB frente a los 0,873B parametros logicos, lo que implica una compresion efectiva de aproximadamente 3,4x respecto a BF16. La model card indica que el checkpoint se re-cuantizo el 2026-11-01 con oMLX v0.7.3 y recomienda volver a descargarlo si se tenia una copia anterior.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-0.8B, aunque degradadas por la cuantizacion agresiva a 2-3 bits en la mayor parte de los pesos.
- Procesamiento de vision: el checkpoint incluye un modulo visual de 0,101B parametros, por lo que el modelo base es multimodal (imagen + texto).
- Prediccion multi-token (MTP): la cabeza dedicada de 0,020B permite decodificacion especulativa interna, orientada a reducir la latencia por token.
- Tool calling / function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base, no documentadas aqui.
- Agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido en Mac con Apple Silicon: el checkpoint esta en formato MLX y ocupa menos de 0,5 GiB, por lo que se puede cargar en un MacBook con 8-16 GB de memoria unificada para probar pipelines multimodales sin GPU dedicada.
- Experimentacion con cuantizacion mixta: util para investigadores que quieran estudiar el impacto de asignar 2, 3, 4 y 5 bits por tensor sobre la calidad de salida en un modelo pequeno.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput en entornos MLX frente a decodificacion autoregresiva clasica.
- Clasificacion y etiquetado de imagenes en local: el modulo de vision de 0,101B puede usarse para tareas ligeras de captioning o VQA en dispositivos con recursos limitados.
- Pruebas de regresion de toolchains MLX: sirve como caso de prueba para validar versiones de oMLX, mlx-lm y conversores de safetensors.
- Educacion y divulgacion: ejemplo practico de como se distribuye el presupuesto de bits en un checkpoint cuantizado y que componentes (LM, vision, MTP) se ven afectados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el checkpoint pesa 0,476 GiB en almacenamiento; en ejecucion hay que sumar activaciones y cache KV, por lo que se estima un consumo de 1-2 GB de memoria, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (series M1, M2, M3, M4). No esta pensado para CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm y oMLX son las vias naturales; llama.cpp, vLLM, TGI y Ollama no soportan directamente el formato oQ/MLX de este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ2e-mtp (este) | 0,873B | no disponible | Mixta 2-16 bits (4,685 bits/peso) | no disponible | MLX safetensors |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | BF16 | no disponible en esta ficha | safetensors |
| Qwen2.5-0.5B-Instruct | 0,49B | 32k (tipico en la familia) | BF16 / GPTQ / GGUF | Apache 2.0 (familia Qwen2.5) | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,24B | 128k | BF16 / GGUF | Llama 3.2 Community License | safetensors, GGUF |

La comparativa con Qwen2.5-0.5B y Llama 3.2 1B es orientativa: son alternativas de tamano similar con licencias y formatos conocidos, mientras que este checkpoint carece de licencia declarada y solo es utilizable en el ecosistema MLX.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica licencia, lo que impide determinar si el uso comercial esta permitido. Hay que consultar la licencia del modelo base Qwen3.5-0.8B antes de cualquier uso en produccion.
- Cuantizacion muy agresiva: el 35,7% de los pesos logicos esta a 2 bits y el 46,1% a 3 bits, lo que previsiblemente degrada razonamiento, matematicas y coherencia en comparacion con el modelo original.
- Artefacto de terceros: no lo publica el equipo de Qwen, sino el usuario bambocher; no hay garantias de mantenimiento ni de fidelidad al modelo base.
- Sesgos y alucinaciones: no documentados en la model card; se heredan los del modelo base y se amplifican por la cuantizacion.
- Idiomas y contexto: sin datos; no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Compatibilidad limitada: el formato MLX/oQ no es portable a vLLM, TGI o llama.cpp, lo que restringe el despliegue a entornos Apple.
- Re-descarga obligatoria: la model card advierte de que las copias anteriores al 2026-11-01 estan obsoletas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ2e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen3.5-0.8B: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
