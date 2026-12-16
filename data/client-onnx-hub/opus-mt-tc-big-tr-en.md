# client-onnx-hub/opus-mt-tc-big-tr-en

## Resumen

`client-onnx-hub/opus-mt-tc-big-tr-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-tr-en`, desarrollado originalmente por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. El modelo traduce de turco a inglés y pertenece a la familia Marian, una arquitectura transformer encoder-decoder diseñada específicamente para traducción neuronal.

Este repositorio no contiene los pesos originales en PyTorch, sino artefactos de inferencia en formato ONNX con cuantización incluida (`q8` en INT8 para CPU/WASM y `fp16` para WebGPU) y el `tokenizer.json` necesario para funcionar con `@huggingface/transformers` (Transformers.js). Su relevancia radica en que permite ejecutar traducción turco-inglés directamente en el navegador o en entornos cliente sin dependencias de Python, algo poco habitual en modelos de traducción de calidad.

El modelo base está entrenado sobre datos del corpus OPUS y se distribuye bajo licencia CC-BY-4.0, lo que permite uso comercial con atribución. El tamaño del repositorio es de 1,1 GB, coherente con un modelo Marian de tamaño "big" exportado en varias precisiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | turco (origen) e inglés (destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (con tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-tc-big-tr-en` emplea la arquitectura Marian, un transformer encoder-decoder con atención estándar, optimizado para traducción neuronal. La variante "tc-big" indica un modelo de mayor tamaño dentro de la familia OPUS-MT, entrenado sobre el corpus OPUS (colección de corpus paralelos multilingües). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del repositorio upstream.

La modificación realizada por `client-onnx-hub` consiste en exportar los pesos a ONNX, fusionar y deduplicar los grafos del decoder cuando aplica, y cuantizar el modelo para inferencia en cliente. Se incluyen dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). Esta doble variante permite elegir entre menor huella de memoria y mayor velocidad en función del entorno de ejecución.

## Capacidades

- Traducción de texto de turco a inglés.
- Inferencia en navegador o entornos JavaScript/TypeScript mediante Transformers.js.
- Ejecución en CPU (variante `q8` INT8) y en GPU vía WebGPU (variante `fp16`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par turco-inglés; no se indican otros idiomas soportados.

## Casos de uso

- Traducción en el navegador sin backend: integrable en una web o extensión que traduzca contenido turco a inglés en cliente usando Transformers.js con la variante `q8`, evitando enviar texto a servidores externos.
- Procesamiento de documentos turcos en pipelines locales: útil para convertir contratos, correos o informes en turco a inglés antes de aplicar análisis posteriores, con la ventaja de no requerir Python ni GPU dedicada.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes de usuarios turcos a inglés para que un sistema de soporte opere en un único idioma interno.
- Moderación de contenido: traducción previa de publicaciones en turco a inglés para pasarlas por clasificadores de toxicidad o moderación entrenados en inglés.
- Investigación en PLN de bajo recurso: evaluación de traducción turco-inglés en entornos reproducibles y ligeros, sin necesidad de infraestructura de servidor.
- Aplicaciones offline o de privacidad: escenarios donde el texto no puede salir del dispositivo del usuario, como herramientas de accesibilidad o traducción de correo en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 1,1 GB; la variante `q8` (INT8) reduce aproximadamente a la mitad el peso respecto a FP16, por lo que la inferencia en CPU puede ejecutarse con menos de 1 GB de memoria disponible.
- GPU recomendadas: no se especifican; al ser un modelo Marian de tamaño "big" exportado a ONNX, es viable en GPUs consumer (RTX 3060, RTX 4090) mediante WebGPU o en CPU moderna.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte WebGPU y al menos 2 GB de VRAM para la variante `fp16`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también es compatible con ONNX Runtime en otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `client-onnx-hub/opus-mt-tc-big-tr-en` | Marian (ONNX, q8/fp16) | no disponible | CC-BY-4.0 | Hugging Face, Transformers.js |
| `Helsinki-NLP/opus-mt-tc-big-tr-en` | Marian (PyTorch) | no disponible | CC-BY-4.0 | Hugging Face, transformers |
| `Helsinki-NLP/opus-mt-tc-big-en-tr` | Marian (PyTorch) | no disponible | CC-BY-4.0 | Hugging Face (dirección inversa) |
| Modelos NLLB de Meta | Transformer encoder-decoder | no disponible | CC-BY-NC (según variante) | Hugging Face |

La diferencia principal frente al modelo upstream es el formato (ONNX frente a PyTorch) y la inclusión de cuantización para ejecución en cliente. Frente a NLLB, la licencia CC-BY-4.0 de OPUS-MT permite uso comercial sin las restricciones no comerciales de algunas variantes de NLLB.

## Limitaciones y advertencias

- Solo traduce turco a inglés; no soporta la dirección inversa ni otros pares de idiomas.
- No se dispone de datos sobre sesgos, tasas de alucinación ni calidad medida en benchmarks en la información proporcionada.
- La longitud máxima de contexto no está documentada; los modelos Marian suelen estar limitados a secuencias de unas pocas centenas de tokens, por lo que textos largos deben dividirse en segmentos.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al autor original (Helsinki-NLP) y a la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- Al ser una exportación de terceros (`client-onnx-hub`), la fidelidad de la cuantización y del grafo fusionado respecto al modelo original no está verificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-tr-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-tr-en
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
