# kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4

## Resumen

CellGemma-E4B-WHT128-HLUT4 es una cuantización derivada del modelo base google/cellgemma-e4b, orientada a biología computacional de célula única (single-cell), transcriptómica y biología de perturbaciones. Lo publica kapitoshkina-ai como un artefacto de infraestructura de metrología computacional para entornos regulados y aislados de red (air-gapped), con inferencia en C++17 sin dependencias de Python ni salida de red. El repositorio ocupa 11,7 GB y declara 1371 descargas y 2 likes en Hugging Face.

El modelo hereda la arquitectura de texto de la familia Gemma 4 (etiqueta gemma4_text, base google/cellgemma-e4b) y añade una capa de cuantización propia identificada como WHT128-HLUT4, con referencias a codificación entrópica rANS y a la retícula E8 de Gosset en las versiones sucesoras. La model card indica que esta revisión concreta está retirada y congelada como línea base histórica (Wave 11), sustituida por variantes E8-RANS4 y E8-RANS3.

Su relevancia radica en el nicho: despliegue on-premise en hospitales, laboratorios clínicos y casas de diseño de semiconductores, con controles de calidad alineados con ISO/IEC/FDA/NIST y sin tráfico saliente. No es un modelo de propósito general, sino un artefacto especializado con requisitos de validación propios de cada instalación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (gemma4_text), derivada de google/cellgemma-e4b; cuantización WHT128-HLUT4 |
| Parametros totales | No disponible (el sufijo E4B sugiere del orden de 4B, sin cifra confirmada en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens de caché KV (según la model card) |
| Tipos de cuantizacion | WHT128-HLUT4 (este repo); las variantes sucesoras declaran E8-RANS4 (~4,0 bpw) y E8-RANS3 (~3,0 bpw) |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF, Google) para el modelo base; ingeniería declarada Apache-2.0 |
| Formato de pesos | safetensors (repo de 11,7 GB) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como una cuantización del checkpoint google/cellgemma-e4b, con relación base_model_relation: quantized. La model card menciona que las variantes sucesoras se transcodifican directamente desde BF16/FP32 con "42 capas de atención sin pérdida", módulos PLE y "13 decodificadores de Stage-2". Para esta revisión WHT128-HLUT4 no se detallan hiperparámetros de arquitectura ni datos de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones.

Las innovaciones técnicas declaradas son de infraestructura más que de modelado: 27 binarios ELF64 compilados en C++17 con Full RELRO, PIE y NX, enlazados sin libcurl, libssl ni getaddrinfo, con enlace exclusivo a 127.0.0.1 y montajes de pesos en O_RDONLY. Se citan además técnicas de codificación entrópica rANS en SRAM, retícula E8 de Gosset, redes digitales GF(2) para cuasi-Monte Carlo y un desconfundidor de Lüders certificado según ISO/IEC 4879:2024. Todas estas afirmaciones proceden de la model card del autor y no se han verificado de forma independiente.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Dominio especializado en célula única, transcriptómica y biología de perturbaciones, con referencias explícitas a ERAP1 y HLA-B27.
- Inferencia local en entornos aislados de red, con binarios C++17 sin runtime de Python.
- Ejecución sobre múltiples familias de silicio declaradas: AMD Instinct MI50 (ROCm gfx906), Tenstorrent Blackhole P150A, Google Cloud TPU Trillium v6e, NVIDIA Blackwell SM120 y DGX Spark SM121a.
- Verificación offline mediante el objetivo make iso-evidence y cabeceras de gobernanza clínica opcionales (--ca-statutory-headers).
- Firma post-cuántica declarada con NIST FIPS 205 (SLH-DSA-SHA2-256s, 29.792 B).
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis transcriptómico de célula única en laboratorio clínico: el modelo se usaría para interpretar matrices de expresión génica y anotar poblaciones celulares dentro de la red local del laboratorio, sin exportar datos de pacientes, aprovechando el enlace exclusivo a 127.0.0.1 y la ausencia de librerías de red.
- Biología de perturbaciones en investigación traslacional: evaluación de respuestas a perturbaciones génicas en modelos celulares, con el foco declarado en ERAP1 y HLA-B27, en un entorno donde los datos de cribado no pueden salir de la instalación.
- Despliegue en hospital con requisitos de calidad: integración del binario y sus evidencias de validación en el sistema de gestión de calidad del centro, apoyándose en las referencias a ISO 13485, ISO 14971 e IEC 62304 que cita la model card.
- Verificación regulatoria de documentación: generación y comprobación de texto técnico en pipelines internos con controles de polaridad de seguridad farmacológica, según las 8 comprobaciones declaradas sobre FDA BLA 125433 (21 CFR 201.57).
- Auditoría de trazabilidad y procedencia: uso de las firmas SLH-DSA y del inventario CycloneDX 1.5 para demostrar integridad de pesos y binarios ante auditores externos.
- Evaluación comparativa de metrología entre hardware: reproducción del mismo resultado sobre MI50, Blackhole P150A, TPU v6e y Blackwell para validar repetibilidad según ISO 5725-2 antes de estandarizar una plataforma.
- Procesamiento de propiedad intelectual en bóvedas privadas: análisis de documentación técnica sensible en máquinas sin egreso de red, con montajes de pesos en solo lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona métricas internas del autor (por ejemplo, una relación GRK2:ADORA2A de 39,73:1 sobre 225.113 células y un recorte CVaR_0.96 de 9,993x en cuasi-Monte Carlo), pero no son benchmarks estándar de modelos de lenguaje y no se acompañan de comparaciones verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo pesa 11,7 GB en safetensors; las variantes sucesoras declaran ~4,0 bpw (E8-RANS4) y ~3,0 bpw (E8-RANS3), lo que sitúa el peso en el rango de pocos GB, pero la cifra exacta de este checkpoint no se indica.
- GPU recomendadas según la model card: AMD Instinct MI50 (ROCm gfx906), Tenstorrent Blackhole P150A, Google Cloud TPU Trillium v6e, NVIDIA Blackwell SM120 y DGX Spark SM121a, con host AMD EPYC 7542.
- Cabe en GPU de consumo: no disponible. La documentación no menciona RTX 4090 ni otras GPU consumer.
- Opciones de despliegue: binarios C++17 propios (27 binarios ELF64) con enlace a 127.0.0.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma-E4B-WHT128-HLUT4 | Cuantización WHT128-HLUT4 de CellGemma-E4B, retirada (Wave 11) | No disponible | 1.048.576 tokens de KV | HAI-DEF (base) | Hugging Face, 11,7 GB |
| CellGemma-E4B-E8-RANS4 | Sucesora, ~4,0 bpw, sin doble cuantización | No disponible | No disponible | HAI-DEF (base) | Hugging Face |
| CellGemma-E4B-E8-RANS3 | Sucesora, ~3,0 bpw | No disponible | No disponible | HAI-DEF (base) | Hugging Face |
| google/cellgemma-e4b | Modelo base sin cuantizar | No disponible | No disponible | HAI-DEF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Repositorio retirado y congelado: la model card indica que WHT128-HLUT4 quedó obsoleto en la Wave 12 en favor de E8-RANS4 y E8-RANS3. No debería usarse para despliegues nuevos.
- Licencia HAI-DEF (Health AI Developer Foundations): es una licencia con términos específicos de Google para aplicaciones sanitarias; conviene revisar sus restricciones antes de cualquier uso comercial o clínico.
- Idioma único: solo inglés. No hay soporte multilingüe declarado.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación. Al ser un modelo de dominio biomédico, cualquier salida con implicaciones clínicas requiere validación humana.
- Afirmaciones no verificadas: las referencias a cumplimiento ISO, FDA, NIST y a técnicas como la retícula E8 o el desconfundidor de Lüders proceden únicamente de la model card del autor; no hay evidencia independiente en la información disponible.
- Dependencia de hardware poco común: el despliegue declarado asume plataformas específicas (MI50, Blackhole P150A, TPU v6e, Blackwell) y una pila C++17 propia; la portabilidad a entornos estándar no está documentada.
- Ausencia de datos de entrenamiento y de benchmarks públicos dificulta evaluar la calidad real frente al modelo base.
- El tamaño de 11,7 GB del repositorio no se corresponde con una cuantización de 4 bits típica de un modelo de ~4B; no se explica en la información disponible qué contiene ese volumen.

## Enlaces

- Repositorio principal: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4
- Variante sucesora E8-RANS4: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
- Variante sucesora E8-RANS3: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS3
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
