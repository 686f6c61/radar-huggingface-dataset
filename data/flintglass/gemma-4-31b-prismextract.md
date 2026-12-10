# flintglass/Gemma-4-31B-PrismExtract

## Resumen

Flintglass Gemma-4-31B-PrismExtract es un ajuste fino de tipo LoRA fusionado sobre `google/gemma-4-31b-it`, desarrollado por el usuario independiente flintglass y publicado bajo licencia Apache-2.0. Su proposito es muy concreto: convertir documentos de texto (o pares imagen-texto) en objetos JSON que cumplan estrictamente un JSON Schema proporcionado por el usuario, incluyendo la verificacion de invariantes aritmeticas entre campos (por ejemplo, que subtotal + impuestos sea igual al total de una factura).

El modelo parte de la arquitectura multimodal de Gemma 4 (entrada image-text-to-text) con 31.273.086.512 parametros en formato safetensors y un repositorio de 62,6 GB en BF16. El entrenamiento se realizo con SFT de una sola epoca sobre 3.547 ejemplos sinteticos del corpus `flintglass/PrismExtract-Hard-Corpus`, aplicando LoRA (r=32, alpha=64) unicamente sobre las proyecciones de atencion y densas del modulo de texto, preservando intactos los codificadores de vision y audio del modelo base.

La relevancia actual del modelo reside en su enfoque de extraccion estructurada para entornos empresariales: segun la model card, alcanza un 100,0% de conformidad con el esquema, 100,0% en invariantes matematicas y 100,0% en JSON crudo valido sobre el conjunto de evaluacion `PrismExtract-Hard`, con un 97,29% de coincidencia exacta global. No obstante, la propia model card advierte que el conjunto de test comparte el mismo pipeline sintetico que el de entrenamiento, por lo que las cifras no deben interpretarse como una medida de generalizacion fuera de distribucion con documentos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Gemma 4; ajuste LoRA fusionado sobre proyecciones de atencion y densas del modulo de texto |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M (18 GB) y Q5_K_M (21 GB) publicados en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-31b-it`, un transformer multimodal capaz de procesar entradas de imagen y texto. El ajuste fino se realizo mediante SFT con LoRA de una sola epoca en precision BF16, con rango r=32, alpha=64 y tasa de aprendizaje 5e-5, aplicado exclusivamente sobre las proyecciones de atencion y densas del modulo de texto. Los codificadores de vision y audio del modelo base se mantuvieron intactos, y los adaptadores se fusionaron posteriormente en safetensors BF16 limpios.

El corpus de entrenamiento es `flintglass/PrismExtract-Hard-Corpus`, compuesto por 3.547 ejemplos verificados de extraccion con esquema, generados de forma sintetica y publicados bajo Apache-2.0. Segun la model card, el 95% de los esquemas del conjunto `hard_test_700` no aparecen durante el entrenamiento, lo que se presenta como evidencia de generalizacion a esquemas no vistos. El prompt de sistema recomendado instruye al modelo a actuar como motor de extraccion JSON Schema de precision y a emitir unicamente el objeto JSON crudo, con `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Extraccion de objetos JSON que cumplen estrictamente un JSON Schema Draft-2020-12 proporcionado en el prompt.
- Verificacion de invariantes aritmeticas entre campos (sumas, impuestos, totales) segun los resultados reportados por el autor.
- Emision de JSON crudo valido sin texto adicional ni bloques de codigo, segun la evaluacion del autor.
- Procesamiento de entradas de texto e imagen-texto, heredado de la arquitectura Gemma 4.
- Generacion de texto y conversacion multi-turno a traves de la plantilla de chat de transformers.
- Capacidad de razonamiento desactivable mediante el parametro `enable_thinking` de la plantilla de chat (etiquetas think).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto del documento junto con un JSON Schema de factura y devuelve un objeto con proveedor, fecha, subtotal, impuestos y total, verificando que la aritmetica cuadre. Es adecuado porque el ajuste se entreno especificamente sobre este tipo de invariantes.
- Digitalizacion de contratos y polizas: se define un esquema con clausulas, fechas y partes implicadas, y el modelo emite el JSON conforme al esquema para su ingestion en un sistema de gestion documental.
- Procesamiento de formularios escaneados: al conservar el codificador de vision del modelo base, puede recibir la imagen del formulario junto con el esquema objetivo y devolver los campos estructurados.
- Pipelines ETL con validacion estricta: integrado en un flujo que valida la salida contra el JSON Schema antes de insertar en base de datos, el modelo reduce la necesidad de post-procesado correctivo gracias a su tasa reportada de conformidad del 100,0%.
- Extraccion de datos financieros con cuadre contable: en informes con desgloses de importes, el modelo puede comprobar que las sumas parciales coincidan con los totales declarados, lo que lo hace util en conciliacion automatizada.
- Normalizacion de documentos heterogeneos a un esquema comun: dado un esquema unico de destino, el modelo puede mapear documentos de distintos proveedores a una estructura uniforme para analitica posterior.
- Despliegue local en infraestructura propia: con las cuantizaciones GGUF Q4_K_M (18 GB) y Q5_K_M (21 GB) publicadas, es viable ejecutarlo en estaciones de trabajo con GPU de consumo alta gama sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto `PrismExtract-Hard` (decodificacion greedy, `do_sample=False`, `enable_thinking=False`), con coincidencia exacta de objeto JSON canonico, conformidad estricta con JSON Schema Draft-2020-12 e invariantes aritmeticas programaticas:

| Split | Documentos | `google/gemma-4-31b-it` (base) | `Gemma-4-31B-PrismExtract` | Delta | Schema / Math / Raw JSON |
|---|---:|---:|---:|---:|---:|
| Validation (`val_300`) | 300 | 87,33% | 96,33% | +9,00 pts | 100,0% / 100,0% / 100,0% |
| `PrismExtract-Hard` (`hard_test_700`) | 700 | 96,43% | 97,29% | +0,86 pts | 100,0% / 100,0% / 100,0% |
| Subconjunto sintetico con esquemas no vistos (95% de Hard) | 665 | 97,14% | 97,74% | +0,60 pts | 100,0% / 100,0% / 100,0% |

Comparativa de referencia publicada por el autor en el mismo benchmark `PrismExtract-Hard` (global / esquemas no vistos):

| Modelo | Global | Esquemas no vistos |
|---|---:|---:|
| Qwen3.6-35B-A3B | 99,00% | 99,25% |
| Qwen3.8-27B | 97,71% | 98,35% |
| Gemma-4-31B-PrismExtract | 97,29% | 97,74% |
| Gemma-4-31B-IT | 96,86% | 97,59% |
| GPT-OSS-120B | 96,00% | 96,24% |
| DeepSeek-V3.2 | 90,43% | 90,83% |

El autor advierte explicitamente que los documentos de test de `PrismExtract-Hard` comparten el mismo pipeline generador sintetico que el split de entrenamiento (esquemas disjuntos, pero no documentos humanos independientes fuera de distribucion), por lo que estas cifras no equivalen a una evaluacion OOD real.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,6 GB de pesos, por lo que se necesitan al menos 64-70 GB de memoria de GPU para cargar el modelo completo con margen para el contexto.
- VRAM estimada con cuantizacion GGUF: 18 GB para Q4_K_M y 21 GB para Q5_K_M, segun los datos del repositorio GGUF del autor.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: el modelo completo en BF16 no cabe en una RTX 4090 (24 GB); las versiones GGUF Q4_K_M y Q5_K_M si caben en tarjetas con 24 GB de VRAM, como la RTX 4090 o la RTX 3090.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText`), llama.cpp / `llama-cli` para los GGUF (verificado por el autor), y potencialmente otros runners compatibles con GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `PrismExtract-Hard` (global / no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-PrismExtract | 31,3 B | no disponible | 97,29% / 97,74% | Apache-2.0 | Hugging Face, GGUF |
| Qwen3.6-35B-A3B | 35 B (MoE, activos no disponibles) | no disponible | 99,00% / 99,25% | no disponible | no disponible |
| Qwen3.8-27B | 27 B | no disponible | 97,71% / 98,35% | no disponible | no disponible |
| Gemma-4-31B-IT (base) | 31,3 B | no disponible | 96,86% / 97,59% | Apache-2.0 | Hugging Face |
| GPT-OSS-120B | 120 B | no disponible | 96,00% / 96,24% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 90,43% / 90,83% | no disponible | no disponible |

Los datos de comparativa proceden exclusivamente de la tabla publicada por el autor en la model card; no se dispone de informacion adicional sobre contexto, licencia o parametros de los modelos de referencia.

## Limitaciones y advertencias

- El conjunto de evaluacion `PrismExtract-Hard` es sintetico y comparte el pipeline generador con el split de entrenamiento; el autor reconoce que no constituye una prueba OOD con documentos humanos reales.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar el procesamiento de documentos largos.
- El ajuste se limita a las proyecciones de texto; las capacidades de vision y audio son las del modelo base sin ajuste especifico para extraccion, por lo que el rendimiento en imagenes no esta validado por el autor.
- Riesgo de alucinacion en campos no presentes en el documento: no se documentan mecanismos de abstención ni de deteccion de campos ausentes.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o robustez del modelo.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, el modelo base Gemma 4 debe verificarse contra sus propios terminos de uso en la cadena de procedencia.
- El autor no publica resultados con `enable_thinking=True`; el modo de razonamiento puede alterar el formato de salida y romper la conformidad estricta con el esquema.
- El modelo tiene un proposito muy especializado: su uso como modelo conversacional general no esta evaluado y probablemente degrade respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract-GGUF
- Modelo relacionado PrismGuard: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Modelo relacionado PrismVerify: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
