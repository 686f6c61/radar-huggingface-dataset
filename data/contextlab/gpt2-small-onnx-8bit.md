# contextlab/gpt2-small-onnx-8bit

## Resumen

`contextlab/gpt2-small-onnx-8bit` es una conversion a ONNX de 8 bits de `openai-community/gpt2` (124 millones de parametros), creada por el usuario contextlab para ejecutar generacion de texto directamente en el navegador mediante Transformers.js. No se ha reentrenado ningun peso: se trata exclusivamente de una cuantizacion y reempaquetado del modelo original de OpenAI, con cache de clave-valor incluida en el grafo.

La relevancia de esta ficha es acotada: el modelo base GPT-2 small es de 2019 y esta ampliamente superado en calidad por modelos actuales, pero esta version demuestra una via practica de despliegue en cliente (wasm y WebGPU) con un peso de repositorio de 0,1 GB. El interes tecnico esta en el esquema de cuantizacion (`MatMulNBits` de 8 bits con una escala por cada 128 pesos, mas 16 columnas de la tabla de embeddings en float16) y en las mediciones de error publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 original), grafo ONNX reescrito desde cero con cache KV |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2 small) |
| Tipos de cuantizacion | 8 bits en matrices de peso y tabla de embeddings (`MatMulNBits`, escala por cada 128 pesos consecutivos de una fila); 16 columnas de 768 de la tabla de embeddings en float16; computo en float32 |
| Idiomas soportados | Ingles (etiqueta `language: en`); el autor incluye textos en espanol en la evaluacion de precision, pero no se declara soporte multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es GPT-2 small en su definicion original: transformer decoder-only con 12 capas, 768 dimensiones de modelo y 12 cabezas de atencion, con 124 millones de parametros. No hay entrenamiento ni ajuste asociado a esta publicacion; los pesos provienen de `openai-community/gpt2` y se conservan sin reentrenar.

La innovacion tecnica esta en la conversion a ONNX. Las matrices de peso y la tabla de embeddings se almacenan como enteros de 8 bits con una escala por cada 128 pesos consecutivos de una fila, operacion implementada con el operador `MatMulNBits`. Dieciseis de las 768 columnas de la tabla de embeddings se guardan en float16 porque los vectores finales son mayores en esas columnas. La tabla de embeddings se almacena una sola vez y se reutiliza tanto en el primer paso como en el ultimo. Todo el computo en tiempo de ejecucion se realiza en float32. El grafo se escribio desde cero siguiendo la definicion original e incluye cache de clave-valor. Como limitacion de diseno, el grafo no acepta mascara de atencion, por lo que los textos de un mismo lote deben tener exactamente el mismo numero de tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 1024 tokens.
- Ejecucion en navegador mediante Transformers.js 4.3.2, con backends `wasm` y `webgpu` (probado en Chrome).
- Inferencia en Node con ONNX Runtime: la version 1.21 rechaza `MatMulNBits` de 8 bits y la 1.30 lo ejecuta.
- Cache de clave-valor integrada en el grafo, lo que evita recalcular el prefijo en cada token.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, vision, audio ni modo thinking.
- No hay soporte multilingue declarado; el unico idioma etiquetado es el ingles.

## Casos de uso

- Autocompletado de texto en el navegador: el modelo se carga con `pipeline('text-generation', ...)` y `device: 'webgpu'`, de modo que la generacion ocurre en el cliente sin enviar datos a un servidor; es adecuado porque el repositorio pesa 0,1 GB y el grafo ya incluye cache KV.
- Prototipado de interfaces de escritura asistida: sirve para validar flujos de UX de sugerencia de texto en una pagina web antes de invertir en un modelo mayor, gracias a la integracion directa con Transformers.js y a la licencia MIT.
- Demostraciones educativas de cuantizacion: el modelo permite comparar la salida de los pesos originales con la version de 8 bits usando las metricas publicadas por el autor (error medio de 0,5 puntos porcentuales en la probabilidad del siguiente token, coincidencia del token mas probable en el 99 % de las posiciones).
- Generacion offline en entornos sin backend: al ejecutarse en wasm o WebGPU, puede usarse en aplicaciones web empaquetadas o en entornos con conectividad intermitente, siempre que el texto de entrada no supere los 1024 tokens.
- Evaluacion de latencia y portabilidad de ONNX Runtime: util para medir el rendimiento de `MatMulNBits` en distintos navegadores y versiones de runtime antes de adoptar el esquema en modelos propios.
- Generacion de texto en lote de longitud fija: como el grafo carece de mascara de atencion, encaja en escenarios donde todos los textos del lote tienen el mismo numero de tokens, por ejemplo plantillas de prompt de longitud constante.

## Benchmarks y rendimiento

El autor publica mediciones de precision frente a los pesos originales en aritmetica de 64 bits, evaluadas en 220 posiciones de 24 textos cortos (frases, listas, codigo y espanol) con ONNX Runtime sobre CPU, iniciando cada texto con el token 50256 (`<|endoftext|>`).

| Medida | Resultado |
|---|---|
| Error maximo en la probabilidad del siguiente token, media sobre las posiciones | 0,5 puntos porcentuales |
| El mismo error, percentil 95 | 1,3 puntos porcentuales |
| El mismo error, peor posicion | 3,3 puntos porcentuales |
| Coincidencia del token mas probable | 99 % de las posiciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, perplexity en WikiText) en la informacion disponible. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB; con pesos de 8 bits y computo en float32, el consumo en GPU debe situarse en torno a unos pocos cientos de MB, aunque no se publica una cifra medida.
- GPU recomendadas: no hay recomendaciones publicadas; el autor solo indica que se ha probado en Chrome con los backends `wasm` y `webgpu`.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 124 millones de parametros en 8 bits; no se especifican modelos concretos de tarjeta.
- Opciones de despliegue: Transformers.js 4.3.2 en navegador (wasm y webgpu) y ONNX Runtime en Node (version 1.30; la 1.21 no soporta `MatMulNBits` de 8 bits). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| contextlab/gpt2-small-onnx-8bit | 124 M | 1024 | ONNX 8 bits | MIT | Hugging Face, 18 descargas |
| openai-community/gpt2 | 124 M | 1024 | safetensors/PyTorch | MIT | Hugging Face, modelo base |
| GPT-2 medium (openai-community/gpt2-medium) | 355 M | 1024 | safetensors/PyTorch | MIT | Hugging Face |

La comparativa se limita al modelo base y a su variante de mayor tamano, ya que no se dispone de datos de rendimiento de esta conversion frente a otras cuantizaciones ONNX de GPT-2. Frente a `openai-community/gpt2`, la diferencia es el formato (ONNX de 8 bits con cache KV, orientado a navegador) y el peso del repositorio; frente a `gpt2-medium`, el modelo aqui descrito es mas pequeno y no hay datos que permitan comparar calidad.

## Limitaciones y advertencias

- El modelo base GPT-2 small es de 2019 y su calidad de generacion es muy inferior a la de modelos actuales; no es adecuado para tareas de produccion que requieran razonamiento, codigo o matematicas.
- Riesgo alto de alucinacion y de generar texto incoherente, heredado del modelo original; el autor remite a la model card de GPT-2 para sesgos y limites, que aplican igualmente a este archivo.
- El grafo no tiene entrada de mascara de atencion: todos los textos de un lote deben tener el mismo numero de tokens, lo que impide el batching de secuencias de longitud variable.
- Solo se declara ingles; la evaluacion incluye textos en espanol, pero no hay garantia de calidad en ese idioma.
- Contexto limitado a 1024 tokens.
- Dependencia de versiones concretas de ONNX Runtime: la 1.21 en Node rechaza `MatMulNBits` de 8 bits y se requiere la 1.30.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo subyacente conserva las limitaciones descritas en la model card original.
- El repositorio tiene 18 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/contextlab/gpt2-small-onnx-8bit
- Modelo base: https://huggingface.co/openai-community/gpt2
- Transformers.js (CDN usado en el ejemplo): https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
