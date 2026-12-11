# Jakewillson/ere-gemma4-e4b-lora16k

## Resumen

`ere-gemma4-e4b-lora16k` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `google/gemma-4-E4B-it`, publicado por el usuario Jakewillson. Su proposito es muy concreto: extraer de forma estructurada los seis campos financieros GAAP mas recientes (periodo, trimestre fiscal, moneda, ingresos, beneficio neto y beneficio por accion diluido) a partir de comunicados de prensa de resultados presentados en formularios 8-K (Item 2.02) ante la SEC, devolviendo un objeto JSON estricto con importes resueltos a unidades enteras de USD.

El modelo resuelve un problema clasico de ingenieria de datos financieros: la extraccion fiable de cifras contables a partir de texto no estructurado y tablas delimitadas por barras verticales, con notas de escala como "(in thousands, except per share data)". Frente a un enfoque basado en expresiones regulares o al modelo base en modo zero-shot, el adaptador mejora drasticamente la exactitud a nivel de registro, segun los datos reportados por el autor.

La relevancia practica radica en su especializacion y en su tamano reducido (repo de 0,2 GB, adaptador LoRA de rango 16), lo que permite desplegarlo sobre el modelo base sin reentrenar y con requisitos de hardware modestos. La licencia declarada es Apache 2.0, sujeta a los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer `google/gemma-4-E4B-it` (atencion + MLP de lenguaje; capas de vision congeladas) |
| Parametros totales | no disponible (adaptador LoRA; el repo ocupa 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado con `max_seq = 6144`; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Base cuantizada a 4 bits durante entrenamiento (QLoRA); inferencia verificada en bf16 sin `bitsandbytes` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4, y se entrena mediante QLoRA: la base se cuantiza a 4 bits durante el entrenamiento con computo en bf16. Los hiperparametros LoRA son `r = 16`, `lora_alpha = 16`, `lora_dropout = 0`, `bias = "none"`, aplicados a modulos de atencion y MLP del lenguaje, con las capas de vision congeladas y enmascaramiento de perdida solo sobre la respuesta. La optimizacion usa 1 epoca (1.000 pasos), tamano de lote efectivo 16 (`batch_size = 2`, `grad_accum = 8`), `lr = 2e-4` con schedule lineal y 3% de warmup, `adamw_8bit`, `weight_decay = 0.001`, `max_seq = 6144` y `seed = 13`. El entrenamiento completo duro 398,5 minutos en una unica RTX 3090, con `train_loss` final de 0,0206 y `eval_loss` de 0,0127.

Los datos provienen de comunicados de prensa publicos de la SEC (Form 8-K, Item 2.02, exhibit EX-99.1 o cuerpo del 8-K) emparejados con los valores GAAP reales de los 10-Q o 10-K posteriores (XBRL `companyfacts`) en un plazo de 120 dias. El rango temporal abarca del 2020-01-02 al 2026-12-03. Tras un embudo de curacion con PySpark, de 124.055 8-K en bruto se obtuvieron 62.679 comunicados depurados de 3.874 empresas no financieras (excluyendo SIC 6000-6999, enmiendas, duplicados, parses rotos y valores no verificados). La particion evita fugas de datos agrupando por empresa y tiempo: el conjunto de entrenamiento contiene 53.259 comunicados de 3.298 empresas, y el adaptador se entreno sobre un subconjunto determinista de 16.000 ejemplos. El conjunto de prueba son 1.316 comunicados de 381 empresas completamente no vistas, con cero solapamiento de accesiones ni de CIK.

## Capacidades

- Extraccion de informacion financiera estructurada: dado un comunicado de resultados, devuelve JSON con `period_end`, `fiscal_period`, `currency`, `revenue`, `net_income` y `diluted_eps`.
- Normalizacion de escalas: convierte importes expresados en miles o millones a unidades enteras de USD.
- Manejo de valores ausentes: usa `null` para campos que el comunicado no reporta.
- Procesamiento de contexto largo: entradas de hasta 6.144 tokens (media de prueba de 3.205 tokens, p95 de 4.532).
- Salida estrictamente JSON valido (100% en el conjunto de prueba).
- Generacion de texto conversacional heredada del modelo base (etiquetado como `text-generation`, `conversational`), aunque el adaptador esta especializado en la tarea de extraccion.
- Capacidad multimodal heredada del modelo base (Gemma 4 E4B-it incluye capas de vision), si bien el adaptador solo entrena modulos de lenguaje.
- No se documenta soporte especifico de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Canalizacion de extraccion de datos financieros a escala: procesar lotes de 8-K (Item 2.02) y poblar una base de datos con ingresos, beneficio neto y EPS por trimestre, sustituyendo heuristicas de expresiones regulares que rinden un 32,7% de exactitud a nivel de registro frente al 94,8% del adaptador.
- Enriquecimiento de pipelines de datos de mercado: integrar el adaptador como paso de normalizacion tras la descarga de filings de EDGAR, resolviendo escalas (miles, millones) y formatos de fecha de forma consistente.
- Auditoria y control de calidad: comparar las cifras extraidas con las de los XBRL de 10-Q/10-K para detectar discrepancias o errores en los comunicados publicados.
- Analisis cuantitativo y backtesting: generar series historicas limpias de resultados trimestrales de empresas no financieras para modelos de valoracion o senales de trading.
- Monitorizacion de resultados en tiempo real: al publicarse un 8-K, extraer los campos clave con baja latencia (el modelo base es de 4B efectivos y el adaptador es ligero) para alertas o resumenes automaticos.
- Investigacion academica en finanzas: construir paneles de datos GAAP verificados a partir de comunicados de prensa, con particiones libres de fuga temporal y por empresa documentadas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de prueba (n = 1.316, 381 empresas no vistas). La metrica principal es la exactitud a nivel de registro: todos los campos puntuados correctos simultaneamente y JSON valido con las seis claves.

| Sistema | Exactitud de registro | IC 95% (registro) | IC 95% agrupado por empresa | JSON valido | Period end | Revenue | Net income | Diluted EPS | Fiscal period |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| `regex-v2` (baseline) | 32,7% | [30,2; 35,3] | [28,6; 36,8] | 100,0% | 58,4% | 75,4% | 69,7% | 91,1% | 98,8% |
| `base-e4b` (zero-shot) | 51,7% | [49,2; 54,5] | [48,0; 55,4] | 100,0% | 99,4% | 63,3% | 58,9% | 88,7% | 99,2% |
| `lora-1k` | 89,5% | [87,8; 91,1] | [86,9; 92,0] | 99,8% | 99,8% | 95,7% | 93,1% | 98,9% | 99,8% |
| `lora-4k` | 94,2% | [92,9; 95,4] | [92,2; 96,0] | 100,0% | 99,8% | 97,3% | 97,3% | 99,1% | 99,9% |
| **`lora-16k`** | **94,8%** | **[93,5; 95,9]** | **[92,8; 96,5]** | **100,0%** | **99,8%** | **97,6%** | **97,2%** | **99,5%** | **100,0%** |

Diferencias pareadas de exactitud de registro: `base-e4b -> lora-16k` +43,0 pp (IC de registro [+40,3; +45,7]); `lora-1k -> lora-4k` +4,7 pp (IC [+3,3; +6,2]); `lora-4k -> lora-16k` +0,5 pp (IC de registro [-0,4; +1,6], no significativa).

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB; el requisito real lo marca el modelo base `google/gemma-4-E4B-it`.
- Entrenamiento realizado en 1x RTX 3090 (24 GB) con QLoRA a 4 bits, lo que indica que la inferencia cabe en GPUs de consumo.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; dependera de la cuantizacion del modelo base (4 bits, 8 bits o bf16) y del contexto (hasta 6.144 tokens en entrenamiento).
- GPUs recomendadas: RTX 3090/4090 para uso en consumo; A100/H100 para despliegues de alto throughput.
- Opciones de despliegue: PEFT sobre el modelo base (libreria `peft`), con inferencia verificada en bf16 sin `bitsandbytes`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de registro (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lora-16k` (este adaptador) | Adaptador LoRA r=16 sobre Gemma 4 E4B-it | 6.144 tokens (entrenamiento) | 94,8% | Apache 2.0 | Hugging Face (0 descargas) |
| `base-e4b` (zero-shot) | Gemma 4 E4B-it | no disponible | 51,7% | Apache 2.0 | Hugging Face |
| `lora-4k` (variante del autor) | Adaptador LoRA sobre Gemma 4 E4B-it | 6.144 tokens | 94,2% | Apache 2.0 | No disponible en la informacion |
| `regex-v2` (baseline no neuronal) | No aplica | No aplica | 32,7% | No disponible | No disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en comunicados de resultados 8-K Item 2.02 de empresas no financieras; excluye bancos, aseguradoras y REITs (SIC 6000-6999), enmiendas y filings sin valores verificables.
- Solo soporta ingles.
- El conjunto de prueba se limita a 1.316 comunicados de 381 empresas; la generalizacion a otros mercados, idiomas o formatos de comunicado no esta validada.
- Riesgo de alucinacion en campos ausentes o ambiguos, aunque el modelo esta entrenado para emitir `null`; la exactitud de `revenue` (97,6%) y `net_income` (97,2%) deja margen de error de aproximadamente 2-3%.
- La mejora de `lora-4k` a `lora-16k` no es estadisticamente significativa (+0,5 pp, IC que cruza cero); el salto relevante se produce con `lora-1k`.
- Licencia Apache 2.0 sujeta a los terminos de la licencia del modelo base Gemma 4; conviene revisar las condiciones de uso comercial del modelo base antes de desplegar en produccion.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion independiente de los resultados reportados.
- No se documentan garantias de robustez ante comunicados con tablas mal formadas, notas de escala atipicas o formatos distintos de los del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakewillson/ere-gemma4-e4b-lora16k
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Mirror de Unsloth del modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
