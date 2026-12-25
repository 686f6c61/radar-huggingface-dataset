# balllvin/LFM3-1.7B-Abliterated-ONNX-WebGPU

## Resumen

LFM3-1.7B-Abliterated-ONNX-WebGPU es una exportación a ONNX del modelo LFM3 de 1.7 mil millones de parámetros, en su variante "abliterated" (con las direcciones de rechazo suprimidas) y cuantizada para ejecutarse en navegador mediante ONNX Runtime Web con el backend WebGPU. Lo publica el usuario balllvin en Hugging Face como derivado de su propio checkpoint NVFP4 del mismo modelo, con el objetivo de habilitar inferencia local en cliente sin servidor.

El interés de esta ficha radica en que combina tres decisiones poco habituales: la eliminación del comportamiento de rechazo por "abliteration", la cuantización NVFP4 del checkpoint intermedio y, finalmente, la exportación a ONNX Runtime Web para aprovechar WebGPU en el navegador. El repositorio ocupa 1,4 GB y se distribuye bajo la licencia LFM 1.0 con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo.

No hay información pública sobre el proceso de entrenamiento, los datos utilizados ni evaluaciones de rendimiento en la model card, por lo que las secciones técnicas se limitan a lo verificable en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, según el identificador del modelo); detalles internos no disponibles |
| Parametros totales | 1.700 millones (1.7B, según el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en el checkpoint base; cuantizacion ONNX específica para WebGPU no detallada |
| Idiomas soportados | Inglés (etiqueta `en`); resto no disponible |
| Licencia | LFM 1.0 (campo `license: other`, acceso restringido) |
| Formato de pesos | ONNX (`onnxruntime`, `onnxruntime-web`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 1.7B parámetros de la familia LFM3, según el identificador y las etiquetas del repositorio. El checkpoint publicado es una conversión a ONNX de un checkpoint previo del mismo autor denominado LFM3-1.7B-Abliterated-NVFP4, que a su vez aplica la técnica de "abliteration" sobre el modelo LFM3 original. La abliteration consiste en modificar los pesos de las direcciones de activación asociadas al rechazo para reducir la probabilidad de respuestas negativas del modelo; no se documenta en esta ficha el método exacto empleado ni el impacto sobre capacidades.

La exportación a ONNX está orientada a `onnxruntime-web` con backend WebGPU, lo que permite ejecutar el modelo en el navegador del usuario aprovechando la GPU cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye `custom_code`, lo que indica que la carga requiere código personalizado más allá del pipeline estándar.

## Capacidades

- Generación de texto conversacional en inglés (etiquetas `text-generation` y `conversational`).
- Razonamiento y generación de código: capacidades habituales de la familia LFM3, aunque no se documentan en la model card.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU, sin servidor backend.
- Inferencia local en cliente, con los datos de la conversación permaneciendo en el dispositivo.
- Comportamiento de rechazo reducido por abliteration (comportamiento observado en la técnica, no evaluado en esta publicación).
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional embebido en una aplicación web: el modelo se carga en el navegador y se ejecuta con WebGPU, de modo que las conversaciones no requieren enviar datos a un servidor externo.
- Prototipado de funcionalidades de IA en páginas estáticas: al ser un ONNX de 1,4 GB, puede desplegarse desde un CDN y ejecutarse sin infraestructura de backend.
- Herramientas de privacidad en entornos regulados: al mantener la inferencia en el cliente, se reduce la exposición de datos sensibles en tránsito y en servidores.
- Aplicaciones de escritorio o PWA: el mismo paquete ONNX puede reutilizarse en entornos de escritorio con ONNX Runtime nativo o en una PWA con WebGPU.
- Experimentos de investigación sobre abliteration: permite evaluar en un modelo pequeño cómo afecta la supresión de direcciones de rechazo a la calidad conversacional y a la seguridad.
- Educación y demostraciones sin coste de servidor: el modelo se puede distribuir en un repositorio gated y cargarse en demos interactivas para mostrar inferencia local en el navegador.
- Evaluación comparativa de cuantizaciones: sirve como caso de estudio de la cadena NVFP4 → ONNX WebGPU en un modelo de 1.7B, midiendo latencia y calidad frente a versiones en otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,4 GB, lo que da una estimación aproximada de 1,4 GB de memoria de dispositivo para los pesos; no se detalla la cuantización exacta del ONNX ni la memoria adicional de activaciones.
- GPU recomendadas: cualquiera con soporte WebGPU en navegador (Chrome, Edge o navegadores basados en Chromium con WebGPU habilitado); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: por el tamaño del repositorio, es previsible que quepa en GPU de consumo recientes con WebGPU, pero no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) en navegador, y ONNX Runtime nativo en otros entornos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-ONNX-WebGPU | 1.7B | No disponible | ONNX (WebGPU) | LFM 1.0 | Gated |
| LFM3-1.7B-Abliterated-NVFP4 (checkpoint base del autor) | 1.7B | No disponible | NVFP4 | No disponible | No disponible |
| LFM3 1.7B original (familia) | 1.7B | No disponible | No disponible | LFM 1.0 | No disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration puede degradar el comportamiento de seguridad del modelo y aumentar la probabilidad de respuestas dañinas; no se documenta una evaluación de seguridad en esta publicación.
- El modelo está etiquetado únicamente para inglés (`en`); no hay evidencia de calidad en otros idiomas.
- El riesgo de alucinación es propio de un modelo de 1.7B parámetros; no se aportan evaluaciones al respecto.
- La licencia LFM 1.0 y el acceso restringido (gated) imponen condiciones que deben revisarse antes de cualquier uso comercial; el uso en producción requiere aceptar dichas condiciones.
- La ejecución en navegador con WebGPU depende del soporte del navegador y del dispositivo del usuario, y la cuantización ONNX puede introducir pérdida de calidad frente al checkpoint NVFP4 intermedio.
- El repositorio utiliza `custom_code`, por lo que la carga requiere ejecutar código personalizado con los riesgos de seguridad que ello implica.
- El modelo cuenta con muy pocas descargas (2) y ningún "like", y no hay validación externa de su funcionamiento.
- No se documentan la longitud de contexto, los requisitos exactos de memoria ni las mediciones de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-ONNX-WebGPU
- Checkpoint base NVFP4: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4 (referenciado en los metadatos)
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- WebGPU: https://www.w3.org/TR/webgpu/
