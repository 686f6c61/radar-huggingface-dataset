# contextlab/smollm2-135m-onnx-8bit

## Resumen

`contextlab/smollm2-135m-onnx-8bit` es una conversión a ONNX de 8 bits de SmolLM2-135M, el modelo de lenguaje pequeño de 135 millones de parámetros publicado por Hugging Face (HuggingFaceTB). El autor de la conversión, contextlab, mantiene los pesos originales sin reentrenar y sustituye las matrices de pesos y la tabla de embeddings por enteros de 8 bits, con una escala por cada 64 pesos consecutivos de una fila (`MatMulNBits`).

El objetivo de esta versión es la ejecución en navegador mediante Transformers.js, con soporte de caché de clave-valor y dispositivos `wasm` y `webgpu`. El repositorio ocupa 0,1 GB, lo que lo hace adecuado para descarga rápida y despliegue en cliente sin servidor.

Es relevante porque demuestra que un modelo de 135 M de parámetros puede ejecutarse íntegramente en una página web con cuantización de 8 bits y una pérdida de precisión medida y acotada, lo que facilita prototipos de generación de texto en el navegador con infraestructura mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según los tags del repositorio), exportado a ONNX |
| Parametros totales | 135 millones (modelo base SmolLM2-135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits para matrices de pesos y tabla de embeddings; cómputo interno en float32 |
| Idiomas soportados | inglés (tag `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con caché de clave-valor, para Transformers.js |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM2-135M, un transformer tipo Llama de 135 millones de parámetros. Esta versión no reentrena los pesos: parte del grafo float32 de `onnx-community/SmolLM2-135M-ONNX` y sustituye las matrices de pesos por enteros de 8 bits con una escala por cada 64 pesos consecutivos de una fila (`MatMulNBits`). La tabla de embeddings se almacena una sola vez y se reutiliza tanto en el primer paso como en el último. Todo el cómputo en tiempo de ejecución se realiza en float32.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo original. La model card remite a la ficha de HuggingFaceTB/SmolLM2-135M para esos detalles.

La innovación técnica destacable de esta conversión es la cuantización de 8 bits con escalas por bloque de 64 pesos y la medición explícita de la deriva de precisión frente a los pesos originales en aritmética de 64 bits: sobre 224 posiciones en 24 textos cortos (frases, listas, código y español), el error máximo medio de la probabilidad del siguiente token es de 1,1 puntos porcentuales, con percentil 95 de 2,9 y peor caso de 7,0; el token más probable coincide en el 94 % de las posiciones.

## Capacidades

- Generación de texto autoregresiva en inglés con un modelo de 135 M de parámetros.
- Ejecución en navegador mediante Transformers.js, con dispositivos `wasm` y `webgpu`.
- Soporte de caché de clave-valor en el grafo ONNX, lo que reduce el coste de generación token a token.
- Cuantización de 8 bits con escalas por bloque de 64 pesos, con precisión medida frente al modelo original.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidad multilingüe limitada al inglés según el tag de idioma del repositorio; la medición de precisión incluyó textos en español, pero el modelo no declara soporte de español.

## Casos de uso

- Autocompletado de texto en formularios web: el modelo puede cargarse en el cliente con Transformers.js y generar sugerencias cortas sin enviar datos a un servidor, gracias a su tamaño de 0,1 GB y a la ejecución en `wasm` o `webgpu`.
- Prototipos de chatbots ligeros en páginas estáticas: sirve para demostrar flujos de generación de texto en el navegador con infraestructura nula, aunque la calidad y la longitud de contexto son limitadas.
- Generación de texto en entornos sin conexión: al ejecutarse íntegramente en el cliente, es adecuado para aplicaciones de escritorio o web que deben funcionar sin backend.
- Filtrado y clasificación de texto corto en el borde: con 135 M de parámetros y cuantización de 8 bits, puede usarse para tareas simples de continuación o etiquetado en dispositivos con recursos reducidos.
- Educación y demostraciones de cuantización: el repositorio incluye mediciones de error frente a los pesos originales, lo que lo convierte en un caso práctico para explicar cuantización de 8 bits en ONNX.
- Pruebas de integración de Transformers.js en CI: el modelo es lo bastante pequeño para incluirlo en pruebas automatizadas de pipelines de generación de texto en navegador.
- Evaluación de despliegue en WebGPU: sirve para validar que el entorno `webgpu` de ONNX Runtime ejecuta `MatMulNBits` de 8 bits correctamente antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones de precisión de la cuantización frente a los pesos originales:

| Medida | Resultado |
|---|---|
| Error máximo de la probabilidad del siguiente token, media sobre posiciones | 1,1 puntos porcentuales |
| El mismo, percentil 95 | 2,9 |
| El mismo, peor posición | 7,0 |
| Coincidencia del token más probable | 94 % de las posiciones |

Dichas mediciones se realizaron sobre 224 posiciones en 24 textos cortos (frases, listas, código y español), con ONNX Runtime en CPU y cada texto iniciado con el token 0 (`<|endoftext|>`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer y en memoria de navegador.
- GPU recomendadas: no se especifican; la model card indica pruebas en Chrome con `wasm` y `webgpu`.
- Cabe en GPU consumer: sí, por tamaño (135 M de parámetros en 8 bits); no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js 4.3.2 en navegador (`wasm` y `webgpu`); ONNX Runtime. La model card advierte que `MatMulNBits` de 8 bits requiere una versión reciente de ONNX Runtime: la versión 1.21 para Node lo rechaza y la 1.30 lo ejecuta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| contextlab/smollm2-135m-onnx-8bit | 135 M | no disponible | ONNX 8 bits | Apache 2.0 | Conversión para Transformers.js en navegador |
| HuggingFaceTB/SmolLM2-135M | 135 M | no disponible | safetensors (modelo original) | Apache 2.0 | Modelo base sin cuantizar |
| onnx-community/SmolLM2-135M-ONNX | 135 M | no disponible | ONNX float32 | Apache 2.0 | Grafo ONNX de referencia en 32 bits |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card remite a la ficha del modelo original (HuggingFaceTB/SmolLM2-135M) para sesgos y límites, que aplican también a esta conversión; no se detallan en la información disponible.
- Riesgo de alucinación: propio de un modelo de 135 M de parámetros; no se documenta una evaluación específica.
- Limitaciones de contexto o idioma: el repositorio declara únicamente inglés; la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, la misma que el modelo original; no se indican restricciones adicionales para uso comercial.
- Caveat de producción: `MatMulNBits` de 8 bits necesita una versión reciente de ONNX Runtime; la 1.21 para Node lo rechaza y la 1.30 lo ejecuta. La model card solo documenta pruebas en Chrome con Transformers.js 4.3.2.
- Precisión: la cuantización introduce un error medio de 1,1 puntos porcentuales en la probabilidad del siguiente token y un peor caso de 7,0; el token más probable coincide en el 94 % de las posiciones medidas.
- Los pesos no se reentrenan; cualquier limitación del modelo base se hereda sin cambios.

## Enlaces

- Hugging Face: https://huggingface.co/contextlab/smollm2-135m-onnx-8bit
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/SmolLM2-135M-ONNX
- Transformers.js (CDN usado en el ejemplo): https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
