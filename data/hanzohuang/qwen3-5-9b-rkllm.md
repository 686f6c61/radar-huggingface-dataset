# HanzoHuang/Qwen3.5-9B-RKLLM

## Resumen

Qwen3.5-9B-RKLLM es una conversión del modelo multimodal Qwen3.5-9B de Alibaba Qwen para su ejecución en las NPU de los SoC Rockchip RK3588 mediante el runtime RKLLM. El autor de la conversión es HanzoHuang, que publica los artefactos ya cuantizados y listos para desplegar en placas como las de la familia reComputer AI Lab. El modelo original acepta entradas de texto e imagen y produce texto, y esta conversión preserva esa capacidad multimodal separando el modelo de lenguaje y el codificador visual en dos ficheros desplegables independientes.

El interés de esta ficha no está en el modelo base, sino en el artefacto de despliegue en el borde: demuestra que un modelo de 9B parámetros con contexto de 16K puede ejecutarse en hardware de bajo consumo (RK3588 con tres núcleos NPU) a costa de una cuantización agresiva W8A8 con grupos de 512 pesos. El rendimiento medido es de 2,31 tokens/s en un contexto de 2.048 tokens, con un consumo de unos 10,2 GB de RAM por encima del estado inactivo.

La relevancia actual es doble: por un lado, valida el pipeline RKLLM Toolkit 1.3.1 para modelos Qwen3.5 multimodales; por otro, expone las limitaciones reales de este tipo de despliegue (latencia alta, ventana completa no verificada, necesidad de un servidor con manejo específico del formato ChatML de Qwen3.5). Es un artefacto para integradores de sistemas embebidos, no para uso general en servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador visual), convertido a RKLLM |
| Parametros totales | 9B (heredados de Qwen/Qwen3.5-9B; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (export); benchmark realizado a 2.048 tokens |
| Tipos de cuantizacion | W8A8 con grupos de 512 pesos (G512); codificador visual en RKNN |
| Idiomas soportados | no disponible (la model card no enumera idiomas; pruebas puntuales en inglés y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rkllm` (modelo de lenguaje) y `.rknn` (codificador visual) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que procesa texto e imágenes. Esta conversión no reentrena el modelo: aplica el toolkit RKLLM 1.3.1 para generar un artefacto cuantizado W8A8 con escala por grupo de 512 pesos, más un codificador visual RKNN a resolución 448 × 448. La cuantización por grupos (G512) se eligió porque los exports W8A8 planos del checkpoint original, aunque cargaban y generaban en la placa, producían texto no relacionado, repeticiones y deriva de idioma en prompts cortos en inglés; el export G512 de 16K superó las pruebas cortas de texto e imagen.

No se registró la revisión exacta del snapshot del checkpoint original durante la conversión, y la model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La calibración se realizó con muestras inglesas de imagen y texto; el autor advierte que conviene calibrar con entradas representativas de los idiomas y modalidades de uso. Se documenta también un problema conocido de EOS prematuro en builds comunitarios separados, que debe comprobarse antes de ajustar la cuantización.

## Capacidades

- Generación de texto a partir de prompts de texto.
- Comprensión de imágenes y descripción de su contenido (requiere cargar también el codificador visual RKNN).
- Conversación multi-turno con formato ChatML de Qwen3.5 (siempre que el servidor lo soporte).
- Razonamiento básico y comprobaciones factuales y aritméticas simples (en pruebas: respondió `4` a una operación aritmética y `Paris` a una pregunta factual con el modo thinking desactivado).
- Respuestas multimodales: una petición con imagen de 448 × 448 devolvió una descripción relevante de un astronauta y la Tierra.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en esta conversión.

## Casos de uso

- Asistente visual en el borde: desplegar el par de ficheros en una placa RK3588 para describir imágenes capturadas por una cámara local, sin enviar datos a la nube, gracias al codificador visual RKNN a 448 × 448.
- Kiosco o panel interactivo offline: un terminal con RK3588 que responde preguntas de texto con contexto de hasta 16K tokens, adecuado para entornos sin conectividad.
- Procesamiento de documentos escaneados: enviar una imagen de página y obtener un resumen o extracción de texto, usando ambos ficheros en el mismo dispositivo.
- Automatización industrial con inspección visual: combinar la NPU con una cámara para generar descripciones o clasificaciones textuales de lo observado en la línea de producción.
- Prototipado de productos IoT multimodales: validar la viabilidad de un asistente texto-imagen en hardware de bajo consumo antes de invertir en un despliegue mayor.
- Evaluación de la cadena RKLLM: usar este artefacto como referencia para medir latencia, consumo de RAM y calidad de cuantización en RK3588 antes de convertir otros modelos.
- Docencia y experimentación: estudiar el efecto de la cuantización W8A8 G512 frente a W8A8 plano en la calidad de generación sobre hardware embebido.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones del autor en placa RK3588 (RKLLM Runtime 1.3.1, driver RKNPU 0.9.8, tres núcleos NPU, `embed_flash=1`):

| Metrica | Valor |
|---|---|
| Throughput (contexto de 2.048 tokens) | 2,31 tokens/s (mediana de tres generaciones de 128 tokens tras calentamiento de 32) |
| RAM al arranque (sobre inactivo) | 10,23 GB |
| RAM estable (sobre inactivo) | 10,26 GB |
| Codificador visual cargado durante el benchmark | Sí |
| Prompt cercano a la ventana completa (~14.500 palabras) | Timeout a los 300 s; calidad y latencia de ventana completa no verificadas |
| Prueba aritmética (thinking desactivado) | Respuesta correcta (`4`) |
| Prueba factual (thinking desactivado) | Respuesta correcta (`Paris`) |
| Prueba de imagen 448 × 448 | Descripción relevante |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 (también se menciona RK3576 en el ecosistema reComputer AI Lab, pero los ficheros publicados son solo para RK3588).
- RAM: unos 10,2 GB por encima del estado inactivo con el codificador visual cargado; el tamaño de fichero (9,53 GiB el modelo de lenguaje, 0,89 GiB el codificador) no equivale a la RAM total en ejecución.
- Runtime: RKLLM Runtime 1.3.1 y driver RKNPU 0.9.8; tres núcleos NPU; `embed_flash=1`.
- Servidor: se requiere un servidor RKLLM 1.3.1 con manejo del formato ChatML de Qwen3.5; el código del servidor no se incluye en el repositorio.
- No cabe en GPU de consumo convencional: los artefactos `.rkllm` y `.rknn` están compilados para NPU Rockchip, no para CUDA ni ROCm.
- Opciones de despliegue: RKLLM Toolkit 1.3.1 y el runtime RKLLM; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,31 tokens/s en contexto de 2.048 tokens; los prompts cercanos a la ventana completa pueden superar los 300 s de timeout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RKLLM (esta ficha) | 9B | 16.384 | `.rkllm` + `.rknn`, NPU RK3588 | Apache-2.0 | 2,31 tokens/s en RK3588; multimodal texto-imagen |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors, GPU | Apache-2.0 | Modelo de referencia sin cuantizar; requiere GPU |
| Mojo24x7/Qwen3.5-9B-HighIQ-rkllm-rk3588 | 9B | no disponible | `.rkllm`, RK3588 | no disponible | Build comunitario citado como referencia; reportó EOS prematuro en su variante |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 2,31 tokens/s limita su uso a tareas interactivas ligeras o por lotes, no a chat en tiempo real.
- Ventana completa no verificada: un prompt de ~14.500 palabras agotó el timeout de 300 s; no hay garantías de calidad ni latencia cerca del límite de 16K.
- Calibración solo en inglés: la cuantización se calibró con muestras inglesas de imagen y texto; el rendimiento en otros idiomas puede degradarse.
- Riesgo de deriva de idioma y repeticiones con cuantizaciones W8A8 planas; el export G512 es el único validado en placa para este checkpoint.
- Posible EOS prematuro: comprobar el token EOS emitido y el límite de tokens solicitado antes de modificar la cuantización o usar `ignore_eos_token`.
- Dependencia de un servidor específico: se necesita un servidor RKLLM 1.3.1 con manejo de ChatML de Qwen3.5; el código no se incluye y el modelo no está registrado en el catálogo público de `rkllm-docker`.
- Revisión del checkpoint base no registrada: no se puede garantizar la correspondencia exacta con una revisión concreta de Qwen/Qwen3.5-9B.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse los términos de la licencia del modelo base y de las herramientas RKLLM de Rockchip.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido en esta conversión.
- Sesgos del modelo base no documentados en esta ficha; al ser una conversión, hereda los del checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/Qwen3.5-9B-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit RKLLM de Rockchip: https://github.com/airockchip/rknn-llm
- Notas comunitarias de conversión (Mojo24x7): https://huggingface.co/Mojo24x7/Qwen3.5-9B-HighIQ-rkllm-rk3588
- reComputer AI Lab (modelos y guías para RK3588): https://sensecraft.seeed.cc/ai-lab/en/models?device=rk3588
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
