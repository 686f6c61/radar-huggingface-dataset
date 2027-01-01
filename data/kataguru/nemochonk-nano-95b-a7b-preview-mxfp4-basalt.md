# kataguru/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt es una cuantización oficial en formato MXFP4 (contenedor `.basalt`) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario kataguru. Se trata de un modelo de mezcla de expertos (MoE) de tipo "latent MoE" con 512 expertos, 95B parámetros totales y 7B parámetros activos, sin poda (0% pruning), que incluye un codificador de visión nativo y una ventana de contexto de 256K tokens.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño con visión y contexto largo en hardware de gama de escritorio: el contenedor pesa 56 GiB y, según el autor, se ejecuta con decodificación especulativa MTP nativa a 170–211 tok/s en 48 GB de VRAM (configuración de 3 GPU Blackwell: 1× RTX 5070 Ti + 2× RTX 5060 Ti). Es relevante ahora porque incorpora en un único archivo el encoder de visión, la cabeza especulativa MTP y pesos cuantizados en MXFP4, junto con un runtime Linux (Basalt Cockpit v2) con controles experimentales de razonamiento y estilo.

La licencia es la `mistral-5-ecosystem-open-weight-license` ("other" en Hugging Face), y el modelo soporta inglés, finés, alemán, francés, italiano y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (latent MoE), 512 expertos, con encoder de visión nativo y cabeza MTP para decodificación especulativa |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | MXFP4 (contenedor `.basalt`); KV cache en FP8; el autor enlaza una versión GGUF separada (`kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF`) |
| Idiomas soportados | Inglés, finés, alemán, francés, italiano, multilingüe |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | `.basalt` (fichero único de 56 GiB); runtime MIT-licensed `kataguru-basalt-cockpit-v2-linux-x64.tar.gz` |

## Arquitectura y entrenamiento

El modelo es una cuantización MXFP4 del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, que emplea una arquitectura MoE de 512 expertos con 7B parámetros activos por token y 0% de poda (todos los expertos se conservan). Incluye un encoder de visión nativo que habilita el pipeline `image-text-to-text` y una cabeza MTP (Multi-Token Prediction) que permite decodificación especulativa con tasas de aceptación citadas del 58–78% en inglés y código.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card sí documenta innovaciones de inferencia: decodificación especulativa MTP nativa, caché KV en FP8, ejecución multi-GPU en modo peer (`gpu-mode = peer`) y controles de "router gain" (`G_rtr`) que compensa la norm del router para evitar el encogimiento de la norm de las ramas enrutadas al aumentar la temperatura del router (`T_rtr`).

## Capacidades

- Generación de texto, razonamiento y matemáticas de nivel de razonamiento avanzado (según el autor, 84,34% en GPQA-Diamond 198).
- Capacidad de visión: el pipeline declarado es `image-text-to-text`, con encoder de visión nativo.
- Generación de código y tareas de razonamiento STEM (el preset `★ Max` está orientado a coding/STEM).
- Decodificación especulativa nativa mediante MTP, con tasas de aceptación del 58–78% en inglés/código.
- Ventana de contexto larga de 256K tokens.
- Multilingüismo declarado: inglés, finés, alemán, francés, italiano y etiqueta multilingüe.
- Escritura creativa y prosa literaria (preset experimental `Prose 75%`, con evaluación MATTR-50 en finés e inglés).
- Controles experimentales de ajuste de generación: `★ Max`, `Prose`, modo manual con sliders `T_rtr`, `G_rtr`, `J_rtr`, `T_think`, `T_answer` y bloqueo persistente.
- No se menciona en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente diario de alto rendimiento: el modelo ofrece 170–211 tok/s en una configuración de 48 GB de VRAM, por lo que es adecuado para uso interactivo continuado con contexto de 256K tokens sin sacrificar velocidad.
- Codificación y tareas STEM: el preset `★ Max` está diseñado para coding y razonamiento; con 84,34% en GPQA-Diamond 198 y decodificación especulativa MTP puede usarse en asistentes de programación locales.
- Atención sobre documentos largos: la ventana de 256K permite procesar informes extensos, contratos o bases de código completas manteniendo el contexto.
- Análisis de imágenes: la entrada image-text-to-text permite describir, resumir o responder preguntas sobre capturas, diagramas o imágenes de interfaz.
- Escritura creativa en finés e inglés: el preset `Prose 75%` con MATTR-50 de 0,908–0,946 en finés y 0% de repetición ofrece salida literaria con voz más rica que la configuración por defecto.
- Evaluación de modelos y A/B testing de generación: el modo manual con sliders y sello de ajustes por respuesta facilita comparar presets de temperatura y razonamiento de forma reproducible.
- Despliegue multiusuario en estación de trabajo: con 3× Blackwell de 16 GB (48 GB totales) se ejecuta en un equipo de escritorio sin servidor dedicado.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en 1× RTX 5070 Ti 16 GB + 2× RTX 5060 Ti 16 GB, 122 GiB DDR5, `kv = fp8`, `gpu-mode = peer`, `T = 0.0` salvo indicación:

| Benchmark / medida | Configuración | Resultado |
|---|---|---|
| Throughput en vivo (↑) | MTP activo, 0% vs 15% Max | 179,4 → 211,3 tok/s |
| GPQA-Diamond 198 (↑) | n=198, eff=low, max_tokens=4096 | 80,81% → 84,34% (167/198, 0 sin parsear) |
| Kotus-Unseen-200 (↑) | n=200, eff=none, seed=42 | 74,5% (149/200, 0 CJK) |
| Constrained Writing (↑) | 20 tareas EN+FI deterministas × 4 semillas | 31,25% (0%) → 38,75% (15% Max) |
| Literary Prose (MATTR-50, ↑) | 0% → Prose 75%, eff=low | FI 0,837 → 0,908–0,946 (0% repetición, 0 CJK) |

No hay comparativas publicadas frente a otros modelos en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 56,0 GiB para el contenedor `.basalt` único; el repositorio ocupa 59,4 GB.
- VRAM activa y KV disponible (FP8) según la tabla del autor:
  - 48 GB VRAM + 32+ GB RAM: ~42 GiB activos, ~14 GiB en RAM, ~6 GiB de KV, contexto práctico 131k–256k.
  - 64 GB VRAM (p. ej. 2× RTX 5090): ~56 GiB activos, ~4 GiB en RAM, ~8 GiB de KV, 256K completo.
  - 96 GB VRAM (1× RTX PRO 6000): ~56 GiB activos, ~4 GiB en RAM, ~40 GiB de KV, 256K completo.
- Configuración validada por el autor: 1× RTX 5070 Ti 16 GB + 2× RTX 5060 Ti 16 GB (48 GB en total) con `gpu-mode = peer` y KV en FP8.
- No cabe en una sola GPU de consumo: requiere al menos 48 GB de VRAM agregados (por ejemplo, tres GPU de 16 GB o dos de 24 GB).
- Opciones de despliegue: runtime Basalt Cockpit v2 (Linux x86_64, MIT) con servidor web en `localhost:8000`; el upstream `jesdga95/basalt` v0.11.0+ carga el `.basalt` sin parches; para `llama.cpp`/LM Studio en Mac existe la versión GGUF enlazada por el autor.
- Throughput estimado: 179,4 tok/s con 0% y 211,3 tok/s con `★ Max 15%` en 48 GB de VRAM; ~170 tok/s en el preset `Prose 75%`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt | 95B | 7B | 256K | Sí | mistral-5-ecosystem-open-weight-license | Hugging Face (`.basalt` + runtime) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | no disponible (el base no detalla) | no disponible | no disponible | Hugging Face, modelo base |
| kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| MoE híbridos de 220B–685B mencionados por el autor | 220B–685B | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor afirma que el modelo es aproximadamente 5× más rápido que MoE híbridos de 220B–685B en el mismo equipo, pero no ofrece cifras de esos modelos. No se dispone de comparativas detalladas con alternativas de igual tamaño.

## Limitaciones y advertencias

- Etiqueta de licencia "other": el uso comercial queda sujeto a los términos de la `mistral-5-ecosystem-open-weight-license`; es obligatorio revisar `LICENSE.md` antes de desplegarlo en producción.
- Los presets `★ Max` y `Prose` son experimentales por declaración del autor; los salidas creativas varían entre ejecuciones, y en finés puede producirse ocasionalmente "bleed" de palabras en inglés salvo que se ajuste `T_ans ≈ 0,78–0,85` en modo manual.
- El resultado de GPQA se obtiene con `effort = low` y en modo greedy (`T = 0.0`); con temperaturas altas los resultados pueden degradarse.
- El modelo es una cuantización MXFP4 del base, por lo que la precisión numérica difiere del modelo original en safetensors.
- No hay datos publicados sobre sesgos sociales, toxicidad, tasas de alucinación ni sobre el entrenamiento (tokens, dataset, RLHF/DPO), lo que limita el análisis de riesgos.
- Los datos de rendimiento y calidad proceden únicamente del autor; no han sido reproducidos por terceros y las descargas y likes del repositorio son 0 en el momento de la ficha.
- El runtime incluido es Linux x86_64; en Windows o macOS la vía recomendada es el paquete GGUF con `llama.cpp`/LM Studio.
- Requiere 48 GB de VRAM agregados mínimo, lo que excluye GPU de consumo únicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión GGUF enlazada por el autor: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF
- Repositorio del runtime Basalt (upstream): https://github.com/jesdga95/basalt
- Repositorio del autor (etiqueta kataguru): https://huggingface.co/kataguru
