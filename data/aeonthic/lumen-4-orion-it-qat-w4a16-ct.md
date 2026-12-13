# Aeonthic/Lumen-4-Orion-it-qat-w4a16-ct

## Resumen

Lumen 4 Orion it qat w4a16 ct es una cuantizacion del modelo multimodal google/gemma-4-31B-it-qat-q4_0-unquantized, publicada por el desarrollador Aeonthic bajo el paraguas de su serie Lumen 4. El modelo conserva la arquitectura y las capacidades del Gemma 4 de 31B en su variante instruction-tuned con cuantizacion consciente del entrenamiento (QAT), y anade una capa de cuantizacion w4a16 en formato compressed-tensors orientada a su despliegue en runtimes de inferencia de alto rendimiento.

El interes principal de esta publicacion es la fidelidad de reconstruccion de pesos declarada: una similitud coseno de pesos del 99,99989897 % respecto a los pesos de referencia en BF16, manteniendo el formato estandar Q4_0. Se trata de una metrica de reconstruccion de pesos, no de precision downstream, tal y como advierte el propio autor en la model card.

El modelo resuelve el problema de servir un modelo multimodal de 31.273.088.876 parametros en entornos con VRAM limitada, con un repositorio de 25,1 GB y un fichero cuantizado de 16,10 GiB. La licencia Apache 2.0 y la compatibilidad con llama.cpp, vLLM y SGLang lo hacen candidato para despliegues de produccion con requisitos de memoria moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a16, formato Q4_0, compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo) y GGUF (fichero cuantizado de 16,10 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 de 31B en variante instruction-tuned, segun se deduce del identificador del modelo base (google/gemma-4-31B-it-qat-q4_0-unquantized). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base de Google y no se reproduce en esta ficha.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica un esquema w4a16 (pesos en 4 bits, activaciones en 16 bits) sobre un modelo que ya habia pasado por cuantizacion consciente del entrenamiento (QAT) en formato Q4_0. El resultado se empaqueta con compressed-tensors y se declara compatible con llama.cpp sin kernels personalizados ni modificaciones del runtime. La metrica de similitud coseno de pesos (99,99989897 %) cuantifica la fidelidad de reconstruccion respecto a los pesos BF16 de referencia, no el rendimiento en tareas downstream.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruction-tuned.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), lo que permite tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 de 31B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con entrada multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto al texto del usuario y responder en conversaciones multi-turno, gracias a su naturaleza image-text-to-text.
- Extraccion de datos de documentos escaneados: facturas, albaranes o formularios pueden procesarse como imagen y devolverse como texto estructurado, aprovechando la componente visual del modelo.
- Asistente de codigo en IDE: la variante instruction-tuned del Gemma 4 de 31B permite autocompletado, explicacion y refactorizacion de codigo; la cuantizacion w4a16 reduce la VRAM necesaria para servirlo junto al resto de herramientas del entorno de desarrollo.
- Moderacion de contenido con contexto visual: clasificacion de imagenes y texto combinados en plataformas de contenido generado por usuarios, con un modelo de 31B que cabe en una sola GPU de 24 GB en su formato cuantizado.
- Generacion aumentada por recuperacion (RAG) multimodal: indexacion de documentos con imagenes y consulta en lenguaje natural, desplegando el modelo con vLLM o SGLang para aprovechar el batching continuo.
- Prototipado e investigacion en vision-lenguaje: evaluacion de tecnicas de cuantizacion QAT sobre modelos multimodales, usando la similitud coseno de pesos como metrica de control de calidad.
- Despliegue en entornos con presupuesto de memoria ajustado: el fichero GGUF de 16,10 GiB permite servir el modelo en configuraciones de una sola GPU consumer de gama alta, algo inviable con el modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la similitud coseno de pesos (99,99989897 %), que mide fidelidad de reconstruccion de pesos y no precision en tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB para el fichero GGUF w4a16 de 16,10 GiB, mas el espacio de cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para despliegues de produccion con batching; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en una sola GPU.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas de VRAM (RTX 3090, RTX 4090) en el formato cuantizado; el modelo en BF16 no cabria en estas tarjetas.
- Opciones de despliegue: llama.cpp (compatibilidad declarada sin kernels personalizados), vLLM, SGLang y vllm.cpp, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen 4 Orion it qat w4a16 ct | 31,27 B | no disponible | w4a16 Q4_0, GGUF y safetensors | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it-qat-q4_0-unquantized (modelo base) | 31,27 B | no disponible | QAT Q4_0 sin cuantizar | Apache 2.0 | Hugging Face |
| Gemma 4 31B it en BF16 | 31,27 B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros desarrolladores (Llama, Qwen, Mistral en el rango de 30B multimodales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La similitud coseno de pesos no es una medida de precision downstream; el propio autor lo advierte. Un valor alto de esta metrica no garantiza que el modelo mantenga el rendimiento del original en benchmarks de tareas.
- El modelo hereda los sesgos y riesgos de alucinacion del Gemma 4 de 31B instruction-tuned; no se documentan evaluaciones de sesgo especificas para esta cuantizacion.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues con requisitos concretos de ventana de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la calidad de la cuantizacion.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de uso comercial del modelo base de Google antes de un despliegue en produccion.
- El formato w4a16 requiere runtimes con soporte de compressed-tensors; la compatibilidad con llama.cpp se declara, pero no se aportan pruebas de rendimiento ni de calidad en ese runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aeonthic/Lumen-4-Orion-it-qat-w4a16-ct
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
