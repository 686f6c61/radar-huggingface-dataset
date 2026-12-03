# flintglass/PrismParse-8B-GGUF

## Resumen

PrismParse-8B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal PrismParse-8B, desarrollado por flintglass. Se trata de un ajuste fino de parametros completos sobre Qwen/Qwen3-VL-8B-Instruct, orientado especificamente a tareas de OCR estructurado: extraccion de documentos, tablas, recibos, facturas y formulas matematicas en LaTeX. El modelo base es un VLM (vision-language model) de aproximadamente 8.190 millones de parametros, y esta distribucion anade el proyector de vision en F16 junto con tres niveles de cuantizacion del modelo de lenguaje.

La relevancia de esta publicacion radica en que empaqueta un VLM especializado en parsing documental en un formato ejecutable con llama.cpp y Ollama, lo que permite desplegarlo en hardware de consumo. El autor reporta una media del 90,56% en cinco benchmarks, con resultados destacados de 90,19% en recibos CORD, 90,70% en facturas, 93,09% en tablas (1-NED) y 94,95% en OCR de LaTeX. La licencia Apache 2.0 facilita su uso comercial.

El repositorio ocupa 21,6 GB e incluye los pesos cuantizados y el proyector multimodal. La model card esta redactada en ingles y el modelo declara soporte de ingles y capacidades multilingues, aunque no se detalla la lista completa de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3-VL-8B-Instruct, con proyector de vision |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (mmproj), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles y multilingue (lista completa no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de lenguaje y proyector mmproj separados) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter fine-tuning) sobre Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje de aproximadamente 8.190 millones de parametros. La distribucion GGUF separa el proyector de vision en un fichero independiente en F16 (`PrismParse-8B-mmproj-F16.gguf`, ~1,2 GB), que debe emparejarse con cualquiera de las cuantizaciones del modelo de lenguaje.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La especializacion declarada es el parsing documental: documentos, tablas, recibos, facturas y OCR matematico en LaTeX. El autor remite a la model card del modelo base no cuantizado para la procedencia completa de los datos y las evaluaciones.

## Capacidades

- Extraccion de texto estructurado de documentos, con salida en formatos estrictos como JSON.
- Parsing de tablas con metrica 1-NED reportada del 93,09%.
- Procesamiento de recibos (CORD) y facturas con precisiones reportadas del 90,19% y 90,70% respectivamente.
- OCR de formulas matematicas y conversion a LaTeX, con 94,95% reportado.
- Comprension de imagenes mediante el proyector de vision en F16.
- Generacion de texto conversacional (tag `conversational`).
- Capacidades multilingues declaradas, sin desglose por idioma.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas en un ERP: el modelo recibe la imagen de la factura y devuelve un JSON estricto con lineas, impuestos y total, listo para ingestarse en un sistema contable. El formato Q4_K_M (~5 GB) permite ejecutarlo en una GPU de 8 GB.
- Extraccion de tablas de informes financieros: convierte tablas escaneadas en estructuras de datos con 1-NED del 93,09%, util para pipelines de analisis de datos que necesitan tablas parseadas de PDFs e imagenes.
- Procesamiento de recibos en aplicaciones de gestion de gastos: con 90,19% en CORD, el modelo puede extraer comercio, fecha, importes e impuestos de fotografias de tickets tomadas con movil.
- Conversion de apuntes cientificos a LaTeX: el 94,95% en OCR de LaTeX permite transcribir formulas manuscritas o impresas a codigo LaTeX editable en entornos academicos.
- OCR local con privacidad de datos: al ejecutarse con llama.cpp u Ollama en hardware propio (Q6_K en 12 GB de VRAM), los documentos sensibles no salen de la infraestructura del cliente.
- Servicio de parsing documental en servidor: la variante Q8_0 (~8,7 GB) ofrece precision practicamente sin perdida para un endpoint de extraccion de documentos en produccion.
- Preprocesado en pipelines de RAG documental: el modelo puede convertir PDFs escaneados e imagenes en texto y JSON estructurado antes de la indexacion vectorial.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (media de cinco benchmarks del 90,56%, +38,05 puntos sobre la referencia indicada):

| Benchmark | Resultado |
|---|---|
| Media 5 benchmarks | 90,56% |
| CORD (recibos) | 90,19% |
| Facturas | 90,70% |
| Tablas (1-NED) | 93,09% |
| OCR LaTeX | 94,95% |

No se han publicado en la informacion disponible los resultados desglosados de los cinco benchmarks ni las comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5 GB con Q4_K_M, ~6,7 GB con Q6_K, ~8,7 GB con Q8_0, mas ~1,2 GB del proyector mmproj en F16.
- GPU de consumo: Q4_K_M cabe en GPU de 8 GB y en Apple Silicon con 16 GB de memoria unificada; Q6_K requiere 12 GB de VRAM o 16 GB de memoria unificada; Q8_0 esta pensado para estaciones de trabajo y servidores.
- GPU recomendadas: no disponible de forma explicita; por tamano, cualquier GPU con 8-12 GB o mas de VRAM (RTX 3060/4060 en adelante) es suficiente para las cuantizaciones menores.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (verificado por el autor) y Ollama; otros motores compatibles con GGUF multimodal no se detallan.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismParse-8B-GGUF | 8.190 M | no disponible | OCR documental (Qwen3-VL-8B fine-tune) | Apache 2.0 | GGUF en HF |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | VLM generalista | no disponible | HF |
| Otros modelos de OCR documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados de benchmarks de los modelos alternativos, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez fuera del dominio documental.
- Riesgo de alucinacion en campos ausentes: en tareas de extraccion estructurada el modelo podria generar valores no presentes en la imagen; se recomienda validacion posterior y temperatura 0, como sugiere el ejemplo del autor.
- La lista completa de idiomas soportados no esta disponible; el unico idioma declarado explicitamente es el ingles.
- La longitud de contexto no se especifica en la informacion disponible.
- Los benchmarks reportados provienen del autor y no se presentan desglosados ni verificados de forma independiente.
- El modelo esta especializado en parsing documental; su rendimiento en tareas generales de vision o conversacion puede ser inferior al del Qwen3-VL-8B-Instruct original.
- Requiere emparejar siempre el fichero mmproj-F16 con la cuantizacion elegida; un proyector ausente o incompatible impide el procesamiento de imagenes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismParse-8B-GGUF
- Modelo base (pesos completos): https://huggingface.co/flintglass/PrismParse-8B
- Modelo original: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- llama.cpp: no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
