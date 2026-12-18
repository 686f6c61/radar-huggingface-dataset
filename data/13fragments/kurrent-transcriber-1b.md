# 13fragments/kurrent-transcriber-1b

## Resumen

Kurrent Transcriber 1B es un modelo de visión-lenguaje de aproximadamente 1.010 millones de parámetros (1,01 B) desarrollado por 13fragments, especializado en reconocimiento de texto manuscrito histórico alemán (Kurrent, Sütterlin y escrituras relacionadas) a nivel de página completa. Se construye como un merge de LightOnOCR-3-1B de LightOn y del modelo LightOnOCR-3-1B-Historic-German-Handwriting de b-straub, y conserva la misma arquitectura, procesador de imagen y formato de entrada (únicamente la imagen de la página).

El modelo resuelve un problema concreto de las humanidades digitales y los archivos: transcribir documentos manuscritos alemanes de los siglos XVIII a XX línea por línea tal como están escritos, incluyendo marcado HTML `<table>` para registros tabulares y libros parroquiales (*Kirchenbücher*), sin modernización silenciosa ni traducción. La versión 1.2 (diciembre de 2026) refina la 1.1.1 mediante un ajuste supervisado de parámetros completos de 200 pasos a doble escala (1540 px y 2044 px) sobre 3.200 vistas (2.693 imágenes únicas).

Es relevante ahora porque ofrece pesos abiertos (CC BY-SA 4.0) con un tamaño de 1 B que permite ejecución local en CPU mediante GGUF, además de despliegue en servidores vLLM, lo que lo hace viable para proyectos de digitalización archivística con presupuesto de hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Mistral 3 (transformers, pipeline image-text-to-text); arquitectura heredada de LightOnOCR-3-1B |
| Parametros totales | 1.005.647.872 (~1,01 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la configuración recomendada usa 4.096 tokens de salida en modo general y 8.192 en modo tablas densas, con backend de contexto >= 16.384 para este último |
| Tipos de cuantizacion | GGUF Q8_0 (texto y mmproj), mmproj BF16 opcional; BF16 en el repo principal (safetensors) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC BY-SA 4.0 (pesos); CLI y código de inferencia bajo Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (llama.cpp) en repo separado |

## Arquitectura y entrenamiento

El modelo es un merge de dos modelos base: LightOnOCR-3-1B de LightOn y LightOnOCR-3-1B-Historic-German-Handwriting de b-straub. La arquitectura es de tipo vision-lenguaje con backbone Mistral 3, con 532 tensores en BF16, de los cuales 465 difieren respecto a la versión 1.1.1 (200 de visión y 265 del modelo de lenguaje) y 477 respecto a la 1.0. El procesador de imagen por defecto opera a 1540 px, con una escala adicional de 2044 px para tablas densas y registros de embarque.

El entrenamiento de la versión 1.2 consistió en un ajuste supervisado (SFT) de parámetros completos de 200 pasos a doble escala (1540 px + 2044 px) sobre 3.200 vistas que corresponden a 2.693 imágenes únicas, combinando 1.000 ejemplos de prosa de Parent A y datos de tablas y libros parroquiales. Los conjuntos de datos asociados son `dh-unibe/image-text_kurrent-xix`, `dh-unibe/image-text_historisches-grundbuch-basel_xix-xx` y `dh-unibe/image-text_german-20th-century`. No se documenta en la información disponible el uso de RLHF o DPO. La innovación técnica destacable es el modo diplomático (`--raw` / `raw_text`, cliente `lg-v2`) que preserva la `ſ` larga y las marcas originales, junto con la generación de tablas HTML parseables.

## Capacidades

- Transcripción de páginas completas de manuscritos históricos alemanes (Kurrent, Sütterlin y manos relacionadas) línea por línea, sin modernización ni traducción.
- Generación de marcado HTML `<table>` para registros tabulares de archivo y libros parroquiales.
- Modo diplomático (`--raw` / `raw_text`) que conserva la `ſ` larga y las marcas originales del documento.
- Entrada de página completa sin recorte de líneas: procesa imágenes de página en bruto con un paso fijo de máscara de borde.
- Soporte de dos escalas de imagen: 1540 px (por defecto, 4.096 tokens de salida) y 2044 px (tablas densas, 8.192 tokens de salida).
- Capacidad conversacional declarada en los metadatos del pipeline (`conversational`).
- Ejecución local en CPU mediante GGUF y en servidores con vLLM.
- No soporta otros idiomas distintos del alemán; los registros parroquiales daneses regresan a 2044 px.

## Casos de uso

- Digitalización de libros parroquiales (*Kirchenbücher*): el modelo transcribe registros tabulares completos generando HTML `<table>`, lo que permite alimentar bases de datos genealógicas tras revisión humana; en pruebas internas obtuvo 6/6 en tablas de *Kirchenbücher* de Wikimedia a 1540 px / 4.096 tokens.
- Procesamiento de censos y registros administrativos históricos: con la escala de 2044 px y 8.192 tokens de salida puede abordar tablas densas como los registros de población de Basilea (siglos XIX-XX) del dataset `historisches-grundbuch-basel`.
- Proyectos de investigación con corpus masivos: el caso de estudio del estudio médico de Baviera (1858-1861) con 26.325 páginas demuestra la viabilidad de transcribir corpus completos en hardware local con el camino GGUF.
- Archivística con presupuesto limitado: la ruta GGUF Q8_0 (1,09 GB) permite ejecutar la transcripción en portátiles y CPU sin GPU, con un rendimiento medido de 21,9 s/página en CPU x86 de 8 núcleos y 8,2 s/página en M1 Pro.
- Investigación histórica y policial: la transcripción diplomática con `--raw` preserva grafías originales (como la `ſ` larga), útil para expedientes judiciales y documentos legales históricos como el caso de estudio "The Fourth Man" (1883-1893).
- Integración en pipelines de humanidades digitales: el script `transcribe.py` acepta carpetas locales o PDF, lo que facilita el procesamiento por lotes de fondos documentales completos antes de la revisión humana línea por línea.
- Servicio de transcripción en servidor: el despliegue con vLLM permite atender solicitudes concurrentes de digitalización para instituciones archivísticas.

## Benchmarks y rendimiento

No se ha ejecutado la Kurrent Pages Benchmark gold para las versiones 1.2 ni 1.1.1; los registros históricos de benchmarks de versiones anteriores permanecen archivados en las etiquetas `v1.1` y `v1.0`. Los datos de evaluación disponibles en la información proporcionada son:

| Evaluacion | Resultado | Notas |
|---|---|---|
| POPP (tablas reales) | 21/21 (−17,2/−18,2 pp) | Modo `--raw` / `lg-v2` |
| BSB-90 | 42/60 y 41/60 | 14/15 volúmenes a 8.192 tokens |
| Tablas de *Kirchenbücher* de Wikimedia | 6/6 | A 1540 px / 4.096 tokens |
| Tablas espurias de prosa/Standesamt | 0 | Sin falsos positivos |
| Paridad BF16 en GGUF (tablas) | 10/12 estricto | Fallo de paridad en todas las configuraciones GGUF probadas |
| Regresión danesa DiEm a 2044 px | Documentada | Los registros parroquiales daneses regresan |
| Bucles HisClima a 1540 px | Documentados | Excepción Gate 1 de tablas densas autorizada por el propietario |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~1,01 B parámetros; en BF16 ocupa aproximadamente 2 GB de pesos, más el procesador de visión y el contexto. En GGUF Q8_0 el par descargable es de 1,09 GB (texto + mmproj Q8_0) o 1,47 GB con mmproj BF16.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargar el modelo en BF16 o cuantizado.
- Cabe en GPU consumer: sí, por el tamaño de 1 B; no se detallan modelos concretos.
- Opciones de despliegue: vLLM (servidor, con contexto >= 16.384 para el modo 2044 px / 8.192 tokens), llama.cpp (ruta GGUF, probado con `llama.cpp b12651`), transformers (usado en el demo Space), y el script `transcribe.py` con `uv` para carpetas locales o PDF.
- Latencia y throughput estimados: 21,9 s/página en CPU x86 de 8 núcleos y 8,2 s/página en M1 Pro (prueba v1.1) con GGUF; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B v1.2 | ~1,01 B | 4.096 tokens de salida (1540 px) / 8.192 (2044 px) | HTR alemán histórico, tablas HTML | CC BY-SA 4.0 | Pesos abiertos (safetensors + GGUF) |
| LightOnOCR-3-1B | ~1 B (base) | No disponible | OCR generalista | No disponible en la información | Pesos abiertos en Hugging Face |
| LightOnOCR-3-1B-Historic-German-Handwriting | ~1 B (base) | No disponible | Manuscrito alemán histórico | No disponible en la información | Pesos abiertos en Hugging Face |

El modelo comparte arquitectura, procesador e interfaz de entrada con LightOnOCR-3-1B y LightOnOCR-3-1B-Historic-German-Handwriting, por lo que es un reemplazo directo (*drop-in*) de ambos. No se dispone de datos comparativos de rendimiento frente a otros modelos de HTR en la información proporcionada.

## Limitaciones y advertencias

- La salida es un borrador: hay que verificar cada línea contra el escaneo antes de usarla como evidencia archivística, legal o genealógica.
- No se ha ejecutado la Kurrent Pages Benchmark gold para las versiones 1.2 ni 1.1.1; no hay puntuaciones selladas de benchmark para estas versiones.
- Fuera de alcance: extracción automática de entidades sin verificación, recortes de línea única (se alimentan páginas completas; las líneas adyacentes se filtran), dobles páginas sin dividir, idiomas distintos del alemán (los registros parroquiales daneses regresan a 2044 px) y afirmaciones de precisión a nivel de celda en tablas de archivo sin anotar.
- La paridad BF16 en tablas falla en todas las configuraciones GGUF probadas (10/12 estricto a 1540/4096); la parseabilidad del HTML no equivale a precisión de celda.
- Se documentan bucles en HisClima a 1540 px y una excepción Gate 1 de tablas densas autorizada por el propietario.
- Licencia CC BY-SA 4.0: requiere atribución y compartir igual; revisar implicaciones para uso comercial y productos derivados.
- Riesgo de alucinación: como todo modelo generativo aplicado a OCR, puede producir texto plausible no presente en el escaneo; la verificación humana es obligatoria.
- El demo Space ejecuta sobre transformers, por lo que su texto puede diferir ligeramente de los resultados con vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b
- GGUF para llama.cpp: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Demo Space: https://huggingface.co/spaces/13fragments/german-handwriting-ocr
- Colección "German handwriting: Kurrent and Sütterlin": https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Caso de estudio "Reading a Kingdom's Medical Survey": https://13fragments.com/blog/bavarian-medical-survey/
- Dataset del estudio médico de Baviera: https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Caso de estudio "The Fourth Man": https://13fragments.com/blog/the-fourth-man/
- Script de transcripción: https://huggingface.co/13fragments/kurrent-transcriber-1b/resolve/main/transcribe.py
- Modelo base LightOnOCR-3-1B: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base LightOnOCR-3-1B-Historic-German-Handwriting: https://huggingface.co/b-straub/LightOnOCR-3-1B-Historic-German-Handwriting
- Dataset Kurrent XIX: https://huggingface.co/datasets/dh-unibe/image-text_kurrent-xix
- Dataset Historisches Grundbuch Basel XIX-XX: https://huggingface.co/datasets/dh-unibe/image-text_historisches-grundbuch-basel_xix-xx
- Dataset alemán del siglo XX: https://huggingface.co/datasets/dh-unibe/image-text_german-20th-century
- Referencia arXiv: arxiv:2601.14251 (no se dispone de URL directa en la información proporcionada)
