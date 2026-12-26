# byte-ai-sa/byteai-ocr-pro

## Resumen

ByteAI-OCR-Pro es un adaptador PEFT (LoRA) sobre el modelo base SalahALHaismawi/Nuqta-Arabic-OCR-4B, desarrollado por ByteAI (byte.sa). Se trata de un motor de OCR y parsing estructurado de documentos en arabe y bilinguies arabe-ingles, con arquitectura de multi-adaptador guiada por layout. El modelo combina el VLM base de 4,75 mil millones de parametros con un motor de layout PP-DocLayoutV4 en formato ONNX y dos adaptadores LoRA especializados (uno para recorte quirurgico de tablas y otro para texto e ilustraciones).

La relevancia del modelo radica en su enfoque de cero contaminacion y licencia Apache-2.0 completamente limpia para uso comercial, junto con un rendimiento declarado por el autor de 77,8 en ArabicDocBench-public, superando a Jata-OCR-Mini (75,9) y ATHR-OCR-v1 (68,8). El punto fuerte es el manejo de documentos complejos: tablas anidadas, layouts academicos a dos columnas, horarios graficos sin lineas de rejilla y texto superpuesto sobre fotografias.

El modelo se publica en diciembre de 2026 y su repo ocupa 0,7 GB (los adaptadores y modelos de layout, no los pesos del VLM base, que residen en el modelo mencionado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo transformer (Qwen3.5, 4,75B) base + PEFT LoRA multi-adaptador + PP-DocLayoutV4 (ONNX) como motor de layout |
| Parametros totales | 4,75B en el modelo base; adaptadores LoRA: r=32 (table_crop_lora_v2) y r=16 (pass1_textfmt_lora) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ejecucion en bf16; el modelo base en 4,75B sugiere posibles cuantizaciones de terceros para el VLM) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapters), ONNX (layout engine PP-DocLayoutV4) |

## Arquitectura y entrenamiento

ByteAI-OCR-Pro es un sistema multi-etapa. El VLM base es Nuqta-Arabic-OCR-4B (Qwen3.5, 4,75B), sobre el que se cargan dos adaptadores LoRA en el mismo modelo: `table_crop_lora_v2` (r=32), especialista en tabla con recorte quirurgico en el pase 2, y `pass1_textfmt_lora` (r=16, escala 0,65), especialista en texto con figuras del pase 1. El pipeline usa PP-DocLayoutV4 (ONNX, 131 MiB) para detectar y segmentar regiones de layout, validar rejillas de tablas y disparar el recorte de tablas problematicas a 1,4 megapixeles cuando el primer pase produce errores de `rowspan`.

Los datos de entrenamiento, el numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. El autor destaca que el modelo es de "cero contaminacion" y comercialmente limpio bajo licencia Apache-2.0, y que ha sido evaluado sobre ArabicDocBench-public (105 paginas reales).

## Capacidades

- OCR de texto en arabe e ingles, incluido texto manuscrito (tag `handwriting`).
- Parsing de documentos estructurados: tablas HTML y Markdown con celdas combinadas, `rowspan`, celdas vacias y encabezados multinivel.
- Analisis de layout (deteccion de regiones, columnas, tablas y figuras) con PP-DocLayoutV4.
- Extraccion de tablas anidadas y densas (hasta 3 tablas compactas en una misma pagina).
- Manejo de layouts academicos a dos columnas y documentos bilinguies arabe-ingles.
- Preservacion de tablas graficas sin lineas de rejilla (horarios, infografias) con celdas vacias.
- Salida a texto/markdown/HTML con tablas.
- No se menciona soporte de tool calling, function calling, agentes ni multi-step reasoning en la informacion disponible.
- No se menciona modo thinking ni capacidades de audio u otras modalidades.

## Casos de uso

- Digitalizacion de archivos administrativos arabes: el modelo extrae texto e informacion estructurada de documentos oficiales con tablas, manteniendo la estructura de filas y columnas en HTML/Markdown para su insercion en sistemas de gestion documental.
- Procesamiento de revistas academicas y papers bilinguies: el sistema detecta regiones de layout, tablas estadisticas anidadas y encabezados en ingles/arabe, y los valida contra el motor de layout para reconstruir tablas con fidelidad estructural.
- Extraccion de tablas de informes financieros o estadisticos: dado que `table_crop_lora_v2` realiza un segundo pase de recorte quirurgico, es adecuado para tablas densas con celdas vacias y decimales negativos.
- Conversion de horarios y cuadrantes graficos a datos estructurados: el manejo de tablas sin rejillas y celdas vacias permite digitalizar horarios medicos o academicos impresos solo como diseño grafico.
- Pipeline de OCR en produccion con requisitos de licencia comercial: al ser Apache-2.0 total (modelo base, adaptadores y layout engine), se puede integrar en productos comerciales sin restricciones de licencia.
- Digitalizacion de documentos con texto manuscrito en arabe: el tag de handwriting facilita la captura de formularios y notas manuscritas en escenarios de atencion al ciudadano o gestion interna.
- Modo CPU offline: el autor ofrece un modelo hermano, byte-ai-sa/byteai-ocr-nano, para entornos sin GPU (no es este modelo, que requiere GPU).

## Benchmarks y rendimiento

Datos declarados por el autor sobre ArabicDocBench-public (105 paginas reales, 0 paginas fallidas, 4,60 s/pagina de media):

| Metrica | ByteAI-OCR-Pro | Jata-OCR-Mini | ATHR-OCR-v1 |
|---|---|---|---|
| Overall (ArabicDocBench-public) | 77,8 | 75,9 | 68,8 |
| Texto | no disponible (diferencia +3,4 sobre Jata) | no disponible | no disponible |
| Formateo | no disponible (diferencia +1,9 sobre Jata) | no disponible | no disponible |
| Tablas | no disponible (diferencia +0,4 sobre Jata) | no disponible | no disponible |
| Hard Tables | 94,1 | no disponible | no disponible |
| Hard Full Tables | 100,0 | no disponible | no disponible |
| Table TEDS (ejemplo tabla anidada) | 0,030 -> 0,990 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,66 GB en bf16 con todos los adaptadores cargados en un unico modelo base.
- GPU recomendadas: una sola GPU NVIDIA de 12-16+ GB; el autor indica 12-16+ GB. Con la VRAM pico de 10,66 GB cabe en GPUs como RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB), A5000/A6000 y A100/H100 (con holgura).
- En consumer GPU: si, en tarjetas de 12 GB o superiores (por ejemplo RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090). Por debajo de 12 GB no es adecuado segun el autor.
- Opciones de despliegue: el repo usa PEFT + ONNX (layout engine PP-DocLayoutV4); no se especifican vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 4,60 s/pagina de media en 105 paginas reales, 0 paginas fallidas, medido por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ArabicDocBench-public) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteAI-OCR-Pro | 4,75B + LoRA | no disponible | 77,8 (0 fallos) | Apache-2.0 | Hugging Face (PEFT/ONNX) |
| Jata-OCR-Mini | no disponible | no disponible | 75,9 | no disponible | no disponible |
| ATHR-OCR-v1 | no disponible | no disponible | 68,8 | no disponible | no disponible |
| SalahALHaismawi/Nuqta-Arabic-OCR-4B | 4,75B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgos conocidos: no informados en la informacion disponible; al estar entrenado sobre documentos arabes y bilinguies, puede tener sesgos hacia estilos tipograficos y formatos de documentos academicos o institucionales arabes.
- Riesgo de alucinacion: como VLM de generacion, puede producir texto plausible pero incorrecto en regiones degradadas, manuscritas ilegibles o documentos atipicos; el autor menciona validacion de rejillas para detectar tablas rotas, pero no garantiza exactitud total.
- Contexto e idioma: solo arabe e ingles; no se proporciona longitud de contexto; documentos en otros idiomas no estan soportados.
- Restricciones de licencia: Apache-2.0 en el modelo, adaptadores y layout engine, lo que permite uso comercial sin restricciones adicionales, segun el autor.
- Caveats para produccion: el modelo base (Nuqta-Arabic-OCR-4B) debe descargarse por separado; los adaptadores del repo (0,7 GB) no incluyen los pesos completos. Requiere GPU de 12+ GB para el modo bf16 declarado. El rendimiento (4,60 s/pagina) y los benchmarks son autoinformados por el autor; no se ha verificado de forma independiente en la informacion disponible.
- El modelo hermano byteai-ocr-nano (59,7 en ArabicDocBench) es una alternativa en CPU, pero con menor rendimiento; no confundir con este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/byte-ai-sa/byteai-ocr-pro
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Modelo hermano CPU: https://huggingface.co/byte-ai-sa/byteai-ocr-nano
- Space de demostracion: https://huggingface.co/spaces/byte-ai-sa/ByteAI-OCR-Pro
- Sitio del autor: https://byte.sa
