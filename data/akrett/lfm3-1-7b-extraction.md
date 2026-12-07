# akrett/LFM3-1.7B-extraction

## Resumen

LFM3-1.7B-extraction es un ajuste fino supervisado del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario akrett y publicado en Hugging Face. El modelo está especializado en una única tarea: la extracción estructurada de información de documentos hacia JSON guiado por esquema (schema-guided document-to-JSON extraction). Para ello se entrenó sobre el dataset LiquidAI/structured-extraction mediante LoRA (r=16, alpha=32) fusionado posteriormente en pesos FP16, en modo no razonamiento (etiquetas think desactivadas).

El modelo conserva la arquitectura y el tamaño del base: 1.728.801.536 parámetros totales (aproximadamente 1,7 mil millones), pesos en safetensors con código de modelado personalizado que requiere `trust_remote_code=True`. Su relevancia práctica radica en que ofrece una extracción JSON fiable en un modelo pequeño, con resultados de validación del 100 % en JSON válido y precisión de campo del 99,6-100 % según cuantización, lo que lo hace apto para despliegue en entornos con recursos limitados.

La ficha corresponde a la versión v1.0, un baseline de una sola época de entrenamiento. El autor indica que futuras ejecuciones con más épocas actualizarán la rama principal y añadirán etiquetas de versión posteriores (v2.0, etc.). Existe además un repositorio paralelo con cuantizaciones GGUF para llama.cpp, Apple Silicon Metal y dispositivos Linux de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B), con código de modelado personalizado (`custom_code`) |
| Parametros totales | 1.728.801.536 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuración de entrenamiento y evaluación |
| Tipos de cuantizacion | F16 (pesos publicados), Q8_0 y Q4_K_M en el repositorio GGUF |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros que se distribuye con código de modelado propio incluido en el checkpoint, por lo que la inferencia exige `trust_remote_code=True`. El ajuste fino se realizó con TRL `SFTTrainer` y PEFT LoRA con rango 16, `lora_alpha=32` y `lora_dropout=0.05` aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3`; los adaptadores se fusionaron con `merge_and_unload()` en pesos FP16.

La configuración de entrenamiento de v1.0 es de una sola época, batch efectivo de 16 (4 × 4 de acumulación de gradiente), LR coseno de 2e-4, 5 % de warmup y `max_length=4096`. El dataset empleado es LiquidAI/structured-extraction y el entrenamiento se ejecutó en modo no razonamiento (`enable_thinking=False`). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Extracción estructurada de documentos a JSON guiado por esquema, con soporte de tipos, campos requeridos y `additionalProperties: false`.
- Generación de texto conversacional mediante plantilla de chat (roles system/user/assistant).
- Modo no razonamiento forzado en el ajuste: la plantilla de chat debe invocarse con `enable_thinking=False`.
- Salida determinista recomendada (`do_sample=False`, `repetition_penalty=1.1`) para tareas de extracción.
- Cobertura multilingüe declarada en 16 idiomas, incluido el español.
- Compatibilidad con decodificación restringida por JSON schema (evaluada con `json_schema` en llama.cpp).
- Soporte de cuantización GGUF para despliegue en llama.cpp, Apple Silicon Metal y dispositivos Linux de borde.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo recibe el texto del documento y un esquema JSON con campos como proveedor, importe total y moneda, y devuelve un objeto válido; es adecuado porque el ajuste se entrenó específicamente para esta tarea y alcanza el 100 % de JSON válido en la evaluación publicada.
- Procesamiento de documentos en pipelines ETL: integrado como paso de normalización entre la extracción de texto (OCR) y la carga en base de datos, con salida JSON validable contra esquema y decodificación determinista para reducir variabilidad.
- Digitalización de formularios y documentos administrativos: con 16 idiomas declarados, puede extraer campos de documentos en español, inglés, francés, alemán, árabe, chino, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso, polaco e italiano.
- Despliegue en dispositivos de borde: las cuantizaciones Q4_K_M y Q8_0 del repositorio GGUF permiten ejecutar el modelo en llama.cpp sobre Apple Silicon Metal y dispositivos Linux con recursos limitados, incluido el escenario de 4 GB citado por el autor.
- Extracción con salida restringida por esquema: combinado con decodificación `json_schema` en llama.cpp, se garantiza que la salida cumpla el contrato JSON definido por la aplicación, lo que simplifica la validación en producción.
- Prototipado rápido de extracción de entidades: al ser un modelo de 1,7 B con licencia lfm1.0 y pesos FP16 de 3,5 GB, permite iterar localmente sobre nuevos esquemas sin depender de APIs externas.
- Enriquecimiento de datos para búsqueda o análisis: conversión de correos, contratos o notas a registros JSON estructurados que alimenten índices o cuadros de mando.

## Benchmarks y rendimiento

Evaluación sobre `LiquidAI/structured-extraction`, split `test_unseen`, n=20, seed=42, mediante conversiones GGUF de este checkpoint en llama.cpp (ctx=4096, temperature=0.0, repeat_penalty=1.1, reasoning off):

| Precisión / cuantización | JSON válido | Precisión de campo | Exact match |
|---|---|---|---|
| F16 (raw) | 100,0 % | 99,6 % | 95,0 % |
| Q8_0 (raw) | 100,0 % | 100,0 % | 100,0 % |
| Q4_K_M (raw) | 100,0 % | 100,0 % | 100,0 % |
| Q4_K_M (json_schema restringido) | 100,0 % | 100,0 % | 100,0 % |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,5 GB solo de pesos, más overhead de activaciones y caché KV para 4096 tokens de contexto.
- Cuantización Q8_0: en torno a 1,8-2 GB de pesos; Q4_K_M: en torno a 1-1,2 GB de pesos, según el tamaño del repositorio GGUF (no se detalla el tamaño exacto de cada fichero en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño y solo se justifican por agregación de peticiones.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más en FP16 y en prácticamente cualquier GPU moderna con cuantización Q4_K_M.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp, Apple Silicon Metal y dispositivos Linux de borde según el autor; vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos que permitan una comparación cuantitativa fiable. A continuación se comparan únicamente los datos conocidos del modelo con su base y con el repositorio GGUF asociado:

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akrett/LFM3-1.7B-extraction | 1,7 B | 4096 | Extracción JSON guiada por esquema | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Propósito general | lfm1.0 | Hugging Face |
| akrett/LFM3-1.7B-extraction-GGUF | 1,7 B | 4096 | Extracción JSON, cuantizado | lfm1.0 | Hugging Face |

## Limitaciones y advertencias

- Es un ajuste de una sola época (v1.0) sobre un dataset específico; el rendimiento fuera de la distribución de LiquidAI/structured-extraction puede degradarse.
- La evaluación publicada es reducida: n=20 en el split `test_unseen`, por lo que las métricas del 100 % deben interpretarse con cautela y no como garantía en producción.
- El modelo está entrenado para operar en modo no razonamiento; usar la plantilla de chat sin `enable_thinking=False` puede producir salidas fuera de formato.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado incluido en el checkpoint; conviene auditar ese código antes de desplegarlo.
- Riesgo de alucinación en campos no presentes en el documento; se recomienda validación contra esquema y, si es posible, decodificación restringida (`json_schema`).
- La licencia lfm1.0 es de tipo "other" y remite al fichero LICENSE del modelo base; es imprescindible revisar sus condiciones antes de un uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo pequeño y especializado, su cobertura multilingüe real puede ser inferior a la lista declarada de 16 idiomas.
- El contexto está limitado a 4096 tokens en la configuración de entrenamiento y evaluación; documentos más largos requieren troceado previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akrett/LFM3-1.7B-extraction
- Repositorio GGUF: https://huggingface.co/akrett/LFM3-1.7B-extraction-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
