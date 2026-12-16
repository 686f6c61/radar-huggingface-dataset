# client-onnx-hub/opus-mt-hi-en

## Resumen

`client-onnx-hub/opus-mt-hi-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-hi-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo realiza traducción neuronal de hindi a inglés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un backend Python.

Se trata de un modelo MarianMT, una arquitectura transformer encoder-decoder de tipo seq2seq entrenada sobre corpus paralelos del proyecto OPUS. El repositorio incluye únicamente los artefactos de runtime ONNX (estructura `onnx/` más `tokenizer.json`), con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB.

Su relevancia radica en que facilita la traducción hindi-inglés completamente en cliente, sin enviar texto a servidores externos, lo que resulta útil para aplicaciones web con requisitos de privacidad o entornos con conectividad limitada. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | hindi (origen) e ingles (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es MarianMT, una arquitectura transformer encoder-decoder diseñada para traducción automática neuronal. El modelo original `Helsinki-NLP/opus-mt-hi-en` fue entrenado por la Universidad de Helsinki sobre corpus paralelos del proyecto OPUS, que agrega datos de múltiples fuentes como OpenSubtitles, TED Talks, EU Bookshop y otros repositorios multilingües. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La modificación principal de esta ficha respecto al modelo upstream consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decoder (cuando aplica) y la cuantización para inferencia en cliente. Las variantes `q8` y `fp16` permiten adaptar el modelo a distintos backends de ejecución: `q8` para CPU/WASM y `fp16` para WebGPU. No se han documentado innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de texto de hindi a inglés.
- Ejecución en navegador mediante Transformers.js (WASM/CPU con `q8`, WebGPU con `fp16`).
- Inferencia en cliente sin dependencia de servidor Python.
- Soporte de tokenización integrada mediante `tokenizer.json`.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par hindi-inglés.

## Casos de uso

- Traducción en el navegador para aplicaciones web: el modelo puede integrarse en una página con Transformers.js para traducir contenido hindi a inglés directamente en el cliente, evitando el envío de texto a servidores externos y cumpliendo requisitos de privacidad.
- Procesamiento de contenido generado por usuarios en tiempo real: foros, chats o comentarios en hindi pueden traducirse al inglés en el propio dispositivo antes de mostrarse, reduciendo la latencia y el coste de infraestructura.
- Aplicaciones offline o con conectividad limitada: al ejecutarse en WASM/CPU con la variante `q8`, el modelo puede funcionar en entornos sin acceso a red o con anchos de banda reducidos.
- Traducción de documentación técnica y artículos: integrado en un pipeline de Node.js, puede traducir lotes de textos hindi a inglés para su posterior indexación o publicación.
- Accesibilidad y localización de interfaces: permite mostrar contenido en hindi con traducción automática al inglés para usuarios que no dominan el idioma, sin depender de servicios cloud.
- Prototipado rápido de aplicaciones de traducción: al estar empaquetado para Transformers.js, se puede desplegar en minutos en una demo web sin gestionar infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,4 GB, por lo que la variante `q8` debería requerir del orden de unos pocos cientos de MB de memoria en CPU/WASM y la `fp16` un uso similar en GPU.
- GPU recomendadas: no disponible; al ejecutarse vía Transformers.js, la variante `fp16` está pensada para WebGPU (navegadores compatibles) y la `q8` para WASM/CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte WebGPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-hi-en | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-hi-en | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros modelos de traducción hindi-inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información proporcionada es con el modelo upstream `Helsinki-NLP/opus-mt-hi-en`, del que este repositorio es una exportación ONNX cuantizada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información facilitada.

## Limitaciones y advertencias

- El modelo solo cubre el par hindi-inglés; no soporta otros idiomas ni direcciones de traducción.
- Riesgo de alucinación y errores de traducción inherente a los modelos MarianMT, especialmente en textos largos, dominios especializados o lenguaje coloquial.
- Sesgos potenciales heredados de los corpus OPUS utilizados en el entrenamiento (datos de subtítulos, TED, documentos de la UE, etc.), que pueden no representar todos los registros del hindi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y los términos del repositorio upstream.
- Al ser una exportación ONNX cuantizada, puede haber pérdida de calidad respecto al modelo original en PyTorch, especialmente en la variante `q8`.
- No se han documentado capacidades de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas que requieran estas funciones.
- La información sobre longitud de contexto y número de parámetros no está disponible en la ficha, lo que dificulta estimar límites de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-hi-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-hi-en
- Transformers.js: https://github.com/huggingface/transformers.js
