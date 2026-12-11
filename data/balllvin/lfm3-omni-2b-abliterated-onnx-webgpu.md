# balllvin/LFM3-Omni-2B-abliterated-ONNX-WebGPU

## Resumen

LFM3-Omni-2B-abliterated-ONNX-WebGPU es una conversión al formato ONNX optimizada para WebGPU del modelo multimodal LFM3-Omni-2B-abliterated, una variante "abliterated" (con los mecanismos de rechazo atenuados o eliminados) del modelo LFM3-Omni de 2B parámetros desarrollado originalmente por Liquid AI. La conversión la publica el usuario balllvin y su objetivo es permitir la inferencia del modelo directamente en el navegador mediante onnxruntime-web y WebGPU, sin necesidad de servidores ni infraestructura GPU dedicada.

El modelo base pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación), que emplea arquitecturas híbridas propias de Liquid AI. Al tratarse de un modelo "Omni", incorpora capacidades multimodales de entrada imagen-texto, lo que se refleja en el pipeline image-text-to-text. La cuantización aplicada es q4f16, es decir, pesos en 4 bits con activaciones en FP16, lo que reduce el tamaño del repositorio hasta 1,6 GB y lo hace viable para ejecución en el navegador.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos multimodales de 2B parámetros completamente en el cliente mediante WebGPU, un patrón que interesa a desarrolladores de aplicaciones web que quieren privacidad de datos, latencia baja y ausencia de costes de servidor. La licencia lfm1.0 y el acceso restringido (gated) condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni de Liquid AI; arquitectura híbrida según la familia LFM3) |
| Parametros totales | 2B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (4 bits de pesos, FP16 en activaciones) |
| Idiomas soportados | inglés (tag `en`); resto no disponible |
| Licencia | lfm1.0 (etiquetada como `license:other` en la model card) |
| Formato de pesos | ONNX (onnxruntime / onnxruntime-web, WebGPU) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. El modelo deriva de LFM3-Omni, de la familia Liquid Foundation Models de Liquid AI, que en generaciones anteriores ha combinado capas convolucionales y de atención en diseños híbridos; sin embargo, no se confirma en la información disponible la composición exacta de esta variante de 2B. La etiqueta `custom_code` indica que la conversión ONNX requiere código personalizado para su carga y ejecución.

El proceso de "abliteration" consiste en modificar los pesos del modelo para eliminar o atenuar la dirección de rechazo aprendida durante el ajuste por preferencias (RLHF/DPO), de modo que el modelo responde a peticiones que el original rechazaría. No se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni los detalles del proceso de abliteración aplicado por balllvin.

La conversión a ONNX con cuantización q4f16 y destino WebGPU implica una optimización específica para ejecución en navegador: pesos en 4 bits para minimizar el tamaño de descarga y activaciones en FP16 para mantener compatibilidad con los shaders de WebGPU. No se detallan innovaciones adicionales como decodificación especulativa o atención lineal en esta variante.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto: acepta imágenes junto con texto (pipeline `image-text-to-text`).
- Ejecución en navegador mediante onnxruntime-web y WebGPU, sin backend servidor.
- Capacidades de razonamiento y generación propias del modelo base LFM3-Omni de 2B, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el tag `en`; resto no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional en el navegador con privacidad total: al ejecutarse íntegramente en el cliente mediante WebGPU, ninguna conversación ni imagen del usuario sale del dispositivo, lo que resulta adecuado para aplicaciones de salud, finanzas personales o entornos corporativos con requisitos estrictos de confidencialidad.
- Descripción y análisis de imágenes en aplicaciones web: el pipeline image-text-to-text permite subir una imagen y obtener una descripción o respuesta contextual sin enviarla a un servidor, útil en herramientas de accesibilidad o catalogación de fotos.
- Prototipado rápido de demos interactivas: con 1,6 GB de pesos cuantizados, un desarrollador puede desplegar una demo estática en Hugging Face Spaces o en una web propia sin aprovisionar GPUs.
- Aplicaciones offline o de baja conectividad: una vez descargado el modelo, la inferencia no requiere red, lo que habilita asistentes en entornos con conectividad intermitente.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparándolo con el modelo base original en tareas de evaluación de seguridad.
- Educación y experimentación con WebGPU: sirve como referencia técnica para desarrolladores que quieran aprender a convertir y ejecutar modelos multimodales en ONNX con WebGPU.
- Moderación y filtrado en cliente: combinado con reglas propias, puede usarse para clasificar contenido localmente antes de enviarlo a un servicio externo, aunque su tamaño de 2B limita la calidad frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,6 GB en q4f16; en ejecución en navegador se recomienda al menos 2-3 GB de memoria de GPU disponible para pesos, buffers de activación y contexto.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable (Chrome/Edge en Windows, macOS con Metal, Android con Vulkan). Para escritorio, GPUs integradas modernas o dedicadas tipo RTX 3060 en adelante ofrecen margen suficiente; para servidor, A100/H100 no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo recientes con WebGPU; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: onnxruntime-web con WebGPU (principal), onnxruntime nativo para escritorio/servidor, y potencialmente conversiones adicionales a otros runtimes no documentadas.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|---|
| LFM3-Omni-2B-abliterated-ONNX-WebGPU | 2B | no disponible | imagen-texto | ONNX q4f16 | lfm1.0 (gated) | Sí, WebGPU |
| LFM3-Omni-2B-abliterated (base) | 2B | no disponible | imagen-texto | safetensors (presumible) | lfm1.0 | No directamente |
| Modelos ONNX WebGPU de 2-3B de la comunidad (p. ej. conversiones de SmolVLM o Qwen2-VL) | 2-3B | variable | imagen-texto | ONNX | variable | Sí |

No se dispone de datos de rendimiento comparativo en la información proporcionada. Las alternativas citadas son orientativas por categoría y no se han verificado sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia lfm1.0: conviene revisar sus términos antes de cualquier uso comercial; la model card la etiqueta como `license:other`, lo que puede implicar restricciones adicionales.
- Variante abliterated: se han atenuado los mecanismos de rechazo, por lo que el modelo puede generar contenido que el original bloquearía; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: inherente a un modelo de 2B parámetros; la calidad factual será inferior a modelos mayores.
- Idiomas: el tag solo declara inglés; el rendimiento en castellano no está garantizado.
- Contexto: no se documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones con conversaciones largas.
- Compatibilidad WebGPU: requiere navegadores y drivers con soporte WebGPU estable; el comportamiento puede variar entre plataformas.
- Código personalizado (`custom_code`): la carga del modelo puede requerir código específico del autor, lo que añade complejidad de integración y riesgo de mantenimiento.
- Trazabilidad limitada: el autor de la conversión es un usuario individual, no el desarrollador original; no hay garantías de soporte ni de actualizaciones.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-abliterated-ONNX-WebGPU
- Modelo base de la conversión: https://huggingface.co/balllvin/LFM3-Omni-2B-abliterated
- Liquid AI (desarrollador original de la familia LFM): https://www.liquid.ai/
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Especificación WebGPU: https://www.w3.org/TR/webgpu/
