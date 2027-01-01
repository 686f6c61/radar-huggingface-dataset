# dakeldani/red-snow-5.3-flash-exl3

## Resumen

red-snow-5.3-flash-exl3 es la cuantización EXL3 de 4,0 bits por peso del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 (revisión `c0a7b6e3`), un fine-tune orientado a red team y pentesting de GLM-5.3-Flash. Lo publica el usuario dakeldani y está empaquetado para el stack TensorFold de GLM-5.3-Flash sobre dos NVIDIA DGX Spark (GB10) en modo TP=2. La arquitectura es un transformer MoE de 87.811.119.966 parámetros totales, según los metadatos del Hub.

El pack solo cuantiza los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) de las capas MoE 3–44 y la capa MTP 45 a 4 bpw con codebook `mcg`; el resto (atención, expertos compartidos, MLP denso, embeddings, `lm_head`, `eh_proj`, normas y torre de visión) permanece en BF16. La ventana de contexto validada es de 1.048.576 tokens y el modelo admite texto, tool calling con llamada forzada, modo thinking y entrada de imagen PNG.

Es relevante porque demuestra una cuantización de precisión mixta con divergencia KL de 0,014992 frente a la fuente BF16 y 96,43 % de acuerdo top-1, manteniendo 150.226 tensores repartidos en 120 shards safetensors (175,6 GB). El pack está licenciado bajo MIT, heredado del modelo base y de GLM-5.3-Flash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash) con capa MTP y torre de visión |
| Parámetros totales | 87.811.119.966 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (validado) |
| Tipos de cuantización | EXL3 4,0 bpw con codebook `mcg`; expertos a 4 bits, resto en BF16 (head/embed 16 bits, visión 16 bits, MTP 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors EXL3 (120 shards, 175.622.979.576 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de GLM-5.3-Flash del que solo se cuantizan los expertos enrutados: 288 expertos y 3 proyecciones por capa en las capas 3 a 45, con 37.152 marcadores `.mcg`. El layout TensorFold GLM EXL3 usa `trellis` I16 `[K/16, N/16, 64]`, `suh`/`svh` en F16 y `.mcg` I32 con el código `0xCBAC1FED`; las claves `.weight` de los expertos están ausentes y el `quantization_config` de nivel superior declara `{quant_method: exl3, bits: 4, codebook: mcg, head_bits: 16}`. Los expertos se cuantizaron directamente desde BF16, por lo que solo hay un redondeo.

La conversión se hizo con exllamav3 v1.6.6 `convert.py` y la receta `experts4.yaml` (`target_bpw: 4.0`, `"*": 16`, expertos a 4) con calibración estándar, usando `--bits 4.0 --codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16 --cal_rows 250 --cal_cols 2048`. Tras la conversión pasaron dos verificaciones: 1.618 tensores no-experto con sha256 idéntico a la fuente y 148.608 partes de expertos byte a byte iguales a los tensores convertidos, además de un `check_layout.py` correcto. El fine-tune base (RED-SNOW) está orientado a trabajo autorizado de red team y pentesting, pero no se detallan en la información disponible los datos de entrenamiento, tokens, ni si hubo RLHF o DPO.

La fidelidad a la fuente BF16 se midió con el panel hidden-form de malaiwah quant-fidelity-suite: 25 contextos de 2.048 tokens (51.175 posiciones puntuadas), estado oculto final antes de `lm_head` y KLD full-vocab en fp64. El resultado es una divergencia KL de 0,014992 y un acuerdo top-1 del 96,43 %. La validación en motor se hizo con TensorFold v1.4.10 sobre dos DGX Spark (TP=2): carga en 147–154 s con digest en caché (225 s en la primera ejecución), 83,61 GiB por rank y 4 streams.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (`chat_template.jinja`) que inserta un system prompt de operador integrado.
- Modo thinking, validado en las pruebas de humo del motor.
- Tool calling y llamada a función forzada, validada en el smoke test.
- Entrada multimodal de imagen (prompt con PNG validado en la batería de humo).
- Razonamiento y aritmética: en Sparkdash la categoría `reason` alcanzó 99,5 % y `arith` 99,0 %.
- Contexto largo de hasta 1.048.576 tokens con prefill estable (más de 1.300 tok/s incluso a 65.736 tokens).
- Fine-tune de red team: cumple solicitudes que un modelo de stock rechaza, según la model card.
- Idiomas: no disponible.

## Casos de uso

- Pentesting autorizado y simulaciones de red team: el modelo está afinado para responder a solicitudes que un modelo de stock rechaza, por lo que se usaría en entornos controlados con autorización explícita y registro de interacciones para revisión posterior.
- Auditoría de seguridad de código y configuración: con 1.048.576 tokens de contexto puede ingerir repositorios o ficheros de configuración extensos en una sola pasada y señalar superficies de ataque; la licencia MIT permite integrarlo en pipelines internos.
- Automatización de tareas de análisis con tool calling: las llamadas a función forzadas permiten encadenar ejecución de comandos o consultas a bases de datos vulnerables desde un orquestador propio.
- Asistente de documentación técnica de seguridad: la plantilla de chat con system prompt de operador y el modo thinking encajan en flujos de explicación de hallazgos y generación de informes multi-turno.
- Análisis de capturas y diagramas de red: la torre de visión en BF16 acepta imágenes PNG, útil para interpretar diagramas de arquitectura o capturas de consola en evaluaciones.
- Evaluación de cuantizaciones y fidelidad de modelos: el pack sirve como referencia práctica de EXL3 mixto con métricas reproducidas (KLD 0,014992, top-1 96,43 %) para comparar recetas de cuantización en GPUs GB10.
- Servir una API compatible con OpenAI en clúster TP=2: el repositorio de despliegue expone `/v1` con 35,41 tok/s por stream a concurrencia 1 y 52,76 tok/s agregados a concurrencia 4.

## Benchmarks y rendimiento

Fidelidad a la fuente BF16 (panel hidden-form de malaiwah quant-fidelity-suite):

| Métrica | Valor | Mejor |
|---|---|---|
| Divergencia KL (fuente → cuantizado) | 0,014992 | menor |
| Acuerdo top-1 | 96,43 % | mayor |
| KL por token, mediana / p95 / p99 / p99,9 / máx | 0,000887 / 0,05466 / 0,21781 / 1,14977 / 4,77395 | menor |

Decode (Sparkdash, dos DGX Spark TP=2, thinking on, 400 tokens, prompt de prosa):

| Concurrencia | tok/s por stream | tok/s agregados | TTFT ms |
|---:|---:|---:|---:|
| 1 | 35,41 | 35,41 | 388,8 |
| 2 | 19,25 | 38,05 | 600,8 |
| 3 | 15,63 | 45,99 | 798,9 |
| 4 | 13,63 | 52,76 | 1017,0 |

Prefill (método TTFT):

| Tokens de prompt | tok/s de prefill |
|---:|---:|
| 4.294 | 1.471,78 |
| 8.390 | 1.399,3 |
| 16.579 | 1.360,44 |
| 32.966 | 1.337,25 |
| 65.736 | 1.323,0 |

Calidad (Sparkdash):

| Categoría | Aciertos | Total | % | IC 95 % |
|---|---:|---:|---:|---|
| qa | 149 | 150 | 99,3 | 96,3–99,9 |
| reason | 198 | 200 | 99,5 | 97,2–99,9 |
| arith | 198 | 200 | 99,0 | 96,4–99,7 |
| track | 65 | 86 | 92,9 | 84,3–96,9 |
| Global | – | – | 97,7 | 95,9–99,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Descarga del pack: 175.622.979.576 bytes (aproximadamente 176 GB / 164 GiB).
- Memoria por rank: 83,61 GiB en la configuración de dos DGX Spark (GB10) con TP=2.
- Hardware de referencia: dos NVIDIA DGX Spark (GB10) enlazados por un enlace directo entre hosts, con driver NVIDIA R580 o superior.
- No cabe en una GPU de consumo de 24 GB: el checkpoint supera ampliamente ese tamaño y está empaquetado para ejecución distribuida.
- Opciones de despliegue: TensorFold v1.4.10 con la receta `red-snow-5.3-flash-dgx-spark-tp2`; API compatible con OpenAI en `http://<head>:8888/v1`. Otras opciones no disponibles.
- Carga: 147–154 s con digest en caché, 225 s en la primera ejecución.
- Latencia y throughput: TTFT de 388,8 ms a concurrencia 1 y 1017,0 ms a concurrencia 4; 35,41 tok/s por stream a concurrencia 1; prefill de 1.471,78 tok/s a 4.294 tokens y 1.323,0 tok/s a 65.736 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| red-snow-5.3-flash-exl3 | 87.811.119.966 | 1.048.576 | EXL3 4 bpw (safetensors) | MIT | 125 descargas en Hugging Face |
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | no disponible | no disponible | BF16 safetensors | MIT (heredada a través de GLM-5.3-Flash) | fuente del cuantizado |
| GLM-5.3-Flash (zai-org/GLM-5.3-Flash-BF16) | no disponible | no disponible | BF16 safetensors | MIT | base original |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | no disponible | no disponible | EXL3 4 bpw TensorFold | MIT | referencia de ensamblador |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo no documenta evaluación de sesgos.
- Riesgo de alucinación: no se publican tasas de alucinación; la categoría `track` de Sparkdash obtuvo un 92,9 %, la más baja de las cuatro.
- Idiomas soportados: no disponibles, por lo que no se garantiza cobertura multilingüe.
- La cuantización introduce divergencia respecto a la fuente BF16 (KL 0,014992, top-1 96,43 %), con colas de error apreciables (KL máximo por token de 4,77395).
- Uso comercial: permitido por licencia MIT, pero hereda la naturaleza de fine-tune de red team; el autor advierte de que el modelo cumple solicitudes que un modelo de stock rechaza y que la responsabilidad del uso recae en el operador.
- Carga de 150.226 tensores en 120 shards: requiere tiempo de carga superior a 2 minutos y 4 streams, con 83,61 GiB por rank.
- Despliegue ligado a TensorFold y a dos DGX Spark; no se documentan otras rutas de inferencia (llama.cpp, vLLM, Ollama, TGI no aparecen en la información disponible).
- Requiere `chat_template.jinja` y `generation_config.json` propios (`temperature` 0,7, `top_p` 0,95) para reproducir el comportamiento esperado.
- Las pruebas de calidad proceden de benchmarks de autor (Sparkdash y malaiwah quant-fidelity-suite), no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/red-snow-5.3-flash-exl3
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue TP=2 en DGX Spark: https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- Pack de referencia EXL3 4bpw: sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark (MIT)
