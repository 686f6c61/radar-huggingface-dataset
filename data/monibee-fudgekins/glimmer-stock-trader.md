# Monibee-Fudgekins/glimmer-stock-trader

## Resumen

`glimmer-stock-trader` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, a su vez derivado de `meta-models/Muse-Glimmer-30B`. Lo publica el usuario Monibee-Fudgekins en Hugging Face y su proposito es generar senales de direccion bursatil a 5 dias (`BUY`, `SELL` o `HOLD`) en formato JSON estructurado, a partir de 20 dias de historico OHLCV, indicadores tecnicos y series macro diarias.

El adaptador no es un modelo generalista: esta especializado en 12 activos liquidos de EE. UU. (acciones y ETF) y produce una salida con campos `signal`, `confidence`, `forward_5d_return_pct` y `rationale`. Su relevancia actual es limitada pero ilustrativa: muestra un flujo completo de fine-tuning financiero con Unsloth y TRL SFT, con un mecanismo de promocion de pesos basado en validacion cronologica sin fuga de datos y un test de signos pareado.

El autor lo etiqueta explicitamente como modelo de investigacion y backtesting, no como asesoramiento financiero. El repositorio ocupa 4,5 GB y acumula 38 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Muse-Glimmer-30B) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=16; el base se referencia como 30B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (`max_seq_length=1024`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de 4 bits usando Unsloth y TRL SFT, con rango `r=16`, `alpha=16`, longitud maxima de secuencia 1024 y optimizador `adamw_8bit`. El modelo base es `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, una version cuantizada a 4 bits de `meta-models/Muse-Glimmer-30B`; no se detalla en la informacion disponible la arquitectura interna del base (atencion, capas, innovaciones como decodificacion especulativa o atencion lineal).

Los pesos actuales provienen de la ejecucion inicial completa (`v10`, 700 pasos). El autor describe un mecanismo de promocion: los candidatos semanales solo sustituyen a los pesos actuales si superan al campeon de validacion cronologica sin fuga de datos (`v13`, exactitud de validacion 0,58 con `n=50`) y pasan un test de signos pareado unilateral con `p <= 0,05`. La tarea de entrenamiento consiste en predecir la direccion a 5 dias con etiquetas definidas por umbrales de retorno futuro: `BUY` si el retorno a 5 dias supera +2 %, `SELL` si es inferior a -2 % y `HOLD` en el resto.

## Capacidades

- Generacion de texto especializada en senales financieras estructuradas en JSON (`signal`, `confidence`, `forward_5d_return_pct`, `rationale`).
- Clasificacion de direccion a 5 dias sobre 12 tickers de EE. UU.: AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA, JPM, XOM, JNJ, SPY y QQQ.
- Procesamiento de entradas tabulares serializadas: 20 dias de OHLCV, indicadores tecnicos (SMA20, SMA50, RSI14, volatilidad a 20 dias, cambio de volumen a 5 dias) y series macro diarias (VIX, TNX, IRX, DXY, oro y petroleo).
- Razonamiento breve en el campo `rationale` justificando la senal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Backtesting de estrategias sistematicas: el modelo puede generar senales historicas sobre los 12 tickers cubiertos y compararse contra reglas tecnicas clasicas (cruce de medias, RSI) para evaluar si el fine-tuning aporta valor predictivo fuera de muestra.
- Investigacion academica sobre LLM en finanzas: sirve como caso reproducible de QLoRA sobre datos OHLCV y macro, con un protocolo de validacion cronologica sin fuga y test estadistico de promocion documentado.
- Generacion de caracteristicas (feature generation) para modelos tabulares: la salida JSON con `confidence` y `rationale` puede alimentar un meta-modelo o un sistema de ranking de activos.
- Prototipado de asistentes de analisis tecnico: integrado en un pipeline que serialice indicadores y series macro, el adaptador devuelve una senal interpretable y una justificacion en texto para revision humana.
- Evaluacion de tecnicas de cuantizacion y PEFT: al ser un adaptador pequeno sobre un base de 30B en 4 bits, es util para medir el impacto de QLoRA en tareas de clasificacion estructurada.
- Docencia y formacion en ML financiero: ejemplo completo de flujo Unsloth + TRL SFT con gestion de versiones de pesos y criterios de aceptacion estadisticos.
- Filtro de candidatos en un screener: usar `confidence` como umbral para descartar senales debiles antes de un analisis mas profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la exactitud de validacion del candidato `v13` (0,58 con `n=50`), que no corresponde a los pesos actualmente publicados (`v10`, 700 pasos).

| Metrica | Valor | Notas |
|---|---|---|
| Exactitud de validacion (v13) | 0,58 | `n=50`, validacion cronologica sin fuga; no son los pesos publicados |
| Exactitud de validacion (v10) | No disponible | Pesos actualmente en el repositorio |
| MMLU / HumanEval / GSM8K | No disponible | No aplica o no reportado |

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 30B en 4 bits requiere aproximadamente 16-20 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el base cuantizado a 4 bits; con cuantizaciones adicionales (GGUF q4) podria caber en GPUs de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080/3090 con cuantizacion agresiva; no en GPUs de 8-12 GB sin offloading.
- Opciones de despliegue: `transformers` + `peft` (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion proporcionada (adaptadores LoRA financieros sobre bases de 30B para senales bursatiles). Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-stock-trader | Adaptador LoRA sobre base 30B | 1024 (entrenamiento) | Senales BUY/SELL/HOLD en JSON | Apache 2.0 | Hugging Face (38 descargas) |
| Muse-Glimmer-30B (base) | 30B | No disponible | Generacion de texto general | No disponible | Hugging Face |
| Alternativas financieras especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental entrenado solo con 12 activos liquidos de EE. UU.; no generaliza a otros mercados, tickers ni clases de activo sin reentrenamiento.
- Los titulares de noticias estan vacios ("none") en las filas de entrenamiento y validacion, por lo que el modelo no aprende a incorporar informacion textual de actualidad.
- Riesgo de alucinacion en el campo `rationale` y en `forward_5d_return_pct`: el modelo puede generar justificaciones plausibles no derivadas de los datos de entrada.
- La exactitud de validacion reportada (0,58 con `n=50`) es baja y con muestra pequena; no hay evidencia de rentabilidad neta tras costes de transaccion.
- No esta validado para trading en vivo; el propio autor lo declara como herramienta de investigacion y backtesting, no asesoramiento financiero.
- Licencia Apache 2.0 en el adaptador, pero la licencia y condiciones del modelo base `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit` y de `meta-models/Muse-Glimmer-30B` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Solo soporta ingles; el contexto de entrenamiento de 1024 tokens limita la longitud de las secuencias de entrada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Monibee-Fudgekins/glimmer-stock-trader
- Modelo base (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
- Modelo base original (referenciado): `meta-models/Muse-Glimmer-30B` (sin URL directa en la informacion disponible)
