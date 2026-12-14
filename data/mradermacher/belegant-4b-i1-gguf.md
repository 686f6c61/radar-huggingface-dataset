# mradermacher/belegant-4b-i1-GGUF

## Resumen

`mradermacher/belegant-4b-i1-GGUF` es la colección de cuantizaciones GGUF en formato imatrix (i1) del modelo multimodal `keyvan-ai/belegant-4b`, especializado en OCR y procesamiento de documentos administrativos y financieros en alemán, francés e italiano. El modelo base está orientado a la extracción estructurada de información de facturas, recibos, facturas electrónicas (e-invoice), documentos ZUGFeRD y QR-bills suizos, un nicho con alta demanda en la digitalización contable de Europa central.

El modelo base cuenta con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y capacidad de visión, lo que lo sitúa en la categoría de modelos pequeños-multimodales aptos para despliegue en hardware modesto. La versión GGUF que nos ocupa la publica mradermacher, un cuantizador de referencia en el ecosistema llama.cpp, y ofrece un abanico amplio de niveles de compresión (desde IQ1_S de 1,6 GB hasta Q6_K de 3,6 GB), lo que permite ajustar el equilibrio entre calidad y huella de memoria.

Su relevancia actual radica en que combina dos factores poco frecuentes: especialización documental en idiomas europeos concretos (no inglés) y licencia Apache 2.0, lo que facilita su integración en productos comerciales de gestión documental sin las restricciones habituales de otros modelos de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con visión; arquitectura interna no detallada en la información proporcionada) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también disponible imatrix.gguf para generar cuantizaciones propias) |
| Idiomas soportados | de (alemán), fr (francés), it (italiano) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `keyvan-ai/belegant-4b`: no se especifica si emplea un transformer multimodal estándar con encoder visual tipo ViT, un modelo híbrido o alguna variante con atención lineal. Los metadatos de Hugging Face indican que es un modelo de visión (`vision` en los tags) y que el pipeline es conversacional, pero no se documentan el número de capas, dimensiones ocultas, mecanismo de atención ni el proceso de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO o SFT).

Sí se conoce el proceso de cuantización aplicado por mradermacher: se trata de cuantizaciones i1 generadas con una matriz de importancia (imatrix) obtenida con el calibrado de llama.cpp, que habitualmente mejora la calidad respecto a las cuantizaciones estáticas para un mismo tamaño. El repositorio incluye el fichero `belegant-4b.imatrix.gguf` (0,1 GB) para que terceros puedan reproducir o generar cuantizaciones propias. Los ficheros mmproj (necesarios para la parte visual en llama.cpp) se distribuyen en el repositorio estático `mradermacher/belegant-4b-GGUF`, no en este repositorio i1.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) y extracción de texto desde imágenes de documentos.
- Procesamiento de documentos administrativos y financieros: facturas, recibos, facturas electrónicas (e-invoice), documentos ZUGFeRD y QR-bills.
- Comprensión de imagen (visión) combinada con generación de texto conversacional.
- Extracción estructurada de campos (presumiblemente en formato JSON o similar, aunque no se detalla en la información disponible).
- Multilingüe en alemán, francés e italiano (los tres idiomas declarados en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas en Alemania, Francia e Italia: el modelo puede recibir la imagen de una factura y extraer campos clave (número, fecha, emisor, importe, IVA) gracias a su capacidad de visión y su entrenamiento específico en documentos administrativos de esos idiomas.
- Procesamiento de facturas electrónicas ZUGFeRD: útil en flujos contables que reciben PDFs híbridos con XML embebido y necesitan validar o complementar la información visual con la estructurada.
- Gestión de QR-bills suizos: el modelo está etiquetado específicamente para QR-bill, por lo que encaja en pipelines de conciliación bancaria y contabilidad de pymes suizas (en italiano, francés o alemán).
- Automatización de gastos y notas de gasto: extracción de recibos fotografiados por empleados para sistemas de expense management, reduciendo la introducción manual en departamentos financieros.
- Integración en ERPs y software de contabilidad: al ser Apache 2.0 y estar en GGUF, puede desplegarse on-premise en servidores modestos o incluso en equipos de oficina, algo crítico cuando los datos fiscales no pueden salir de la empresa.
- Clasificación y enrutado documental: usar el modelo para identificar el tipo de documento (factura, recibo, albarán) antes de enviarlo a un pipeline posterior, aprovechando su conocimiento del dominio documental.
- Extracción en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,8 GB) o IQ4_XS (2,7 GB) permiten ejecutar el modelo en GPUs consumer o incluso en CPU, lo que facilita prototipado y despliegue en pymes sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,6 GB (IQ1_S) y ~3,6 GB (Q6_K) solo para los pesos; hay que añadir la memoria del mmproj (proyección visual) y el KV cache, no cuantificados en los datos proporcionados. En la práctica, con Q4_K_M (2,8 GB) se recomienda disponer de al menos 4-6 GB de VRAM para trabajar con imágenes.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en el segmento profesional, A10, L4, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q3/Q4; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 4 GB, aunque con pérdida de calidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. Para la parte visual es necesario cargar el mmproj del repositorio estático. vLLM y TGI no soportan GGUF de forma nativa en la mayoría de configuraciones, por lo que para esos backends habría que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| belegant-4b (este modelo, vía GGUF i1) | ~4,2 B | no disponible | OCR documental de/fr/it (facturas, ZUGFeRD, QR-bill) | Apache 2.0 | GGUF en HF (mradermacher) y base en keyvan-ai |
| Qwen2.5-VL-3B / 7B | 3 B / 7 B | hasta 128K (según variante) | Visión generalista multilingüe | Apache 2.0 (3B) / licencia específica (7B) | Amplia en HF, GGUF y safetensors |
| PaddleOCR-VL / modelos OCR especializados | variable | no disponible | OCR y layout documental | variable según proyecto | Repositorios públicos |
| InternVL2.5-4B | ~4 B | hasta 32K (según variante) | Visión generalista | MIT / Apache según variante | HF, GGUF comunitario |

La ventaja diferencial de belegant-4b frente a modelos de visión generalistas del mismo tamaño es su especialización en documentos administrativos europeos (ZUGFeRD, QR-bill, facturas en de/fr/it), un dominio donde los modelos generalistas suelen requerir prompts muy elaborados o fine-tuning. En contrapartida, carece de benchmarks públicos que permitan comparar su precisión de extracción frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar especializado en documentos de Alemania, Francia, Italia y Suiza, su rendimiento fuera de esos países o formatos puede degradarse.
- Riesgo de alucinación: como todo modelo generativo aplicado a OCR, puede inventar campos o importes en documentos ilegibles o de baja calidad; en contextos fiscales o contables conviene validar la salida con reglas o revisión humana.
- Limitaciones de contexto o idioma: solo se declaran de, fr e it; no hay garantía de buen rendimiento en español, inglés u otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones relevantes, pero conviene revisar la licencia del modelo base (`keyvan-ai/belegant-4b`) y de los datos de entrenamiento por si hubiera condiciones adicionales no reflejadas en los tags.
- Caveats para producción: las cuantizaciones IQ1/IQ2 tienen pérdida de calidad notable (la propia model card las etiqueta como "for the desperate"); para producción se recomienda Q4_K_M o superior. Es imprescindible cargar el mmproj del repositorio estático para que funcione la parte visual. El repositorio i1 no incluye mmproj.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/belegant-4b-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/belegant-4b-GGUF
- Modelo base: https://huggingface.co/keyvan-ai/belegant-4b
- Página de descargas del cuantizador: https://hf.tst.eu/model#belegant-4b-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
