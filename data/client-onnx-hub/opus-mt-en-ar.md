# client-onnx-hub/opus-mt-en-ar

## Resumen

`client-onnx-hub/opus-mt-en-ar` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-ar`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`) en entornos de cliente (navegador y Node.js). Se trata de un modelo Marian de traducción inglés-arabe, pensado para inferencia local sin dependencias de servidor.

El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, un conjunto de modelos seq2seq basados en la arquitectura MarianNMT entrenados con datos paralelos de OPUS. Esta versión concreta no aporta pesos nuevos: replica los artefactos ONNX y el tokenizador del modelo base, con variantes cuantizadas `q8` (INT8, para WASM/CPU) y `fp16` (para WebGPU).

Su relevancia radica en que permite ejecutar traducción inglés-arabe directamente en el navegador o en dispositivos sin GPU dedicada, con un tamaño de repositorio de aproximadamente 0,4 GB, lo que facilita despliegues edge y aplicaciones web privadas sin enviar texto a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | inglés y árabe (dirección en→ar) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` con tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-ar` emplea la arquitectura Marian, un transformer encoder-decoder diseñado para traducción automática neuronal. El entrenamiento original se realizó sobre corpus paralelos del proyecto OPUS, aunque la información disponible en esta ficha no detalla el número exacto de tokens ni la composición del dataset.

Esta versión de `client-onnx-hub` no reentrena el modelo: se limita a exportar los pesos a ONNX, fusionar y deduplicar grafos del decodificador cuando aplica, y cuantizar para inferencia en cliente. Las variantes `q8` (INT8) están orientadas a ejecución en WASM/CPU y `fp16` a WebGPU, lo que permite elegir el compromiso entre precisión y velocidad según el backend disponible.

## Capacidades

- Traducción automática de inglés a árabe (dirección única en→ar).
- Inferencia en navegador y Node.js mediante Transformers.js.
- Ejecución con backend WASM (variante q8) o WebGPU (variante fp16).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe limitada a la pareja inglés-arabe.

## Casos de uso

- Traducción en el navegador para aplicaciones web: el modelo puede ejecutarse íntegramente en el cliente con Transformers.js, evitando enviar texto sensible a servidores externos y reduciendo costes de infraestructura.
- Extensiones de navegador para lectura bilingüe: integración en extensiones que traducen contenido inglés a árabe de forma local, con la variante q8 para entornos sin WebGPU.
- Procesamiento de documentos en aplicaciones offline: traducción de textos en aplicaciones de escritorio o PWA que deben funcionar sin conexión, aprovechando el tamaño reducido del repositorio (0,4 GB).
- Preprocesado en pipelines de datos: traducción de corpus ingleses a árabe en entornos Node.js antes de alimentar otros sistemas, con la ventaja de no requerir GPU.
- Atención al cliente en árabe: traducción de mensajes entrantes en inglés a árabe en aplicaciones de chat, siempre que la latencia y la calidad de Marian sean suficientes para el caso de uso.
- Prototipado y demos educativas: ejemplos de traducción neuronal en el navegador para formación o demostraciones técnicas sin infraestructura de servidor.
- Traducción de interfaces y contenido estático: generación de versiones en árabe de textos de interfaz durante el build o en tiempo de ejecución en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la variante q8 debería caber en unos pocos cientos de MB de memoria.
- GPU recomendadas: no aplica para la variante q8 (WASM/CPU); la variante fp16 está pensada para WebGPU, ejecutable en GPUs integradas o dedicadas compatibles con WebGPU.
- Cabe en GPU de consumo: sí, en el sentido de que la inferencia puede ejecutarse en el navegador con WebGPU en GPUs de consumo compatibles; también en CPU vía WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportación ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-ar | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-en-ar | no disponible | no disponible | apache-2.0 | PyTorch | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | apache-2.0 | PyTorch | Hugging Face (dirección inversa) |

La diferencia principal frente al modelo base es el formato: esta exportación está optimizada para inferencia en cliente con Transformers.js, mientras que el original está orientado a PyTorch. Frente a `opus-mt-ar-en`, la dirección de traducción es la opuesta.

## Limitaciones y advertencias

- Modelo de traducción unidireccional: solo traduce inglés a árabe, no al revés.
- No se dispone de datos sobre sesgos específicos del modelo base; como todo modelo entrenado con corpus OPUS, puede reflejar sesgos presentes en los datos paralelos.
- Riesgo de alucinación y errores de traducción en textos ambiguos, técnicos o de dominio especializado.
- Longitud de contexto no documentada en la información disponible; textos muy largos pueden requerir segmentación.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene revisar la atribución del modelo upstream.
- Al ser una exportación cuantizada, puede haber pérdida de calidad respecto a los pesos originales en PyTorch, especialmente en la variante q8.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-ar
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- Transformers.js: https://github.com/huggingface/transformers.js
