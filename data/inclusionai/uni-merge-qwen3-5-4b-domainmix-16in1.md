# inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 4.660 millones de parametros publicado por inclusionAI el 23 de diciembre de 2026. Se obtiene fusionando 16 especialistas de codigo abierto (10 generalistas y 6 verticales) mediante el algoritmo CADS-Flow del toolkit Uni-merge, sin reentrenamiento adicional y sin sobrecoste de inferencia. Todos los expertos parten del mismo checkpoint base, Qwen/Qwen3.5-4B.

El modelo parte de un transformer de la familia Qwen3.5, con soporte de vision, razonamiento con etiquetas think y 16K de contexto en modo thinking. Su relevancia estriba en que demuestra que la fusion de pesos a partir de 16 fine-tunes especializados produce ganancias grandes frente al base en benchmarks muy dispares: MMLU de 57,0 a 83,0 (+26,0), MATH-500 de 50,4 a 79,0 (+28,6), GSM8K de 75,4 a 94,0 (+18,7) y MMMU de 40,4 a 56,3 (+15,9).

La ficha cubre la version 4B; el mismo procedimiento se aplica a variantes de 0,8B, 2B y 9B, y existe tambien una mezcla General-10in1 sin los seis dominios verticales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (4,66B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K en modo thinking (segun la evaluacion de MATH-500 y LiveCodeBench) |
| Tipos de cuantizacion | No disponibles en la model card; pesos publicados en bfloat16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue; incluye un experto de 50 lenguas africanas y otro de portugues por base de expertos |
| Licencia | Other (heredada del modelo base; terminos no especificados en la ficha) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 9,3 GB |
| Modo de razonamiento | Soporte de etiquetas think a 16K |
| Fusion | Model merging con CADS-Flow (Uni-merge), sin reentrenamiento |

## Arquitectura y entrenamiento

El modelo es un resultado de fusion de pesos, no de un entrenamiento nuevo. Los 16 expertos que se combinan son fine-tunes del mismo checkpoint Qwen/Qwen3.5-4B, lo que garantiza compatibilidad de parametros. La fusion se realiza con CADS-Flow, tambien llamado Uni-merge, un metodo que integra modelos especializados en un unico conjunto de pesos sin fase de reentrenamiento ni incremento de coste durante la inferencia (el resultado es un bfloat16 estandar de 4,66B).

Los 10 expertos generalistas cubren razonamiento matematico, codigo 3D, salidas estructuradas, uso de herramientas, OCR de documentos, extraccion documental, GUI grounding y razonamiento espacial; los 6 verticales aportan dominios de medicina, lenguas africanas, portugues, comercio electronico y otros. El resultado no aporta cambios arquitectonicos (no introduce decodificacion especulativa ni atencion lineal), sino que redistribuye la capacidad del base entre los dominios cubiertos.

## Capacidades

- Generacion de texto y razonamiento general, con modo thinking a 16K.
- Razonamiento matematico y resolucion de problemas (MATH-500 y GSM8K evaluados).
- Generacion de codigo, incluido codigo 3D, con evaluacion en HumanEval+ y LiveCodeBench.
- Salida estructurada y toma de decisiones con formato (Jev-Decisions).
- Uso de herramientas y funcion calling (experto NeoHorse-1).
- Vision-lenguaje: comprension de documentos, OCR (olmOCR-Bench), extraccion de informacion, grounding de interfaz grafica (ScreenSpot-Pro) y razonamiento espacial (vstar, EmbSpatial, ZoomBench).
- Multilingue: ingles, chino, portugues y cobertura de 50 lenguas africanas (AfriMMLU).
- Dominio medico y clinico: MedMCQA y VQA-RAD.
- Dominio de comercio electronico (Chinese-EcomQA).

## Casos de uso

- Extraccion de informacion de documentos en produccion: los expertos de OCR y extraccion fusionados (OCRia-1, LightOnOCR-3, NuExtract3) permiten procesar facturas, contratos o formularios con salida estructurada y comparar su calidad con olmOCR-Bench y HR-Bench-4K como referencia.
- Automatizacion de interfaz grafica: el experto de GUI grounding permite localizar elementos en pantallas capturadas y encadenar clics con uso de herramientas; util para testing de aplicaciones o agentes de escritorio.
- Atencion al cliente multilingue: la cobertura de ingles, chino, portugues y 50 lenguas africanas permite atender consultas en un unico modelo sin granjas de modelos por idioma.
- Analisis de imagenes medicas de bajo riesgo: VQA-RAD y MedMCQA lo hacen util como apoyo en informes preliminares; no sustituye criterio clinico.
- Generacion de codigo asistida en pipelines: el soporte de uso de herramientas y de codigo 3D permite integrarlo en CI/CD para tareas de manipulacion de escenas o scripts.
- Razonamiento matematico en entornos educativos: MATH-500 en 79,0 y GSM8K en 94,0 lo posicionan para tutoria automatizada con problemas de varios pasos.
- Analisis de catalogos y fichas de producto en comercio electronico: la fusion incluye un experto de Chinese-EcomQA, util para respuestas sobre atributos de producto a partir de imagenes.
- Busqueda visual y espacial en escenas: el experto ZoomGain-4B sostiene preguntas de posicion y relacion entre objetos (vstar, EmbSpatial).

## Benchmarks y rendimiento

| Benchmark | Base Qwen3.5-4B | UniMerge | Delta |
|---|---:|---:|---:|
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| MATH-500 (16K thinking) | 50,40 | 79,00 | +28,60 |
| LiveCodeBench | 28,00 | 30,86 | +2,86 |
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |

Medias agregadas publicadas por el autor: Common-8 (7 benchmarks) 67,04 → 73,92 (+6,88) y media de 15 benchmarks especializados 58,53 → 67,03 (+8,50). No hay comparativa con otros modelos externos en la ficha del autor.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 9,3 GB solo de pesos, aproximadamente 11-12 GB con cache de contexto corta; en cuantizacion 8 bits baja a ~5 GB y en 4 bits a ~2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 con contexto 16K en modo thinking.
- Consumidoras: cabe en RTX 4090 (24 GB) en bfloat16 con margen amplio; en RTX 4080 (16 GB) y RTX 3080 Ti en 8 bits; en RTX 4060 Ti 16 GB en 4 bits.
- Despliegue: transformers es la libreria oficial; por arquitectura Qwen3.5 y formato safetensors, vLLM, SGLang y TGI son opciones razonables; llama.cpp y Ollama si se generan GGUF (no se publican en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4,66B | 16K (thinking) | Si | Other | Hugging Face, endpoints |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Si | No disponible | Hugging Face |
| Uni-Merge-Qwen3.5-4B-General-10in1 | ~4B | No disponible | Si | Other | Hugging Face |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9B | No disponible | Si | Other | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Las ganancias de fusion provienen de 16 expertos distintos; en dominios no cubiertos por ninguno, el comportamiento frente al base es desconocido.
- No hay resultados en algunos benchmarks en los que el delta es muy bajo (MedMCQA +0,30, LiveCodeBench +2,86, VQA-RAD +1,55): en esos dominios no debe asumirse mejora sustancial.
- Riesgo de alucinacion en OCR y extraccion documental tipico de modelos VLM: se recomienda validacion de campos estructurados en produccion.
- Licencia "other" heredada; verificar terminos del modelo base Qwen3.5-4B antes de uso comercial.
- El contexto evaluado es 16K en modo thinking; el limite real de contexto no se documenta.
- El autor no publica ni sesgos conocidos ni evaluaciones de seguridad.
- No se ofrecen pesos cuantizados oficiales; las cuantizaciones mencionadas serian conversiones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- GitHub del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion de modelos: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
