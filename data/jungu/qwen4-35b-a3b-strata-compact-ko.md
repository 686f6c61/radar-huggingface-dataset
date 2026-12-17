# JUNGU/Qwen4-35B-A3B-Strata-Compact-ko

## Resumen

Qwen4-35B-A3B-Strata-Compact-ko es un paquete derivado de Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos) publicado por el usuario JUNGU. Su aportación concreta es fusionar en el peso `lm_head.weight` un LoRA de corrección multilingüe (v2.0, rango 29, escala 1.0) procedente de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA sobre el paquete Compact oficial de Strata. El resto de secciones del fichero `.strata` es idéntico byte a byte al paquete original.

El problema que resuelve es específico: con el modo de razonamiento desactivado (thinking off), el paquete Compact original introduce caracteres chinos (hanja) y kana en las respuestas en coreano. Según las mediciones del autor, el 79,0 % de las respuestas en coreano contenían al menos uno de esos caracteres; tras la fusión, la tasa baja al 4,7 %. El modelo está etiquetado para coreano (ko) e inglés (en), con licencia Apache 2.0, y está pensado para ejecutarse mediante el motor Strata, no como un checkpoint estándar de transformers.

Es relevante porque documenta un caso poco habitual: una corrección de contaminación de script en un modelo MoE grande aplicada mediante fusión de LoRA en la cabeza de salida, con verificaciones de regresión (velocidad y precisión en KMMLU sin cambios) e instaladores automatizados para Linux/WSL, Windows y macOS Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; empaquetado en formato `.strata` con mitad densa convertible a GGUF y expertos leídos desde el fichero `.strata` |
| Parametros totales | 35B (según el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el identificador A3B del modelo base) |
| Longitud de contexto | 32K por defecto en el instalador de macOS; opción `--context 64k` disponible en los instaladores |
| Tipos de cuantizacion | `strata-q4-lite` (perfil Q4 del motor Strata); mitad densa convertida a GGUF con `output.weight` en Q8_0; tabla PLE en Q8 en sistemas con RAM amplia; MTP en fichero `.strata` aparte |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (Qwen4-35B-A3B-Compact.strata renombrado a Qwen4-35B-A3B-Compact-ko.strata), más ficheros auxiliares `Qwen4-35B-A3B-PLE-Q4.gguf` y `Qwen4-35B-A3B-MTP.strata`; conversión parcial a GGUF en macOS |
| Tamano del repositorio | 11,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B; strata-engine/Qwen4-35B-A3B-Strata; LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA |
| Metodo de ajuste | Fusión de LoRA (rango 29, escala 1.0, v2.0) en `lm_head.weight` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parámetros totales con 3.000 millones activos por token. El paquete no se distribuye como safetensors convencional, sino como un contenedor `.strata` del motor Strata, en el que la mitad densa puede convertirse a GGUF y los expertos se leen directamente desde el fichero mediante mmap. El paquete Compact incluye además una tabla PLE (embeddings posicionales o de capa, según la nomenclatura del motor), un fichero MTP (multi-token prediction) y el tokenizador, que Strata descarga en la primera ejecución.

La única modificación respecto al paquete oficial es la fusión del LoRA `lm_head` de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (versión v2.0, rango 29, escala 1.0) dentro de `lm_head.weight`. No se ha realizado un reentrenamiento completo ni un ajuste adicional: el autor indica que todas las demás secciones del fichero son idénticas byte a byte al original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en coreano e inglés, con corrección específica de la contaminación por hanja y kana en respuestas en coreano cuando el modo thinking está desactivado (tasa de respuestas afectadas reducida del 79,0 % al 4,7 % en la prueba del autor; del 82,0 % al 5,0 % en 100 prompts sobre M2 Max).
- Modo de razonamiento (thinking) activable o desactivable; las mediciones de corrección se realizan con thinking off.
- Predicción multi-token (MTP) activada en las pruebas de macOS, con impacto nulo en velocidad respecto al paquete original (42,36 tok/s frente a 42,25 tok/s en M2 Max 32 GB).
- Soporte de visión desactivable (`--vision off` en el lanzamiento de Strata); no se detalla el comportamiento con visión activada.
- Servidor local compatible con la API de Anthropic: el instalador expone `http://127.0.0.1:8080` y se documenta su uso con Claude Code mediante `ANTHROPIC_BASE_URL=http://127.0.0.1:8080` (sin sufijo `/v1`).
- Soporte de agentes y conversaciones multi-turno a través del servidor local y del cliente Claude Code (`claude -p`), con caché de conversación configurable (en macOS de 32 GB se recomienda fijarla a 0).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente de código en coreano con Claude Code: el modelo se expone como servidor local en `127.0.0.1:8080` y se conecta a Claude Code mediante `ANTHROPIC_BASE_URL`. La corrección de hanja/kana es crítica en este escenario porque las respuestas mezcladas degradan la legibilidad y pueden romper identificadores o comentarios; en las pruebas del autor, solo 1 de 20 prompts vía `claude -p` presentó caracteres no deseados.
- Atención al cliente en coreano con despliegue local: el paquete evita la fuga de caracteres chinos y kana en respuestas generadas con thinking off, lo que reduce la necesidad de postprocesado o filtros de script en producción.
- Generación de documentación técnica bilingüe ko/en: el modelo cubre ambos idiomas y la ventana de 32K (ampliable a 64K) permite procesar documentos largos completos en una sola pasada.
- Evaluación académica en coreano (KMMLU): el autor indica que la precisión en KMMLU se mantiene igual que en el paquete original, por lo que sirve como base para experimentos de evaluación en coreano sin el sesgo de script introducido por el paquete Compact.
- Despliegue en estaciones de trabajo con GPU de 16 GB: probado en RTX A4000 16 GB con instalación completa en Linux/WSL (58 minutos desde cero, 18,5 minutos si Strata ya estaba instalado), lo que permite uso en entornos con VRAM limitada gracias a la cuantización Q4 y al mmap de expertos.
- Ejecución en portátiles Apple Silicon: probado en M2 Max 32 GB con macOS 26.5.1, 42,36 tok/s de decodificación y 0,670 s hasta el primer token, adecuado para desarrollo local sin GPU dedicada.
- Integración en pipelines de CI/CD con servidor local: el instalador es idempotente (re-ejecución en 42 s en Linux, 54 s en macOS) y admite `--uninstall` selectivo, lo que facilita aprovisionar y retirar el entorno en máquinas de build.

## Benchmarks y rendimiento

| Prueba | Original Compact | Este paquete |
|---|---:|---:|
| Respuestas con hanja/kana, 100 prompts (API directa, M2 Max 32 GB) | 82,0 % | 5,0 % |
| Hanja/kana por 1.000 caracteres | 24,96 | 0,15 |
| Respuestas con hanja/kana, 20 prompts vía Claude Code (`claude -p`) | — | 5,0 % (1/20) |
| Decodificación (3 ejecuciones, media) | 42,25 tok/s | 42,36 tok/s |
| Tiempo hasta el primer token | 0,671 s | 0,670 s |
| RSS del motor (expertos en mmap, 8 GiB adicionales) | 1,77 GiB | 2,07 GiB |
| Respuestas con hanja/kana, thinking off (prueba del autor, conjunto general) | 79,0 % | 4,7 % |
| Precisión KMMLU | sin cambios | sin cambios |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta que la precisión en KMMLU se mantiene igual que en el paquete original, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El paquete se probó en una RTX A4000 de 16 GB con cuantización `strata-q4-lite` y expertos en mmap; el repositorio ocupa 11,5 GB.
- GPU recomendadas: RTX A4000 16 GB (probada); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en una RTX A4000 de 16 GB; no se confirma en GPUs de 8 GB o 12 GB.
- Apple Silicon: probado en M2 Max de 32 GB (macOS 26.5.1); el instalador rechaza Macs Intel y macOS anterior a 15, y avisa en equipos con menos de 32 GB. No se ha probado en M1, M3, M4 ni M5.
- Espacio en disco: aproximadamente 35 GiB en Linux y 44 GiB en Windows para una instalación desde cero; 43,80 GiB en disco en macOS desde cero; 11,49 GB de descarga si el paquete oficial Compact ya está instalado.
- Opciones de despliegue: motor Strata (Linux, WSL, Windows y macOS Apple Silicon); en macOS, la mitad densa se convierte a GGUF y se lee con el runtime Metal de Strata (`strata-q4-lite 0.1.75.1-metal`, versión 0.2.28, build 0.1.75.2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,36 tok/s de decodificación y 0,670 s hasta el primer token en M2 Max 32 GB con contexto de 32K, thinking off y MTP activado. En RTX A4000 no se publican cifras de velocidad, solo tiempos de instalación.
- RAM: el consumo del motor fue de 2,07 GiB de RSS en macOS, con expertos en mmap que añaden unos 8 GiB; el swap creció como máximo 2,1 GB durante las pruebas con navegador y otras aplicaciones abiertas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-Compact-ko (este) | 35B totales / 3B activos | 32K (opción 64K) | ko, en | Apache 2.0 | `.strata` + GGUF parcial | Corrige hanja/kana en coreano (79,0 % → 4,7 %) |
| Qwen4-35B-A3B-Strata Compact (oficial) | 35B totales / 3B activos | 32K | no disponible | Apache 2.0 (heredada) | `.strata` | Presenta 79,0 % de respuestas en coreano con hanja/kana con thinking off |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin el empaquetado Strata ni la corrección de script |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA (rango 29) | no disponible | multilingüe | no disponible | LoRA | Origen del ajuste fusionado en `lm_head`; no es un modelo completo |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- La corrección de hanja/kana es parcial: queda un 4,7 % de respuestas afectadas en la prueba del autor y un 5,0 % en 100 prompts sobre M2 Max; no elimina por completo el problema.
- El modelo solo está etiquetado para coreano e inglés; no se garantiza el comportamiento en otros idiomas.
- El paquete está acoplado al motor Strata: no es un checkpoint de transformers estándar y no se documenta su carga en vLLM, llama.cpp, Ollama o TGI.
- En macOS, el instalador exige Apple Silicon y macOS 15 o superior, y avisa si hay menos de 32 GB de RAM; con 32 GB se recomienda fijar la caché de conversación a 0.
- El fichero debe renombrarse a `Qwen4-35B-A3B-Compact-ko.strata`: con el nombre oficial, Strata verifica el SHA-256 oficial y rechaza el fichero.
- No se han probado en macOS los Macs con menos de 32 GB, los chips M1/M3/M4/M5, la rama `hf download` de los instaladores ni el arranque con `--port` o `--context` no predeterminados.
- En Linux y Windows no se han probado la rama `hf download` ni el arranque con `--port`/`--context` no predeterminados.
- La fusión del LoRA solo afecta a `lm_head.weight`; cualquier otro sesgo o comportamiento del paquete Compact original se mantiene.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Aunque la licencia es Apache 2.0, el modelo base y el LoRA de origen tienen sus propias condiciones; conviene verificar la licencia de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Instalador Linux/WSL: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko/resolve/main/install_ko.sh
- Instalador Windows (PowerShell): https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko/resolve/main/install_ko.ps1
- Instalador macOS: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko/resolve/main/install_ko_mac.sh
- Repositorio del motor Strata: https://github.com/Niko1221/Strata
- Instalador de Strata para macOS: https://github.com/Niko1221/Strata/releases/latest/download/install.sh
- README en coreano: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko/blob/main/README_ko.md
