# byte-ai-sa/byteai-ocr-pro

## Resumen

ByteAI-OCR-Pro es un adaptador PEFT (LoRA) publicado por byte-ai-sa sobre el VLM SalahALHaismawi/Nuqta-Arabic-OCR-4B, un modelo de 4,75B parámetros basado en Qwen3.5. Está especializado en OCR y parsing estructurado de documentos árabes y bilingües (árabe-inglés), y resuelve la extracción fiable de texto, tablas, estructura de página y escritura manuscrita en documentos reales, que los VLMs genéricos suelen romper.

El release es relevante porque logra sus mejores cifras con un único modelo base y un pico de 10,66 GB de VRAM en bf16, lo que permite desplegarlo en GPUs de 12–16 GB. El repo ocupa 0,7 GB e incluye dos adaptadores LoRA y modelos ONNX auxiliares de layout (PP-DocLayoutV4) y rectificación de cámara (UVDoc). Su licencia es no comercial (byteai-nc-1.0), lo que condiciona su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3.5 (base Nuqta-Arabic-OCR-4B) con adaptadores LoRA PEFT |
| Parametros totales | 4,75B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado/inferido en bf16); incluye modelos ONNX y safetensors PEFT |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | byteai-nc-1.0 (solo no comercial) |
| Formato de pesos | safetensors (adaptadores PEFT) + ONNX (PP-DocLayoutV4, UVDoc) |

Notas adicionales: pipeline image-to-text, librería peft, fecha de creación 2026-12-25, actualización 2026-12-26, 2 likes, 0 descargas. Adaptadores incluidos: `table_crop_lora_v2` (r=32, especialista en tablas, Pass-2) y `pass1_textfmt_lora` (r=16, scale 0.65, especialista en figuras/ilustraciones, Pass-1).

## Arquitectura y entrenamiento

La arquitectura es un VLM transformer (Qwen3.5) sobre el que se aplican dos adaptadores LoRA PEFT, cargados sobre un único modelo base. La inferencia se encadena en dos pasadas: una primera (Pass-1) con `pass1_textfmt_lora` para texto e ilustraciones, y una segunda (Pass-2) con `table_crop_lora_v2` que, tras localizar las tablas, realiza un recorte "quirúrgico" a 1,4 MP para copiarse a especialista de tablas complejas. El pipeline se apoya en `PP-DocLayoutV4` ONNX (131 MiB) para análisis de layout y en `UVDoc_grid.onnx` (31,8 MiB, empaquetado en `layout_models/`) para rectificación de imágenes capturadas con cámara.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de entrenamiento, ni si se emplearon fases de RLHF/DPO. Sí se indica la evaluación sobre 1.781 páginas no vistas y 6 benchmarks OCR reconocidos globalmente, así como 8 documentos árabes reales complejos en el showcase. El autor califica el entrenamiento de los adaptadores LoRA con rangos r=16 y r=32 y una escala de 0.65 para el primer adaptador.

## Capacidades

- OCR de texto árabe e inglés (impreso y manuscrito).
- Parsing y estructuración de tablas: salida en HTML con TEDS medido, incluyendo tablas anidadas, celdas vacías, cabeceras rotadas 90°, tablas sin bordes y decimales negativos.
- Análisis de layout de página mediante PP-DocLayoutV4.
- Rectificación de documentos capturados con cámara móvil (fotos oblicuas 150°+, curvadas/arrugadas, 0/40 falsos disparos en originales digitales limpios).
- Reconocimiento de escritura manuscrita árabe (mashriqi) y manuscritos históricos.
- Capacidad de manejar documentos académicos bilingües a dos columnas con varias tablas estadísticas de pequeño tamaño (hasta 3 tablas compactas de 9%/7%/3% de área de página).
- Soporte de tool calling y funciones: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible (el encuadre es un pipeline OCR de dos pasadas predefinido, no un agente).
- Capacidades multilingües: limitadas a árabe e inglés.
- Capacidades especiales: Pass-1/Pass-2 con adaptadores LoRA específicos; rectificación UVDoc; showcase interactivo con overlay de layout.

## Casos de uso

- Digitalización de archivos y prensa árabe histórica: el modelo OCR de manuscritos y escaneos con 2,05% CER en `ArabicOCR`, 2,67% CER en `Hindawi` y 28,93% CER en manuscritos `Muharaf HW`, adecuado para digitalización masiva en entornos de investigación (uso no comercial por licencia).
- Extracción de tablas de informes, revistas académicas y documentación estadística: convierte tablas complejas y anidadas a HTML con 90,28% TEDS (94,56% RTL) en KITAB-Bench, evitando la transcripción manual cuando hay decenas o cientos de páginas.
- Procesamiento de documentos capturados con móvil en campo: gracias a UVDoc y 85,93% Edit-Sim en MDPBench Arabic (incluyendo fotos móvil), es útil para inspecciones o censos donde las fotos se toman en ángulo, curvadas o con sombras.
- Parsing de documentos de gestión y horarios/calendarios impresos: maneja infografías coloridas con celdas de esquina vacías y cabeceras complejas (0,980 TEDS en el ejemplo de horario médico semanal), útil para digitalizar tablas de turnos, calendarios y planes.
- Análisis de documentos técnicos bilingües árabe-inglés: dos columnas de prosa con cabeceras de revista en inglés y tablas estadísticas en árabe, para repositorios científicos y bibliotecas públicas (uso no comercial).
- Pipeline de OCR offline en CPU como alternativa: aunque ByteAI-OCR-Pro requiere GPU, el autor ofrece el hermana `byte-ai-sa/byteai-ocr-nano` (59,7 en ArabicDocBench en CPU pura) para despliegues sin VRAM; conviene evaluar cuál encaja si no hay GPU disponible.
- Extracción estructurada de datos para bases de conocimiento y búsqueda: salida HTML de tablas y texto permite construir índices de búsqueda interna sobre documentos árabes, siempre que el uso final sea no comercial.

## Benchmarks y rendimiento

Los resultados publicados en la información disponible son:

| Benchmark | Métrica | ByteAI-OCR-Pro | Referencias mencionadas |
|---|---|---|---|
| ArabicDocBench-public | Overall | 77,8 | Jata-OCR-Mini 75,9; ATHR-OCR-v1 68,8 |
| ArabicDocBench-public | Text / Mashriqi Handwriting | 55,0 / 12,0 | Jata-OCR-Mini inferior en el pilar |
| ArabicDocBench-public | Format / Tables / Hard Tables | 91,0 / 87,5 / 94,1 | Jata-OCR-Mini inferior en todos los pilares |
| KITAB-Bench Tables (456/456) | HTML TEDS (RTL / Struct) | 90,28% (94,56% / 98,20%) | GPT-4o 85,76%; Gemini-2.0-Flash 83,08%; AIN-7B 75,94%; Qwen2.5-VL-7B 59,31% |
| KITAB-Bench Tables | Plotly CSV Jaccard | 67,87% | GPT-4o 66,36%; Gemini-2.0-Flash 65,55% |
| Misraj-DocOCR (400/400) | CER / WER / Edit-Sim | 9,98% / 17,94% / 90,52% | Baseer-3B 25% WER / 66% TEDS; Gemini 2.5 Pro 37% WER / 31% CER; Azure Doc Intelligence 27% CER |
| Misraj-DocOCR | Table TEDS | 71,59% | Baseer-3B 66% TEDS |
| MDPBench Arabic (160/160) | Edit-Sim / CER | 85,93% / 15,60% | — |
| MDPBench Arabic | RTL tables / fotos oblicuas / curvadas / digital limpio | 94,63% / 91,29% / 90,13% / 88,81% | 0/40 falsos disparos de rectificación |
| OmniDocBench English (210 pág.) | English Table TEDS / Edit-Sim | 86,55% / 81,40% | 7 dominios en inglés |
| KITAB-Bench (450 págs. libro/escaneo/manuscrito) | Macro CHrF / CER | 79,84 / 0,112 | Hindawi 2,67% CER; ArabicOCR 2,05% CER; Muharaf HW 28,93% CER |

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 10,66 GB en bf16, con todos los adaptadores cargados sobre un único modelo base, más los modelos ONNX auxiliares (PP-DocLayoutV4 131 MiB, UVDoc 31,8 MiB).
- GPU recomendadas: entorno de una sola GPU NVIDIA de 12–16 GB; para este rango encajan RTX 4070 Ti / 4080 / 4090, L4, A10G y A100 (con holgura). El propio autor reporta evaluación en una GPU de 12–16 GB con <11 GB de pico.
- Cabe en consumer GPU: sí, en GPUs NVIDIA de 12 GB o más (RTX 3060 12GB, 4070 12GB, 4080, 4090).
- Opciones de despliegue: librería peft + transformers (el repo es PEFT, con safetensors y ONNX); el material no cita integraciones específicas con vLLM, llama.cpp, Ollama o TGI, así que conviene verificar compatibilidad antes de usar esos runners. Existe una variante CPU hermana (byteai-ocr-nano) para despliegue sin GPU.
- Latencia y throughput estimados: 4,60 s/página de media sobre 105 páginas reales de ArabicDocBench, con 0 fallos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteAI-OCR-Pro | 4,75B (LoRA sobre base) | no disponible | 77,8 ArabicDocBench; 90,28% TEDS; 85,93% Edit-Sim MDPBench | byteai-nc-1.0 (no comercial) | HF: byte-ai-sa/byteai-ocr-pro |
| ByteAI-OCR-Nano | no disponible | no disponible | 59,7 ArabicDocBench en CPU | no disponible | HF: byte-ai-sa/byteai-ocr-nano |
| Jata-OCR-Mini | no disponible | no disponible | 75,9 ArabicDocBench (inferior en todos los pilares) | no disponible | no disponible |
| ATHR-OCR-v1 | no disponible | no disponible | 68,8 ArabicDocBench | no disponible | no disponible |
| Baseer-3B | 3B | no disponible | 25% WER / 66% TEDS en Misraj-DocOCR | no disponible | no disponible |
| GPT-4o | no disponible | no disponible | 85,76% TEDS / 66,36% Plotly CSV en KITAB-Bench Tables | propietaria | API |
| Gemini-2.0-Flash | no disponible | no disponible | 83,08% TEDS / 65,55% Plotly CSV en KITAB-Bench Tables | propietaria | API |
| Qwen2.5-VL-7B | 7B | no disponible | 59,31% TEDS en KITAB-Bench Tables | Apache-2.0 (según modelo base) | HF/Wide availability |

## Limitaciones y advertencias

- Licencia no comercial: byteai-nc-1.0 restringe el uso comercial y de lucro; el autor indica que hay que contactar con ByteAI para uso comercial o con ánimo de lucro.
- Idiomas limitados a árabe e inglés; otros idiomas no están soportados ni evaluados.
- No se documentan en esta entrada los sesgos del modelo, la longitud de contexto máxima ni el número de tokens de entrenamiento.
- Riesgo de alucinación en OCR: como VLM generativo, podría introducir texto o celdas inexistentes; en tablas validadas con TEDS el comportamiento es bueno, pero no hay tasas de error reportadas para contenido fuera de los benchmarks.
- Rendimiento desigual por dominio: 12,0 en Mashriqi Handwriting en ArabicDocBench y 28,93% CER en manuscritos Muharaf HW indican que el manuscrito históricamente difícil sigue siendo un punto débil.
- Dependencias adicionales ONNX (PP-DocLayoutV4, UVDoc) y pipeline de dos pasadas: requiere integrar el flujo completo (layout + rectificación + adaptadores), no solo cargar el adaptador.
- Repo de solo 0,7 GB y 0 descargas en el momento de la ficha: ecosistema y tooling comunitario todavía incipientes; conviene verificar compatibilidad con runners estándar.
- El aviso de la model card es explícito sobre el carácter no comercial y la necesidad de contacto para uso empresarial; no asumir uso comercial por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/byte-ai-sa/byteai-ocr-pro
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Space interactivo: https://huggingface.co/spaces/byte-ai-sa/ByteAI-OCR-Pro
- Variante CPU: https://huggingface.co/byte-ai-sa/byteai-ocr-nano
- Licencia: https://huggingface.co/byte-ai-sa/byteai-ocr-pro/blob/main/LICENSE
- Web del autor: https://byte.sa
