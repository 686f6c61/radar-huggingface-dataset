# 1bit-MONSTER/q35-upstream-loom

## Resumen

q35-upstream-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`, derivado de `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`. Lo publica el usuario 1bit-MONSTER con licencia Apache 2.0 y pipeline `image-text-to-text`, es decir, admite entradas de imagen y texto. El checkpoint subyacente es un modelo Qwen 3.5 de 35B de parámetros totales con arquitectura MoE (la nomenclatura A3B indica aproximadamente 3B de parámetros activos), cuantizado en Q4_K_XL a 22,85 GB.

El valor diferencial del paquete no es el modelo en sí, sino la pila de ejecución: Loom, un runtime de inferencia de ROCm orientado a GPUs AMD (en concreto el Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S), con decodificación especulativa DFlash y un preset ajustado. El autor publica mediciones comparativas frente a llama.cpp ROCm sobre la misma máquina, con mejoras de hasta el 112 % en prefill y del 38-44 % en decode. Es relevante ahora porque documenta una alternativa práctica para servir modelos MoE de 35B en hardware AMD de memoria unificada, con una metodología de evaluación de cuantizaciones basada en KL-divergence y coincidencia de top-1 frente al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nomenclatura A3B; detalles internos no disponibles) |
| Parametros totales | 35B (segun nombre del checkpoint Qwen3.5-35B-A3B) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | No disponible (las mediciones llegan a 32k tokens de contexto) |
| Tipos de cuantizacion | GGUF: BF16 (referencia, 71,07 GB), Q8_0 (37,80 GB), UD-Q4_K_XL (22,85 GB, incluida), Q3_K_M (17,15 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos según la nomenclatura del checkpoint. La model card no documenta la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación destacable del paquete es la integración con Loom y la decodificación especulativa DFlash (profundidad 3 en las mediciones de un solo stream), que acelera la generación en el hardware objetivo. El autor documenta además una metodología rigurosa de selección de cuantización: mide la divergencia KL y la coincidencia de top-1 frente al BF16 de referencia sobre 16 ventanas de 512 tokens de wikitext-2-raw con `llama-perplexity --kl-divergence`, y elige la cuantización más pequeña que supera el 95 % de coincidencia de top-1 con al menos un error estándar de margen. El resultado es UD-Q4_K_XL, con KLD media de 0,0103 y 96,28 ± 0,30 % de coincidencia de top-1; la referencia BF16 tiene una perplejidad de 7,0099 ± 0,27014. El paquete incluye el checkpoint GGUF sin modificar y un preset de memoria con `--pool_backing=fixed` y espera activa de completions en GPU.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento opcional (`enable_thinking`, desactivado por defecto en el ejemplo de la tarjeta).
- Entrada de imagen y texto (pipeline `image-text-to-text`), es decir, capacidades de visión.
- Decodificación especulativa con DFlash para reducir la latencia de generación.
- Servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Atención a contextos de al menos 32k tokens, según las mediciones de decode y prefill publicadas.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y uso de agentes: no documentado en la información disponible.

## Casos de uso

- Servicio local de inferencia en hardware AMD Strix Halo: el paquete está pensado para ejecutarse en un Ryzen AI Max+ 395 con Radeon 8060S mediante `loom-serve`, con un preset de memoria fijo y espera activa de completions, lo que permite servir el modelo en un equipo de escritorio con memoria unificada.
- Aplicaciones de visión y texto: al aceptar entradas de imagen y texto, puede emplearse en tareas de descripción de imágenes, extracción de información de documentos escaneados o preguntas sobre capturas, siempre que el checkpoint base Qwen3.5-35B-A3B incluya el adaptador de visión correspondiente.
- Procesamiento de documentos largos: las mediciones de prefill llegan a 32k tokens con 2089 tok/s en Loom, lo que lo hace adecuado para resumir o analizar documentos extensos en entornos de un solo equipo.
- Despliegue de bajo coste con cuantización agresiva: la cuantización UD-Q4_K_XL de 22,85 GB conserva el 96,28 % de coincidencia de top-1 frente al BF16, lo que permite reducir la huella de memoria a menos de un tercio de la referencia con una degradación medida y controlada.
- Evaluación comparativa de motores de inferencia: el paquete incluye datos reproducibles de Loom frente a llama.cpp ROCm sobre la misma máquina, útil para equipos que evalúan qué runtime desplegar en GPUs AMD.
- Integración en pipelines con API OpenAI-compatible: el servidor expone `/v1/chat/completions`, por lo que puede conectarse a clientes existentes sin adaptar el código de integración.
- Streaming multi-cliente: las mediciones de 4 streams en paralelo (164,8 tok/s agregados en Loom frente a 136,8 en llama.cpp) permiten atender varias peticiones concurrentes en un mismo equipo.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad tipo MMLU o HumanEval. Los datos disponibles son de fidelidad de cuantización y de rendimiento del motor.

Fidelidad de cuantización frente al BF16 de referencia (KLD media y coincidencia de top-1):

| Archivo | Tamano | KLD media vs BF16 | Top-1 coincidente |
|---|---|---|---|
| BF16 (referencia) | 71,07 GB | 0,0000 | 100,00 % |
| Q8_0 | 37,80 GB | 0,0043 | 97,38 ± 0,25 % |
| UD-Q4_K_XL (incluida) | 22,85 GB | 0,0103 | 96,28 ± 0,30 % |
| local-Q3_K_M | 17,15 GB | 0,0774 | 87,70 ± 0,51 % |

Rendimiento Loom frente a llama.cpp ROCm (misma máquina, AMD Ryzen AI Max+ 395 con Radeon 8060S):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 62,5 | 86,0 | +38 % |
| Decode tok/s, contexto 2k | 52,8 | 75,8 | +44 % |
| Decode tok/s, contexto 32k | 41,1 | 43,2 | +5 % |
| Prefill tok/s, documento 1k | 1321,1 | 2268,0 | +72 % |
| Prefill tok/s, documento 2k | 1281,2 | 2443,8 | +91 % |
| Prefill tok/s, documento 8k | 1298,3 | 2680,0 | +106 % |
| Prefill tok/s, documento 16k | 1159,3 | 2462,5 | +112 % |
| Prefill tok/s, documento 32k | 988,3 | 2089,2 | +111 % |
| 4 streams, decode agregado tok/s | 136,8 | 164,8 | +20 % |

Advertencias metodológicas del propio autor: las filas de un stream usan DFlash profundidad 3 en Loom y ninguna decodificación especulativa en llama.cpp (no es la misma configuración en ambos motores); las filas de 4 streams se midieron sin decodificación especulativa en ambos; los valores son medianas de una sola sesión; Loom se cronometra desde el cliente y llama.cpp desde su servidor; la máquina tenía carga de otros procesos (load average 3,84 al inicio y 5,26 al final sobre 32 núcleos); los argumentos del servidor llama.cpp ROCm no se registraron. Los márgenes dentro de ±3 % se consideran empate.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo UD-Q4_K_XL ocupa 22,85 GB; las cuantizaciones alternativas van de 17,15 GB (Q3_K_M) a 71,07 GB (BF16). Con memoria unificada en Strix Halo el modelo cabe en el Ryzen AI Max+ 395.
- GPU recomendadas: el paquete está orientado a AMD Radeon 8060S (Ryzen AI Max+ 395) y al runtime Loom sobre ROCm; no hay datos de funcionamiento en GPUs NVIDIA.
- GPU de consumo: el checkpoint de 22,85 GB no cabe en GPUs de consumo con 16 GB o menos; la variante Q3_K_M de 17,15 GB tampoco cabe en 16 GB. No hay datos sobre GPUs de consumo de 24 GB.
- Opciones de despliegue: Loom (`hrx-loom[hf]==0.3.0`, `loom-fetch` y `loom-serve`) es el motor documentado; llama.cpp ROCm se usa como referencia comparativa y puede cargar el mismo GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 86,0 tok/s de decode con prompt corto y hasta 2680 tok/s de prefill en documentos de 8k en Loom sobre Strix Halo; 164,8 tok/s agregados con 4 streams.
- Nota de entorno: en hosts con memlock de 8 MiB hay que lanzar `loom-serve` mediante `systemd-run --user` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| q35-upstream-loom (este paquete) | 35B totales / ~3B activos | no disponible (medido a 32k) | Apache 2.0 | Hugging Face, formato Loom + GGUF |
| Qwen3.5-35B-A3B-MTP-GGUF (unsloth, base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-35B-A3B (modelo original) | 35B totales / ~3B activos | no disponible | Apache 2.0 (según el paquete) | no disponible en la información |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Las mediciones de rendimiento se hicieron en una única sesión, con la máquina bajo carga de otros procesos y con configuraciones de decodificación especulativa distintas entre motores; los márgenes deben interpretarse con cautela.
- No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de idiomas soportados; la evaluación se limita a fidelidad de cuantización y throughput.
- La cuantización Q3_K_M medida por el autor cae al 87,70 % de coincidencia de top-1 y queda por debajo de su umbral de calidad; no se recomienda para producción.
- El paquete está orientado a hardware AMD Strix Halo y al runtime Loom; no hay evidencia de funcionamiento en GPUs NVIDIA ni en otros motores más allá de la comparación con llama.cpp ROCm.
- La licencia Apache 2.0 del paquete cubre el empaquetado; el modelo base Qwen3.5-35B-A3B tiene su propia licencia que conviene verificar antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El servidor expone una API compatible con OpenAI, pero no se documentan soporte de tool calling ni de agentes.
- El paquete tiene 111 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/q35-upstream-loom
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
