# DollasAndSpence/Qwen3.5-9B-abliterated-MLX-4bit

## Resumen

Qwen3.5-9B-abliterated-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen3.5-9B-abliterated de lukey03, que a su vez deriva del Qwen/Qwen3.5-9B. El modelo ha sido modificado mediante tecnicas de "abliteration" (proyeccion ortogonal iterativa y ajuste fino con LoRA) para eliminar por completo los comportamientos de rechazo, produciendo una variante sin censura del modelo base de 9.000 millones de parametros.

La version publicada por DollasAndSpence esta optimizada para inferencia nativa en Apple Silicon (M1/M2/M3/M4) mediante el framework MLX, aprovechando la memoria unificada de los chips de Apple para evitar copias entre CPU y GPU. El repositorio ocupa 5,1 GB y las notas del autor indican un tamano de pesos de aproximadamente 4,7 GB en cuantizacion de 4 bits.

Su relevancia radica en ofrecer un modelo de 9B sin restricciones de rechazo, ejecutable localmente en equipos Mac con recursos moderados, lo que lo hace atractivo para investigacion sobre seguridad de modelos, estudios de alineacion y aplicaciones que requieren respuestas sin filtros editoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5_text); detalles internos no disponibles |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el repositorio base ofrece tambien GGUF Q4_K_M y MLX 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer de la familia Qwen3.5 con 9.000 millones de parametros. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La modificacion "abliterated" se realizo en dos etapas: tres pasadas iterativas de proyeccion ortogonal siguiendo el metodo de Arditi et al. (2024), seguidas de un ajuste fino con LoRA sobre las categorias de rechazo mas persistentes. El autor reporta una tasa de abliteracion del 100% (18 de 18 prompts de prueba respondidos frente a 0 de 18 en el modelo base). Esta version concreta anade una cuantizacion a 4 bits en MLX para inferencia nativa en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a prompts sin comportamientos de rechazo (abliterated).
- Modo de razonamiento ("thinking mode") del modelo base, desactivable anadiendo `/no_think` al final del prompt.
- El repositorio base dispone de una variante con vision (`lukey03/qwen3.5-9b-abliterated-vision`), aunque esta version MLX 4-bit se etiqueta como text-generation.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de sistemas sin mecanismos de rechazo, comparando respuestas frente al Qwen3.5-9B original en tareas de evaluacion de sesgos y filtros.
- Inferencia local en Mac: gracias al formato MLX y la memoria unificada de Apple Silicon, se puede ejecutar en portatiles y equipos de sobremesa con M1/M2/M3/M4 sin GPU dedicada, usando `mlx-lm` como libreria de carga y generacion.
- Generacion de texto creativo sin filtros editoriales: util para escritura de ficcion, guiones o contenido que el modelo base rechazaria por politicas de contenido.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo responde de forma directa con el system prompt recomendado por el autor, adecuado para pruebas de concepto en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: al existir versiones 4-bit y 8-bit en MLX, GGUF Q4_K_M y safetensors a precision completa, sirve para medir el impacto de la cuantizacion en calidad y velocidad en hardware Apple.
- Analisis de prompts adversarios: la tasa de abliteracion del 100% reportada lo hace util como referencia en estudios de robustez frente a jailbreaks y tecnicas de red teaming.
- Despliegue con Ollama en entornos mixtos: aunque esta version es MLX, el ecosistema del modelo base incluye variantes Ollama (`ollama run lukey03/qwen3.5-9b-abliterated`) para usuarios que prefieran ese runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato reportado por el autor es la tasa de abliteracion (18/18 prompts respondidos frente a 0/18 del modelo base) y una comparacion cualitativa con Dolphin-Mistral 7B en pruebas de abliteracion, sin cifras numericas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,7 GB de pesos en cuantizacion 4-bit; se recomienda al menos 8 GB de memoria unificada para margen de contexto y overhead.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 (requisito del framework MLX). No esta pensado para GPUs NVIDIA o AMD en este formato.
- Cabe en equipos consumer: si, en Mac con 8 GB o mas de memoria unificada; el modelo base en precision completa (~17 GB) requiere equipos de gama alta.
- Opciones de despliegue: `mlx-lm` (Python y CLI) para MLX; para otros entornos existen GGUF Q4_K_M (~5,2 GB) compatible con llama.cpp y Ollama, y MLX 8-bit (~8,9 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-MLX-4bit | 9B | No disponible | MLX 4-bit | Apache 2.0 | Variante sin censura para Apple Silicon |
| Qwen3.5-9B-abliterated (lukey03) | 9B | No disponible | Safetensors (~17 GB) | Apache 2.0 | Version completa de referencia |
| Qwen3.5-9B-abliterated-GGUF | 9B | No disponible | GGUF Q4_K_M (~5,2 GB) | Apache 2.0 | Compatible con llama.cpp y Ollama |
| Qwen3.5-9B-abliterated-MLX-8bit | 9B | No disponible | MLX 8-bit (~8,9 GB) | Apache 2.0 | Mayor precision, mayor consumo |
| Dolphin-Mistral 7B | 7B | No disponible | Varios | No disponible | Referencia citada por el autor en pruebas de abliteracion |

## Limitaciones y advertencias

- La eliminacion de los comportamientos de rechazo implica que el modelo puede generar contenido danino, ilegal o eticamente cuestionable; el autor lo declara para investigacion y educacion, y la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado mediciones especificas; al tratarse de un ajuste fino sobre un modelo base, el riesgo es comparable al del Qwen3.5-9B original.
- Idiomas: los metadatos solo declaran ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero la modificacion abliterated puede entrar en conflicto con politicas de proveedores o plataformas que exijan filtros de contenido.
- Formato MLX: no es portable a GPUs NVIDIA/AMD sin reconversion; para esos entornos hay que usar las variantes GGUF o safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento de esta cuantizacion concreta.
- El recuento de parametros (9B) proviene del nombre del modelo y no ha sido verificado; no se debe inferir el tamano exacto de pesos ni los requisitos de VRAM a partir de ese dato.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DollasAndSpence/Qwen3.5-9B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version abliterated de referencia: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Version GGUF: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated-GGUF
- Version MLX 8-bit: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated-MLX-8bit
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Framework MLX: https://github.com/ml-explore/mlx
