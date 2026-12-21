# Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT es una version cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por el proyecto Drop-by-Drop (DbyD). Su particularidad es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, con la propiedad de que las precisiones bajas son prefijos de las altas: se puede cambiar de 4 a 3 o 2 bits sin recuantizar ni recargar los pesos. La cuantizacion se basa en codebooks aditivos (4 codebooks, codigos de 8 bits, grupos de 8 pesos) combinados con rotacion Block-Hadamard y fine-tuning KL tipo Matryoshka.

El modelo resuelve un problema practico de despliegue: adaptar el compromiso entre calidad y memoria en tiempo de ejecucion sobre un mismo artefacto. El checkpoint ocupa 5,5 GB en el Hub y declara 4.357.101.056 parametros en los metadatos. Se distribuye en formato safetensors para transformers, con codigo de carga propio en GitHub, y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion aditiva DbyD |
| Parametros totales | 4.357.101.056 (metadatos del Hub; modelo base de 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (evaluado a 4096 tokens) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (codebooks aditivos) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, carga via `hf.dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre ese modelo base se aplica el metodo Drop-by-Drop: 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, mas una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce valores atipicos antes de cuantizar. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2, con 1024 secuencias de 4096 tokens. Despues de una calibracion capa por capa se aplico un fine-tuning KL tipo Matryoshka a 2 y 4 bits, de modo que las precisiones intermedias (3 bits) quedan cubiertas por la estructura anidada de los codebooks.

La innovacion principal es la naturaleza anidada de la representacion: los bits menos significativos se anaden como prefijos, lo que permite cambiar la precision en tiempo de ejecucion mediante `model.set_bits(n)` sin recargar pesos. El modelo acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876).

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-7B-Instruct (chat multi-turno).
- Razonamiento y matematicas: capacidades del modelo base, no re-evaluadas en esta ficha.
- Generacion de codigo: capacidades del modelo base, no re-evaluadas en esta ficha.
- Soporte de tool calling / function calling: heredado del modelo base Instruct.
- Capacidades multilingues: heredadas del modelo base; el Hub no declara lista de idiomas.
- Precision ajustable en tiempo de ejecucion (2, 3 o 4 bits) sin recuantizar.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Despliegue con presupuesto de memoria variable: cargar el checkpoint a 4 bits en una GPU con holgura y bajar a 3 o 2 bits bajo picos de carga, sin recargar pesos, usando `set_bits`.
- Servicio de chat en GPU de consumo: a 2 bits (2,01 bits/peso medidos) el modelo cabe en GPUs de 8-12 GB, habilitando asistencia conversacional local.
- Evaluacion comparativa de precisiones: un unico artefacto permite medir perplejidad y calidad a 2, 3 y 4 bits en las mismas condiciones, util para investigacion en cuantizacion.
- Pipelines de generacion de texto en produccion con requisitos de latencia ajustados: la precision menor reduce el ancho de banda de memoria y acelera la decodificacion.
- Prototipado de agentes con tool calling: al heredar las capacidades Instruct del modelo base, sirve para orquestacion multi-paso en entornos de recursos limitados.
- Fine-tuning o adaptacion posterior (LoRA) sobre el checkpoint cuantizado, aprovechando la licencia Apache 2.0 y el formato transformers.
- Docencia y experimentacion en tecnicas de cuantizacion: el codigo de carga y el paper asociado documentan el metodo completo.

## Benchmarks y rendimiento

Perplejidad medida en el checkpoint (contexto 4096, una sola ejecucion segun el autor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 6.86 | 10.40 |
| 4 bits | 4.01 | 6.99 | 10.71 |
| 3 bits | 3.01 | 7.62 | 11.69 |
| 2 bits | 2.01 | 9.79 | 15.08 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,5 GB; a 4 bits los pesos rondan 2,2 GB, a 3 bits unos 1,7 GB y a 2 bits unos 1,1 GB, mas overhead de activaciones y KV cache (no cuantizado).
- GPU recomendadas: A100, H100 o L40S para servicio de alta concurrencia; RTX 4090 para uso individual con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB a 2-3 bits con contexto moderado; a 4 bits es comodo en 12-16 GB.
- Opciones de despliegue: carga via `hf.dbyd_hf.load_dbyd` (transformers) desde el repositorio GitHub del proyecto; el Hub declara compatibilidad con text-generation-inference y endpoints; no se documenta soporte en llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT | 4.357.101.056 (metadatos) | no disponible (evaluado a 4096) | 2/3/4 bits en un checkpoint | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en esta ficha | FP16/BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GPTQ/AWQ de Qwen2.5-7B-Instruct | 7B | no disponible | 4 bits fijos | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a GPTQ o AWQ es la precision conmutable sin recuantizar; el modelo base ofrece mayor fidelidad numerica a costa de memoria.

## Limitaciones y advertencias

- La perplejidad a 2 bits degrada notablemente (9,79 en WikiText-2 frente a 6,86 en FP16); usar 2 bits solo cuando la memoria sea critica.
- Los resultados publicados provienen de una unica ejecucion y no incluyen benchmarks de tareas.
- La carga requiere codigo externo (`hf.dbyd_hf`) desde el repositorio GitHub del proyecto; no es un checkpoint transformers estandar.
- No se documenta el soporte de llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue.
- El modelo base Qwen2.5-7B-Instruct puede presentar sesgos y alucinaciones; la cuantizacion puede amplificarlos a baja precision.
- La lista de idiomas no esta declarada en el Hub.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas aqui.
- El articulo asociado esta aceptado en ICLR 2027; el identificador arXiv (2606.12876) corresponde a una fecha posterior a la actual, lo que debe verificarse antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper: https://arxiv.org/abs/2606.12876
