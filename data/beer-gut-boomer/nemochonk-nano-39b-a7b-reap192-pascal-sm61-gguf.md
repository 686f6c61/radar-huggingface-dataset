# Beer-Gut-Boomer/NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF

## Resumen

NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF es una cuantización GGUF de tercera generación del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario independiente Beer-Gut-Boomer bajo el paraguas de su proyecto "Pascal Factory". No es un modelo nuevo: es un derivado del base de Mistral al que se le han podado 192 de los 512 expertos por capa (37,5 %) mediante el método REAP y se ha recuantizado específicamente para GPUs NVIDIA Pascal (`sm_61`), empleando instrucciones `dp4a` y formatos `Q4_K_M` acompañados de un proyector visual `Q8_0`.

El interés de esta ficha reside en el nicho al que apunta: hacer correr en hardware Pascal antiguo (P40, P6000, 1080 Ti) un MoE de ~40 000 millones de parámetros con aproximadamente 7000-8000 millones activos, algo que los cuantizados habituales con `IQ*` o `Q3_K`/`Q5_K` no permiten en esas arquitecturas. El paquete ocupa 26,2 GB e incluye un sidecar `mmproj` de 1,70 GiB para la torre de visión.

Es un lanzamiento preliminar: el autor indica explícitamente que no se han ejecutado todavía las evaluaciones N=200 (GSM8K, ARC-C, MMLU-Pro, HumanEval) sobre estos pesos, por lo que cualquier decisión de producción debe contemplar que aún no hay verificación empírica de calidad publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con 512 expertos por capa antes del pruning y 192 supervisores tras REAP; incluye MTP y torre de visión (pipeline `image-text-to-text`) |
| Parametros totales | 40 079 510 607 (según metadatos del Hub); el modelo base completo declara 95,2B (100,2B con MTP y visión) |
| Parametros activos | 7B por token (denominación A7B del nombre) |
| Longitud de contexto | 32 768 tokens de presupuesto de razonamiento (*think*) y 65 536 tokens de contexto, según la model card |
| Tipos de cuantizacion | GGUF v3: `Q4_K_M` para el tronco (`PF-24G-Q4_K_M`), `Q8_0` para el proyector multimodal; sin `IQ*`, `Q3_K`, `Q5_K`, `BF16`, `F16` ni `F64` en disco |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub); herramienta de cuantización bajo `GNU AGPL-3.0-or-later` |
| Formato de pesos | GGUF v3 (`gguf` library), con archivo principal y sidecar `mmproj` |

## Arquitectura y entrenamiento

La base es un transformer con mezcla de expertos de Mistral: el modelo original `NemoChonk-Nano-95B-A7B-Preview` distribuye 512 expertos por capa y activa 7B parámetros por token. Esta variante aplica REAP (*Retain and Evict by Attention Path* o método de saliencia de expertos) para retener 192 de 512 expertos, es decir, elimina el 62,5 % de los expertos manteniendo buena parte de su energía en la matrix de información. El autor ha publicado material de referencia sobre la retención energética del *imatrix* en el modelo hermano REAP256 (87,28 % de media, 75,96 % de mínimo), pero para este REAP192 no se indica cifra explícita de retención en la información disponible.

La cadena de optimización corresponde al "Tier-4" del pipeline Pascal Factory: ajuste del profesor en FP64 con `imatrix` + DoRA, pruning REAP en FP64, entrenamiento posterior de recuperación con `KL-DoRA` (merge FP64, con un descenso de KL del 38,27 % reportado) y recuantización final a Pascal `sm_61` en una pasada. El resultado debe ejecutarse en GPUs Pascal con instrucciones `dp4a`, y exige driver NVIDIA 580 LTS o el `nvdriver` P2P del proyecto, con CUDA 12.6–12.9 (anterior a 13.0). El modelo base, según la propia tarjeta, se mantiene sin modificar en salp socio: no hay abliteración ni destilación adicional.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento mediante etiquetas think, con presupuesto de 32 768 tokens.
- Capacidad multimodal de imagen-a-texto con el sidecar `mmproj` en `Q8_0` (pipeline `image-text-to-text`).
- Conversación multi-turno (`conversational` en los tags del Hub).
- Soporte de contexto largo: hasta 65 536 tokens.
- Perfil de inferencia orientado a endpoint compatible (tag `endpoints_compatible`).
- Capacidad de cómputo de expertos reducida por el pruning REAP por capa, lo cual mantiene la ocupación VRAM de la parte densa activada como MoE de 7B por token.

## Casos de uso

- Ejecución de un MoE de gran tamaño en hardware Pascal de segunda mano: con el archivo principal de 22,50 GiB en `Q4_K_M`, el modelo cabe íntegro en una GPU de 24 GB (P6000, 1080 Ti, P40, RTX 3060 de 24 GB) o en una configración de dos tarjetas de 24 GB, permitiendo un MoE de 40B en máquinas de presupuesto limitado.
- Asistentes conversacionales offline: el soporte de 65 536 tokens de contexto permite mantener historiales largos en despliegues locales sin API de terceros, integrando el modelo en aplicaciones de escritorio con llama.cpp.
- Análisis de imágenes en entornos locales: la torre de visión empaquetada en `mmproj-Q8_0` permite describir capturas, revisar documentos escaneados o extraer información de gráficos sin enviar datos fuera de la red.
- Razonamiento de agentes en autohospedaje: el modelo base es de tipo instruct y las capacidades de razonamiento de Mistral se conservan, aunque no se documenta explícitamente tool calling en la información disponible.
- Evaluación y benchmarking de cuantización para ingenierías que investigan el efecto de REAP y de `imatrix` FP64 sobre calidad; el repositorio forma parte de una escalera de cuatro niveles (512/384/256/192 expertos) que permite comparaciones controladas.
- Prototipado de aplicaciones *edge* de visión-lenguaje en torres con una sola GPU: la pareja fichero principal + `mmproj` se carga con llama.cpp o `llama-server` en nodos sin tensor parallelism.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explícita que el conjunto de evaluación Z420 N=200 (GSM8K, ARC-C, MMLU-Pro, HumanEval) todavía no se ha ejecutado sobre estos archivos y que las cifras se añadirán cuando terminen.

Se conoce únicamente un dato auxiliar de recuperación: el post-entrenamiento `KL-DoRA` tras REAP reporta una mejora de KL del −38,27 % frente al estado inmediatamente posterior al pruning.

## Requisitos de hardware

- VRAM para el directorio completo: 22,50 GiB de pesos `Q4_K_M` (24,2 GB) más 1,70 GiB del proyector `mmproj-Q8_0` (1,8 GB); con caché KV y buffers de contexto se recomienda un margen de al menos 25 GB totales.
- GPUs recomendadas: NVIDIA Pascal `sm_61` (GTX 1080 Ti, P40, P6000). La tarjeta del proyecto lista "1080 Ti + P40 (35 GB) en VRAM" y "doble P6000/P40 (48 GB)" como destinos de referencia; para este REAP192 la propia tabla de la escalera lo encuadra entre una tarjeta de 24 GB y configuraciones de 48 GB.
- ¿Cabe en GPU de consumo? Sí en modelos de 24 GB con cuantización `Q4_K_M` sin hueco de contexto; con contexto de 65K completo conviene disponer de 32–48 GB o descargar capas a RAM del sistema.
- Opciones de despliegue: llama.cpp y `llama-server` (GGUF v3), Ollama si del extremo acepta GGUF personalizado, y cualquier framework que consuma GGUF en Pascal; el autor hace referencia a su propio runner `PF-Strata` para multi-GPU con P2P (`BAR1_P2P`, `sFNX`).
- Requisitos de software: driver NVIDIA 580 LTS (o `nvdriver` P2P del proyecto) y CUDA 12.6–12.9; incompatible con CUDA 13.0 o superior.
- Latencia y throughput: no disponible; el pipeline no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61 (esta ficha) | 40B (7B activos) | 32K think / 65K ctx | Mistral 5 Ecosystem Open-Weight + AGPL-3.0-or-later para la herramienta | GGUF v3, 22,5 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base oficial) | 95,2B (7B activos) | No disponible en la información proporcionada | Mistral 5 Ecosystem Open-Weight | Modelo oficial completo en safetensors no documentado aquí |
| NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61 (hermano) | ~72,7B (7B activos) | 32K think / 65K ctx | Mistral 5 Ecosystem-Open-Weight | GGUF v3, 42,22 GiB |
| NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61 (hermano) | ~50,1B (7B activos) | 32K think / 65K ctx | Mistral 5 Ecosystem-Open-Weight | GGUF v3, 29,57 GiB |

El valor diferencial de la versión REAP192 frente a las versiones 384 y 256 es el tamaño: 22,5 GiB frente a 42,22 y 29,57 GiB respectivamente, a costa de retener un tercio de los expertos por capa (192/512) frente a los tres cuartos (384/512) de la versión de 73B.

## Limitaciones y advertencias

- Es un lanzamiento preliminar sin evaluación N=200; el autor advierte explícitamente de que no hay evaluación publicada y que las puntuaciones llegarán más tarde.
- El pruning REAP de 192/512 expertos conserva entre un 50 y un 70 % del tronco del modelo; la pérdida de calidad frente a la versión 384 o al modelo base no está cuantificada en la información disponible.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de atribución y la model card exige el aviso: "2026 - Mistral. Construido con Mistral 5 Nano bajo la licencia de pesos abiertos del ecosistema Mistral 5". Revisar `LICENSE.md` y `USAGE_POLICY.md` antes de uso comercial.
- La herramienta de cuantización está bajo GNU AGPL-3.0-or-later, licencia con obligaciones de copyleft distintos de la modelo.
- No se especifican idiomas soportados en los metadatos del Hub.
- No consta soporte documentado de tool calling, agentes multi-paso ni capacidades de audio en la información proporcionada.
- Restricciones de software: driver 580 LTS y CUDA 12.6–12.9; el modelo no funcionará en stacks CUDA 13.0 o superiores.
- Riesgo de alucinación no medido por no existir pruebas de evaluación; es especialmente relevante al haberse podado el 37 % de los expertos por capa.
- El proyecto tiene licencia de uso y atribución condicional ("AMBER"); verificar si el uso previsto cumple el `USAGE_POLICY.md` de Mistral.
- Sesgos: no disponible; el modelo base no indica datos de sesgo publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guía y buscador de GPUs `sm_61` del autor: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección "Giant MoE REAP & PolyStrata": https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Colección "Complete sm_61 Suite": https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Hermano REAP384 (73B): https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF
- Base sin pruning (95B): https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF
