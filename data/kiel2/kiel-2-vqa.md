# kiel2/Kiel-2-VQA

## Resumen

Kiel-2-VQA es un modelo multimodal de vision y lenguaje desarrollado por KielTech, obtenido mediante ajuste fino del modelo Qwen2.5-VL-7B-Instruct en su variante cuantizada a 4 bits (BNB NF4) publicada por Unsloth. El modelo esta disenado especificamente para tareas de respuesta visual a preguntas (VQA), analisis de documentos, graficos y tablas, extraccion OCR densa y localizacion visual de precision, integrandose dentro de la suite Kiel AI como motor de comprension de imagenes.

El modelo parte de la arquitectura Qwen2.5-VL, un transformer multimodal que procesa imagenes y texto de forma conjunta mediante un codificador visual y un decodificador de lenguaje. Al estar construido sobre una base de 7.000 millones de parametros cuantizada a 4 bits, ofrece un equilibrio entre capacidad de comprension visual y requisitos de memoria reducidos, lo que facilita su despliegue en entornos con GPU de gama media.

Su relevancia actual radica en que cubre un nicho concreto: la extraccion estructurada de informacion a partir de documentos e imagenes con alta precision, con licencia Apache 2.0 que permite uso comercial sin restricciones, y con soporte para los formatos safetensors y GGUF que facilitan tanto la inferencia en servidores como en equipos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (`Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-VL-7B); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits BNB NF4 (base); disponible en safetensors y GGUF |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2-VQA emplea la arquitectura Qwen2.5-VL, un modelo de lenguaje causal multimodal que combina un codificador visual con un decodificador de texto basado en transformer. El modelo ha sido ajustado fino a partir de la version `unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit`, que ya incorpora cuantizacion de 4 bits en formato NF4 mediante bitsandbytes. El ajuste fino se orienta a tareas de VQA, analisis de documentos, OCR y localizacion espacial.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se emplearon tecnicas de RLHF o DPO durante el proceso. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de la arquitectura Qwen2.5-VL (como el procesamiento de imagenes de resolucion variable y la capacidad de grounding visual). El modelo se distribuye en el repositorio con un tamano de 84,8 GB, lo que incluye los pesos en safetensors y GGUF.

## Capacidades

- Respuesta visual a preguntas (VQA) y razonamiento sobre fotografias, diagramas, interfaces de usuario e ilustraciones.
- Analisis de documentos, tablas y graficos para extraccion de datos estructurados de facturas, recibos y documentos tecnicos.
- OCR de alta precision con reconocimiento de texto en multiples fuentes, orientaciones y escalas.
- Localizacion espacial de objetos y elementos visuales mediante coordenadas.
- Generacion de texto conversacional multimodal en ingles.
- Procesamiento de entradas imagen-texto mediante el pipeline `image-text-to-text`.
- Compatibilidad con `transformers`, `bitsandbytes` y despliegue via `text-generation-inference`.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo puede procesar imagenes de documentos contables y extraer campos estructurados (importes, fechas, conceptos) gracias a su capacidad de OCR y analisis de layout, integrándose en pipelines de contabilidad automatizada.
- Digitalizacion de tablas y graficos: permite convertir graficos de informes y tablas en imagenes a formato estructurado, util para sistemas de business intelligence que alimentan bases de datos desde documentos escaneados.
- Atencion al cliente con soporte visual: el modelo puede responder consultas de usuarios que adjuntan capturas de pantalla o fotos de productos, aprovechando su capacidad de comprension de interfaces y fotografias en conversaciones multi-turno.
- Automatizacion de revision documental en seguros o banca: para verificar documentacion adjunta (polizas, justificantes, identificaciones) mediante OCR y extraccion de campos, reduciendo la revision manual.
- Localizacion visual para robótica o inspeccion industrial: la capacidad de identificar coordenadas de objetos permite su uso en sistemas que necesitan localizar elementos concretos dentro de una imagen, como inspeccion de calidad o guiado visual.
- Accesibilidad: generacion de descripciones detalladas de imagenes para usuarios con discapacidad visual, aprovechando la comprension de escenas y la generacion de texto en ingles.
- Analisis de interfaces de usuario: interpretacion de capturas de pantalla para automatizacion de pruebas o generacion de documentacion de producto a partir de la UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 7.000 millones de parametros en cuantizacion de 4 bits, se estima un consumo de memoria en torno a 4-6 GB para los pesos, mas la memoria adicional del codificador visual y las activaciones; no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar ejecucion en GPU de consumo como RTX 4090 o RTX 3090, y en GPU de datacenter como A100 o H100, aunque no hay datos oficiales confirmados.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con al menos 8 GB de VRAM, gracias a la cuantizacion de 4 bits; no confirmado oficialmente.
- Opciones de despliegue: `transformers` con `bitsandbytes`, `text-generation-inference` (etiqueta `text-generation-inference` presente en el repositorio), y formatos GGUF compatibles con llama.cpp y Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2-VQA | 7.000 millones (base Qwen2.5-VL-7B) | no disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-VL-7B-Instruct | 7.000 millones | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de VQA de 7B | no disponible | no disponible | no disponible | no disponible |

Kiel-2-VQA es un ajuste fino de Qwen2.5-VL-7B-Instruct, por lo que su comparacion natural es con el modelo base original. No se dispone en la informacion proporcionada de datos de rendimiento comparativo ni de otros modelos de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen2.5-VL, hereda los sesgos potenciales del modelo base.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede producir descripciones o extracciones incorrectas, especialmente en OCR de documentos de baja calidad o imagenes ambiguas.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun la model card; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar las condiciones del modelo base Qwen2.5-VL.
- Caveats para produccion: el modelo parte de una base cuantizada a 4 bits (BNB NF4), lo que puede implicar una ligera perdida de precision frente a la version en precision completa; el recuento de parametros no esta verificado; el repositorio ocupa 84,8 GB, lo que requiere espacio de almacenamiento considerable; no hay benchmarks publicados que respalden las afirmaciones de rendimiento de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-VQA
- Modelo base: https://huggingface.co/unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit
