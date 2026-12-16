# client-onnx-hub/opus-mt-en-ru

## Resumen

`client-onnx-hub/opus-mt-en-ru` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-ru`, empaquetada específicamente para su uso con la librería `@huggingface/transformers` (Transformers.js). El modelo traduce texto de inglés a ruso y está pensado para ejecutarse en el navegador o en entornos cliente con JavaScript, sin necesidad de backend Python.

El modelo subyacente pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) entrenada sobre corpus paralelos de OPUS. Esta versión incluye dos variantes de precisión cuantizada (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU), lo que reduce el tamaño del repositorio a aproximadamente 0,4 GB y permite inferencia en dispositivos con recursos limitados.

Su relevancia radica en que facilita la integración de traducción neuronal en aplicaciones web del lado del cliente, con licencia Apache 2.0 permisiva, sin depender de servicios en la nube. Es una opción práctica para desarrolladores que necesitan traducción EN-RU con privacidad de datos y baja latencia en el navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`q8`), FP16 (`fp16`) |
| Idiomas soportados | inglés a ruso (EN-RU) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, el framework de traducción neuronal desarrollado por la Universidad de Helsinki en el marco del proyecto OPUS. La arquitectura sigue el diseño estándar de traducción secuencia a secuencia con atención, entrenado sobre corpus paralelos multilingües de OPUS para el par inglés-ruso.

Esta versión concreta no ha sido reentrenada: es una exportación a ONNX del modelo original `Helsinki-NLP/opus-mt-en-ru`. El proceso de exportación incluye la fusión y deduplicación de grafos del decodificador (cuando aplica) y la cuantización para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Traducción automática de texto de inglés a ruso.
- Generación de texto secuencia a secuencia (pipeline `text2text-generation`).
- Ejecución en navegador mediante Transformers.js con backend WASM/CPU (`q8`) o WebGPU (`fp16`).
- Inferencia en cliente sin necesidad de servidor Python.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada estrictamente al par EN-RU.

## Casos de uso

- Traducción en aplicaciones web del lado del cliente: integrar el modelo con Transformers.js para traducir contenido EN-RU directamente en el navegador, evitando enviar texto sensible a servidores externos y reduciendo la latencia de red.
- Procesamiento de documentos privados: traducir contratos, correos o informes en inglés a ruso en entornos donde los datos no pueden salir del dispositivo del usuario, aprovechando la ejecución local con ONNX.
- Extensiones de navegador: desarrollar plugins que traduzcan páginas o fragmentos seleccionados en tiempo real usando el backend WASM (`q8`) en equipos sin GPU dedicada.
- Internacionalización de interfaces: traducir cadenas de texto o contenido generado dinámicamente en aplicaciones web orientadas a usuarios rusohablantes, con un modelo ligero de 0,4 GB.
- Sistemas de mensajería o chat con privacidad: traducir conversaciones EN-RU en aplicaciones de mensajería que requieren procesamiento local por requisitos de cumplimiento o privacidad.
- Prototipado y demos educativas: mostrar pipelines de traducción neuronal en el navegador sin infraestructura de servidor, útil para talleres y documentación interactiva sobre NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` (INT8) debería requerir del orden de cientos de MB de memoria y la `fp16` aproximadamente el doble.
- GPU recomendadas: no se especifican; la variante `fp16` está orientada a WebGPU, por lo que se beneficia de GPUs integradas o dedicadas con soporte WebGPU en el navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU para la variante `fp16`, y en CPU para la variante `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con ONNX Runtime Web; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-ru | Marian (transformer) | no disponible | Apache 2.0 | ONNX | Hugging Face (Transformers.js) |
| Helsinki-NLP/opus-mt-en-ru | Marian (transformer) | no disponible | Apache 2.0 | PyTorch | Hugging Face (transformers) |
| Helsinki-NLP/opus-mt-ru-en | Marian (transformer) | no disponible | Apache 2.0 | PyTorch | Hugging Face (transformers) |

La diferencia principal frente al modelo original es el formato: esta versión está optimizada para inferencia en cliente con ONNX y cuantización, mientras que el original requiere PyTorch y un entorno Python. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado sobre corpus OPUS, puede heredar sesgos presentes en los datos paralelos originales.
- Riesgo de alucinación: en traducción automática, puede producir traducciones incorrectas o inventar contenido en frases ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: solo cubre el par inglés-ruso; no se documenta la longitud máxima de secuencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio original `Helsinki-NLP/opus-mt-en-ru`.
- Caveats para producción: el modelo no ha sido reentrenado ni validado específicamente en esta exportación; conviene evaluar la calidad de la cuantización `q8` frente a `fp16` en el caso de uso concreto. El repositorio tiene 0 descargas y 0 likes, lo que indica que es una exportación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-ru
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Librería Transformers.js: https://huggingface.co/docs/transformers.js
