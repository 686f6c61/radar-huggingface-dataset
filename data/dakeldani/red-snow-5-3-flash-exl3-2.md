# dakeldani/red-snow-5.3-flash-EXL3

## Resumen
RED-SNOW-5.3-FLASH-EXL3 es una cuantización EXL3 de 4 bits por peso (4.0 bpw) del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, revisión `c0a7b6e3`, publicado por el usuario dakeldani. El modelo base es un fine-tune de tipo red-team de GLM-5.3-Flash, de arquitectura MoE, orientado a ciberseguridad y pruebas de penetración autorizadas. Esta cuantización conserva en BF16 todo lo que no son expertos enrutados (atención, expertos compartidos, MLP denso, embeddings, `lm_head`, normas y torre de visión) y solo comprime los expertos enrutados de las capas MoE 3–44 y la capa MTP 45.

El interés de la ficha está en que permite ejecutar un GLM-5.3-Flash de ~88.000 millones de parámetros con 1.048.576 tokens de contexto en dos DGX Sparks (GB10, TP=2) con unos 83,61 GiB de peso por rango, con una divergencia KL de 0,015 respecto al original BF16 y un acuerdo top-1 del 96,43 %. La licencia MIT se hereda tanto del modelo base como de GLM-5.3-Flash. No se dispone de métricas publicadas en la información disponible más allá de las verificaciones del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GLM-5.3-Flash), con capa MTP y torre de visión |
| Parámetros totales | 87.811.119.966 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (según la validación del motor) |
| Tipos de cuantización | EXL3 4.0 bpw (`mcg`, bits 4.0 en expertos; 16 bits en `head`, `embed` y visión; 4 bits en expertos MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3 de TensorFold: trellis I16, `suh`/`svh` F16, `.mcg` I32) |

Datos adicionales: 150.226 tensores en 120 shards, 175.622.979.576 bytes (unos 176 GB / 164 GiB) de tamaño de repo; 288 expertos y 3 proyecciones por capa, con 37.152 marcadores `.mcg`; `quantization_config` con `quant_method: exl3`, `bits: 4`, `codebook: mcg`, `head_bits: 16`. Tree de librería: `exllamav3`. Pipeline: `text-generation`.

## Arquitectura y entrenamiento
El modelo base es GLM-5.3-Flash, un transformer con mezcla de expertos (MoE) de 3–44 capas más una capa MTP. En esta cuantización solo los expertos enrutados (`gate_proj`, `up_proj` y `down_proj`) se han reducido a 4 bits, mientras que el resto de componentes permanecen en BF16 copiados sin cambios del origen. El layout de tensores es el esperado por la pila TensorFold para GLM-5.3-Flash en formato EXL3, y coincide con otros checkpoints de 4 bits de la familia.

El proceso de conversión se realizó con `exllamav3 v1.6.6` (`convert.py`), receta `experts4.yaml` con `target_bpw: 4.0`, calibración estándar de 250 filas por 2.048 columnas y ajustes `--bits 4.0 --codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16`. Los expertos se cuantizaron directamente desde BF16, de modo que solo se redondean una vez. Se verificó que los 1.618 tensores no-experto coinciden por sha256 con el original y que las 148.608 partes de expertos son idénticas en bytes a los tensores convertidos. En cuanto a la fidelidad, sobre el panel oculto de `malaiwah quant-fidelity-suite` (25 contextos de 2.048 tokens, 51.175 posiciones puntuadas) se obtiene una divergencia KL de 0,014992, acuerdo top-1 del 96,43 % y KL por token con mediana 0,000887, p95 0,05466, p99 0,21781, p99,9 1,14977 y máximo 4,77395. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento multi-paso con modo thinking activable.
- Llamadas a herramientas (`tool calling` / `function calling`), verificadas con un caso forzado en la validación del autor.
- Procesamiento de imágenes: la validación incluyó una petición con prompt de imagen PNG; la torre de visión se mantiene en BF16.
- Contexto muy largo (1.048.576 tokens) apto para tareas de reconocimiento de código y análisis de repositorios enteros.
- Perfilado para red-team y pruebas de penetración autorizadas: el modelo base está afinado para estas tareas y atiende peticiones que un modelo estándar rechaza.
- Capacidad multilingüe: no disponible.
- Modo de razonamiento (thinking) verificado en la prueba de la model card.

## Casos de uso
- Auditoría de seguridad defensiva sobre documentos técnicos: la ventana de 1.048.576 tokens permite cargar especificaciones y logs extensos de forma íntegra y pedir al modelo un análisis de riesgos con trazabilidad.
- Asistencia en red-team autorizado: el modelo está afinado para este dominio y puede generar hipótesis de explotación, revisar políticas de firewall y proponer justificaciones de mitigación dentro de un alcance previamente autorizado.
- Análisis de código en CI/CD: con `tool calling` puede invocar linters, ejecutar consultas al repositorio y devolver informes estructurados; su ventana larga permite incluir el histórico de commits o el árbol completo del proyecto.
- Generación de informes de pentest: a partir de transcripciones y capturas de sesión (es entrada multimodal), el modelo redacta el informe final en formato Markdown o JSON con hallazgos, severidades y referencias.
- Copiloto de vulnerabilidades en producción: el endpoint compatible con OpenAI sirve para integrar el modelo en plataformas internas de gestión de CVEs, con thinking activado para tareas de razonamiento y desactivado para extracciones rápidas.
- Formación interna: permite generar retos controlados de laboratorio (CTFs, máquinas virtuales vulnerables) con explicación de la solución, aprovechando el modo de razonamiento para justificar cada paso.
- Pruebas de residencia de información: la ventana de un millón de tokens permite colocarse en un entorno cuasi-in-context learning con documentación interna completa y evaluar las respuestas del modelo sin recuperación dinámica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sin embargo, el autor sí aporta métricas de calidad y rendimiento del despliegue en dos DGX Sparks (TP=2), servido como `GLM-5.3-Flash`:

Calidad (Sparkdash, 2026-12-26 UTC):

| Categoría | Aprobados | Total | % | IC 95 % |
|---|---:|---:|---:|---|
| qa | 149 | 150 | 99.3 | 96.3–99.9 |
| reason | 198 | 200 | 99.5 | 97.2–99.9 |
| arith | 198 | 200 | 99.0 | 96.4–99.7 |
| track | 65 | 86 | 92.9 | 84.3–96.9 |
| Total | | | 97.7 | 95.9–99.1 |

Decodificación (concurrencia 1–4, thinking activado, 400 tokens, prompt de prosa):

| Concurrencia | tok/s por stream | tok/s agregado | TTFT (ms) |
|---:|---:|---:|---:|
| 1 | 35.41 | 35.41 | 388.8 |
| 2 | 19.25 | 38.05 | 600.8 |
| 3 | 15.63 | 45.99 | 798.9 |
| 4 | 13.63 | 52.76 | 1017.0 |

Prefill (TTFT):

| Tokens de prompt | Prefill tok/s |
|---:|---:|
| 4.294 | 1.471,78 |
| 8.390 | 1.399,30 |
| 16.579 | 1.360,44 |
| 32.966 | 1.337,25 |
| 65.736 | 1.323,00 |

Fidelidad al BF16 (suite `malaiwah`):

| Métrica | Valor |
|---|---:|
| KL (fuente → cuantizado) | 0,014992 |
| Acuerdo top-1 | 96,43 % |
| KL por token mediana | 0,000887 |
| KL por token p95 | 0,05466 |
| KL por token p99 | 0,21781 |
| KL por token p99,9 | 1,14977 |
| KL por token máximo | 4,77395 |

## Requisitos de hardware
- VRAM estimada para inferencia: unos 83,61 GiB por rango con TP=2 según la validación del autor (el repo pesa 175,6 GB / 164 GiB, por lo que no cabe en una sola GPU de 80 GB a 4 bits sin un esquema de descarga).
- GPU recomendadas: dos NVIDIA DGX Sparks (GB10) con TP=2 y enlace directo entre hosts; NVIDIA driver R580+ obligatorio en la receta publicada.
- Cobro en consumer GPU: no cabe en GPUs de consumo (RTX 4090, 5090, etc.) por el tamaño agregado por encima de 164 GiB; requiere al menos dos dispositivos con memoria combinada suficiente.
- Opciones de despliegue: receta `red-snow-5.3-flash-dgx-spark-tp2` sobre TensorFold v1.4.10; endpoint compatible con OpenAI en `http://<head>:8888/v1`; la carga del checkpoint tarda 147–154 s con digest en caché (225 s en la primera ejecución); verificación de TensorFold 4/4 (repeat, drafted, resumed, concurrent).
- Latencia y throughput: decodificación de 35,41 tok/s por stream a concurrencia 1 (TTFT 388,8 ms), 13,63 tok/s por stream a concurrencia 4 (52,76 tok/s agregados, TTFT 1017 ms); prefill de 1.471,78 tok/s con 4.294 tokens de prompt y 1.323 tok/s con 65.736 tokens.
- Flujo de despliegue: clonar el repositorio de la receta, ejecutar `scripts/fetch-engine.sh` en ambos hosts y `scripts/rank-key.sh` en la cabeza, arrancar con `./start.sh` y detener con `./stop.sh`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dakeldani/red-snow-5.3-flash-EXL3 | 87,8 B | 1.048.576 tokens | EXL3 4.0 bpw | MIT | Hugging Face (repo de esta ficha) |
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | no disponible | no disponible | BF16 | MIT (según el modelo actual) | Hugging Face, repo `Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16` |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | BF16 | MIT | Hugging Face, repo `zai-org/GLM-5.3-Flash-BF16` |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | no disponible | no disponible | EXL3 4 bpw | MIT | Hugging Face, repo citado por el autor; mismo layout TensorFold |

Los cuatro son comparables por familia (GLM-5.3-Flash) y por licencia. El modelo de esta ficha es el único que se presenta como fine-tune de red-team en 4 bits y el único con métricas de calidad y rendimiento publicadas en la información disponible; el resto no tiene datos de rendimiento verificables en este documento.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; el modelo base está afinado para red-team y puede mostrar un comportamiento permisivo frente a peticiones sensibles.
- El propio autor advierte de que RED-SNOW "cumple con peticiones que un modelo estándar rechaza"; la responsabilidad de uso recae sobre quien despliega el modelo.
- Riesgo de alucinación: el modelo base tiene una ventana de más de un millón de tokens, lo que puede aumentar el coste de atención y la probabilidad de mezclar información entre documentos muy largos; conviene delimitar las fuentes.
- Calidad cuantizada: el acuerdo top-1 es del 96,43 % y el p99 de la KL por token es 0,21781, con un máximo de 4,77395; en un contexto extremadamente largo las divergencias puntuales pueden amplificarse.
- Licencia MIT, uso comercial permitido con atribución; no se detallan restricciones adicionales en la información disponible.
- Idiomas soportados: no disponible; no hay garantía verificable de calidad multilingüe.
- Requisitos de hardware estrictos: solo funciona en el modo TP=2 descrito; no está probado con otros motores de inferencia (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Dependencias: exllamav3 v1.6.6 o superior, TensorFold v1.4.10, NVIDIA driver R580+ y enlace directo entre hosts.
- La cuantización solo cubre los expertos enrutados; si se intenta recalcular la línea base con otras herramientas, hay que respetar el layout `trellis`/`mcg` para no romper la compatibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/dakeldani/red-snow-5.3-flash-EXL3
- Modelo base: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- GLM-5.3-Flash origen: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Receta de despliegue: https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- Pila TensorFold: https://github.com/ashhart/TensorFold
- Checkpoint EXL3 de referencia de la familia: https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
