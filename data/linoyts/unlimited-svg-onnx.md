# linoyts/Unlimited-SVG-ONNX

## Resumen

Unlimited-SVG-ONNX es la conversión a formato ONNX del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Baidu que convierte imágenes en gráficos vectoriales SVG estructurados y editables. Esta versión, publicada por el usuario linoyts, tiene como objetivo permitir la ejecución del modelo directamente en el navegador mediante Transformers.js y WebGPU, sin necesidad de servidores ni infraestructura de GPU en la nube.

El modelo emplea una arquitectura basada en LLaVA (vision encoder más decoder de lenguaje), tal como indican las etiquetas del repositorio, y se distribuye con cuantización mixta (fp16 para el codificador visual y q4f16 para el decoder y los embeddings) para reducir el peso y hacer viable la inferencia en el navegador. El repositorio ocupa 6,4 GB.

Su relevancia radica en la combinación de vectorización de imágenes de alta calidad con un despliegue 100% local en el cliente, lo que abre casos de uso en herramientas de diseño, edición gráfica web y procesamiento de imágenes con privacidad por diseño. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (vision encoder + decoder de lenguaje), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (vision_encoder), q4f16 (embed_tokens, decoder_model_merged) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (Transformers.js) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base baidu/Unlimited-SVG sigue una arquitectura de tipo LLaVA, con un codificador visual que procesa la imagen de entrada y un decoder de lenguaje autorregresivo que genera la secuencia SVG como texto. La imagen se redimensiona y rellena (padding) hasta un lienzo cuadrado de 2048 x 2048 píxeles, y el SVG resultante se dibuja sobre esa misma superficie.

Esta versión ONNX no aporta información sobre el proceso de entrenamiento del modelo original: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión a ONNX aplica cuantización mixta para permitir la ejecución en WebGPU, con el codificador visual en fp16 y el resto de componentes en q4f16. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Conversión de imágenes raster a SVG vectorial estructurado y editable.
- Generación de código SVG como salida de texto a partir de una entrada de imagen y un prompt.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Ejecución local en el navegador mediante Transformers.js y WebGPU.
- Decodificación determinista (do_sample: false) o estocástica (do_sample: true con temperatura 0,5-0,8) según el tipo de imagen.
- Generación de hasta 8192 tokens nuevos por invocación.
- Soporte de streaming de tokens mediante TextStreamer.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Vectorización de logotipos en herramientas de diseño web: el usuario sube un logotipo raster y el modelo devuelve un SVG editable que puede insertarse directamente en un editor vectorial en el navegador, sin enviar la imagen a un servidor.
- Conversión de iconos e ilustraciones en aplicaciones de edición gráfica: al ejecutarse en WebGPU local, permite previsualizar el SVG generado en tiempo real dentro de la propia aplicación.
- Digitalización de diagramas y esquemas técnicos: el modelo redibuja diagramas de flujo o esquemas como SVG estructurado, facilitando su posterior edición y escalado sin pérdida.
- Herramientas de accesibilidad y documentación: conversión de capturas e infografías a vectores que pueden reescalarse y modificarse para distintos formatos de publicación.
- Procesamiento con privacidad por diseño: al ejecutarse 100% en el navegador, es adecuado para imágenes sensibles (documentos, material médico, diseños confidenciales) que no deben salir del dispositivo del usuario.
- Aplicaciones web sin backend de GPU: permite ofrecer funcionalidad de vectorización en sitios estáticos o aplicaciones de escritorio basadas en web, reduciendo costes de infraestructura.
- Generación de assets vectoriales para prototipado rápido: diseñadores que necesitan convertir bocetos o fotos de referencia en SVG base para refinar posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6,4 GB, aunque la cuantización q4f16 del decoder y los embeddings reduce el peso efectivo en memoria respecto a los pesos completos.
- El codificador visual se carga en fp16, por lo que requiere memoria adicional para el procesamiento de imágenes de 2048 x 2048.
- Diseñado para ejecutarse en el navegador sobre WebGPU; requiere un navegador con soporte de WebGPU (Chrome/Edge recientes) y una GPU compatible.
- No se especifican GPU concretas (A100, H100, RTX 4090) en la información disponible.
- El despliegue previsto es Transformers.js en el cliente; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI para esta exportación ONNX.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| linoyts/Unlimited-SVG-ONNX | LLaVA (ONNX) | no disponible | MIT | Navegador (Transformers.js/WebGPU) |
| baidu/Unlimited-SVG | LLaVA | no disponible | no disponible | Servidor (formato original) |
| Alternativas de vectorizacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otros modelos de vectorización de imágenes en cuanto a parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni de sus datos de entrenamiento.
- Riesgo de alucinación: como modelo generativo de texto, puede producir SVG mal formados o con elementos inexistentes respecto a la imagen de entrada.
- Las imágenes con transparencia deben componerse sobre fondo blanco antes de procesarlas, según indica la model card.
- La imagen se redimensiona y rellena a 2048 x 2048, lo que puede degradar detalles en imágenes con relaciones de aspecto muy distintas.
- No se especifican los idiomas soportados; el prompt de ejemplo está en inglés.
- Licencia MIT, lo que permite uso comercial, pero se recomienda verificar la licencia del modelo base baidu/Unlimited-SVG.
- El rendimiento depende de la GPU del cliente y del soporte de WebGPU del navegador; puede no funcionar en dispositivos o navegadores sin WebGPU.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan limitaciones específicas de contexto ni de longitud de salida más allá del máximo de 8192 tokens nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linoyts/Unlimited-SVG-ONNX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Demo online (WebGPU): https://huggingface.co/spaces/linoyts/Unlimited-SVG-WebGPU
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Paquete NPM de Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
