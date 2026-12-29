# Fazmaj/Run-2-Mellum2.1-REAP-38-Healing-LoRA

## Resumen

Run-2-Mellum2.1-REAP-38-Healing-LoRA es un resultado experimental de poda estructural y posterior recuperacion de rendimiento ("healing") sobre JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de mezcla de expertos (MoE) orientado a codigo y tool calling. El autor, Fazmaj, aplica el metodo REAP para reducir el numero de expertos enrutados por capa a 38, lo que deja el modelo en 7.640B parametros en bfloat16 nativo, y despues repasa el modelo con un LoRA de tipo full MoE (LoRA 2D sobre atencion, LoRA 3D fusionada con grouped-MM sobre expertos y ajuste suave del router) que se fusiona sin perdida en shards safetensors por experto.

La relevancia esta en el procedimiento: tras la poda, la perplejidad empeora de forma marcada (de 2.8261 a 3.3182 en el conjunto `all`), pero tras el healing baja a 2.552, por debajo incluso del modelo base sin podar, con mejoras en todos los grupos evaluados (`xlam`, `open_code_reasoning`, `swe_rebench` y `gretel_sql`). Es decir, el checkpoint resultante pesa bastante menos que el modelo de 12B original y recupera calidad con un finetune muy corto (1500 muestras, mejor checkpoint en el paso 50).

El repositorio contiene el checkpoint raiz directamente cargable con `AutoModelForCausalLM.from_pretrained`, ademas del adaptador sin fusionar en FP32 (unos 273 MB) y los informes de entrenamiento y evaluacion. La model card no documenta licencia ni lista de idiomas, y no se publican benchmarks estandar tipo MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base JetBrains/Mellum2.1-12B-A2.5B-Thinking; podada con REAP a 38 expertos enrutados por capa |
| Parametros totales | 7.640B tras poda REAP-38 (bfloat16) |
| Parametros activos | 2.5B segun la nomenclatura A2.5B del modelo base (no disponible el dato exacto tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; el checkpoint se publica en bfloat16 nativo |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors por experto (checkpoint fusionado en bfloat16) y adaptador LoRA en FP32 (`best_adapter.pt`, ~273 MB) |

## Arquitectura y entrenamiento

El modelo parte de Mellum2.1-12B-A2.5B-Thinking, un MoE con 12B parametros totales y aproximadamente 2.5B activos. Sobre esa base se aplica poda estructural REAP que deja 38 expertos enrutados por capa y reduce el total a 7.640B parametros. El proceso de recuperacion ("healing") usa un adaptador full MoE LoRA con dos componentes: LoRA 2D sobre las matriculas de atencion (`r=16`, `alpha=32`) y LoRA 3D sobre los expertos fusionada con grouped-MM (`r=8`, `alpha=16`), junto con ajuste del router (`lr_mult=0.15`). El adaptador se fusiona despues en shards safetensors por experto en bfloat16, sin perdida de precision adicional documentada.

El entrenamiento del healer utilizo 1600 muestras con la siguiente mezcla: `swe_rebench` 35%, `xlam` 30%, `open_code_reasoning` 25% y `gretel_sql` 10%, con funcion de perdida solo sobre tokens de asistente (`assistant_only loss`) y mejor checkpoint en el paso 50. La evaluacion se realizo con perplejidad ponderada por tokens sobre secuencia completa (`eval_50`), comparando tres variantes: base 12B, REAP-38 sin healer y REAP-38 curado.

## Capacidades

- Generacion de texto en contexto conversacional, con sesgo hacia codigo y razonamiento de codigo.
- Tool calling y function calling: el modelo base esta orientado a este uso y el healer incluye datos de xLAM, un dataset de llamadas a funciones.
- Razonamiento multi-paso en tareas de codigo y SQL, con el modo "thinking" heredado del modelo base.
- Generacion y razonamiento sobre SQL (el healer entrena con `gretel_sql`, y la perplejidad en ese grupo pasa de 5.5593 a 3.320).
- Razonamiento de codigo abierto (`open_code_reasoning`), con mejora de perplejidad de 2.5193 a 2.178.
- Capacidades de agente sobre tareas de tipo SWE (el healer entrena con `swe_rebench`).
- Soporte multilingue: no disponible (la model card no documenta idiomas).
- Otras capacidades (vision, audio): no disponibles.

## Casos de uso

- Asistentes de codigo con requisitos de memoria reducidos: el checkpoint con 7.640B parametros y formato bfloat16 ocupa del orden de 15-16 GB, lo que permite desplegarlo en una unica GPU de 24 GB sin cuantizacion, a diferencia del base de 12B.
- Generacion de SQL asistida: con perplejidad de 3.320 en el grupo `gretel_sql`, el modelo es adecuado para autocompletar o generar consultas SQL en herramientas de BI o pipelines de datos.
- Tool calling en agentes: el entrenamiento con xLAM y la reduccion de perplejidad en ese grupo (de 3.9822 a 2.783) hacen viable usarlo como planificador de llamadas a funciones en un orquestador de agentes.
- Resolucion de issues y tareas tipo SWE-bench: con el ajuste sobre `swe_rebench`, encaja en pipelines de revision de codigo o generacion de parches en entornos de CI.
- Inferencia local en estaciones de trabajo: el checkpoint cabe en GPU consumer de 24 GB (RTX 4090 y similares) en bfloat16, sin necesidad de cuantizacion adicional.
- Fine-tuning posterior ligero: el adaptador sin fusionar (`best_adapter.pt`, ~273 MB) se puede cargar sobre la base podada para continuar el healing con nuevos conjuntos sin reentrenar el modelo completo.
- Evaluacion de tecnicas de poda y reparacion: el repositorio incluye curvas de entrenamiento, `train_history.json` y `eval_final_3way.json`, utiles como material de referencia para reproducir el procedimiento REAP+LoRA.

## Benchmarks y rendimiento

La model card publica evaluacion de perplejidad (`eval_50`, PPL ponderada por tokens en secuencia completa) en tres variantes:

| Grupo | Base 12B PPL | REAP-38 sin heal PPL | REAP-38 curado PPL | Delta NLL vs crudo | % recuperado |
|---|---:|---:|---:|---:|---:|
| `all` | 2.8261 | 3.3182 | 2.552 | -0.2625 | 163.5% |
| `xlam` | 2.847 | 3.9822 | 2.783 | -0.3583 | 106.8% |
| `open_code_reasoning` | 2.3935 | 2.5193 | 2.178 | -0.1457 | 284.5% |
| `swe_rebench` | 3.5392 | 4.8209 | 3.185 | -0.4145 | 134.1% |
| `gretel_sql` | 5.6008 | 5.5593 | 3.320 | -0.5156 | n/a |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: en torno a 15-16 GB solo para pesos (7.640B parametros) mas KV cache; el tamano del repositorio es de 15.6 GB, consistente con ese rango.
- GPU recomendadas: una A100 40 GB, H100 o L40S con amplio margen, o una RTX 4090 (24 GB) para el checkpoint en bfloat16 con margen moderado.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) en bfloat16; en tarjetas de 16 GB o menos seria necesaria cuantizacion adicional (no se proporcionan archivos GGUF en el repositorio).
- Opciones de despliegue: al ser un checkpoint de `transformers` compatible con `AutoModelForCausalLM`, funciona con vLLM (si el MoE podado es compatible con la version) y con TGI; no se documenta soporte en llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fazmaj/Run-2-Mellum2.1-REAP-38-Healing-LoRA | 7.640B (MoE, 38 expertos/layer) | No disponible | PPL `all` 2.552 (mejor que base 2.8261) | No disponible | Hugging Face (0 descargas, 0 likes) |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12B totales / 2.5B activos | No disponible | PPL `all` 2.8261 | No disponible en esta ficha | Hugging Face |
| REAP-38 sin healer | 7.640B | No disponible | PPL `all` 3.3182 | No disponible | No publicado como checkpoint separado en esta ficha |

## Limitaciones y advertencias

- La model card no documenta licencia; no se puede confirmar el uso comercial sin consultar la licencia del modelo base (JetBrains/Mellum2.1-12B-A2.5B-Thinking).
- La poda REAP a 38 expertos degrada el modelo sin healer (perplejidad `all` sube de 2.8261 a 3.3182); aunque el healer lo compensa en los grupos evaluados, no hay benchmarks estandar que confirmen la calidad fuera de esos dominios.
- El healer se entreno con solo 1600 muestras y 50 pasos de mejor checkpoint; es probable un sobreajuste a los dominios de entrenamiento (codigo, xLAM, SQL) y un deterioro relativo en generacion general o conversacional fuera de esos ambitos.
- No se ha documentado la longitud de contexto del modelo base ni la del checkpoint podado; no se debe asumir contexto largo.
- No hay informacion sobre idiomas soportados; no es seguro asumir buen rendimiento en castellano.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo dia de su actualizacion; no existe validacion externa del checkpoint.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos, pero el finetune sobre datos de codigo y tool calling puede sesgar las respuestas hacia esos formatos.

## Enlaces

- Hugging Face: https://huggingface.co/Fazmaj/Run-2-Mellum2.1-REAP-38-Healing-LoRA
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
