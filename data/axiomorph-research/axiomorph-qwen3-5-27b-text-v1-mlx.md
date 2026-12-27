# axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX

## Resumen

Axiomorph-Qwen3.5-27B-Text-v1-MLX es una distribucion cuantizada en formato MLX del modelo base Qwen/Qwen3.5-27B, publicada por la organizacion axiomorph-research. Se trata de un checkpoint de generacion de texto empaquetado especificamente para Apple Silicon mediante la libreria mlx-lm, con un peso total de 12,10 GiB (12,99 GB), aproximadamente 4,44 veces menor que la version bfloat16 original de 53,8 GB.

El modelo resuelve el problema de ejecutar un modelo de 27B parametros en Macs de 24 GB o mas de memoria unificada, donde la version bfloat16 no cabe. La cuantizacion a 3 bits permite mantener un rendimiento cercano al modelo original: obtiene un promedio macro del 89,39% en HumanEval, MBPP y GSM8K, frente al 90,43% del bfloat16 de referencia. Es relevante ahora porque demuestra que la brecha de rendimiento entre un modelo cuantizado a 3-4 bits para hardware de consumo y su version original es inferior a un punto porcentual en tareas de codigo y matematicas.

El paquete es un bundle estandar de mlx-lm con shards safetensors, tokenizer y chat template, sin archivos Python personalizados. El vocabulario tiene 248.320 tokens y la licencia es Apache-2.0. La model card indica compatibilidad con textos en ingles, chino y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-27B; no se detalla variante en la informacion disponible) |
| Parametros totales | 27B (segun el nombre y el modelo base; no verificado por el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita (se documentan estimaciones de memoria a 32K y 64K con KV cache Q4) |
| Tipos de cuantizacion | 3-bit (MLX; KV cache configurable a 4 bits via --kv-bits) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bundle mlx-lm) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna ni el proceso de entrenamiento del modelo base; se limita a indicar que se trata de una redistribucion cuantizada de Qwen/Qwen3.5-27B (Apache-2.0). Por tanto, la arquitectura subyacente (configuracion de capas, atencion, posibles innovaciones como decodificacion especulativa o atencion lineal) no esta disponible en la informacion proporcionada.

Lo que si documenta el autor es el proceso de empaquetado: cuantizacion a 3 bits con MLX, resultado en shards safetensors nativos de mlx-lm, con config.json, tokenizer y chat_template.jinja estandar y sin codigo Python propio. El checkpoint ocupa 12,10 GiB (12,99 GB) y se estima un consumo total de memoria de aproximadamente 12,73 GiB con KV cache Q4 a 32K tokens y de 13,30 GiB a 64K tokens. No se han publicado datos sobre composicion del dataset de entrenamiento ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas etiquetados como multilingue.
- Razonamiento y resolucion de problemas matematicos, validado en GSM8K con un 92,34% de exact match.
- Generacion de codigo, validada en HumanEval (90,24% pass@1) y MBPP sanitizado (85,60% pass@1).
- Conversacion multi-turno mediante chat template incluido; la model card muestra enable_thinking como parametro del template (etiquetas think).
- Formato de pesos listo para usar con mlx-lm, tanto en CLI como en servidor local compatible con la API de OpenAI.
- Solo texto: no acepta imagenes ni video.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo text-only).

## Casos de uso

- Asistente de codigo local en Mac: mediante mlx-lm, el modelo puede generar funciones, refactors y tests unitarios (la model card muestra como ejemplo una peticion de funcion Python para fusionar intervalos solapados con tests) sin salir del equipo ni depender de la nube, con un rendimiento de 90,24% en HumanEval.
- Servidor local compatible con OpenAI: el comando mlx_lm.server expone el modelo en el puerto 8080 como API compatible con OpenAI, lo que permite conectarlo a clientes existentes (editores, scripts, herramientas de evaluacion) en flujos de desarrollo individual.
- Resolucion de problemas matematicos y cuantitativos: con un 92,34% en GSM8K, es adecuado para prototipos de tutoria matematica o calculos encadenados en aplicaciones de escritorio donde no se quiere enviar datos fuera del dispositivo.
- Generacion de codigo en pipelines de desarrollo personal: integrable en scripts de revision o generacion de boilerplate en maquinas Apple Silicon de 24 GB o mas, manteniendo privacidad de codigo propietario.
- Prototipado de chatbots en ingles y chino: el soporte de ambos idiomas y el chat template estandar permiten montar conversaciones de prueba con mlx_lm.generate y evaluar calidad antes de pasar a produccion.
- Evaluacion comparativa de cuantizacion: util para investigaciones sobre el impacto de la cuantizacion a 3 bits frente a bfloat16, ya que el autor publica resultados lado a lado con el modelo de referencia y con Qwen3.5-9B en 4 bits.
- Despliegue en entornos con restricciones de conectividad o datos sensibles: al ejecutarse en local con pesos descargados una vez, encaja en contextos de investigacion o desarrollo con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Qwen3.5-9B (MLX 4-bit) | Qwen3.5-27B (bfloat16 ref.) | Axiomorph-Qwen3.5-27B-Text-v1-MLX |
|---|---|---|---|---|
| HumanEval (openai/openai_humaneval) | pass@1 | 79,88% | 92,68% | 90,24% |
| MBPP Sanitized (google-research-datasets/mbpp) | pass@1 | 75,49% | 87,55% | 85,60% |
| GSM8K (openai/gsm8k) | Exact Match | 89,39% | 91,05% | 92,34% |
| Promedio macro de 3 benchmarks | Media | 81,59% | 90,43% | 89,39% |

## Requisitos de hardware

- VRAM/memoria estimada: 12,10 GiB en pesos (12,99 GB); el autor estima unos 12,73 GiB totales a 32K de contexto con KV cache Q4 y unos 13,30 GiB a 64K.
- Mac recomendados: 24 GB o mas de memoria unificada Apple Silicon bajo ajustes por defecto.
- Mac de 16 GB: puede funcionar, pero requiere elevar el limite de memoria Metal (sudo sysctl iogpu.wired_limit_mb=<MB>) y usar --kv-bits 4; el autor advierte de inestabilidad con otras aplicaciones abiertas.
- Alternativas para 16 GB: los hermanos Axiomorph-Qwen3-14B-Text-v1-MLX-3bit (6,49 GiB) y Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit (4,69 GB).
- GPU NVIDIA: no aplica; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (CLI mlx_lm.generate y servidor mlx_lm.server); requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Velocidad estimada de decodificacion: aproximadamente 9-10 tok/s en un M4 (120 GB/s); la version 9B en 4 bits ronda los 19-22 tok/s en el mismo chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro 3 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3.5-27B-Text-v1-MLX | 27B | 32K-64K estimado (KV Q4) | 89,39% | Apache-2.0 | HF, formato MLX 3-bit |
| Qwen/Qwen3.5-27B (bfloat16) | 27B | No disponible | 90,43% | Apache-2.0 | HF, necesita 64 GB+ en Apple Silicon |
| Qwen/Qwen3.5-9B (MLX 4-bit) | 9B | No disponible | 81,59% | No disponible en la informacion | HF, orientado a 16 GB+ |
| Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit | 9B | No disponible | No disponible (solo datos de memoria: 4,69 GB) | No disponible en la informacion | HF, formato MLX 4-bit |
| Axiomorph-Qwen3-14B-Text-v1-MLX-3bit | 14B | No disponible | No disponible (peso: 6,49 GiB) | No disponible en la informacion | HF, formato MLX 3-bit |

El compromiso principal frente al bfloat16 de referencia es una perdida de 0,44 puntos porcentuales de promedio macro a cambio de un peso 4,44 veces menor.

## Limitaciones y advertencias

- Modelo solo de texto: no acepta imagenes ni video.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA o AMD sin reconversion.
- En Macs de 16 GB puede ser necesario modificar sysctl y usar KV cache de 4 bits; con aplicaciones abiertas el rendimiento o la estabilidad pueden degradarse.
- La cuantizacion a 3 bits implica una perdida de calidad frente al bfloat16 (0,44 puntos en el promedio macro); en tareas fuera de los benchmarks publicados la degradacion no esta medida.
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad en la informacion disponible.
- El rendimiento fuera de ingles y chino no esta verificado dentro de los benchmarks publicados.
- La etiqueta de parametros del autor esta marcada como no verificada por Hugging Face.
- La licencia Apache-2.0 permite uso comercial; conviene verificar los terminos del modelo base Qwen/Qwen3.5-27B, tambien Apache-2.0 segun la model card.
- Las cifras de velocidad (9-10 tok/s en M4) y de memoria total son estimaciones del autor, no mediciones exhaustivas.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Benchmark hub: https://github.com/axiomorph-research/benchmarks
- Hermano 14B 3-bit: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit
- Hermano 9B 4-bit: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit
- Contacto: evals@axiomorph-research.org
