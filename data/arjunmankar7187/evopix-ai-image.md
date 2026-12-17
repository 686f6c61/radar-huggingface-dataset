# arjunmankar7187/evopix-ai-image

## Resumen

evopix-ai-image es una conversión a ONNX de 8 bits del modelo de difusión de imágenes epiCRealism (creado por epinikion y publicado originalmente en Civitai), con el adaptador LCM-LoRA de Latent Consistency fusionado en los pesos. El repositorio lo mantiene el usuario arjunmankar7187 y está pensado para ejecutarse en dispositivo (on-device) dentro de la aplicación Android Evopix, no como un modelo de lenguaje.

Técnicamente es un modelo de difusión de texto a imagen derivado de la familia Stable Diffusion 1.5, cuantizado a 8 bits y exportado al formato ONNX para inferencia en hardware móvil. La fusión de LCM-LoRA reduce el número de pasos de muestreo necesarios, lo que resulta clave para la latencia en un teléfono. El repositorio ocupa 2,6 GB y no presenta descargas ni interacciones en el momento de la consulta.

Su relevancia es acotada: se trata de un artefacto de despliegue específico de una aplicación, sin documentación técnica detallada ni métricas publicadas, por lo que su interés principal es como ejemplo de pipeline de conversión (checkpoint SD 1.5 + LoRA de consistencia latente → ONNX 8 bits) para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto a imagen (familia Stable Diffusion 1.5, con U-Net + VAE + codificador de texto) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; longitud de prompt no disponible) |
| Tipos de cuantizacion | 8 bits (pesos comprimidos a 8 bit), formato ONNX |
| Idiomas soportados | No disponible (los prompts de Stable Diffusion 1.5 funcionan mejor en inglés) |
| Licencia | CreativeML OpenRAIL-M, con Attachment A y Attachment B del creador original |
| Formato de pesos | ONNX (8 bits) |

## Arquitectura y entrenamiento

El modelo es una conversión de epiCRealism, un checkpoint de la familia Stable Diffusion 1.5 orientado a fotorrealismo, al que se le ha fusionado el adaptador LCM-LoRA de Latent Consistency (versión para SD 1.5). La fusión de LCM-LoRA permite generar imágenes con muy pocos pasos de denoising (típicamente entre 4 y 8), lo que reduce el coste computacional frente a los 20-50 pasos habituales de un sampler estándar.

Posteriormente, los pesos se convirtieron a ONNX y se comprimieron a 8 bits para su ejecución en dispositivo en la aplicación Android Evopix. No se dispone de información sobre el dataset de entrenamiento original de epiCRealism, el número de tokens o imágenes utilizadas, ni sobre procesos de ajuste adicionales (RLHF, DPO u otros), ya que la model card no los documenta. Tampoco se detalla el esquema exacto de cuantización (por ejemplo, si es cuantización dinámica de pesos o estática con calibración) ni el runtime de inferencia empleado en Android (ONNX Runtime Mobile, NNAPI, etc.).

## Capacidades

- Generación de imágenes a partir de descripciones textuales (texto a imagen) con estética fotorrealista heredada de epiCRealism.
- Muestreo acelerado mediante LCM-LoRA fusionado: generación con pocos pasos, adecuada para dispositivos con recursos limitados.
- Ejecución local en Android mediante ONNX en 8 bits, sin necesidad de conexión a servidores externos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües no documentadas; se recomienda usar prompts en inglés por la base SD 1.5.
- No dispone de modo de razonamiento (thinking), visión de entrada, audio ni otras modalidades.

## Casos de uso

- Generación de imágenes en la app Evopix para Android: el modelo está empaquetado en ONNX 8 bits precisamente para ejecutarse en el dispositivo, de modo que la app puede crear imágenes sin depender de una API en la nube y sin coste por inferencia.
- Creación de avatares o retratos fotorrealistas en móvil: la base epiCRealism está orientada a realismo fotográfico, por lo que encaja en funciones de perfil o retrato generado dentro de una app de consumo.
- Funciones de edición creativa con latencia baja: al incorporar LCM-LoRA, el modelo permite iterar con pocos pasos de muestreo, lo que facilita previsualizaciones rápidas mientras el usuario ajusta el prompt.
- Prototipado de pipelines de conversión SD 1.5 a ONNX 8 bits: el repositorio sirve como referencia práctica para equipos que quieran replicar el flujo (checkpoint + LCM-LoRA → ONNX → cuantización 8 bits) en otras apps móviles.
- Aplicaciones sin conectividad: al ejecutarse localmente, puede usarse en escenarios offline donde no hay acceso a servicios de generación de imágenes en la nube.
- Demostraciones educativas de inferencia on-device: útil para ilustrar el coste y las limitaciones de ejecutar modelos de difusión en hardware móvil con cuantización de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,6 GB en disco y los pesos están en 8 bits, por lo que el consumo de memoria en ejecución será del orden de unos pocos GB, dependiendo del runtime y de las resoluciones de imagen.
- GPU recomendadas: no disponible. El destino declarado es hardware móvil Android con ONNX, no GPU de servidor.
- Compatibilidad con GPU de consumo: no documentada; al ser un modelo ONNX 8 bits, podría ejecutarse en GPUs de consumo mediante ONNX Runtime, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (incluida la variante Mobile para Android); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput estimados: no disponibles. La inclusión de LCM-LoRA sugiere inferencia con pocos pasos, pero no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evopix-ai-image | Difusión texto a imagen (SD 1.5 + LCM-LoRA, ONNX 8 bits) | No disponible | No aplica | CreativeML OpenRAIL-M (+ Attachment B) | Hugging Face (0 descargas) |
| emilianJR/epiCRealism | Difusión texto a imagen (SD 1.5) | No disponible | No aplica | CreativeML OpenRAIL-M | Hugging Face (modelo base) |
| latent-consistency/lcm-lora-sdv1-5 | Adaptador LoRA para SD 1.5 | No disponible | No aplica | No disponible en la información | Hugging Face (adaptador) |
| Stable Diffusion 1.5 (CompVis) | Difusión texto a imagen | No disponible | No aplica | CreativeML OpenRAIL-M | Hugging Face |

La comparativa se limita a los artefactos citados en la model card; no hay datos de rendimiento que permitan comparar calidad de imagen entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos de difusión de la familia SD 1.5 heredan sesgos de sus datos de entrenamiento, pero no se detallan aquí.
- Riesgo de alucinación: no aplica en el sentido de texto; sí existe riesgo de artefactos visuales y de imágenes que no reflejen fielmente el prompt, especialmente con cuantización de 8 bits y pocos pasos de muestreo.
- Limitaciones de contexto o idioma: no hay datos; los prompts en inglés son la opción recomendada por la base SD 1.5.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso descritas en su Attachment A, y el creador original añade un Attachment B; cualquier uso o redistribución debe respetar ambas. Es imprescindible revisar estas cláusulas antes de un uso comercial.
- Caveats para producción: el repositorio no tiene descargas ni likes, no incluye pipeline declarado ni documentación de rendimiento; la cuantización a 8 bits puede degradar la calidad de imagen frente al checkpoint original; no se especifica el runtime ONNX ni la versión de la app Evopix que lo utiliza.

## Enlaces

- Hugging Face: https://huggingface.co/arjunmankar7187/evopix-ai-image
- Modelo base epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- epiCRealism en Civitai: https://civitai.com/models/25694
- LCM-LoRA SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Licencia del creador (Attachment B): https://civitai.com/models/license/119609
