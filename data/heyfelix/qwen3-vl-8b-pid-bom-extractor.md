# heyfelix/qwen3-vl-8b-pid-bom-extractor

## Resumen

`heyfelix/qwen3-vl-8b-pid-bom-extractor` es un adaptador LoRA de tipo PEFT sobre el modelo visión-lenguaje `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`, desarrollado por el usuario heyfelix y orientado a una tarea vertical muy concreta: la extracción verbatim de etiquetas (tags) de diagramas de tuberías e instrumentación (P&ID) de ingeniería química y la generación de listas de materiales (BOM) en Excel. El adaptador se entrenó con Unsloth `FastVisionModel` ajustando simultáneamente las capas de visión y de lenguaje a resolución nativa (`resize="max"`), con rango LoRA 16 y alpha 16.

El modelo resuelve un problema clásico de digitalización documental industrial: convertir hojas P&ID de gran formato (4000×3000 px o más) en libros `.xlsx` con varias pestañas (`Equipment_List`, `Valve_List`, `Instrument_Index`, `Line_List`, `All_Raw_Tags`) mediante una herramienta de tiling solapado incluida en el repositorio (`scripts/pid_to_excel.py`). Su relevancia radica en que ataca el cuello de botella de la ingeniería de detalle (revisión manual de planos para construir BOM), aunque con métricas de precisión que aún no alcanzan el nivel de producción estricto.

El repositorio ocupa 0,2 GB, se publica bajo licencia CC BY-SA 4.0 y declara inglés y chino como idiomas. La información disponible se limita a la model card; no hay paper, demo ni documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un VLM transformer Qwen3-VL de 8B; se ajustan capas de visión y de lenguaje |
| Parametros totales | No disponible en la model card (modelo base Qwen3-VL-8B; el adaptador LoRA tiene r=16, lora_alpha=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base referenciado es `unsloth-bnb-4bit` (4 bits); no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (PEFT / LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`, un modelo visión-lenguaje de la familia Qwen3-VL en versión Instruct cuantizada a 4 bits. El ajuste se realizó con Unsloth `FastVisionModel` activando `finetune_vision_layers=True` y `finetune_language_layers=True`, con `r=16`, `lora_alpha=16`, `resize="max"` y `train_on_responses_only=True`. Según la model card, el entrenamiento se ejecutó en una NVIDIA L4 con un pico de VRAM de 16,24 GB, en 136 pasos (2 épocas, 42,49 minutos), con pérdida de entrenamiento de 0,0658 y pérdida de validación de 0,0237.

El conjunto de datos combinó 540 muestras de entrenamiento y 56 de validación: dibujos CAD sintéticos multiestilo con BOM y recortes reales de alta resolución (1024×1024) procedentes de `Dataset-P&ID` / `PID2Graph` (Zenodo 14803338, CC BY-SA 4.0) y de las hojas 0–449 de `mgupta70/PIDQA`. La partición de evaluación se hizo a nivel de hoja (hojas 450–499) para evitar fuga de datos. La innovación técnica destacable es el emparejamiento del adaptador con una herramienta de tiling solapado de 1024×1024 que permite procesar planos completos de gran formato y deduplicar los tags extraídos entre teselas.

## Capacidades

- Extracción verbatim de etiquetas de P&ID preservando espacios, guiones, barras, paréntesis, símbolos de grado, marcas de pulgada y etiquetas de tubería rotadas 90°.
- Generación de BOM estructurada en JSON con esquema validado (100 % de validez de esquema en el benchmark de 30 planos retenidos).
- Clasificación de atributos de válvulas: acción de fallo (`FO`/`FC`) y estado de bloqueo (`LO`/`LC`/`CSO`/`CSC`).
- Clasificación de instrumentos por tipo y montaje (`Field`/`DCS`/`SIS`) e identificación de lazos (Loop ID).
- Extracción de líneas de tubería con tamaño nominal, código de fluido y especificación.
- Procesamiento de imágenes de gran formato mediante tiling solapado con deduplicación posterior.
- Salida conversacional `image-text-to-text` en inglés y chino.
- No se documenta soporte de tool calling, agentes, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Digitalización de BOM de ingeniería: a partir de hojas P&ID escaneadas o exportadas a PNG de 4000×3000 px o más, el pipeline `scripts/pid_to_excel.py` genera un `.xlsx` con cinco pestañas listas para revisión por el equipo de instrumentación y tuberías.
- Revisión de listas de válvulas en proyectos de detalle: el modelo extrae tag, tipo, acción de fallo y estado de bloqueo, lo que permite contrastar contra la especificación del cliente antes de emitir la lista de compra.
- Inventario de instrumentación para integración DCS/SIS: la clasificación de montaje (`Field`/`DCS`/`SIS`) y el Loop ID facilitan la carga inicial en bases de datos de control de proyectos.
- Control de calidad de planos recibidos de terceros: la pestaña `All_Raw_Tags` con inventario verbatim sirve para detectar discrepancias entre el plano y la BOM entregada por el contratista.
- Migración de archivos históricos: digitalización masiva de planos en papel o PDF de plantas existentes para construir un gemelo digital documental.
- Extracción de líneas de tubería para estimación de materiales: tamaño nominal, código de fluido y especificación alimentan hojas de cálculo de cantidades.
- Prototipado de asistentes de ingeniería: el adaptador puede integrarse en una interfaz conversacional que responda preguntas sobre el contenido de un plano concreto.

## Benchmarks y rendimiento

Benchmark 1: hojas completas retenidas de `mgupta70/PIDQA` (hojas 450–499), métrica de coincidencia exacta de conjunto de tags (zero-tolerance):

| Pipeline | Precision | Recall | F1 | Exact-Set Match |
|---|---:|---:|---:|---:|
| Base Qwen3-VL-8B (hoja completa a 1600 px) | 60,0 % | 18,2 % | 27,9 % | 25,0 % |
| Base Qwen3-VL-8B + tiling solapado 1024×1024 | 82,5 % | 100,0 % | 90,4 % | 50,0 % |
| `pid-bom-extractor` + tiling solapado 1024×1024 | 61,4 % | 81,8 % | 70,1 % | 25,0 % |

Benchmark 2: extracción de BOM de 4 tablas en 30 planos retenidos multiestilo:

| Metrica | Base Qwen3-VL-8B | `pid-bom-extractor` |
|---|---:|---:|
| Validez de esquema JSON | 96,7 % | 100,0 % |
| F1 exacto de todos los tags verbatim (P / R / F1) | 31,9 % | 90,7 % (90,9 % / 90,5 %) |
| F1 de búsqueda dirigida por prefijo | 50,0 % | 100,0 % |
| Precisión de atributos de válvula `FO/FC` y `LO/CSO` | 0,0 % | 75,8 % |
| Tasa de alucinación en teselas vacías (FPR) | 0,0 % | 0,0 % |

Nota: en el Benchmark 1 el adaptador obtiene métricas inferiores al modelo base con tiling solapado en coincidencia exacta de conjunto, lo que sugiere una especialización orientada a la estructura de BOM del Benchmark 2 más que a la recuperación exhaustiva de tags en hojas completas.

## Requisitos de hardware

- El entrenamiento se realizó en una NVIDIA L4 con pico de 16,24 GB de VRAM.
- Inferencia del modelo base en 4 bits: cabe en GPUs de consumo con 16 GB o más (RTX 4080, RTX 4090, RTX 5070 Ti) si se mantiene la cuantización bnb-4bit; en FP16 el modelo de 8B requiere aproximadamente 16–20 GB, por lo que encaja en A100 40 GB, H100 80 GB, L40S o RTX 4090 de 24 GB.
- El pipeline de tiling 1024×1024 multiplica el número de llamadas por hoja, por lo que la VRAM pico depende del tamaño de lote de teselas; la model card no detalla el throughput.
- Opciones de despliegue: la model card solo documenta el uso vía `peft` + Unsloth con `scripts/pid_to_excel.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `heyfelix/qwen3-vl-8b-pid-bom-extractor` | Adaptador LoRA sobre Qwen3-VL-8B | No disponible | Extracción de tags P&ID y BOM | CC BY-SA 4.0 | Hugging Face (13 descargas) |
| `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit` (base) | 8B | No disponible | VLM generalista | No disponible en la información | Hugging Face |
| `mgupta70/PIDQA` (dataset) | No aplica | No aplica | Benchmark de QA sobre P&ID | No disponible en la información | Hugging Face |
| Dataset-P&ID / PID2Graph | No aplica | No aplica | Dataset de P&ID | CC BY-SA 4.0 | Zenodo 14803338 |

No se dispone de datos de otros adaptadores especializados en P&ID para una comparación directa.

## Limitaciones y advertencias

- En el benchmark de hojas completas retenidas, el adaptador obtiene F1 de 70,1 % frente al 90,4 % del modelo base con el mismo tiling solapado; la coincidencia exacta de conjunto baja al 25 %. No es apto para uso sin revisión humana en contextos de "tolerancia cero".
- La precisión de atributos de válvula (`FO/FC`, `LO/CSO`) es del 75,8 %, insuficiente para generar listas de compra sin verificación.
- El modelo solo declara inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en teselas vacías declarado como 0,0 %, pero no se han publicado métricas de alucinación sobre contenido presente en planos reales fuera del conjunto de evaluación.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir-al-igual sobre obras derivadas; conviene revisar su compatibilidad con el uso comercial previsto.
- El adaptador depende del modelo base cuantizado a 4 bits de Unsloth; el uso con otras cuantizaciones o con el modelo base en FP16 no está documentado.
- El repositorio tiene solo 13 descargas y 0 likes, sin validación independiente de la comunidad.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre datos sintéticos y de un único dominio (P&ID de ingeniería química) es previsible un rendimiento pobre fuera de ese dominio.
- El pipeline requiere `unsloth`, `openpyxl`, `pillow` y `numpy`, y procesa las hojas por teselas, lo que incrementa el coste computacional por plano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyfelix/qwen3-vl-8b-pid-bom-extractor
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit
- Dataset PIDQA: https://huggingface.co/datasets/mgupta70/PIDQA
- Dataset-P&ID / PID2Graph (Zenodo): https://zenodo.org/records/14803338
- No se han encontrado paper, blog, demo ni repositorio adicional en la información proporcionada.
