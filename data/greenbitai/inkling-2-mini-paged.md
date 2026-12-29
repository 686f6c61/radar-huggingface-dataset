# GreenBitAI/Inkling-2-Mini-paged

## Resumen

Inkling-2-Mini-paged es un empaquetado cuantizado del modelo mixto de expertos (MoE) looped de Thinking Machines, `thinkingmachines/Inkling-2-Mini`, con 26.400 millones de parámetros totales y 3.400 millones activos por token. Lo distribuye GreenBitAI para ejecutarse con `gbx_lm`, un binario firmado (sin instalación vía pip) que sirve una API compatible con OpenAI y está orientado a Apple Silicon y a NVIDIA DGX Spark.

La aportación principal del empaquetado es la paginación de expertos desde disco: en Mac de 32 GB o 16 GB los expertos enrutados se leen del almacenamiento a medida que los tokens los necesitan, mientras que en equipos de 64 GB o más (y en DGX Spark con 128 GB) el modelo se mantiene íntegro en memoria. Los expertos enrutados conservan el formato original NVFP4/MXFP8 de Thinking Machines, y el resto del modelo (atención, embeddings y cabeza de salida) se almacena en 8 bits.

Es relevante porque permite inferir un MoE multimodal de 26,4 B en hardware de consumo con memoria limitada sin re-cuantizar los expertos, y ofrece una medición concreta de la degradación introducida por el trunk en 8 bits frente al checkpoint oficial. El repo ocupa 17,43 GiB en cuatro ficheros separados (trunk, expertos, draft head MTP y torre de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con mecanismo looped (tag `inkling2_loop`); multimodal imagen-texto |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token (MoE) |
| Longitud de contexto | Prompts de hasta 38.800 tokens con el modelo íntegro en memoria (64 GB o más) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 y MXFP8 (formato original, sin re-cuantizar); trunk (atención, embedding, cabeza de salida) en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (trunk 1,63 GiB; MTP draft head 0,59 GiB; torre visual 0,59 GiB) y `experts.bin` (14,60 GiB); contenedor propio de `gbx_lm`, no legible por `mlx-lm` |

## Arquitectura y entrenamiento

Es un modelo Mixture-of-Experts con arquitectura "looped" de Thinking Machines: 26,4 B de parámetros totales con 3,4 B activos por token. El paquete conserva los expertos enrutados tal como los publicó Thinking Machines (NVFP4 y MXFP8) y recomprime a 8 bits el resto de componentes (atención, embeddings y cabeza de salida), que todo token debe leer; según el autor, pasar el trunk de 3,00 GiB a 1,63 GiB es lo que acelera la ejecución.

El paquete incluye además la cabeza de borrador MTP (`mtp.safetensors`, 0,59 GiB), utilizada para decodificación especulativa con el draft head activado, y la torre de visión en su formato original (`visual.safetensors`, 0,59 GiB), que se carga al recibir la primera imagen. Sobre la cuantización del trunk, el autor reporta una medición: alimentando 14 textos (3.421 posiciones de token) tanto al modelo oficial como a este build, la divergencia de predicciones es 1,24 veces la deriva interna del modelo oficial al cambiar el tamaño de troceado del mismo texto; ambos coinciden en el siguiente token el 98 % de las veces. No se dispone de datos públicos sobre tamaño del dataset de entrenamiento, composición, ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional con API compatible con OpenAI.
- Entrada multimodal imagen-texto: la torre de visión procesa imágenes enviadas como `image_url` en base64 (el servidor no descarga imágenes de la web) y la carga bajo demanda.
- Decodificación especulativa mediante la cabeza de borrador MTP incluida (0,59 GiB), desactivable para ahorrar 1,7 GiB en pico.
- Ejecución con paginación de expertos desde disco cuando la memoria es insuficiente, con intercambio transparente a nivel de token.
- Soporte de tool calling y agentes: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Generación por línea de comandos (`gbx_lm generate`) con opción `--images`.

## Casos de uso

- Asistentes locales con imagen en Mac Apple Silicon: ejecutar un MoE multimodal de 26,4 B en un sobremesa de 32 GB paginando expertos dentro de ~16 GiB, sin subir datos a la nube.
- Aplicaciones de escritorio que integran un endpoint OpenAI-compatible en `localhost:11688`: clientes tipo SDK de OpenAI pueden hablar con el modelo cambiando solo la URL base.
- Análisis de capturas y fotos en flujos de oficina: la torre de visión permite describir, resumir o clasificar imágenes enviadas como data URL base64 por usuarios de red local.
- Experimentación con MoE en DGX Spark (128 GB): el modelo cabe entero en memoria, lo que permite pruebas de contexto largo (hasta 38.800 tokens de prompt) con decodificación especulativa.
- Prototipos de agentes sobre contexto extenso en equipos de 64 GB o más: la ventana de 38.800 tokens facilita mantener documentos largos cargados en sesión sin truncado.
- Evaluación comparativa de cuantización: el empaquetado ofrece una referencia medida (coincidencia del 98 % en siguiente token frente al checkpoint oficial) para estudiar el efecto de 8 bits en el trunk frente a esquemas mixtos de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son el pico de memoria (24,5 GiB con draft head, 22,8 GiB sin él en 64 GB o más) y longitud máxima de prompt (38.800 tokens).

## Requisitos de hardware

- Pico de memoria con el modelo íntegro en memoria (64 GB o más): 24,5 GiB con draft head activado; 22,8 GiB sin él; la torre de visión añade 0,6 GiB al llegar una imagen.
- Mac de 32 GB: expertos paginados dentro de aproximadamente 16 GiB de RAM.
- Mac de 16 GB: expertos paginados dentro de aproximadamente 8 GiB de RAM; mínimo declarado de 16 GB.
- DGX Spark (128 GB, GB10): el modelo se mantiene completo en memoria.
- Plataformas soportadas: macOS 15.0 o superior en Apple Silicon (arm64, sin build Intel); Linux solo en NVIDIA DGX Spark con arm64, glibc 2.39 o superior, DGX OS/Ubuntu 24.04 y driver CUDA 13.
- Despliegue: exclusivamente `gbx_lm` v0.8.7 o posterior (binario único; no requiere Python ni CUDA toolkit). No es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI. Variable `GBX_PAGING=off` fuerza expertos en memoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Ejecucion | Datos |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini-paged (GreenBitAI) | 26,4 B | 3,4 B | 38.800 tokens (prompt, 64 GB) | Trunk 8 bits; expertos NVFP4/MXFP8; paginado | Apache-2.0 | gbx_lm en Apple Silicon y DGX Spark | Medido: 98 % coincidencia de siguiente token vs oficial |
| thinkingmachines/Inkling-2-Mini (oficial) | 26,4 B | 3,4 B | No disponible | Trunk 16 bits; expertos NVFP4/MXFP8 | Apache-2.0 | Requiere memoria para el trunk en 16 bits (3,00 GiB) | Checkpoint de referencia |
| Conversión de omlx (mismo modelo) | 26,4 B | 3,4 B | No disponible | Trunk 8 bits + expertos 4 bits en las últimas 4 capas | Apache-2.0 | Flujo omlx | Medido por GreenBitAI: 1,66 veces la deriva interna; ~98 % coincidencia |

## Limitaciones y advertencias

- La cuantización del trunk en 8 bits introduce una deriva medible (1,24 veces la deriva interna del oficial); no es idéntica al checkpoint original.
- Restricción de plataforma severa: solo Apple Silicon (macOS 15+) o NVIDIA DGX Spark; no hay soporte para GPUs de consumo NVIDIA, Intel ni otros equipos Linux.
- El formato no lo lee `mlx-lm`; no se puede reutilizar en vLLM, llama.cpp ni Ollama sin conversión.
- Con paginación de expertos activada, la lectura desde disco introduce latencias variables no documentadas; los valores de pico de memoria asumen carga completa.
- La API HTTP escucha por defecto en todas las interfaces de red (`0.0.0.0`); usar `--host 127.0.0.1` para limitarla.
- El servidor no descarga imágenes remotas: solo acepta base64 inline.
- Idiomas soportados no declarados; no se puede asumir calidad multilingüe.
- Licencia Apache-2.0: uso comercial permitido con atribución y conservación de avisos, pero los pesos originales pertenecen a Thinking Machines.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K, etc.) que permitan evaluar calidad de tareas concretas.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenBitAI/Inkling-2-Mini-paged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Releases de gbx-lm (binarios macOS y Linux arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest
- Repositorio gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Conversión de omlx (mencionada en la card, sin URL): no disponible
