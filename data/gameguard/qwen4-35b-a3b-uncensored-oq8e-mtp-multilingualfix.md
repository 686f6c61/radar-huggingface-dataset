# Gameguard/Qwen4-35B-A3B-Uncensored-oQ8e-mtp-MultilingualFix

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp-MultilingualFix es una variante del modelo Qwen4-35B-A3B (arquitectura MoE de la familia Qwen) publicada por el usuario Gameguard en Hugging Face. Se trata de un checkpoint en formato MLX, cuantizado en 8 bits con el esquema oQ8e (affine, grupo 128), que parte de la versión "uncensored" (abliterated) de bulletshimeji y le fusiona de forma permanente una LoRA de corrección multilingüe de rango 37 sobre la capa de salida (lm_head). El objetivo es corregir el problema de contaminación lingüística del modelo base, que en respuestas en coreano, japonés y otras 60 lenguas mezclaba caracteres hanzi simplificados, palabras en inglés y empalmes de escrituras.

El modelo resuelve un problema de compatibilidad concreta: oMLX rechaza cargar adaptadores LoRA que apunten a lm_head, por lo que la única vía para aplicar la corrección multilingüe en ese entorno es fusionar los pesos. El resultado es un checkpoint autónomo que conserva byte a byte el resto de pesos del modelo base y solo altera la capa de salida. Está pensado para ejecutarse en Apple Silicon mediante oMLX.

Por su naturaleza derivada (abliterated, cuantizada y fusionada), no es un modelo de referencia para producción general, sino una pieza de nicho para usuarios de oMLX que necesiten generación multilingüe sin censura y con soporte de imagen y texto. La información publicada por el autor es muy limitada: no hay datos de benchmarks, idiomas declarados ni detalles de entrenamiento más allá del proceso de fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos), con MTP |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre indica 35B-A3B (35B totales, 3B activos), discrepancia no aclarada por el autor |
| Parametros activos | 3B (según nomenclatura A3B del nombre; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, esquema oQ8e (affine, grupo 128) en MLX; lm_head re-cuantizado con el mismo esquema |
| Idiomas soportados | no disponible (la LoRA corrige salidas en más de 60 idiomas, entre ellos coreano y japonés, según el autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con la variante "A3B" que sugiere 3B parámetros activos por token sobre un total nominal de 35B. El checkpoint aquí publicado conserva esa arquitectura e incorpora MTP (multi-token prediction), una técnica de decodificación especulativa que predice varios tokens por paso. La cuantización es oQ8e de 8 bits con grupo 128, propia del ecosistema MLX.

El proceso de creación documentado por el autor es puramente de fusión, no de entrenamiento adicional: se des-cuantizó lm_head, se sumó el delta `lora_B @ lora_A` de la LoRA multilingüe (rango 37, escala alpha/rank = 1.0), y se re-cuantizó con el mismo esquema. El error de re-cuantización es como máximo 0.0018 (media 0.00013), inferior al efecto de la LoRA (media 0.0039). El resto de pesos son idénticos byte a byte al modelo de bulletshimeji. No se dispone de información sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de abliteration aplicado en la cadena de derivación.

## Capacidades

- Generación de texto en más de 60 idiomas, con corrección específica de la contaminación por hanzi simplificado y palabras en inglés en coreano y japonés.
- Procesamiento de imagen y texto (pipeline image-text-to-text), es decir, entrada multimodal.
- Razonamiento multi-paso con modo thinking (configuración "thinking xhigh" recomendada por el autor).
- Decodificación especulativa mediante MTP (multi-token prediction).
- Comportamiento sin censura (abliterated), sin rechazos por contenido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Generación de texto multilingüe en coreano y japonés: el modelo corrige el problema de mezcla de escrituras del base, por lo que es adecuado para redactar párrafos en esos idiomas sin caracteres hanzi espurios, tal como valida el autor en su prueba en oMLX.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo sin rechazos y comparar con la versión alineada original.
- Prototipado local en Apple Silicon: al estar en formato MLX y cuantizado en 8 bits, permite ejecutar un MoE de gran tamaño en equipos con memoria unificada de Apple, sin GPU dedicada.
- Experimentación con decodificación especulativa: la integración de MTP permite medir el impacto de la predicción multi-token en latencia y throughput dentro de oMLX.
- Aplicaciones multimodales de imagen y texto: el pipeline image-text-to-text habilita tareas de descripción de imágenes y respuesta a preguntas visuales, aunque sin benchmarks publicados que confirmen su calidad.
- Evaluación de pipelines de fusión de LoRA: el repositorio documenta con precisión el método de fusión y el error de re-cuantización, por lo que es un caso de referencia para quien quiera replicar la técnica en otros modelos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 62,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en 8 bits.
- Entorno objetivo: Apple Silicon con memoria unificada (oMLX), dado que el formato es MLX y la librería declarada es mlx.
- GPU dedicadas: no disponible; el formato MLX no está pensado para CUDA, por lo que A100, H100 o RTX 4090 no son el destino natural de este checkpoint.
- Consumer GPU: no aplicable en su formato actual; requeriría conversión a otro formato (por ejemplo GGUF) para usarse en GPUs de consumo.
- Opciones de despliegue: oMLX (con Trust Remote Code activado y, según el autor, SSD N-gram offload y MTP activados). Otras opciones como vLLM, llama.cpp o TGI no están soportadas por el formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gameguard/Qwen4-35B-A3B-Uncensored-oQ8e-mtp-MultilingualFix | 56,8B (según safetensors) | no disponible | MLX safetensors 8 bits | Apache-2.0 | Variante fusionada para oMLX |
| bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 35B-A3B (nominal) | no disponible | MLX safetensors 8 bits | Apache-2.0 | Base directa, sin corrección multilingüe |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B (nominal) | no disponible | no disponible | Apache-2.0 | Variante abliterated de origen |
| Qwen/Qwen4-35B-A3B | 35B-A3B (nominal) | no disponible | no disponible | Apache-2.0 | Modelo original alineado |

## Limitaciones y advertencias

- Es una variante abliterated: no aplica rechazos por contenido y la responsabilidad sobre las salidas recae en el usuario, tal como advierte el autor.
- Riesgo elevado de alucinación y de contenido inapropiado en producción, al haberse eliminado los mecanismos de alineación.
- Solo funciona en oMLX con Trust Remote Code activado; no es portable a vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- La corrección multilingüe se limita a lm_head y se validó con una única prueba en coreano; no hay evaluación sistemática de los más de 60 idiomas mencionados.
- Discrepancia entre el nombre (35B-A3B) y el recuento real de safetensors (56,8B), no aclarada por el autor; conviene verificar antes de planificar recursos.
- Sin datos de benchmarks, contexto, idiomas declarados ni tool calling, lo que impide evaluar su calidad frente a alternativas.
- La licencia Apache-2.0 se hereda de toda la cadena, pero el uso comercial de un modelo abliterated puede acarrear riesgos legales y reputacionales según el contexto.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Gameguard/Qwen4-35B-A3B-Uncensored-oQ8e-mtp-MultilingualFix
- Modelo base directo: https://huggingface.co/bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante uncensored de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
