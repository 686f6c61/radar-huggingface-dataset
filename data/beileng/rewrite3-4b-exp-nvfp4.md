# beileng/rewrite3-4b-exp-nvfp4

## Resumen
rewrite3-exp-4B es un modelo de reescritura de texto especializado en "des-AIGC" de novelas web: recibe texto generado o modificado por IA y lo reescribe para acercarlo a la escritura humana sin alterar el significado original. Lo desarrolla el autor beileng y se publica en Hugging Face como checkpoint experimental (exp) de la serie rewrite3, pensado para contrastar y dar compatibilidad a proyectos previos mientras se prepara la versión formal.

El modelo parte del backbone Qwen3.5-4B, se ajusta por LoRA SFT y se fusiona, e incorpora un entrenamiento de cadena de pensamiento (CoT) propio: primero analiza cada frase, diagnostica el grado de "AI-slop" y decide cómo intervenir, y después produce la reescritura. La tarea de la versión exp es "acortamiento": el output debe quedar entre 0,4 y 1,0 veces la longitud de entrada, con mediana en torno a 0,7.

El checkpoint distribuido aquí es una cuantización ModelOpt NVFP4 W4A4 calibrada con AWQ en un único archivo safetensors de 4,2 GB, lo que reduce el consumo de VRAM dentro de la gama 4B. Incorpora además una cabeza MTP de decodificación especulativa (sin cuantizar, en bf16) para acelerar la inferencia en GPUs modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con LoRA SFT fusionada y cabeza MTP para decodificación especulativa |
| Parametros totales | ~4B (según la nomenclatura del repositorio; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (`--max-model-len 32768` en la configuración recomendada) |
| Tipos de cuantizacion | NVFP4 W4A4 (ModelOpt, calibración AWQ); cabeza MTP en bf16 |
| Idiomas soportados | no disponible (el README y el caso de uso apuntan a chino para novelas web) |
| Licencia | no disponible de forma explícita; el README indica que "el peso sigue la licencia del backbone Qwen3.5" |
| Formato de pesos | safetensors (archivo único) |

## Arquitectura y entrenamiento
Base Qwen3.5-4B afinada mediante LoRA SFT y posterior fusión de adaptadores. Sobre esa base se entrena internamente una cadena de pensamiento específica del dominio (CoT de edición): el modelo primero emite un análisis por frase (tipo de八股/AI-slop detectado, probabilidad de "frase mala" y plan de reescritura) y luego la versión reescrita del texto completo, separados por la etiqueta think de cierre. Incluye una cabeza MTP entrenada con teacher forcing (top-1 72,8%, accept_proxy 83,7%) que permite decodificación especulativa; la cabeza se mantiene en bf16 mientras el resto se cuantiza a NVFP4.

El pipeline de datos parte de 20.000 textos humanos de novelas web (dominio general y nichos). A partir de ahí se catalogan más de 100 patrones de "AI-slop" (estructura, ritmo, tono, imágenes, transiciones, explicaciones redundantes) y se generan pares (humano, degradado sintéticamente) usando deepseek v4.1 flash 1017. Cada frase del texto degradado se puntúa con el profesor jevnovel3-27B (probabilidad de "suena a IA"), y finalmente gemini 4 argon ensambla cadenas de razonamiento que conectan texto degradado, tipo de slop, puntuación jevnovel y versión humana. Esas cadenas y las reescrituras resultantes forman el dataset de entrenamiento.

## Capacidades
- Reescritura de texto manteniendo el significado original, con foco en eliminar marcas de generación automática (iteraciones retóricas, explicaciones superfluas, patrones de "八股", exageraciones emocionales).
- Cadena de pensamiento entrenada (no inducida por prompt) que separa análisis por frase y decisión de reescritura de la salida final.
- Modo de "acortamiento" como parte de la definición de tarea: salidas entre 0,4× y 1,0× de la longitud de entrada.
- Consumo de puntuaciones externas (jevnovel) interpoladas en el texto como marcas tipo `【0.04】`, usadas para calibrar la agresividad de la reescritura; función de "狙击 puntual" sobre frases extremadamente afectadas.
- Longitud de contexto de 32.768 tokens, suficiente para pegar capítulos o secciones completas sin trocear (el README sugiere trocear de forma opcional para textos muy largos).
- Decodificación especulativa mediante cabeza MTP integrada (útil en GPUs de gama baja).
- Integraciones listas con el backend github.com/bei-leng/rewrite para uso vía web, adaptador para SillyTavern y API HTTP.
- Soporte de tool calling / agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso
- Limpieza de manuscritos antes de publicación: introducir capítulos completos (hasta 32k tokens) con marcas jevnovel y obtener la versión reescrita con análisis adjunto; el autor revisa y aplica micro-ajustes sobre el texto reducido.
- Integración en el backend rewrite: usar el endpoint local para "reescritura en vivo" de capítulos desde un editor web o herramienta interna, dejando al modelo el paso previo de análisis y la propuesta de reescritura.
- Automatización de un pipeline editorial: encadenar paso 1 (jev-novel-3-0.8b-fp8 generando puntuaciones por frase) y paso 2 (rewrite3-exp reescribiendo con esas marcas) para procesar lotes de capítulos y devolver al editor solo los que requieren revisión humana.
- Control de calidad para webs de novelas: detectar capítulos con alta probabilidad de ser AIGC (puntuaciones jevnovel altas) y ofrecer una versión reescrita al autor antes de publicar, sin bloquear únicamente por detección.
- Ajuste de estilo en producción: usar la reescritura como pre-paso antes de entregar un capítulo a la fase de corrección lingüística y maquetación, reduciendo el tiempo que un editor dedica a eliminar patrones mecánicos.
- Integración en SillyTavern: el backend rewrite ya soporta el adaptador, por lo que el modelo puede usarse en el flujo de juego/narración para retocar diálogos y descripciones sin salir del entorno, con la instrucción del sistema específica de este checkpoint.
- Evaluación comparativa de corpus: generar pares (original, reescrito) para medir de forma objetiva cambios en longitud, puntuaciones jevnovel post-reescritura y naturalidad percibida en estudios de preferencia.
- Prototipado en GPU de consumo: al estar en NVFP4, el modelo cabe en GPUs de gama media y permite experimentar con el pipeline de reescritura (incluida decodificación especulativa) sin depender de nodos con A100/H100.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Se dispone únicamente de dos métricas del entrenamiento de la cabeza MTP (no son benchmarks de calidad del modelo, sino de aceptación de la decodificación especulativa):

| Metrica | Valor |
|---|---|
| Teacher-forced top-1 (MTP) | 72,8 % |
| accept_proxy (MTP) | 83,7 % |

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente, pero el archivo de pesos pesa 4,2 GB. Con NVFP4 W4A4 (4 bits) el peso utilizable ronda los ~2–2,5 GB más overhead de KV cache y activaciones; con 32k de contexto el consumo real será mayor. Se recomienda reservar al menos ~6 GB de VRAM y comprobar en tiempo de ejecución por la caché KV.
- GPU recomendadas: cualquier NVIDIA con soporte de NVFP4/Blackwell para aprovechar la cuantización de forma nativa; el README sólo exige vLLM ≥ 0,28 y no fija arquitectura mínima. GPUs para probar: RTX 4090, RTX 5090, L40S, A100, H100. En GPUs Ampere/Ada puede requerirse descomprimir o usar un backend compatible con simulación de FP4.
- ¿Cabe en GPU de consumo? Sí, con el formato NVFP4 y siempre que el runtime soporte NVFP4 (típicamente Blackwell/RTX 50). En RTX 40 serie probablemente no sea nativo; ahí conviene comprobar si el runtime descomprime a FP8/FP16 (en cuyo caso el tamaño sube y sigue cabiendo en 16–24 GB sin problema).
- Opciones de despliegue:
  - vLLM ≥ 0,28 con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}' --max-model-len 32768 --gpu-memory-utilization 0.85`.
  - Backend oficial github.com/bei-leng/rewrite (web, SillyTavern, API).
  - Otros backends (llama.cpp, Ollama, TGI) no están soportados en la información disponible para este checkpoint NVFP4; para esos casos el autor mantiene releases GGUF de otras series (ver rewrite2-4b-gguf) pero no de exp.
- Latencia y throughput: no disponibles. El uso de MTP (num_speculative_tokens=2) está orientado a mejorar el throughput en GPUs de gama baja, según el README.

## Comparativa con modelos similares

| Modelo | Base / parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | Qwen3.5-4B, ~4B | 32.768 | NVFP4 W4A4 | Hereda Qwen3.5 (no explícita en el repo) | Hugging Face `beileng/rewrite3-4b-exp-nvfp4` |
| rewrite2-4b-gguf | No disponible; ~4B | No disponible | GGUF | No disponible | Hugging Face `beileng/rewrite2-4b-gguf` |
| jev-novel-3-0.8b-fp8 | 0,8B | No disponible | FP8 | No disponible | Hugging Face `beileng/jev-novel-3-0.8b-fp8` |

La comparación cuantitativa de rendimiento entre ellos no está disponible en la información proporcionada. La diferencia fundamental entre rewrite2 y rewrite3-exp es que rewrite3 incorpora CoT propio y mejor generalización de longitud (no requiere trocear la entrada), y su tarea es explícitamente de acortamiento. jev-novel-0.8b-fp8 no es alternativo, sino complementario: genera las puntuaciones por frase que rewrite3 espera en la entrada.

## Limitaciones y advertencias
- Es un checkpoint experimental de archivo; el propio autor indica que la versión formal de rewrite3 llega con mejoras notables y recomienda usarla en proyectos nuevos.
- Presupuesto de longitud fijado por diseño: la salida será entre 0,4× y 1,0× de la entrada. No es apto para casos donde deba conservarse o ampliarse la longitud.
- El modelo asume específicamente texto narrativo en chino (novelas web); no hay declaración oficial de idiomas soportados. Su uso fuera de ese dominio puede degradar la calidad.
- No hay licencia explícita en el repositorio: solo una referencia a la licencia del backbone Qwen3.5. Antes de uso comercial hay que verificar los términos de Qwen3.5 aplicables (uso permitido, atribución, restricciones).
- No se han publicado benchmarks estandarizados (MMLU, HumanEval, etc.) por lo que la calidad objetiva no está documentada; la evaluación disponible se limita a métricas del MTP y a un fichero `samples_autotavern.jsonl` con 3 ejemplos.
- Riesgo de alucinación en el sentido de introducir cambios semánticos o de contenido cuando el modelo interpreta que una frase es "demasiado AI": el README enfatiza preservación de significado, pero no hay evaluación independiente publicada.
- Depende de la combinación de longitud de contexto y del uso de marcadores jevnovel: sin puntuaciones (todo `【NA】`) la agresividad de la reescritura baja mucho, por lo que el resultado sin paso 1 puede ser insuficiente.
- Se espera CoT larga (a menudo 3.000–4.000 tokens); con `max_tokens` pequeño el modelo devuelve solo el análisis y no la reescritura. Asegurar `max_tokens=6144` o más.
- La separación entre análisis y texto se hace por la etiqueta think; los clientes deben parsear según esa convención (en llama.cpp server: `reasoning_content` vs `content`).
- La cuantización NVFP4 es de 4 bits: puede introducir degradaciones de calidad menores respecto a bf16; no hay evaluación publicada del impacto.
- Sesgos de dominio: el modelo está ajustado sobre novelas web en chino y, por tanto, arrastra los sesgos de ese corpus (temas, tropos, estilos). No es un modelo generalista.
- Compatibilidad de runtime limitada: requiere vLLM ≥ 0,28 para usar MTP en el formato entregado; en otras herramientas no hay garantía.
- Repo con muy pocas descargas (55) y 0 likes en el momento de la consulta: soporte comunitario limitado.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/beileng/rewrite3-4b-exp-nvfp4
- Repositorio del backend rewrite: https://github.com/bei-leng/rewrite
- Modelo complementario jev-novel-3-0.8b-fp8: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Serie anterior rewrite2 (GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
