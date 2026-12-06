# HanzoHuang/Qwen3.5-9B-RKLLM

## Resumen

Qwen3.5-9B-RKLLM es una conversión del modelo multimodal Qwen/Qwen3.5-9B de Alibaba Qwen al formato RKLLM propietario de Rockchip, realizada por el usuario HanzoHuang. El objetivo no es otro que permitir la inferencia local del modelo sobre la NPU integrada en las placas Rockchip RK3588, un SoC de bajo consumo habitual en dispositivos de borde, cajas industriales y mini-PC. El repositorio incluye dos artefactos separados: el modelo de lenguaje cuantizado y un codificador visual en formato RKNN para entrada de imágenes.

La conversión se ha realizado con RKLLM Toolkit 1.3.1 y emplea cuantización W8A8 agrupada en bloques de 512 pesos (G512), con una exportación de contexto de 16.384 tokens. El modelo base Qwen3.5-9B es un transformer multimodal de aproximadamente 9.000 millones de parámetros que acepta texto e imagen y produce texto; aquí hereda la licencia Apache-2.0 del original.

La relevancia de esta ficha es acotada pero concreta: no se trata de un modelo nuevo ni de un fine-tune, sino de un artefacto de despliegue para hardware específico. Su interés radica en demostrar que un modelo multimodal de 9B puede ejecutarse en una NPU de 6 TOPS como la del RK3588, a costa de un throughput muy bajo (2,31 tokens/s medidos) y de un runtime que aún no está integrado en el catálogo público de despliegue de Rockchip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la del Qwen3.5-9B base); artefacto convertido a RKLLM |
| Parametros totales | ~9.000 millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no consta que el base sea MoE) |
| Longitud de contexto | 16.384 tokens (exportación); benchmark realizado con contexto de 2.048 tokens |
| Tipos de cuantizacion | W8A8_G512 (pesos y activaciones a 8 bits, grupos de 512 pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .rkllm (modelo de lenguaje) y .rknn (codificador visual) |
| Tamano del modelo de lenguaje | 10.234.453.748 bytes (9,53 GiB) |
| Tamano del codificador visual | 955.398.641 bytes (0,89 GiB), entrada 448 × 448 |
| Hardware objetivo | Rockchip RK3588 (3 núcleos NPU) |
| Runtime requerido | RKLLM Runtime 1.3.1, RKNPU driver 0.9.8 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal desarrollado por Alibaba Qwen que procesa entradas de texto e imagen y genera texto. Esta ficha no dispone de los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que no se pueden aportar cifras al respecto. La conversión aquí publicada no modifica los pesos de forma sustancial: aplica cuantización W8A8 agrupada en bloques de 512 pesos sobre el modelo de lenguaje y exporta el codificador visual a formato RKNN con resolución de entrada de 448 × 448.

La innovación técnica del artefacto es de despliegue, no de modelado: se separa el modelo de lenguaje y el codificador visual en dos ficheros independientes que se combinan solo cuando hay entrada de imagen, y se activa `embed_flash=1` para reducir el consumo de memoria en la NPU. La exportación se ha validado con tres núcleos NPU del RK3588 y un contexto de ejecución de 16.384 tokens, aunque el propio autor advierte que la calidad y la latencia con la ventana completa no están verificadas: una petición cercana al límite de ventana (unas 14.500 palabras) agotó el tiempo de espera de 300 segundos.

## Capacidades

- Generación de texto a partir de prompts de texto, con el modelo de lenguaje en formato RKLLM.
- Entrada de imagen y salida de texto (image-text-to-text), siempre que se cargue también el codificador visual RKNN de 448 × 448.
- Razonamiento básico y respuesta a preguntas factuales: en las pruebas del autor, con el modo de razonamiento desactivado, el modelo devolvió `4` en una comprobación aritmética y `Paris` en una comprobación factual.
- Descripción de imágenes: una petición con una imagen de 448 × 448 devolvió una descripción relevante de un astronauta y la Tierra.
- Modo de razonamiento (thinking) desactivable; el autor menciona explícitamente pruebas "with thinking disabled", lo que implica que el modelo base soporta etiquetas think.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Inferencia multimodal en dispositivos de borde: el par de ficheros RKLLM + RKNN permite ejecutar un modelo de 9B con entrada de imagen en una placa RK3588 sin GPU dedicada, útil en kioscos, cámaras inteligentes o terminales industriales con requisitos de privacidad estrictos.
- Descripción de imágenes en local: con el codificador visual de 448 × 448 se pueden generar descripciones de fotografías o capturas para sistemas de accesibilidad o catalogación, sin enviar datos a la nube.
- Asistente de texto en caja industrial: el modelo de lenguaje por sí solo (sin el codificador visual) sirve para responder consultas textuales con un contexto de hasta 16.384 tokens, adecuado para manuales técnicos o documentación de producto embebida.
- Prototipado de asistentes conversacionales en hardware Rockchip: el artefacto permite validar flujos de conversación multi-turno en placas RK3588 antes de decidir si se migra a un servidor con GPU, gracias a que reproduce el comportamiento del Qwen3.5-9B original.
- Verificación de pipelines de conversión: sirve como referencia para equipos que quieran convertir otros modelos Qwen al formato RKLLM, ya que documenta la cuantización W8A8_G512, el contexto de 16K y los parámetros de runtime (`embed_flash=1`, driver 0.9.8).
- Procesamiento de documentos con imagen y texto: combinando ambos ficheros se pueden extraer respuestas a partir de capturas o escaneos de baja resolución (448 × 448), útil en digitalización de formularios o tickets en dispositivos sin conectividad.
- Evaluación de latencia en NPU: el benchmark publicado (2,31 tokens/s con contexto de 2.048) permite dimensionar si este hardware cumple los requisitos de un caso de uso concreto antes de invertir en él.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de despliegue en placa RK3588:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput | 2,31 tokens/s | Contexto de ejecución de 2.048 tokens; mediana de tres generaciones nativas de 128 tokens tras un calentamiento de 32 tokens; codificador visual cargado |
| RAM de arranque | 10,23 GB | Por encima del estado inactivo |
| RAM estable | 10,26 GB | Por encima del estado inactivo |
| Tiempo de espera agotado | 300 s | Prompt cercano al límite de ventana (~14.500 palabras) |
| Prueba aritmética | `4` | Modo thinking desactivado |
| Prueba factual | `Paris` | Modo thinking desactivado |
| Descripción de imagen | relevante (astronauta y Tierra) | Imagen 448 × 448 |

## Requisitos de hardware

- VRAM/RAM: el modelo de lenguaje ocupa 9,53 GiB en disco y el codificador visual 0,89 GiB; el consumo medido en placa es de 10,23 GB al arrancar y 10,26 GB en estado estable por encima del inactivo, por lo que se necesita al menos 12 GB de RAM disponible en el sistema.
- GPU: no aplica; el artefacto está diseñado para la NPU del Rockchip RK3588 (3 núcleos). No es ejecutable en A100, H100 ni RTX 4090 con el runtime RKLLM.
- Consumer GPU: no. El formato .rkllm/.rknn es específico de Rockchip y no se puede cargar en CUDA.
- Placas compatibles: RK3588 (validado). El autor menciona RK3576 en el contexto de reComputer AI Lab, pero la validación de este artefacto es solo para RK3588.
- Opciones de despliegue: servidor RKLLM 1.3.1 con manejo de ChatML de Qwen3.5 (código no incluido en el repositorio); RKNPU driver 0.9.8; `embed_flash=1`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,31 tokens/s medidos con contexto de 2.048 tokens; con la ventana completa de 16K la latencia no está verificada y una petición cercana al límite agotó 300 segundos de espera.
- Estado de despliegue: el autor indica que esta release no está registrada en el catálogo público de `rkllm-docker` y que el runtime público actual no incluye el manejo de ChatML de Qwen3.5, por lo que no hay comando Docker específico disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RKLLM (este) | ~9B | 16.384 | .rkllm + .rknn / NPU RK3588 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | safetensors / GPU | Apache-2.0 | Hugging Face (oficial) |
| Otras conversiones RKLLM de Qwen | no disponible | no disponible | .rkllm / NPU RK3588 | según base | catálogo rkllm-docker |

La comparación directa con el modelo base es la más informativa: el original conserva toda la precisión y puede ejecutarse en GPU con frameworks estándar, mientras que esta conversión pierde precisión por la cuantización W8A8 y queda atada al hardware Rockchip, a cambio de un consumo energético muy inferior y de la posibilidad de funcionar sin GPU. No se dispone de datos de benchmarks del base en esta información, por lo que no se puede cuantificar la pérdida de calidad.

## Limitaciones y advertencias

- Rendimiento muy bajo: 2,31 tokens/s con contexto de 2.048 tokens hace inviable el uso interactivo en tiempo real para generaciones largas.
- Ventana completa no verificada: el autor reconoce que la calidad y la latencia con 16.384 tokens no están comprobadas y que una petición cercana al límite agotó el tiempo de espera de 300 segundos.
- Dependencia de un servidor no publicado: se requiere un servidor RKLLM 1.3.1 con manejo de ChatML de Qwen3.5 cuyo código no está incluido en el repositorio; el runtime público actual no lo incorpora.
- Sin comando de despliegue listo: la release no está registrada en el catálogo de `rkllm-docker`, por lo que la puesta en marcha exige trabajo adicional.
- Cuantización W8A8: la pérdida de precisión respecto al modelo original no está cuantificada; no hay benchmarks que la midan.
- Revisión del checkpoint base no registrada: el autor no anotó la revisión del snapshot de Qwen/Qwen3.5-9B usada en la conversión, lo que dificulta la reproducibilidad.
- Idiomas no declarados: la model card no especifica cobertura lingüística; el comportamiento multilingüe del base no está garantizado en esta conversión.
- Sesgos y alucinaciones: no hay información específica en la model card; al heredar el comportamiento del modelo base, cabe esperar los sesgos y alucinaciones propios de un LLM de su familia, no evaluados aquí.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de las herramientas RKLLM de Rockchip, que pueden tener condiciones adicionales.
- Artefacto con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/Qwen3.5-9B-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Organización Qwen en Hugging Face: https://huggingface.co/Qwen
- Toolkit RKLLM de Rockchip: https://github.com/airockchip/rknn-llm
- reComputer AI Lab (modelos y guías para RK3588): https://sensecraft.seeed.cc/ai-lab/en/models?device=rk3588
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
