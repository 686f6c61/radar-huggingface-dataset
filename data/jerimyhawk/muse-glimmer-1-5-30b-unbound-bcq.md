# Jerimyhawk/Muse-Glimmer-1.5-30B-Unbound-BCQ

## Resumen

Muse-Glimmer-1.5-30B-Unbound-BCQ es una cuantización en formato BCQ del modelo Muse-Glimmer-1.5-30B-Unbound, desarrollado por nokeepai (Nokeep Labs) y convertido de forma no oficial por Jerimyhawk. El modelo original es un transformer de 30.000 millones de parámetros con capacidades multimodales, orientado a generación de texto, código, tool calling y razonamiento con modo de pensamiento (etiquetas think). Esta conversión reduce los pesos a 11,09 GiB en GPU para que el modelo quepa en una GPU AMD BC-250, una APU de gama baja con memoria limitada.

La relevancia de esta versión radica en que demuestra una vía de despliegue de un modelo de 30B en hardware AMD consumer mediante Vulkan, fuera del ecosistema habitual de CUDA y GGUF. BCQ no es GGUF: es un formato propio de cuantización que solo se ejecuta en el runtime PreonStar, lo que implica dependencia de un toolchain específico.

Se trata de una conversión comunitaria sin respaldo de los autores originales, orientada a investigación y pruebas en hardware BC-250. El modelo base está marcado como uncensored, abliterated y unbound, con implicaciones de seguridad que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor de ejemplo en el comando de lanzamiento; no confirmado como limite maximo) |
| Tipos de cuantizacion | BCQ (formato propio; pesos en GPU de 11,09 GiB; objetivo de tamano 11,1 GiB) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (no GGUF; solo compatible con PreonStar) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo original más allá de la etiqueta generic de transformer. Muse-Glimmer-1.5-30B-Unbound es un modelo de 30B parámetros derivado de una familia con capacidades multimodales, pero esta conversión BCQ no incluye el codificador de visión: PreonStar no ejecuta el encoder visual, por lo que el paquete es solo texto.

El proceso de cuantización se realizó con BCQ de Trecto (repositorio bcq-quant, commit 9eed3f58f5) y se calibró con texto generado por el comando corpus de bcq-quant, re-tokenizado para Muse Glimmer. No se utilizó el conjunto cal4a que hay detrás de los lanzamientos propios de Trecto, por lo que las cifras de calidad no son directamente comparables con esas otras fichas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Programación y asistencia en código (etiqueta coding).
- Tool calling y function calling.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think).
- Soporte multilingüe además del inglés.
- Capacidad multimodal en el modelo base, no operativa en esta conversión (sin encoder de visión).
- Modelo base con ajuste uncensored/abliterated: menor rechazo ante peticiones sensibles.

## Casos de uso

- Asistente de código local en una BC-250: el modelo puede generar y revisar código en un entorno sin GPU NVIDIA, usando PreonStar con backend Vulkan, con la contrapartida de no tener aceleración CUDA.
- Automatización de agentes con tool calling: su soporte de function calling permite encadenar llamadas a herramientas en flujos de varios pasos, ejecutados íntegramente en local.
- Razonamiento con modo de pensamiento: para tareas de análisis o depuración donde interese que el modelo explicite su cadena de razonamiento antes de responder.
- Investigación sobre cuantización de baja precisión: el paquete incluye el script tests/muse_glimmer_check.py y un golden_ref.json para validar logits frente a la referencia en PyTorch, útil para estudiar el impacto de BCQ.
- Procesamiento de texto multilingüe en local: el modelo base soporta varios idiomas, aunque la ficha solo declara inglés y multilingüe sin listado completo.
- Pruebas de despliegue en hardware AMD alternativo: como banco de pruebas para validar el stack PreonStar y Vulkan frente a soluciones CUDA.
- Chat conversacional de contexto medio: con 8192 tokens en el ejemplo de lanzamiento, admite conversaciones con historial moderado en entornos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad es la divergencia KL frente al modelo BF16 de origen sobre los 64 tokens de mayor probabilidad en texto retenido, medida en PyTorch inmediatamente después de GPTQ y antes de empaquetar la cabeza de salida:

| Metrica | Valor |
|---|---:|
| KLD (todos) | 0.0284 |
| Acuerdo top-1 | 94.0% |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,09 GiB de pesos residentes en GPU (objetivo de 11,1 GiB) en formato BCQ.
- GPU objetivo: AMD BC-250 (APU con memoria unificada); la model card indica que no se ha verificado todavía en una BC-250 ni se ha medido la velocidad.
- Compatibilidad con GPU consumer: el modelo está pensado para BC-250, pero no se aportan datos de otras tarjetas; no se confirma compatibilidad con NVIDIA ni con ROCm.
- Opciones de despliegue: exclusivamente PreonStar (versión v2026.12.27 o posterior) con backend Vulkan; no funciona con vLLM, llama.cpp, Ollama ni TGI, ya que BCQ no es GGUF.
- Lanzamiento de referencia: `./p36-server --vulkan -m <directorio> --ctx 8192 --port 8080`.
- Latencia y throughput: no disponibles (la model card indica que no se ha probado la velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (nokeepai) | 30B | no disponible | safetensors/BF16 (original) | Apache 2.0 | Modelo fuente, multimodal |
| Muse-Glimmer-1.5-30B-Unbound-BCQ | 30B | 8192 (ejemplo) | BCQ | Apache 2.0 | Esta ficha, solo texto, 11,09 GiB |
| Modelos de 30B en GGUF y 4 bits | ~30B | variable | GGUF | variable | No disponible en la información proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada más allá del propio modelo fuente, por lo que no se pueden contrastar cifras de rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por los autores del modelo original; cualquier incidencia debe atribuirse a la conversión.
- Solo texto: el encoder de visión del modelo base queda fuera del paquete, de modo que las capacidades multimodales no están disponibles.
- Dependencia de PreonStar: BCQ no es GGUF y no se ejecuta en otros runtimes; el código de despliegue queda atado a un toolchain concreto y a una versión mínima (v2026.12.27).
- Validación incompleta: no se ha comprobado en una BC-250 ni se ha medido la velocidad; la ficha reconoce que fue convertido automáticamente.
- Calibración distinta: las cifras de KLD se obtuvieron con el corpus de bcq-quant y no con el conjunto cal4a, por lo que no son comparables con otros lanzamientos de Trecto.
- Seguridad: el modelo base está marcado como uncensored, abliterated y unbound, lo que reduce los rechazos ante contenido sensible; conviene evaluar filtros externos antes de ponerlo en producción.
- Sesgos: no se documentan análisis de sesgo en la información disponible; un modelo abliterated puede amplificar respuestas no alineadas.
- Alucinación: no se aportan métricas de fiabilidad, por lo que debe asumirse el riesgo habitual en modelos de esta clase.
- Licencia Apache 2.0: permite uso comercial, pero los pesos fueron modificados (cuantizados) y hay que conservar LICENSE y NOTICE.
- Contexto: el valor de 8192 aparece como ejemplo en el comando de lanzamiento y no está confirmado como límite máximo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jerimyhawk/Muse-Glimmer-1.5-30B-Unbound-BCQ
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Repositorio bcq-quant: https://github.com/Trecto34/bcq-quant
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Commit de bcq-quant usado: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e
- Commit de PreonStar usado: https://github.com/Trecto34/PreonStar/commit/866d38df4725c5a1f83f44e3f64c9fc2beabe05f
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
