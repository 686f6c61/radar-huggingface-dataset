# chiragsb16/adaption_indian_financial_extraction

## Resumen

`chiragsb16/adaption_indian_financial_extraction` es un adaptador LoRA entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen. El adaptador ha sido generado con AutoScientist, la plataforma de entrenamiento automatizado de Adaption Labs, y está orientado a tareas de extracción de información financiera en el contexto del mercado indio.

El modelo resuelve un problema acotado: adaptar un LLM generalista de 4B a un dominio financiero específico sin necesidad de reentrenar el modelo completo, manteniendo el coste computacional bajo gracias al uso de LoRA (r=64, alpha=128) sobre los módulos de proyección de atención y MLP. Es relevante para desarrolladores que necesitan un extractor de entidades o datos financieros desplegable en hardware modesto, aunque su adopción real es muy limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

El adaptador se distribuye en formato PEFT/safetensors con pesos en FP32 (0,5 GB de tamaño de repositorio) y licencia "other", lo que obliga a revisar los términos del modelo base Qwen3-4B-Base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) con adaptador LoRA acoplado |
| Parametros totales | 4B en el modelo base; el adaptador LoRA añade parámetros entrenables sobre 7 módulos (r=64, alpha=128) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones soportadas por Qwen3-4B-Base (no detalladas en la ficha) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Other (heredada de Qwen3-4B-Base; revisar términos) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-4B-Base`, un transformer denso de 4B parámetros. El ajuste se realiza con LoRA de rango 64 y alpha 128, sin dropout, aplicado a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento es SFT en formato de chat, con `train_on_inputs=false`, 4 épocas, batch size máximo, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio de 0,05, weight decay 0,02, max_grad_norm 0,3 y min_lr_ratio 0,1. La precisión de entrenamiento es BF16 en mixto, con pesos maestros del adaptador en FP32 que se exportan directamente sin cuantizar.

Los datos de entrenamiento consisten en 19.315 filas adaptadas con la siguiente distribución de dominio: market-analysis (51%), corporate-business (19%), data-analysis-visualization (10%), math (5%), how-to (2%), science (2%), governance (2%), technology (2%), academic-education (2%) y writing-editing-communication (2%). No se detalla la composición lingüística del dataset ni si proviene de fuentes indias reales o de datos sintéticos. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto específico de dominio más amplio para medir generalización.

## Capacidades

- Extracción de información financiera en inglés, orientada al dominio del mercado indio.
- Generación de texto condicionada a formato de chat (SFT con `data_format: chat`).
- Razonamiento y análisis de mercado, dado que el 51% de los datos de entrenamiento pertenece a `market-analysis`.
- Procesamiento de contenido empresarial y corporativo (19% del dataset).
- Análisis de datos y visualización descrito en los datos (10%).
- Capacidades matemáticas básicas (5% del dataset).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Multilingüe: no; la ficha declara únicamente inglés.

## Casos de uso

- Extracción de entidades financieras de informes de empresas indias: el adaptador puede procesar texto de informes anuales o comunicados y devolver campos estructurados (cifras, fechas, entidades) gracias al ajuste específico sobre `market-analysis` y `corporate-business`.
- Clasificación y resumen de noticias de mercado: con el 51% de datos de análisis de mercado, el modelo es adecuado para resumir y etiquetar titulares financieros en inglés.
- Normalización de tablas financieras: el componente de `data-analysis-visualization` (10%) permite convertir descripciones textuales de tablas en estructuras más limpias.
- Asistente interno de análisis para equipos de research: al ser un adaptador ligero sobre un 4B, puede desplegarse en una GPU consumer para consultas internas de bajo volumen.
- Prototipado de pipelines de extracción KYC/financiera: útil como primer eslabón en un pipeline que después valide con reglas o con un modelo mayor.
- Generación de borradores de informes corporativos: el 19% de datos de `corporate-business` permite redactar secciones descriptivas a partir de datos estructurados.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye métricas de win rate frente al modelo base, lo que lo hace útil como referencia metodológica para experimentos de adaptación de dominio.

## Benchmarks y rendimiento

El autor publica una única métrica de win rate frente al modelo base en el dominio `market-analysis`:

| Dominio | Win rate vs. modelo base |
|---|---|
| market-analysis | 76% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se detallan métricas absolutas de precisión, recall o F1 para la tarea de extracción financiera.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantización 4-bit puede bajar a unos 3-4 GB. El adaptador LoRA en FP32 añade un overhead reducido (0,5 GB de repositorio).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en BF16 sin cuantizar.
- GPU consumer: cabe en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB si se cuantiza el modelo base a 4-bit.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador), vLLM (tras fusionar pesos), llama.cpp u Ollama (requiere convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chiragsb16/adaption_indian_financial_extraction` | 4B (base) + LoRA | No disponible | Extracción financiera india (EN) | Other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible | LLM generalista | Qwen license | Hugging Face, ampliamente usado |
| Adaptadores LoRA financieros similares | Variable | Variable | Dominio financiero | Variable | No disponible en la búsqueda |

La comparativa directa con alternativas específicas de extracción financiera india no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos de dominio financiero indio, puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM de 4B; en extracción de cifras financieras el riesgo es crítico y requiere validación posterior.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada en la ficha, aunque se hereda del modelo base.
- Restricciones de licencia: licencia "other" heredada de Qwen3-4B-Base; es obligatorio revisar los términos de Qwen antes de uso comercial.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción; las métricas publicadas se limitan a un win rate del 76% en un único dominio; no hay benchmarks estándar ni evaluación de robustez frente a entradas adversarias.
- El adaptador se guarda en FP32, lo que incrementa ligeramente el tamaño frente a adaptadores cuantizados; para despliegue conviene fusionarlo con el base y cuantizar el conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/chiragsb16/adaption_indian_financial_extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
