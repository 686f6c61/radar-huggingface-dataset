# mradermacher/Affine-I-9B-i1-GGUF

## Resumen

Affine-I-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Affine-I-9B, un modelo de lenguaje de aproximadamente 8.950 millones de parametros desarrollado en el ecosistema affine-sn120 (subnet 120 de Bittensor) y distribuido por el cuantizador mradermacher. El modelo original esta orientado a tareas de agentes, generacion de codigo, razonamiento y contexto largo, segun las etiquetas declaradas en su model card.

Esta publicacion concreta es un repositorio de cuantizaciones GGUF generadas con el metodo imatrix (etiquetado como i1), que abarca desde variantes de 1 bit (IQ1_S, 3,0 GB) hasta Q6_K (7,5 GB). Esto permite ejecutar el modelo en hardware de consumo, algo inviable con los pesos completos en precision original.

La relevancia actual reside en que facilita el despliegue local de un modelo de 9B especializado en agentes y codigo mediante llama.cpp y herramientas compatibles, bajo licencia MIT. No obstante, la informacion disponible es limitada: no se publican detalles de arquitectura, longitud de contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, detalles no especificados) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiquetado como "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones imatrix); pesos originales del modelo base no disponibles en este repo |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Affine-I-9B: la model card de esta cuantizacion no detalla si emplea atencion estandar, atencion lineal, arquitectura hibrida u otra variante. Tampoco se especifican el numero de capas, dimensiones de atencion, tipo de tokenizador ni si utiliza mezcla de expertos (los parametros totales de 8.953.803.264 no sugieren un MoE, pero no se confirma).

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada. Las etiquetas de la model card indican que el modelo fue desarrollado en el contexto de Bittensor subnet 120 (sn120) y esta orientado a agentes, codigo, contexto largo y razonamiento, pero no se aportan detalles tecnicos que respalden estas capacidades. La cuantizacion i1 se genero con imatrix, un metodo que usa datos de calibracion para preservar mejor la calidad en cuantizaciones agresivas.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento, segun la etiqueta "reasoning" de la model card.
- Generacion y asistencia de codigo, segun la etiqueta "coding".
- Capacidades orientadas a agentes, segun la etiqueta "agent"; no se detalla soporte explicito de tool calling o function calling.
- Contexto largo, segun la etiqueta "long-context"; no se especifica la longitud concreta.
- Modelo marcado como "This is a vision model" en la model card de la cuantizacion, con ficheros mmproj (si los hay) en el repositorio estatico; no se confirma ni detalla la capacidad de vision.
- Soporte multilingue: solo ingles declarado.
- No se documentan capacidades de audio, thinking mode ni otras modalidades.

## Casos de uso

- Asistencia de programacion en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama usando la cuantizacion Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB), ofreciendo generacion y explicacion de codigo sin depender de la nube.
- Agentes autonomos en entornos con recursos limitados: las etiquetas "agent" y "reasoning" sugieren su uso en bucles de decision multi-paso; con cuantizaciones IQ3 o IQ4 puede ejecutarse en una GPU de consumo de 8-12 GB.
- Procesamiento de documentos largos: la etiqueta "long-context" indica que el modelo admite ventanas extensas, adecuado para resumen o analisis de ficheros de codigo o documentacion tecnica, aunque la longitud exacta no esta documentada.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las variantes Q2_K a Q4_K permiten inferencia en CPU o en GPU modestas, util para prototipado y pruebas de concepto.
- Evaluacion y experimentacion con modelos del ecosistema Bittensor: util para investigadores que quieran probar modelos de subnet 120 sin descargar los pesos completos.
- Generacion de codigo en pipelines internos: con licencia MIT, puede incorporarse a herramientas internas de generacion de tests, documentacion o refactorizacion, siempre que se validen los resultados.
- Chatbot tecnico en ingles: el etiquetado "conversational" y el soporte de ingles lo hacen apto para asistentes tecnicos en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion, mas overhead de contexto y KV cache):
  - IQ1_S (3,0 GB) a IQ2_M (3,8 GB): aproximadamente 4-6 GB de VRAM.
  - IQ3_XXS (4,1 GB) a Q3_K_L (5,1 GB): aproximadamente 5-7 GB de VRAM.
  - IQ4_XS (5,4 GB) a Q4_K_M (5,8 GB): aproximadamente 6,5-8 GB de VRAM.
  - Q5_K_S (6,4 GB) a Q5_K_M (6,6 GB): aproximadamente 7,5-9 GB de VRAM.
  - Q6_K (7,5 GB): aproximadamente 9-10 GB de VRAM.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 funcionan con holgura; en datacenter, A100 o H100 son sobredimensionadas para un 9B, pero validas.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones IQ3 o Q4_K_S, y en tarjetas de 12 GB o mas con Q4_K_M a Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los pesos originales (no GGUF) serian desplegables con transformers, vLLM o TGI, pero no se incluyen en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Affine-I-9B-i1-GGUF | ~9B | no disponible | MIT | GGUF (imatrix) | Orientado a agentes, codigo, contexto largo; solo ingles |
| Qwen2.5-7B-Instruct (GGUF) | ~7,6B | 128K | Apache 2.0 | GGUF, safetensors | Multilingue, benchmarks publicos, ecosistema amplio |
| Llama-3.1-8B-Instruct (GGUF) | ~8B | 128K | Llama 3.1 Community | GGUF, safetensors | Multilingue, benchmarks publicos, soporte de tool calling documentado |
| Mistral-7B-Instruct-v0.3 (GGUF) | ~7,2B | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, benchmarks publicos |

La comparativa se ofrece como referencia de categoria (modelos de 7-9B cuantizados en GGUF); no hay datos de rendimiento de Affine-I-9B que permitan una comparacion cuantitativa. Los modelos alternativos citados cuentan con documentacion tecnica y benchmarks publicos, mientras que Affine-I-9B carece de ellos en la informacion disponible.

## Limitaciones y advertencias

- Ausencia de documentacion tecnica: no se publican arquitectura, contexto real, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Solo ingles: el modelo no declara soporte de castellano ni otros idiomas.
- Riesgo de alucinacion: al no haber benchmarks ni evaluaciones publicadas, no es posible estimar su fiabilidad en tareas factuales o de codigo.
- Sesgos desconocidos: no hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (3,0-3,8 GB) degradan notablemente la calidad; la propia model card advierte "for the desperate" en IQ1_S y "very low quality" en Q2_K_S.
- Capacidad de vision no confirmada: la model card menciona que es un modelo de vision y que los ficheros mmproj estarian en el repositorio estatico, pero no se detalla ni se confirma su funcionamiento.
- Licencia MIT: permisiva para uso comercial, pero sin garantias; el usuario asume la responsabilidad de validar el modelo en produccion.
- Repositorio de 112 GB: incluye todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- Origen Bittensor: el modelo procede de un ecosistema descentralizado (subnet 120); la trazabilidad y el mantenimiento del modelo base no estan documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/Affine-I-9B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Affine-I-9B-i1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
