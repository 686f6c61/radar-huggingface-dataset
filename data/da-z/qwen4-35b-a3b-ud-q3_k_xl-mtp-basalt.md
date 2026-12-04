# da-z/Qwen4-35B-A3B-UD-Q3_K_XL-MTP-basalt

## Resumen
Qwen4-35B-A3B-UD-Q3_K_XL-MTP-basalt es un empaquetado (pack) del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el usuario da-z para el motor de inferencia Basalt. No se trata de un modelo entrenado desde cero, sino de una conversión del cuantizado GGUF UD-Q3_K_XL de Unsloth (revisión 85a51187) al formato propietario de Basalt, con los tensores cuantizados preservados y algunos tensores Q8_0 ensanchados a BF16 mediante la opción `--compat-bf16`.

El pack incorpora además el drafter MTP (multi-token prediction) del modelo original para decodificación especulativa, extraído de Qwen/Qwen4-35B-A3B en revisión 849378c8, y el proyector de visión mmproj-BF16.gguf de Unsloth. Su relevancia radica en que permite ejecutar un modelo MoE de 35B parámetros totales con capacidades multimodales (imagen y vídeo) en una GPU consumer Blackwell de 16 GB, gracias a una cuantización de 3 bits y a la planificación de expertos con desbordamiento a RAM del sistema.

El repositorio ocupa 32,8 GB y la librería declarada es basalt. Requiere una compilación específica del fork da-z/basalt en la etiqueta `qwen4-q3-v1`, ya que las versiones upstream 0.6.x no pueden cargar el pack todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con drafter MTP y proyector de vision |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en `basalt_config.json`) |
| Tipos de cuantizacion | UD-Q3_K_XL (3 bits, Unsloth Dynamic); tensores Q8_0 seleccionados en BF16; expertos del drafter en Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt), derivado de GGUF |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35B parámetros totales y unos 3B activos por token. El pack no reentrena pesos: parte del GGUF UD-Q3_K_XL de Unsloth, lo convierte con el conversor de Basalt y preserva los formatos de cuantización de Unsloth, salvo los tensores Q8_0 que el motor lee en BF16 (hyper-connection down/up/inject por capa y en la salida, y `ssm_alpha/beta`), ensanchados mediante `--compat-bf16`.

La innovación principal del pack es la integración del drafter MTP para decodificación especulativa. Los 31 tensores `mtp.*` (1,72 GB en BF16) se toman del checkpoint original de Qwen porque los GGUF de llama.cpp almacenan el bloque next-n en un formato que Basalt no lee. Los expertos del drafter se almacenan en Q2_0 (unos 0,3 GB). Además, el vocabulario de borrador de Qwen4 MTP que acompaña a Basalt (`data/draft-vocab/qwen4-mtp.txt`) hace que el drafter puntúe 106.056 de los 248.320 tokens, más los tokens propios de la conversación, lo que abarata el proceso de drafting. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno, con soporte de contexto largo de hasta 262.144 tokens.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text), con visión dinámica configurada como `"vision": "dynamic"`.
- Tool calling / function calling, verificado manualmente en opencode con llamadas de lectura, shell y edición, incluyendo detección y corrección de bugs plantados con tests pasando.
- Razonamiento agéntico multi-paso: el autor reporta uso como agente de codificación con prompts de 12K a 18K tokens reutilizados.
- Decodificación especulativa mediante drafter MTP propio, con tasas de aceptación medidas del 53 al 80 % de los tokens propuestos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Agente de codificación en local: el pack se ha probado en opencode con llamadas de lectura, shell y edición, alcanzando entre 176 y 228 tok/s con prompts de 12K a 18K tokens reutilizados. Es adecuado para desarrolladores que quieren un agente de código en una GPU de 16 GB sin depender de la nube.
- Análisis de vídeo y respuesta a preguntas visuales: con visión dinámica y FFmpeg 6-9, procesa vídeos de al menos 12 segundos (colores, palabras, orden y movimiento verificados), con 212 tok/s en un prompt de 2.800 tokens y respuesta de 555 tokens.
- Asistente conversacional de contexto largo: los 262.144 tokens de ventana permiten mantener conversaciones extensas o analizar documentos largos en una sola sesión.
- Servidor local compatible con OpenAI y Anthropic APIs: el binario `basalt serve` expone ambos protocolos en 127.0.0.1:8080, lo que facilita integrarlo en herramientas existentes sin cambios de cliente.
- Prototipado de decodificación especulativa: sirve como referencia práctica para evaluar el impacto del drafter MTP (mejoras medidas de 174/133 en conversación, 214/137 en estructurado, 191/126 en código, 160/129 en prosa y 155/131 en imagen, drafting on frente a off).
- Inferencia multimodal en hardware consumer: caso de uso central del pack, ejecutar un MoE de 35B con visión en una RTX 5080 de 16 GB manteniendo unos 4,7 GiB de los 15 GiB de expertos en RAM del sistema.
- Investigación sobre cuantización de 3 bits en MoE: permite medir el impacto de UD-Q3_K_XL frente a BF16 en tareas concretas, aunque el autor advierte que no ha hecho comparación de calidad contra el original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de throughput en RTX 5080 16 GB, Linux, 60 GB RAM, `kv int8` y contexto de 262K:

| Escenario | tok/s |
|---|---|
| Greedy, 400 tokens en tres prompts (conversación, estructurado, prosa), media de dos ejecuciones | 123 |
| Agente de codificación (opencode), prompts de 12K a 18K tokens reutilizados, respuestas largas | 176 a 228 |
| Pregunta sobre vídeo, prompt de 2.800 tokens, respuesta de 555 tokens | 212 |

| Comparativa drafting on/off (build anterior, mismo drafter sin vocabulario de borrador) | On / Off (tok/s) |
|---|---|
| Conversación | 174 / 133 |
| Estructurado | 214 / 137 |
| Código | 191 / 126 |
| Prosa | 160 / 129 |
| Imagen | 155 / 131 |

Tasa de aceptación de tokens propuestos: 53 a 80 % según el texto.

## Requisitos de hardware
- VRAM estimada: 16 GB es el mínimo práctico documentado (RTX 5080); unos 4,7 GiB de los 15 GiB de expertos permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5080 probada). Tarjetas mayores mantendrían más expertos en VRAM y deberían ser más rápidas, pero no se han medido.
- Cabe en GPU consumer: sí, en RTX 5080 de 16 GB; no se documenta compatibilidad con GPUs no Blackwell.
- RAM del sistema: 60 GB en la máquina de prueba; necesaria para los expertos que no caben en VRAM.
- Software: Linux x64 (AVX2) o Windows x64, CUDA 13, CMake 3.24+, GCC 13+ (Linux), Python 3.10+, FFmpeg 6-9 para vídeo, CLI `hf`. Solo Linux x64 fue probado.
- Despliegue: exclusivamente mediante el fork da-z/basalt en la etiqueta `qwen4-q3-v1`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Disco: unos 33 GB.
- Latencia y throughput: ver tabla de benchmarks (123 tok/s greedy, hasta 228 tok/s en agente de código).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q3_K_XL-MTP-basalt | 35B totales, ~3B activos | 262.144 | `.basalt`, solo fork da-z/basalt | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | safetensors (checkpoint de 114 GB / 106 GiB) | Apache 2.0 | Modelo base oficial |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | GGUF (UD-Q3_K_XL entre otros) | Apache 2.0 | Fuente del cuantizado de este pack |

No se dispone de datos de benchmarks del modelo base ni de los GGUF de Unsloth en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre las tres variantes.

## Limitaciones y advertencias
- Cuantización de 3 bits: el autor advierte explícitamente que se espera cierta pérdida de calidad frente al modelo original; no se ha realizado comparación contra BF16 porque el checkpoint de 114 GB no cabía en la máquina de prueba.
- Reproducibilidad: la salida greedy con drafting no es bit-reproducible en tarjetas donde los expertos desbordan a RAM, porque la planificación de ventanas de verificación difiere entre ejecuciones. Con colocación fija de expertos (`--expert-cache 6000 --adapt-swaps 0`) y drafting desactivado, la salida se repite exactamente.
- Dependencia de un fork no fusionado: requiere da-z/basalt en `qwen4-q3-v1`; las versiones upstream 0.6.x y `main` no cargan el pack. La compatibilidad futura depende de que se fusionen los PRs 1263, 1258, 1274 y 1276.
- Aviso en el arranque: el motor registra `warning: the device-planned MoE tail is off`, esperado porque la ruta device-planned solo cubre los expertos de Qwen3.8-Flash-Next (n_ff 640); este pack usa n_ff 512 con Q4_K down y va por la ruta host-planned.
- Plataforma: solo probado en Linux x64 con GPU Blackwell sm_120; sin datos de rendimiento en otras GPUs.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingüe.
- Sesgos y alucinaciones: no hay información específica en la documentación proporcionada; aplican los riesgos habituales del modelo base, no evaluados aquí.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los GGUF de Unsloth.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-04), sin validación comunitaria.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/da-z/Qwen4-35B-A3B-UD-Q3_K_XL-MTP-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork de Basalt: https://github.com/da-z/basalt
- Repositorio upstream de Basalt: https://github.com/jesdga95/basalt
- PR 1263 (soporte Qwen4-35B-A3B): https://github.com/jesdga95/basalt/pull/1263
- PR 1258 (carga de GGUF de llama.cpp): https://github.com/jesdga95/basalt/pull/1258
- PR 1274 (fix de `verify_pack`): https://github.com/jesdga95/basalt/pull/1274
- PR 1276 (copia 2-bit del cabezal MTP): https://github.com/jesdga95/basalt/pull/1276
