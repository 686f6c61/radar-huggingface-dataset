# ibrahima2222/ocr-long-horizon-258m

## Resumen

ocr-long-horizon-258m es un modelo de visión-lenguaje de 257,5 millones de parámetros desarrollado por el usuario ibrahima2222 y publicado en Hugging Face el 26 de diciembre de 2026. Está especializado en OCR y conversión de PDF a Markdown, y se ha obtenido mediante ajuste fino del modelo ibm-granite/granite-docling-258M, manteniendo la arquitectura estándar Idefics3ForConditionalGeneration sin necesidad de trust_remote_code.

El modelo resuelve el problema de extraer texto estructurado (Markdown, HTML de tablas) de documentos PDF en local, sin depender de servicios en la nube ni de modelos de decenas de miles de millones de parámetros. Su relevancia reside en que cabe en CPU: con cuantización Q8_0 de llama.cpp (178 MB) más el proyector visual mmproj-f16 (190 MB) alcanza entre 42 y 53 tokens por segundo en CPU y una precisión de 0,90 a 0,97 (1 - NED) en PDF de prosa inglesa limpia.

La ventana de contexto declarada es de 32.768 tokens (frente a los 8.192 del modelo base), con soporte para 12 idiomas o alfabetos (en, zh, ja, ko, ar, ru, hi, de, fr, es, el, he) y licencia Apache-2.0. La documentación del autor advierte, no obstante, que la precisión degrada de forma acusada cuando se empaquetan más de 2 páginas por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje Idefics3ForConditionalGeneration (transformer con proyector visual), RoPE configurado a 32.768 tokens |
| Parametros totales | 257,5M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados (precisión verificada solo hasta 2–4 páginas por pasada) |
| Tipos de cuantizacion | GGUF Q8_0 (178,0 MB), GGUF F16 (331,7 MB), mmproj F16 (190,0 MB); pesos safetensors F16/BF16 en el repositorio |
| Idiomas soportados | Multilingüe: en, zh, ja, ko, ar, ru, hi, de, fr, es, el, he (alfabetos latino, cirílico, árabe, devanagari, griego, hebreo, han, hangul, japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La arquitectura es Idefics3ForConditionalGeneration, un modelo de imagen-texto a texto con proyector visual y configuración RoPE ampliada a 32.768 tokens frente a los 8.192 del modelo base ibm-granite/granite-docling-258M. El modelo no requiere trust_remote_code y es compatible de forma nativa con la librería transformers. La decodificación con caché KV está habilitada en config.json y generation_config.json (text_config.use_cache), lo que aporta entre 4,75 y 5,75 tokens por segundo en CPU con PyTorch, unas 20 veces más rápido que sin caché.

El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Los conjuntos de datos declarados en las etiquetas son allenai/olmOCR-mix-1025 y nvidia/OCR-Synthetic-Multilingual-v2. La información disponible no indica si se emplearon técnicas de RLHF, DPO u otras fases de alineación. Sí se documenta explícitamente el uso de un mecanismo de parada anti-bucle (DegenerateLoopStopper y trim_degenerate_tail) en la inferencia de producción, porque los diseños con tablas densas y varias columnas tienden a generar bucles de repetición.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de imágenes de páginas y PDF, con salida en Markdown y HTML de tablas.
- Conversión de PDF a Markdown página a página mediante el script parse_pdf.py incluido.
- Procesamiento multilingüe sobre 12 idiomas y alfabetos, con mejoras sustanciales frente al modelo base en alfabetos no latinos.
- Comprensión de documentos estructurados (encabezados, listas, tablas, columnas) hasta 1–2 páginas por pasada.
- Inferencia 100 % local en CPU o GPU mediante llama.cpp, Ollama, transformers, vLLM, SGLang y Docker.
- Compatibilidad con servidores compatibles con la API OpenAI (llama-server en el puerto 8080) para uso con herramientas existentes.
- Generación con caché KV activada para decodificación rápida en PyTorch.
- Soporte de parada anti-bucle para evitar repeticiones en tablas y diseños densos.
- Capacidad conversacional básica (etiqueta conversational), aunque el uso previsto es el análisis de documentos.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo procesa cada página con --pages-per-shot 1 en llama.cpp a unos 45–50 tokens por segundo en CPU y alcanza 0,9119 (1 - NED) en páginas de prosa, por lo que es adecuado para pipelines de archivado local sin GPU.
- Conversión de manuales y currículums a Markdown: en PDF de prosa inglesa limpia obtiene entre 0,9001 y 0,9682 de precisión, con carga inferior a un segundo y tamaño total de 368 MB (Q8_0 + mmproj), lo que permite ejecutarlo en portátiles.
- Extracción de tablas en sistemas de gestión documental: aunque la precisión cae a 0,21–0,29 en páginas con varias tablas, el modelo genera HTML de tabla y, con el repetidor de bucles activo, es utilizable para extraer inventarios y presupuestos con revisión manual posterior.
- OCR multilingüe en servidores de atención al público: con 0,4147 en árabe, 0,3867 en devanagari, 0,4570 en hebreo y 0,5268 en japonés, cubre formularios e impresos en idiomas no latinos donde el modelo base obtiene valores muy inferiores (0,0141 en devanagari o 0,0414 en hebreo).
- Integración en flujos de agentes y herramientas de desarrollo: la compatibilidad con la API OpenAI de llama-server permite conectar el OCR a scripts, aplicaciones o pipelines de CI/CD como un servicio local en http://localhost:8080/v1.
- Despliegue en dispositivos sin GPU: la cuantización Q8_0 de 178 MB y el proyector de 190 MB caben en memoria de cualquier ordenador actual, lo que permite procesar facturas, partes médicos o contratos sin salida a internet y cumpliendo requisitos de soberanía de datos.
- Procesamiento por lotes en GPU: con vLLM o SGLang y transformers (use_cache=true) se puede servir el modelo como endpoint image-text-to-text en un clúster interno para digitalizar lotes grandes de PDF.
- Extracción de texto de documentación técnica (por ejemplo, páginas de manual de zlib): el autor verifica 0,9001–0,9682 de precisión y decodificación en 41,9–46,1 tokens por segundo sin bucles cuando se activa la parada explícita.

## Benchmarks y rendimiento

Resultados publicados por el autor (GPU PyTorch, 1024 px, use_cache=true y anti-loop stopper):

| Metrica | ocr-long-horizon-258m | granite-docling-258M (stock) | SmolVLM-256M-Instruct (stock) |
|---|---:|---:|---:|
| Parametros | 257,5M | 257,5M | 256,5M |
| Ventana de contexto configurada | 32.768 | 8.192 | 8.192 |
| PDF reales (olmOCR-mix-1025 Eval, 50 p) Acc (1 - NED) | 0,8196 | 0,7522 | 0,2066 |
| PDF reales (OmniDocBench Zero-Shot, 40 p) Acc (1 - NED) | 0,4407 | 0,5174 | 0,0992 |
| Analisis multilingüe 10 alfabetos (50 p) Acc (1 - NED) | 0,4180 | 0,2163 | 0,0569 |
| 4 paginas/pasada, 50 paginas (NED medio / NED tras 40 p) | 0,4859 / 0,4690 | no disponible | 0,8677 / 0,7846 |

Verificación independiente en CPU con llama.cpp Q8_0 y mmproj-f16:

| Carga de trabajo | Precision (1 - NED) | Velocidad de decodificacion | Notas |
|---|---:|---:|---|
| PDF de prosa inglesa limpia (manpage zlib, curriculum) | 0,9001 – 0,9682 | 41,9 – 46,1 tok/s | Parada limpia, sin bucles |
| Subconjunto olmOCR de 25 paginas (mediana / media) | 0,8535 / 0,7330 | 53,3 tok/s | Media afectada por 3 casos atipicos de bucle o longitud |
| 1 pagina/pasada (paginas 41–45) | 0,9119 (NED 0,0881) | ~45–50 tok/s | Modo por defecto recomendado |
| 2 paginas/pasada (zlib 2p / olmOCR 2p) | 0,9617 / 0,9167 | 43,5 – 48,5 tok/s | Adecuado para prosa limpia |
| 4 paginas/pasada (olmOCR p1–8 / p41–48) | 0,8169 / 0,5777 | 37,5 – 44,6 tok/s | Degrada en diseños densos |
| 8–10+ paginas/pasada | 0,4567 – 0,5821 | 22,7 – 32,7 tok/s | No recomendado |
| PDF con varias tablas complejas (tables_p2/p3) | 0,2117 – 0,2902 | 47,9 – 49,1 tok/s | Requiere anti-loop stopper |
| PyTorch CPU (fp32, use_cache=true) | 0,6689 – 0,9452 | 4,75 – 5,75 tok/s | ~20x mas rapido que use_cache=false |

Precisión por alfabeto (1 - NED, 1024 px):

| Alfabeto | Este modelo | granite-docling-258M (stock) |
|---|---:|---:|
| Arab | 0,4147 | 0,1103 |
| Cyrl | 0,3523 | 0,1165 |
| Deva | 0,3867 | 0,0141 |
| Grek | 0,4598 | 0,2688 |
| Hang | 0,4560 | 0,1357 |
| Hans | 0,0867 | 0,0080 |
| Hant | 0,2380 | 0,2699 |
| Hebr | 0,4570 | 0,0414 |
| Jpan | 0,5268 | 0,4273 |
| Latn | 0,8021 | 0,7705 |

## Requisitos de hardware

- VRAM estimada: el tamaño del repositorio es de 1,2 GB. Los artefactos GGUF pesan 178,0 MB (Q8_0), 331,7 MB (F16) y 190,0 MB (mmproj-f16), de modo que la inferencia en GGUF cabe en menos de 1 GB de memoria total.
- GPU recomendadas: no se especifican en la información disponible; el autor orienta el modelo a ejecución en CPU y documenta la inferencia en PyTorch en GPU (sin detallar modelo de tarjeta). Por tamaño, cualquier GPU con 1–2 GB de VRAM es suficiente en cuantización GGUF.
- Cabe en GPU de consumo: sí, con margen amplio (por ejemplo, cualquier GPU con 4 GB o más); el modelo también corre exclusivamente en CPU.
- Opciones de despliegue: llama.cpp (recomendado para CPU, llama-server con --mmproj y -c 8192), Ollama (Modelfile incluido), transformers (PyTorch), vLLM, SGLang, Docker y servidores compatibles con la API OpenAI.
- Latencia y throughput: en CPU con llama.cpp Q8_0, 41,9–53,3 tokens por segundo según carga, con carga inferior a 1 segundo. En PyTorch CPU con fp32 y use_cache=true, 4,75–5,75 tokens por segundo. Con 8–10 o más páginas por pasada la velocidad cae a 22,7–32,7 tokens por segundo y la precisión colapsa a 0,46–0,58.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PDF reales olmOCR Eval (1 - NED) | OmniDocBench Zero-Shot (1 - NED) | Multilingüe 10 alfabetos | Licencia/Disponibilidad |
|---|---:|---:|---:|---:|---:|---|
| ocr-long-horizon-258m | 257,5M | 32.768 | 0,8196 | 0,4407 | 0,4180 | Apache-2.0, Hugging Face (safetensors + GGUF) |
| granite-docling-258M (stock) | 257,5M | 8.192 | 0,7522 | 0,5174 | 0,2163 | Licencia del modelo base (no disponible en la informacion) |
| SmolVLM-256M-Instruct (stock) | 256,5M | 8.192 | 0,2066 | 0,0992 | 0,0569 | Modelo de Hugging Face; licencia no disponible en la informacion |

## Limitaciones y advertencias

- Tablas complejas y diseños académicos con varias columnas: el modelo queda por debajo del base en OmniDocBench (0,4407 frente a 0,5174) y cae a 0,21–0,29 en PDF con varias tablas sin post-entrenamiento específico de tablas.
- Alfabetos CJK y no latinos densos: Hans obtiene 0,0867 y Hant 0,2380, valores bajos pese a mejorar el modelo base; Hant incluso empeora (0,2699 en el stock). El modelo es insuficiente para chino denso a 1024 px.
- Escalado multipágina: aunque la ventana RoPE es de 32.768 tokens, la precisión verificada degrada de forma acusada más allá de 2–4 páginas por pasada; con 8–10 o más páginas se hunde a 0,46–0,58. Hay que procesar con 1–2 páginas por pasada.
- Riesgo de bucles degenerativos: en tablas densas y diseños multicolumna aparece repetición de HTML, tablas o párrafos si no se activa un parada anti-bucle; es imprescindible usar parse_pdf.py o repeat_penalty=1.05 y repeat_last_n=128 en llama.cpp.
- Riesgo de alucinación no documentado explícitamente, pero inherente a un modelo de 257,5M en OCR: en diseños densos pueden aparecer tokens repetidos o contenido mal transcrito, y los valores de precisión de 0,21–0,29 indican producción de texto incorrecto en esos casos. Para documentos con valor legal conviene revisión humana.
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin garantía; no se especifican restricciones adicionales en la información disponible.
- El recuento de parámetros no está verificado por la plataforma_y el tamaño del repositorio (1,2 GB) es reducido frente a modelos de su familia; no se han publicado resultados de entrenamiento detallados (número de tokens, composición) ni pruebas en idiomas individuales más allá de los alfabetos.
- No apta para contextos de más de 2–4 páginas consecutivas en producción, pese a los 32.768 tokens configurados: la ventana es nominal, no verificada a esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/ocr-long-horizon-258m
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-258M
- Datasets declarados en las etiquetas: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset declarado en las etiquetas: https://huggingface.co/datasets/nvidia/OCR-Synthetic-Multilingual-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
