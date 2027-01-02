# dmitryko/Swift-Qwen3.8-Flash-Next-GSQ-RCO-IQ2_XS-MTP-Basalt

## Resumen

Swift-Qwen3.8-Flash-Next-GSQ-RCO-IQ2_XS-MTP-Basalt es un paquete autocontenido en formato Basalt que empaqueta una cuantización de muy bajo bit (IQ2_XS, con mezcla GSQ-RCO) del modelo MoE Swift 1.5 Qwen3.8-Flash-Next, junto con el proyector de visión Swift y el borrador MTP oficial para decodificación especulativa. Lo publica el usuario dmitryko en Hugging Face como adaptación práctica (quantized) del modelo base Qwen/Qwen3.8-Flash-Next y de su cuantización GGUF ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF, con pipeline image-text-to-text y una licencia propia swift-open-license-1.0.

El objetivo declarado es hacer viable un MoE de aproximadamente 125.000 millones de parámetros (el pack ocupa 67,222 GiB) en una única GPU de consumo RTX 4070 de 12 GB (arquitectura Ada, sm_89), manteniendo los expertos en RAM del sistema y transmitiendo los expertos enrutados a la tarjeta durante la inferencia. El autor reporta entre 50 y 84 tok/s con contexto de 196.608 tokens y decodificación especulativa MTP de 6 posiciones, y documenta las adaptaciones necesarias para ejecutar en Ada sobre un motor Basalt v0.3.20 (fallbacks AVX2, native_mmvq para IQ3_S, glue off en capas 8, 13 y 37).

Es relevante ahora porque demuestra una ruta concreta (empaquetado con cuantización extrema + borrador especulativo + cache de proyecciones) para ejecutar modelos MoE de gran tamaño en hardware de gama media, con procedimiento reproductible (SHA-256 de los tensores MTP verificados contra la revisión fijada de Qwen3.8-Flash-Next) y configuraciones y benchmarks medidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (50-84/125B; 48 capas de expertos enrutados) + proyector vision + borrador MTP (decodificacion especulativa); empaquetado en formato Basalt con seccion dense bf16/f32 y seccion experts cuantizada (IQ2_S / IQ2_XXS / IQ1_M / Q2_0) |
| Parametros totales | ~125B (modelo MoE de referencia; el pack contiene 38,4 GiB de pesos cargados en 33 s) |
| Parametros activos | no disponible |
| Longitud de contexto | 196.608 tokens (max-context: 196608; MTP window: 32768; kv-resident: 32768) |
| Tipos de cuantizacion | IQ2_XS (tier principal, GSQ-RCO); experts en IQ2_S / IQ2_XXS / IQ1_M / Q2_0; PLE IQ4_NL, IQ4_XS, IQ3_S, Q6_K, Q8_0, Q2_0, BF16 y F16; MTP draft en Q2_0 por experto y Q2_0 denso |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como license: other) |
| Formato de pesos | Basalt (.basalt, 18 secciones, 72.179.515.418 bytes / 67,222 GiB, SHA-256 0898ff96...333) y GGUF origen (00001-of-00002 39.788.473.344 B + 00002-of-00002 28.363.693.824 B + mmproj 907.543.520 B) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un MoE de aproximadamente 125.000 millones de parámetros con 48 capas de expertos enrutados, sobre el que se aplica la cuantización GSQ-RCO en el tier IQ2_XS más pequeño publicado para la familia Swift. El pack no entrena pesos nuevos: es una conversión y recomposición. La sección dense (bf16/f32, 1,432 GiB, 777 tensores) contienen las proyecciones densas; la sección experts (33,020 GiB, 144 tensores) contiene los expertos enrutados en formatos de baja precisión; la sección gguf aporta 30,442 GiB con un PLE en IQ4_NL (26,853 GiB), IQ4_XS, IQ3_S, BF16, Q6_K, Q8_0, Q2_0 y F16. El cache hc8 (hyper-connection) ocupa 0,664 GiB. La sección de visión contiene el proyector mmproj (0,845 GiB) y su vocabulario de texto (0,010 GiB).

El borrador MTP proviene de la capa draft MTP oficial de Qwen/Qwen3.8-Flash-Next en la revisión fijada de4b8e4d43b917e7706784d8bb445c9af86a3540: 31 tensores BF16/F32 (gate_up [512,1280,2560], down [512,2560,640], ne=512, ff=640, h=2560) cuya SHA-256 se verificó 31/31 antes del build. Los expertos MTP se cuantizaron a Q2_0 por experto (707.788.800 B) y la sección densa MTP a la disposición del motor; el draft_vocab contiene 106.299 identificadores int32 con máximo 248.319 sobre un vocabulario de 248.320. El proceso de conversión (convert.py con --mtp-source, --draft-vocab, --mmproj) tardó 920,6 s y --verify confirmó 1.224 tensores de origen (63,461 GiB) localizados sin discrepancias. El pack añade +4,03 GB sobre los GGUF de origen (MTP 0,768 GiB, visión 0,855 GiB, hc8 0,664 GiB, tokenizer y meta 0,017 GiB, alineación 0,024 GiB).

## Capacidades

- Generación de texto y razonamiento en un MoE de ~125B a través de una decodificación especulativa con MTP (spec 6: un token aceptado más hasta 5 borradores MTP).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión Swift (mmproj BF16, 0,845 GiB).
- Contexto largo: ventana máxima de 196.608 tokens con KV k8v4 y 32.768 tokens residentes; ventana MTP de 32.768 tokens.
- Razonamiento de múltiples pasos y agentes: no se documenta explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capas con conexiones de hiper-conexión (sección hc8, 0,664 GiB).
- Decodificación especulativa con borrador MTP oficial del modelo base; el motor selecciona rutas de expertos enrutados con kernels agrupados y planificación de cola en el dispositivo.
- Idiomas soportados: no disponible; el tokenizer incluye tokenizer.json, vocab.json, merges.txt, token_type.json y chat_template.jinja.
- Ejecución en GPU Ada (sm_89) con expertos residentes en RAM del host y streaming a la tarjeta, con fallbacks AVX2 en CPU y native_mmvq en proyecciones densas IQ3_S.

## Casos de uso

- Inferencia local de alta capacidad en una RTX 4070 de 12 GB: el pack sustenta un MoE de ~125B con 38,4 GiB de pesos cargados (8,1 GiB en tarjeta, el resto en RAM del host + PLE), lo que permite experimentar con un modelo de escala grande en un equipo de escritorio con 64 GiB de DDR4.
- Aplicaciones de contexto largo (documentos extensos, análisis de repositorios): la ventana de 196.608 tokens con 32.768 tokens de KV residentes permite mantener conversaciones o análisis largos sin recortar contexto.
- Asistentes multimodales imagen-texto: la sección de visión (proyector mmproj + vocabulario de texto) permite describir imágenes, extraer información y responder preguntas sobre contenido visual en la misma ventana.
- Investigación sobre cuantización extrema y decodificación especulativa: el pack empaqueta IQ2_XS + MTP + cache hc8 con verificación SHA-256 y configuración reproductible, útil para estudiar latencias y tasas de aceptación del borrador.
- Evaluación de despliegue con Basalt: la configuración JSON de ejemplo (`max-context` 196608, `kv` k8v4, `ple-io` direct, `vision` dynamic, `drafter` mtp, `spec` 6) y `basalt.exe serve` permiten levantar un servidor en localhost:8082 para pruebas.
- Generación de código y tareas técnicas: al ser una cuantización del MoE Qwen3.8-Flash-Next, hereda la capacidad general de generación de texto/código del modelo base; utilizable en pipelines de asistencia de desarrollo que toleren 50–84 tok/s en una tarjeta de consumo.
- Conexión con APIs compatibles: el servidor Basalt expone endpoint local; se puede adelantar como backend de aplicaciones propias con contexto largo y visión, siempre que el hardware cuente con RAM suficiente para los expertos residentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí aporta mediciones de ejecución del pack (no puntuaciones MMLU/HumanEval/etc., no disponibles):

| Metrica | Valor medido |
|---|---|
| Carga de pesos al inicio | 38,4 GiB en 33 s (8,1 GiB en tarjeta, resto en RAM del host + PLE) |
| Throughput de decodificacion | 50–84 tok/s en RTX 4070 12 GB (Ada) |
| Diferencia entre perfiles de CPU | 8–22 % entre Balanced (turbo desactivado, 3,80 GHz base) y Ultimate Performance (~4,71 GHz all-core) |
| Tamano del pack | 72.179.515.418 bytes = 67,222 GiB, 18 secciones |
| Tiempo de build | 920,6 s; verificacion: 1.224 tensores, 63,461 GiB, OK en 209 s |
| Contexto probado | 196.608 tokens (configuracion del motor) |
| Draft MTP | 31 tensores verificados (31/31 SHA-256); geometria ne=512, ff=640, h=2560; spec=6 |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,1 GiB en tarjeta en la configuración medida (RTX 4070 12 GB), con el resto de los 38,4 GiB de pesos en RAM del host. Se reserva una VRAM-reserve de 512 MiB en la configuración del motor.
- RAM del host: 64 GiB DDR4-2666 documentados en el equipo de pruebas (Intel i7-10700KF); los expertos residentes en memoria son imprescindibles para esta configuración.
- GPU recomendadas: RTX 4070 12 GB (Ada, sm_89) como tarjeta objetivo documentada. Los packs oficiales de Basalt están construidos para Blackwell (sm_120); en Ada se usan fallbacks documentados (AVX2 en lugar de AVX-512 VNNI + VBMI, native_mmvq para IQ3_S, glue off en capas 8, 13 y 37).
- Cabe en GPU de consumo: sí, en una RTX 4070 de 12 GB con el streaming de expertos descrito; para otras consumer GPUs no hay datos en la información disponible.
- Opciones de despliegue: motor Basalt v0.3.20 (basalt-rtx40-v0.3.20-windows-x64, CUDA 13) con `basalt.exe serve --config`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este formato .basalt.
- Latencia y throughput estimados: 50–84 tok/s medidos en RTX 4070 12 GB / PCIe Gen3 x16 / i7-10700KF / 64 GiB DDR4-2666; la carga inicial de pesos tarda 33 s.
- Nota de plataforma: la tarjeta soporta Gen4 pero la ranura es Gen3 en la medición; el autor lo señala como limitante de plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen3.8-Flash-Next-GSQ-RCO-IQ2_XS-MTP-Basalt (este) | MoE ~125B (pack 67,222 GiB) | 196.608 tokens | 50–84 tok/s en RTX 4070 12 GB; carga 33 s | swift-open-license-1.0 | Hub HF (dmitryko); pack local + convert.py |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF (origen) | MoE ~125B (GGUF origen 63,472 GiB en tensores) | no disponible | cuantizacion GGUF IQ2_XS sin MTP/visión empaquetados | no disponible (misma familia Swift) | Hub HF |
| Qwen/Qwen3.8-Flash-Next (base) | MoE ~125B | no disponible | no disponible | no disponible | Hub HF |
| jesdga/Qwen3.8-FN-UD-IQ2_XS.basalt (base Qwen3.8-Flash-Next, oficial) | MoE ~125B | no disponible | no disponible | no disponible | Hub HF (mencionado por el autor; pack oficial de 79,86 GB, no usado como donante) |

## Limitaciones y advertencias

- Es un pack cuantizado a IQ2_XS/IQ2_S/IQ2_XXS/IQ1_M/Q2_0: la precisión de los pesos es mínima y puede degradar la calidad respecto a FP16/BF16 del modelo base; no hay benchmarks publicados que cuantifiquen el impacto.
- El autor advierte de que los packs auto-convertidos son más lentos que los archivos .basalt oficiales, y que el donante oficial IQ2_XS no se utilizó (las secciones MTP se ensamblaron localmente).
- La configuración requiere una GPU Ada con fallbacks específicos (AVX2 en CPU, native_mmvq para IQ3_S, glue off en capas 8/13/37); en Blackwell se usan rutas distintas. Las mediciones son de una única plataforma (RTX 4070, PCIe Gen3, i7-10700KF, 64 GiB DDR4), no extrapolables automáticamente.
- El rendimiento depende fuertemente del perfil de CPU (8–22 % de diferencia entre Balanced y Ultimate Performance).
- Requiere 64 GiB de RAM del host para mantener los expertos residentes; sin esa memoria el modelo no arranca en la configuración medida.
- Licencia swift-open-license-1.0 (etiquetada como "other"): conviene leer el LICENSE del repositorio base antes de uso comercial; las condiciones no están detalladas en la información disponible.
- Idiomas soportados no documentados; no hay evidencia aquí de capacidades multilingües más allá de lo que herede del modelo base.
- No se documentan soporte de tool calling ni de agentes en la información disponible.
- Riesgo de alucinación: inherente a modelos de lenguaje sin benchmarks ni evaluación de seguridad publicados para esta cuantización.
- El modelo base (Qwen3.8-Flash-Next) tampoco tiene datos de licencia o benchmarks en la información disponible; esta ficha no los inventa.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/dmitryko/Swift-Qwen3.8-Flash-Next-GSQ-RCO-IQ2_XS-MTP-Basalt
- Modelo base GGUF de origen: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF/blob/main/LICENSE
- Modelo base Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next (revision fijada de4b8e4d43b917e7706784d8bb445c9af86a3540)
- Pipeline en Hugging Face: image-text-to-text; libreria: basalt
- Motor Basalt v0.3.20: no disponible como URL en la informacion proporcionada (mencionado como basalt-rtx40-v0.3.20-windows-x64, CUDA 13)
