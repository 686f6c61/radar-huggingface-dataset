# dakeldani/RED-SNOW-5.3-Flash-EXL3-4bpw

## Resumen

RED-SNOW-5.3-Flash-EXL3-4bpw es una cuantizacion EXL3 de 4 bits por peso del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, un fine-tune de red-team y ciberseguridad ofensiva construido sobre GLM-5.3-Flash. La publica el usuario dakeldani y emplea la libreria exllamav3 junto con el stack TensorFold para su carga y ejecucion en configuraciones con paralelismo de tensor (TP=2).

El modelo conserva la arquitectura MoE del GLM-5.3-Flash original: solo se cuantizan los expertos enrutados (gate_proj, up_proj y down_proj) en las capas MoE 3-44 y en la capa MTP 45, mientras que atencion, expertos compartidos, MLP denso, embeddings, lm_head, normas y el tower de vision se mantienen en BF16 sin cambios respecto al origen. El resultado es un checkpoint de 87.811.119.966 parametros y unos 176 GB en 120 shards safetensors, con 150.226 tensores.

Su relevancia reside en que abre la ejecucion de un modelo MoE de gran tamano en hardware GB10 (dos DGX Spark) con 1.048.576 tokens de contexto, y en que es un fine-tune disenado para tareas autorizadas de seguridad ofensiva que acepta peticiones que un modelo estandar rechaza. Los datos de fidelidad y rendimiento medidos por el autor indican una divergencia KL de 0.014992 y una velocidad de decodificacion de 35,41 tok/s por stream a concurrencia 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer Mixture of Experts segun el stack GLM-5.3-Flash de TensorFold) |
| Parametros totales | 87.811.119.966 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurado en la validacion del autor) |
| Tipos de cuantizacion | EXL3 4 bits por peso (`bits: 4`, `codebook: mcg`) en expertos enrutados y capa MTP; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 120 shards, 175.622.979.576 bytes (unos 176 GB / 164 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo: parte de Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 en la revision `c0a7b6e3` y aplica el cuantizador exllamav3 v1.6.6 (`convert.py`) con la receta `experts4.yaml` (target_bpw 4.0, `"*": 16`, expertos a 4 bits). Los parametros usados fueron `--bits 4.0 --codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16 --cal_rows 250 --cal_cols 2048` con calibracion estandar. El modelo base es un fine-tune de Blackfrost AI sobre GLM-5.3-Flash (zai-org/GLM-5.3-Flash-BF16) orientado a red-team. No se especifican datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La arquitectura mantiene el esquema MoE del GLM-5.3-Flash con 288 expertos y 3 proyecciones por capa, repartidos en las capas 3-45 (incluye la capa MTP). Los expertos se cuantizaron directamente desde BF16, de modo que solo hubo un redondeo. El layout EXL3 usa tensores `trellis` I16 `[K/16, N/16, 64]`, `suh`/`svh` en F16 y marcadores `.mcg` con `0xCBAC1FED`; los expertos no conservan `.weight`. La verificacion posterior confirmo 1.618 tensores no-expertos iguales por sha256 al origen, 148.608 partes de expertos identicas byte a byte a los tensores convertidos y la presencia de 37.152 marcadores `.mcg`. Un total de 150.226 tensores en 120 shards.

La configuracion de generacion del modelo base usa `temperature` 0.7 y `top_p` 0.95, y el chat template `chat_template.jinja` inserta un prompt de sistema integrado de tipo operador.

## Capacidades

- Generacion de texto y razonamiento conversacional con el formato de chat de RED-SNOW.
- Razonamiento matematico y aritmetico (la evaluacion del autor reporta 99,0% en aritmetica y 99,5% en razonamiento).
- Soporte de thinking mode, validado con pruebas de smoke en modo thinking-on.
- Soporte de tool calling / function calling, probado con una llamada forzada.
- Procesamiento de imagenes via tower de vision (prompt PNG validado).
- Capacidad de seguimiento de instrucciones y de tareas de "tracking" (92,9% en la evaluacion del autor).
- Diseno especifico para red-team y pentesting autorizado, acepta peticiones que un modelo estandar rechaza.
- Contexto largo: hasta 1.048.576 tokens con TensorFold de TP=2.

## Casos de uso

- Pruebas de penetracion autorizadas: el modelo puede asistir en fase de reconocimiento y generacion de comandos y scripts ofensivos, aceptando peticiones que modelos generalistas suelen rechazar, lo que conviene a equipos con evaluacion de seguridad y reglas de engagement formal.
- Red-team de aplicaciones conversacionales: simula adversarios que intentan extraer informacion o eludir filtros, entrenado para red-team, y sirve para probar robustez de otros modelos frente a jailbreaks.
- Automatizacion de agentes con contexto muy largo: los 1.048.576 tokens permiten cargar repositorios o sesiones enteras de pentesting sin truncar, con el modelo manteniendo tool calling.
- Analisis de informes e imagenes tecnicas: el tower de vision permite procesar capturas de herramientas como nmap, Burp o consolas de errores y razonar sobre ellas en el mismo dialogo.
- Generacion y revision de codigo de seguridad: el modelo puede escribir PoCs y scripts de explotacion dentro de un entorno autorizado, apoyandose en su rendimiento en tareas de razonamiento y seguimiento.
- Asistencia en laboratorios de formacion: al estar bajo licencia MIT y ser cuantizable a 4 bpw, es desplegable en entornos de entrenamiento con dos DGX Spark para practicar ejercicios ofensivos en un modelo abierto.
- Produccion on-prem con requisitos de confidencialidad: el despliegue en dos DGX Spark con endpoint OpenAI-compatible permite aislar las pruebas en infraestructura propia sin enviar datos a terceros.

## Benchmarks y rendimiento

Fidelidad a la fuente BF16 (panel hidden-form de malaiwah quant-fidelity-suite, 25 contextos de 2.048 tokens, 51.175 posiciones, KLD con vocabulario completo en fp64):

| Metrica | Valor | Mejor |
|---|---|---|
| Divergencia KL (fuente -> cuant) | 0.014992 | menor |
| Acuerdo top-1 | 96,43% | mayor |
| KL por token (mediana) | 0.000887 | menor |
| KL por token (p95) | 0.05466 | menor |
| KL por token (p99) | 0.21781 | menor |
| KL por token (p99.9) | 1.14977 | menor |
| KL por token (max) | 4.77395 | menor |

Rendimiento Sparkdash en dos DGX Sparks (TP=2), 26-12-2026, decodificacion a concurrencia 1-4, thinking on, 400 tokens:

| Concurrencia | Decode tok/s por stream | Agregado tok/s | TTFT ms |
|---:|---:|---:|---:|
| 1 | 35.41 | 35.41 | 388.8 |
| 2 | 19.25 | 38.05 | 600.8 |
| 3 | 15.63 | 45.99 | 798.9 |
| 4 | 13.63 | 52.76 | 1017.0 |

Prefill (metodo TTFT, 3 muestras):

| Tokens de prompt | Prefill tok/s |
|---:|---:|
| 4.294 | 1.471,78 |
| 8.390 | 1.399,3 |
| 16.579 | 1.360,44 |
| 32.966 | 1.337,25 |
| 65.736 | 1.323,0 |

Calidad (evaluacion del autor):

| Categoria | Aprobados | Total | % | IC 95% |
|---|---:|---:|---:|---:|
| qa | 149 | 150 | 99,3 | 96,3-99,9 |
| reason | 198 | 200 | 99,5 | 97,2-99,9 |
| arith | 198 | 200 | 99,0 | 96,4-99,7 |
| track | 65 | 86 | 92,9 | 84,3-96,9 |
| Overall | - | - | 97,7 | 95,9-99,1 |

## Requisitos de hardware

- VRAM estimada: 83,61 GiB por rango en TP=2 sobre dos DGX Spark (GB10); el repo ocupa unos 176 GB / 164 GiB repartidos entre ambos nodos.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) con TP=2, con driver NVIDIA R580+ y enlace directo entre hosts; no se documentan otras configuraciones.
- Consumer GPU: no cabe en GPUs de consumo; un modelo de 87.811 millones de parametros con este layout EXL3 requiere el reparto en el stack DGX Spark.
- Opciones de despliegue: TensorFold v1.4.10 mediante el repositorio red-snow-5.3-flash-dgx-spark-tp2, con endpoint OpenAI-compatible en `http://<head>:8888/v1`; script `scripts/fetch-engine.sh` en ambos hosts, `scripts/rank-key.sh` en la cabeza, y `./start.sh` / `./stop.sh` para arrancar y parar.
- Carga: 147-154 s con el digest del checkpoint en cache; 225 s en la primera ejecucion.
- Throughput y latencia: 35,41 tok/s por stream a concurrencia 1 y 52,76 tok/s agregados a concurrencia 4; prefill de 1.471,78 tok/s con 4.294 tokens de prompt, manteniendo mas de 1.300 tok/s hasta 65.736 tokens.
- La validacion del motor `tensorfold verify` pasa 4/4 (repeat, drafted, resumed, concurrent).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RED-SNOW-5.3-Flash-EXL3-4bpw | 87.811 M totales | 1.048.576 (configuracion evaluada) | MIT | safetensors EXL3 4 bpw | Hugging Face, 113 descargas, 0 likes |
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | no disponible | no disponible | MIT (segun el modelo) | BF16 | Hugging Face, modelo base |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | MIT | BF16 | Hugging Face, base original |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | no disponible | no disponible | MIT | EXL3 4 bpw | Repo de receta referido en la model card |

No se incluyen datos de benchmarks comparativos entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de red-team entrenado para aceptar peticiones que un modelo estandar rechaza: el uso debe limitarse a actividades autorizadas y el responsable del uso asume el riesgo legal y etico.
- Sesgos conocidos: no disponible; el corpus de entrenamiento del modelo base no se documenta.
- Riesgo de alucinacion: no se publican tasas; los datos de calidad del autor son internos y no comparable con benchmarks publicos.
- Idiomas soportados: no disponibles; la model card no lista idiomas, por lo que el comportamiento multilingue no esta verificado.
- Restricciones de licencia: MIT, heredada del modelo base y de GLM-5.3-Flash; el aviso de responsabilidad sobre el uso ofensivo sigue aplicando.
- Requiere hardware muy especifico (dos DGX Spark GB10 con TP=2), TensorFold v1.4.10 y un driver NVIDIA R580+, lo que limita su portabilidad.
- Los pesos solo son compatibles con el cargador EXL3 de exllamav3 y con el layout TensorFold; no se garantiza compatibilidad con llama.cpp, Ollama u otros backends.
- Los expertos enrutados estan cuantizados a 4 bits, lo que introduce perdida frente al BF16 (KL 0.014992, acuerdo top-1 96,43%); tareas sensibles a precision en dominios de seguridad deben validarse contra el checkpoint BF16.
- La cuantizacion no esta cuantificada por el autor en benchmark publico; los resultados de rendimiento proceden de pruebas del propio repositorio.
- Es una cuantizacion derivada: la responsabilidad de seguridad del modelo original y de su fine-tune permanece.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/RED-SNOW-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- GLM-5.3-Flash-BF16: referencia `zai-org/GLM-5.3-Flash-BF16` (mencionado en la model card, sin URL directa)
- Receta de despliegue: https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- Stack TensorFold: https://github.com/ashhart/TensorFold
- Receta EXL3 de referencia: `sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark` (mencionada en la model card, sin URL directa)
- Herramienta de fidelidad: malaiwah quant-fidelity-suite (mencionada, sin URL directa)
- Libreria: exllamav3 (MIT, mencionada, sin URL directa)
