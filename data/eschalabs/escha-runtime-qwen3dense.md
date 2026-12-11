# EschaLabs/escha-runtime-qwen3dense

## Resumen

Escha Runtime `qwen3dense` es el entorno de ejecución (serving runtime) publicado por Escha Labs Inc. para sus modelos cuantizados a 2 y 3 bits con el formato propietario `escha`, aplicados sobre la arquitectura densa `qwen3_5` (familia Qwen3.8-27B y variantes). No se trata de un modelo de lenguaje en sí, sino de un paquete de inferencia: un fork de SGLang empaquetado dentro de un wheel de Python que incluye los kernels CUDA de Escha y expone una API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).

El repositorio sigue una convención de un repositorio por arquitectura y un directorio por motor; en este caso solo existe el motor `sglang/`. Su propósito es permitir desplegar modelos de la familia Qwen3.8 cuantizados a muy baja precisión (2 bits de media con tasas mixtas) sin necesidad de instalar SGLang por separado, ya que el wheel incorpora su propia copia del fork junto con toda la cadena de dependencias.

Es relevante porque aborda uno de los cuellos de botella prácticos de la inferencia local y en servidor: reducir un modelo denso de ~27B parámetros a un peso manejable en GPUs de 24 GB de VRAM, manteniendo decodificación especulativa, batching continuo, caché KV paginada y soporte de tool calling y modo de razonamiento. El modelo asociado, `EschaLabs/Qwen3.8-27B-Escha-W2`, es el primer artefacto compatible listado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia para modelos densos `qwen3_5` (fork de SGLang con kernels CUDA Escha) |
| Parametros totales | No disponible (depende del modelo servido; el modelo de referencia es Qwen3.8-27B) |
| Parametros activos | No aplica (arquitectura densa; el wheel también registra el método `eschamoe` para `qwen3_5_moe`, pero sin tuning específico) |
| Longitud de contexto | 65.536 tokens en la configuración por defecto del `serve.sh` |
| Tipos de cuantizacion | 2 bits y 3 bits con formato `escha` de tasa mixta (mixed-rate); el modelo listado es 2-bit (`W2`) |
| Idiomas soportados | No disponible (heredados del modelo Qwen3.8 subyacente) |
| Licencia | Apache 2.0 |
| Formato de pesos | Wheel de Python `cp312` con kernels CUDA propietarios; pesos del modelo en el repositorio separado `Qwen3.8-27B-Escha-W2` (formato exacto no disponible) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo entrenado, sino un runtime de inferencia. El motor es un fork de SGLang incluido dentro del wheel `escha-*.whl`, que ejecuta kernels CUDA propios de Escha para descuantizar y multiplicar matrices a 2 y 3 bits. La ruta de lanzamiento de kernels se autoselecciona según la GPU (compute capability 8.0–12.0, de Ampere a Blackwell) sin intervención del usuario. El wheel registra tanto el método denso `escha` como el método `eschamoe` para modelos de mezcla de expertos, aunque los valores por defecto de `sglang/serve.sh` y la documentación están calibrados para la arquitectura densa.

En cuanto a entrenamiento, no se proporciona información sobre datos, número de tokens, composición del dataset ni etapas de RLHF o DPO, ya que el artefacto es de despliegue y no de entrenamiento. Las innovaciones técnicas documentadas son de infraestructura: batching continuo, caché KV paginada, caché de prefijos radix opcional, captura de grafos CUDA con compilación JIT de Triton de un shim en tiempo de captura, y desde la versión 1.2.2 un `escha._C` compilado contra la ABI estable de PyTorch, lo que elimina el pin duro a `torch==2.9.*` de versiones anteriores. También incluye un parser de tool calls, esquemas JSON y modo de razonamiento.

## Capacidades

- Servicio de generación de texto mediante API compatible con OpenAI: `/v1/chat/completions`, `/v1/completions` y `/v1/models`.
- Modo de razonamiento con separación de campos: la cadena de pensamiento se devuelve en `reasoning_content` y la respuesta final en `content`.
- Control de esfuerzo de razonamiento por petición mediante `chat_template_kwargs`: `reasoning_effort` acepta `xhigh` (por defecto), `medium` y `low`; valores no válidos provocan un HTTP 400.
- Presupuesto de pensamiento (`thinking_budget`) que fuerza el cierre de las etiquetas think tras N tokens de razonamiento, garantizando que siempre se emita una respuesta.
- Tool calling y salida estructurada con esquemas JSON.
- Batching continuo, caché KV paginada y caché de prefijos radix opcional para cargas concurrentes.
- Soporte de agentes y razonamiento multi-paso mediante el bucle de tool calls del servidor.
- Carga de modelos densos `qwen3_5` cuantizados en formato `escha` a 2 y 3 bits.
- Compatibilidad declarada con GPUs NVIDIA de compute capability 8.0 a 12.0 en Linux x86-64 con glibc ≥ 2.28.

## Casos de uso

- Despliegue de un modelo de ~27B en una GPU de 24 GB: con los valores por defecto (contexto de 65.536 tokens y un peso de aproximadamente 10,15 GB), el runtime permite servir el modelo cuantizado a 2 bits en tarjetas consumer de gama alta, algo inviable con los pesos en BF16.
- Asistentes de razonamiento con control de coste: usando `reasoning_effort: "low"` o un `thinking_budget` acotado, se evita el fallo típico de `finish_reason: "length"` con `content: null` en pipelines de evaluación y agentes, donde una respuesta truncada se puntúa como incorrecta.
- Agentes con herramientas en producción: el soporte de tool calling, esquemas JSON y API compatible con OpenAI permite integrar el servidor en orquestadores existentes sin adaptadores adicionales, manteniendo conversaciones multi-turno dentro de la ventana de 65.536 tokens.
- Evaluación comparativa de cuantización: el repositorio separa el runtime del modelo, de modo que un equipo puede medir la degradación de un modelo denso a 2 bits frente a su versión de referencia usando el mismo servidor y la misma plantilla de chat.
- Servicio multiinquilino con concurrencia moderada: el batching continuo y la caché de prefijos radix permiten atender aproximadamente 8–9 flujos concurrentes con prompts cortos en 24 GB de VRAM, adecuado para equipos pequeños o entornos internos.
- Investigación sobre decodificación en baja precisión: los kernels `escha` y el registro de `torch.ops.escha.eschamoe_decode_gemv` permiten inspeccionar y perfilar la ruta de cómputo cuantizada desde Python, útil para estudiar el equilibrio entre precisión y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos operativos: 24 GB de VRAM para los valores por defecto, un peso de aproximadamente 10,15 GB y entre 8 y 9 flujos concurrentes con prompts cortos.

## Requisitos de hardware

- VRAM estimada: 24 GB para la configuración por defecto (contexto de 65.536 tokens, ~8–9 flujos concurrentes con prompts cortos), con un peso de modelo de aproximadamente 10,15 GB; el resto se destina a caché KV y estados de ejecución.
- GPU compatibles: NVIDIA con compute capability 8.0–12.0, es decir, desde Ampere (A100, RTX 30xx) hasta Blackwell; la ruta de lanzamiento de kernels se selecciona automáticamente por GPU.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB como la RTX 4090, siempre que se respete la receta de lanzamiento por VRAM documentada en `sglang/INSTALL.md`.
- Sistema: Linux x86-64 con glibc ≥ 2.28; Python 3.12 (wheel `cp312` únicamente) y PyTorch con CUDA 12, versión 2.9 o superior.
- Compilador: se requiere un compilador C de host funcional y cabeceras de desarrollo de Python, porque Triton compila JIT un shim en la captura de grafos CUDA; imágenes de contenedor recortadas con `libisl` eliminado fallan con `CalledProcessError` de `gcc` dentro de `cuda_graph_runner.py`.
- En torch 2.10 o superior debe instalarse `sglang-kernel` desde el índice CUDA 12 de SGLang antes del wheel, ya que la build de PyPI es solo CUDA 13/sm100.
- Opciones de despliegue: exclusivamente el servidor SGLang empaquetado en el wheel (no debe instalarse otro SGLang en el entorno); no se documentan rutas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Runtime | Modelos objetivo | Cuantizacion | Contexto por defecto | Licencia | Notas |
|---|---|---|---|---|---|
| Escha Runtime `qwen3dense` | Densa `qwen3_5` (Qwen3.8-27B y familia) | 2 y 3 bits `escha` de tasa mixta | 65.536 tokens | Apache 2.0 | Fork de SGLang empaquetado; requiere GPU NVIDIA CC 8.0–12.0 |
| Escha Runtime `qwen3moe` | `qwen3_5_moe` | `escha` | No disponible | Apache 2.0 | Mismo fabricante; valores por defecto medidos sobre MoE |
| SGLang upstream | Amplia variedad de arquitecturas | FP16/BF16, FP8, AWQ, GPTQ | Configurable | Apache 2.0 | No incluye kernels `escha` ni el formato de 2 bits |
| llama.cpp | GGUF de múltiples arquitecturas | 2–8 bits (Q2_K, Q4_K_M, etc.) | Configurable | MIT | No soporta el formato `escha`; alternativa para CPU y GPU consumer |

## Limitaciones y advertencias

- No es un modelo: no genera contenido por sí mismo y carece de pesos, datos de entrenamiento o evaluación de capacidades propias; cualquier afirmación sobre calidad debe referirse al modelo servido.
- Solo carga modelos de la arquitectura `qwen3_5`; una arquitectura distinta no cargará y requiere el repositorio `escha-runtime-<arch>` correspondiente.
- El wheel también registra `eschamoe`, pero el tuning, los valores por defecto y la documentación están escritos para la arquitectura densa; para mezcla de expertos debe usarse `escha-runtime-qwen3moe`.
- El campo `enable_thinking` a nivel superior de la petición se ignora silenciosamente; debe enviarse dentro de `chat_template_kwargs`, lo que puede provocar configuraciones que parecen aplicadas y no lo están.
- `reasoning_effort` no acota el razonamiento: solo inyecta una frase de sistema, y `medium` no inyecta nada. Sin `thinking_budget`, el fallo habitual es `finish_reason: "length"` con `content: null`.
- La cuantización a 2 bits implica pérdida de precisión frente a los pesos originales; no se publican métricas de degradación en la información disponible.
- Restricciones de plataforma: solo Linux x86-64, solo Python 3.12, solo GPU NVIDIA de CC 8.0–12.0; no hay soporte documentado para CPU, macOS ni ROCm.
- La licencia Apache 2.0 cubre el runtime, pero el uso comercial del modelo servido depende de la licencia de dicho modelo, que no se detalla aquí.
- El repositorio tiene 0 descargas y 14 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- Riesgo de alucinación, sesgos y cobertura idiomática: no disponibles para este artefacto; deben evaluarse sobre el modelo Qwen3.8 subyacente.

## Enlaces

- Repositorio del runtime: https://huggingface.co/EschaLabs/escha-runtime-qwen3dense
- Modelo compatible (2 bits): https://huggingface.co/EschaLabs/Qwen3.8-27B-Escha-W2
- Runtime para mezcla de expertos: https://huggingface.co/EschaLabs/escha-runtime-qwen3moe
- Sitio del fabricante: https://eschalabs.com/
- SGLang upstream: https://github.com/sgl-project/sglang
- Guía de instalación: `sglang/INSTALL.md` dentro del repositorio
- Script de presupuesto de pensamiento: `sglang/thinking_budget.py` dentro del repositorio
- Script de servicio: `sglang/serve.sh` dentro del repositorio
