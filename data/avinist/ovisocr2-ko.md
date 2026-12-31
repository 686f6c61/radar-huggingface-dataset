# avinist/OvisOCR2-Ko

## Resumen

OvisOCR2-Ko es un modelo compacto de OCR end-to-end para documentos y texto manuscrito en coreano, desarrollado por el usuario avinist como ajuste fino de ATH-MaaS/OvisOCR2. Recibe una imagen de pagina y genera un unico documento Markdown en orden de lectura natural, cubriendo texto en coreano e ingles, tablas en HTML, formulas en LaTeX y regiones visuales, sin necesidad de una pipeline separada de deteccion de layout.

El modelo parte de la arquitectura qwen3_5 del modelo base (etiqueta `qwen3_5` en el Hub) y cuenta con 1.107.265.600 parametros segun los metadatos del Hub (la model card lo describe como 0.86B). El ajuste se centra en corregir el principal defecto del base en documentos coreanos: la sustitucion de caracteres chinos en palabras sino-coreanas, que se reduce 17,6 veces (de 8,46 a 0,48 caracteres por pagina en 769 paginas impresas), preservando el 82,9 % de los hanja genuinos.

Su relevancia actual radica en que, con un solo pase y menos de 1B de parametros, alcanza 0,849 de puntuacion global en KoOCR-Bench v2 (877 paginas publicas), superando a modelos de 4B como OCRia-1 (0,841) y quedando a 0,002 de PaddleOCR-VL-1.6 (0,851), que requiere dos etapas. Esta publicado con licencia Apache 2.0 y soporte de vLLM, lo que facilita su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal qwen3_5 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.107.265.600 segun metadatos del Hub (0,86B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 8,9 GB) |

## Arquitectura y entrenamiento

OvisOCR2-Ko es un ajuste fino supervisado de ATH-MaaS/OvisOCR2, un modelo multimodal de tipo image-text-to-text basado en la familia qwen3_5 segun las etiquetas del Hub. El modelo procesa la imagen de una pagina completa y genera directamente la representacion estructurada de su contenido: texto en Markdown, tablas como `<table>...</table>`, formulas en LaTeX e imagenes o graficos como etiquetas `<img>` con coordenadas de bounding box escaladas a [0, 1000). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal documentada es la adaptacion especifica al dominio coreano: el modelo base destacaba en documentos en ingles y chino (96,58 en OmniDocBench v1.6) pero generaba caracteres chinos espurios en palabras sino-coreanas y tenia dificultades con escritura manuscrita coreana. El ajuste reduce la fuga de CJK impreso de 8,46 a 0,48 caracteres por pagina en 769 paginas impresas (17,6 veces menos) y de 10,38 a 0,44 en las 877 paginas totales (23,6 veces menos), con un 88,9 % de paginas impresas sin ningun CJK espurio, manteniendo el 82,9 % de los hanja legitimos.

## Capacidades

- OCR end-to-end de una sola pasada: convierte la imagen de una pagina en un unico documento Markdown en orden de lectura natural, sin pipeline externa de deteccion de layout.
- Reconocimiento de texto impreso y manuscrito en coreano e ingles.
- Extraccion de tablas como estructuras HTML `<table>`, con puntuaciones especificas en subtareas de formato (`tbl_form`) y contenido (`tbl_text`) de tabla.
- Conversion de formulas a LaTeX.
- Deteccion de regiones visuales (graficos, imagenes) con coordenadas de bounding box escaladas a [0, 1000) mediante etiquetas `<img>`.
- Preservacion del texto original sin traduccion ni parafraseo, segun el prompt recomendado por el autor.
- Soporte de modo conversacional mediante chat template de transformers, con parametro `enable_thinking=False` en el ejemplo de inferencia (etiquetas think desactivadas).
- Compatible con vLLM (incluido `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes ni audio.

## Casos de uso

- Digitalizacion masiva de boletines oficiales: el modelo obtiene 0,053 CER en la porcion `gwanbo_table` de KoOCR-Bench v2, por lo que es adecuado para convertir paginas escaneadas de boletines y documentos administrativos coreanos a Markdown con tablas fieles.
- Extraccion de tablas contables y estadisticas: alcanza 0,972 TEDS en `accounting_table` (78,2 % de grillas exactas) y 0,881 TEDS en `kostat_wide`, lo que lo hace apto para ingestas de informes financieros y tablas anchas de organismos estadisticos.
- Procesamiento de formularios medicos: con 0,063 CER en `medical_form_synth`, puede alimentar pipelines de extraccion de datos de formularios clinicos escaneados hacia bases de datos estructuradas.
- Analisis de patentes y documentacion tecnica: 0,070 CER y 0,999 de acierto en orden de lectura (`patent_exp`) lo hacen util para indexar expedientes de patente coreanos con orden de lectura correcto para busqueda y resumen posterior.
- Reconocimiento de etiquetas de medicamentos y prospectos: 0,126 CER en `drug_label` permite extraer principio activo, dosis y advertencias de fotografias de envases en aplicaciones farmaceuticas.
- Transcripcion de manuscritos y examenes: 0,201 CER en `handwritten_rw11`, 0,258 en `suneung2026` y 0,303 en `handwritten_owner20` lo hacen viable para digitalizar apuntes, examenes y manuscritos coreanos con revision humana.
- Servicio de OCR como API: al ser compatible con vLLM y `endpoints_compatible`, puede desplegarse como servidor OpenAI-compatible para conversion de PDFs escaneados a Markdown en un pipeline de RAG documental.
- Archivado de documentos historicos con hanja: al preservar el 82,9 % de los hanja genuinos y reducir la fuga de CJK espurio, sirve para digitalizar textos mixtos hangul-hanja sin contaminar el corpus.

## Benchmarks y rendimiento

Resultados en KoOCR-Bench v2 segun la model card (OvisOCR2-Ko evaluado en 877 paginas publicas; el resto de modelos de referencia en 1.070 paginas del leaderboard o en el mismo subconjunto indicado):

| Modelo | Alcance | Total | Tables | Text | Hand | Order |
|---|---|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (API) | 1.070p board | 0,924 | 0,920 | 0,901 | 0,948 | 0,941 |
| Upstage Document Parse (API) | 1.070p board | 0,868 | 0,856 | 0,838 | 0,901 | 0,918 |
| PaddleOCR-VL-1.8 (2-stage) | 1.070p board | 0,864 | 0,881 | 0,817 | 0,811 | 0,978 |
| NAVER CLOVA OCR (API) | 1.070p board | 0,853 | 0,874 | 0,736 | 0,943 | 0,800 |
| PaddleOCR-VL-1.6 (2-stage) | 1.070p board | 0,851 | 0,879 | 0,814 | 0,755 | 0,976 |
| OCRia-1 (4B) | 1.070p board | 0,841 | 0,889 | 0,801 | 0,718 | 0,929 |
| OvisOCR2-Ko (0,86B, 1-pass) | 877p public | 0,849 | 0,882 | 0,830 | 0,748 | 0,925 |
| KDL-Frontier-Parser-nano-v2 (1,2B) | 1.070p board | 0,819 | 0,896 | 0,812 | 0,580 | 0,921 |
| PepperOCR-VL (4B) | 1.070p board | 0,810 | 0,751 | 0,849 | 0,836 | 0,976 |
| OvisOCR2 Base (0,86B, 1-pass) | 877p public | 0,792 | 0,845 | 0,787 | 0,594 | 0,933 |
| PaddleOCR-VL-1.6 (0,96B, 1-pass) | 877p public | 0,778 | 0,749 | 0,782 | 0,782 | 0,909 |
| LightOnOCR-3-0.8B | 1.070p board | 0,776 | 0,848 | 0,861 | 0,435 | 0,928 |
| MinerU 2.5 | 1.070p board | 0,758 | 0,804 | 0,810 | 0,478 | 0,984 |

Resultados por porcion (877 paginas publicas): `accounting_table` 0,972 TEDS (78,2 % de grillas exactas); `kostat_wide` 0,881 TEDS; `tables` 0,772 TEDS; `kdi_headings` 0,049 CER; `gwanbo_table` 0,053 CER; `medical_form_synth` 0,063 CER; `patent_exp` 0,070 CER (0,999 de orden); `drug_label` 0,126 CER; `handwritten_rw11` 0,201 CER; `suneung2026` 0,258 CER; `user_real` 0,265 CER; `handwritten_owner20` 0,303 CER.

En una muestra estrictamente emparejada de 88 paginas (`koocr_printed.jsonl`), OvisOCR2-Ko obtiene 0,823 frente a Mistral OCR 4 (0,868), OvisOCR2 Base (0,798) y PaddleOCR-VL-1.6 de un pase (0,760). No se han publicado resultados de benchmarks generalistas como MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra exacta. Con 1.107.265.600 parametros, en BF16 los pesos ocupan aproximadamente 2,2 GB; el repo completo ocupa 8,9 GB, pero incluye activos adicionales. El ejemplo de vLLM configura `gpu_memory_utilization=0.8` con `tensor_parallel_size=1`.
- GPU recomendadas: el autor no especifica modelos. Por tamano de pesos, una GPU consumer con 8 GB o mas (RTX 3070/4060 Ti/4070 en adelante) deberia poder alojar el modelo en BF16 o FP16 junto con el cache de imagenes y KV; las GPUs de datacenter (A100, H100) permiten mayor concurrencia y `max-model-len` de 16.384.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o superiores, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: vLLM (servidor y API Python documentados por el autor, con `--trust-remote-code` y `--limit-mm-per-prompt '{"image":1,"video":0}'`) y transformers (libreria declarada, con chat template). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Total KoOCR-Bench v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OvisOCR2-Ko | 1,107B (0,86B segun card) | 1-pass, coreano | 0,849 (877p) | Apache 2.0 | Hugging Face |
| OvisOCR2 Base | 0,86B | 1-pass, ingles/chino | 0,792 (877p) | no disponible en la informacion | Hugging Face (ATH-MaaS/OvisOCR2) |
| PaddleOCR-VL-1.6 | 0,96B (1-pass) / 2-stage | OCR estructurado | 0,851 (2-stage, board) / 0,778 (1-pass, 877p) | no disponible | board de benchmark |
| OCRia-1 | 4B | 1-pass | 0,841 (board) | no disponible | board de benchmark |
| NAVER CLOVA OCR | API propietaria | OCR comercial | 0,853 (board) | propietaria | API |
| Mistral OCR 4 | no disponible | OCR comercial/API | 0,868 en muestra de 88p | no disponible | API |

## Limitaciones y advertencias

- Rendimiento desigual por tipo de documento: en manuscrito y documentos reales de usuario el CER sube a 0,201-0,303 (`handwritten_rw11`, `suneung2026`, `user_real`, `handwritten_owner20`), muy por encima de las porciones impresas, lo que exige revision humana en esos casos.
- El modelo genera caracteres chinos en palabras sino-coreanas en un 11,1 % de las paginas impresas (684 de 769 sin CJK), aunque la tasa se reduce 17,6 veces respecto al base.
- Solo soporta coreano e ingles; no hay evaluacion ni declaracion de soporte para otros idiomas.
- Sesgos concretos del modelo (genero, dialecto, sesgo de dominio) no estan documentados en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo de OCR, puede parafrasear o inventar contenido en imagenes de baja calidad; el prompt recomendado insiste en preservar el texto original sin traduccion ni parafraseo.
- La licencia Apache 2.0 permite uso comercial, pero la model card no incluye analisis de riesgos de la base ATH-MaaS/OvisOCR2 ni de los datos de entrenamiento de terceros.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo remoto del repositorio y debe evaluarse antes en entornos de produccion.
- Contexto limitado a 16.384 tokens en la configuracion de ejemplo, lo que puede restringir paginas muy densas o con salida Markdown extensa.
- Los resultados de KoOCR-Bench v2 se publican sobre un subconjunto de 877 paginas publicas frente a 1.070 paginas de los modelos de referencia en el leaderboard, por lo que la comparacion directa con algunas entradas no es estrictamente equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/avinist/OvisOCR2-Ko
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Repositorio GitHub: https://github.com/avinist/ovisocr2-ko
