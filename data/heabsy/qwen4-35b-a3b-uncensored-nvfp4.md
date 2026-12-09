# heabsy/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización en NVFP4 (formato de 4 bits de NVIDIA) del modelo heabsy/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura de la familia Qwen4 en su variante MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. El autor de la cuantización y del fine-tune es el usuario heabsy, no el equipo oficial de Qwen, por lo que se trata de un derivado comunitario sobre el que no hay garantías de calidad equivalentes al modelo original.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con capacidades multimodales (pipeline image-text-to-text) en hardware con memoria limitada, reduciendo el peso a 46,9 GB en disco gracias a la cuantización NVFP4 de 4 bits. Mantiene etiquetas declaradas de razonamiento, tool calling y contexto largo, además de un ajuste orientado a eliminar restricciones de contenido.

Es relevante ahora porque combina tres tendencias del ecosistema: cuantizaciones de 4 bits optimizadas para GPUs Blackwell de NVIDIA (NVFP4 vía ModelOpt), modelos MoE con activación dispersa para abaratar la inferencia y fine-tunes sin censura que interesan a investigadores que estudian alineamiento y seguridad. La ficha se basa únicamente en los metadatos públicos del repositorio; no se ha publicado información sobre arquitectura interna detallada, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag qwen4_moe); detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (según safetensors), pese a que el nombre indica 35B; discrepancia no aclarada |
| Parametros activos | Aproximadamente 3.000 millones por token (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible (el tag long-context sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA); el repo indica además 8-bit y modelopt en los tags |
| Idiomas soportados | Inglés y multilingüe (según tags; sin lista de idiomas concreta) |
| Licencia | heabsy-model-license (licencia propia, "other" en Hugging Face); acceso restringido con aceptación de condiciones |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo de mezcla de expertos (MoE) identificado con el tag qwen4_moe, derivado de la familia Qwen4, con un fine-tune sin censura realizado por heabsy y posteriormente cuantizado a NVFP4 mediante la herramienta ModelOpt de NVIDIA. El pipeline declarado es image-text-to-text, lo que implica que el modelo base incorpora un codificador visual y acepta entradas de imagen junto con texto, aunque no se detalla la arquitectura del proyector multimodal ni la del backbone.

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La cuantización NVFP4 es en sí misma la innovación operativa del repo: emplea bloques de escala de 16 valores con escalas de segundo nivel en FP8, un formato pensado para las GPUs Blackwell (B200, GB200, RTX 50) que reduce el peso a un cuarto respecto a FP16 con pérdida de precisión controlada, aunque el autor no publica métricas de degradación.

## Capacidades

- Generación de texto y razonamiento con etiquetas think declaradas en los tags (modo de razonamiento explícito).
- Tool calling y function calling, según los tags del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita tareas de VQA y descripción de imágenes.
- Contexto largo declarado mediante el tag long-context, sin cifra concreta publicada.
- Soporte multilingüe según tags, con inglés como idioma principal.
- Fine-tune sin censura: el modelo está ajustado para reducir rechazos y filtros de contenido, lo que cambia su comportamiento en conversaciones sensibles.
- Capacidad de agentes y razonamiento multi-paso no confirmada explícitamente más allá del tool calling.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo un fine-tune sin censura altera las respuestas frente al base, comparando comportamientos en tareas de rechazo, sesgo y contenido sensible en entornos controlados.
- Despliegue multimodal en GPUs Blackwell: al estar en NVFP4, se puede servir un MoE con entrada de imagen en una sola GPU B200 o GB200, útil para prototipos de asistentes visuales con memoria limitada.
- Clasificación y descripción de imágenes a escala: el pipeline image-text-to-text permite generar descripciones y etiquetas para catálogos o datasets, aprovechando la activación dispersa de 3B parámetros para abaratar el coste por inferencia.
- Asistente de código con tool calling: los tags indican soporte de llamadas a funciones, lo que permite integrarlo en flujos que consultan APIs o ejecutan herramientas, siempre con validación humana por la falta de benchmarks.
- Procesamiento de documentos largos: el tag long-context sugiere uso en resumen y extracción sobre textos extensos, aunque la ventana real debe verificarse empíricamente antes de producción.
- Experimentación con cuantización de 4 bits: sirve como banco de pruebas para medir la pérdida de calidad de NVFP4 frente a FP8 o BF16 en un MoE multimodal, comparando salidas sobre el mismo conjunto de prompts.
- Generación creativa sin restricciones temáticas: escritura de ficción o guiones con temáticas que los modelos alineados suelen rechazar, en contextos donde el operador asume la responsabilidad del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en disco en NVFP4; en GPU se necesita al menos esa cifra más overhead de activaciones y caché KV, por lo que conviene prever 55-70 GB según longitud de contexto.
- GPU recomendadas: NVIDIA B200, GB200 o RTX 5090 (arquitecturas Blackwell con soporte nativo de NVFP4); en GPUs Hopper o Ampere la cuantización NVFP4 no se acelera por hardware y requerirá de-cuantización o kernels alternativos.
- Cabe en consumer GPU de gama alta con 32 GB o más solo si el runtime soporta NVFP4 y se limita el contexto; en RTX 4090 (24 GB) no cabe sin descarga parcial a CPU.
- Opciones de despliegue: transformers (librería declarada), TensorRT-LLM y ModelOpt para aprovechar NVFP4; vLLM, llama.cpp u Ollama no confirman soporte de NVFP4 en la información disponible.
- Latencia y throughput: no disponibles; la activación de 3B parámetros por token sugiere un coste por token bajo frente a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored-NVFP4 | ~56,8B totales, ~3B activos | No disponible | heabsy-model-license | Restringido (gated) | Cuantización NVFP4 de un fine-tune sin censura |
| heabsy/Qwen4-35B-A3B-Uncensored | ~35B (según nombre) | No disponible | heabsy-model-license | No disponible | Modelo base del que deriva esta cuantización |
| Modelo Qwen4 original (oficial) | No disponible | No disponible | No disponible | No disponible | Referencia de la familia; sin datos en la información proporcionada |

No se dispone de datos suficientes sobre alternativas comparables (parámetros, contexto y rendimiento) en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune sin censura elimina filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o dañino; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación: no hay benchmarks publicados que validen la calidad tras el fine-tune ni tras la cuantización NVFP4.
- Discrepancia de parámetros: el nombre indica 35B pero safetensors reporta 56,8B totales; conviene verificar la arquitectura real antes de planificar el despliegue.
- Licencia heabsy-model-license de tipo "other": es necesario revisar los términos completos antes de cualquier uso comercial, y el acceso está restringido con aceptación de condiciones en Hugging Face.
- Idiomas: solo inglés y multilingüe genérico; no hay garantía de calidad en castellano ni en otras lenguas.
- Contexto largo declarado pero sin cifra verificable; el rendimiento en ventanas extensas puede degradarse.
- Compatibilidad hardware limitada: NVFP4 requiere GPUs Blackwell para aprovecharse; en otras arquitecturas el rendimiento puede ser peor que una cuantización GGUF o AWQ equivalente.
- Modelo comunitario con 33 descargas y 3 likes: sin validación de la comunidad ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
