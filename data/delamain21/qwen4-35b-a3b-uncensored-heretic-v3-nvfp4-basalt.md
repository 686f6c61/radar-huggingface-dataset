# Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt

## Resumen

Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt es un empaquetado cuantizado en formato Basalt v2 (un solo fichero, 20 secciones) del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, que a su vez deriva del Qwen/Qwen4-35B-A3B. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos por token, especializado en tareas multimodales (image-text-to-text) y con un proceso de "uncensoring" (abliteración) que elimina los rechazos del modelo original.

El pack está diseñado específicamente para GPUs NVIDIA Blackwell (sm_120 / sm_121) y utiliza cuantización NVFP4 para los expertos enrutados, int8 para las proyecciones densas y el head de salida, FP8 para las hyper-connections y Q8_0 para la tabla de n-gramas por capa (PLE). El objetivo es ofrecer una inferencia de alta fidelidad en hardware consumer Blackwell con un único fichero de 44,6 GB.

Es relevante ahora porque combina tres innovaciones: uncensoring de mínimo desplazamiento (solo 44 tensores densos modificados de 270), cuantización NVFP4 con error-feedback GPTQ para los expertos, y soporte de decodificación especulativa mediante DFlash 2 y MTP. El modelo base conserva todas las capacidades multimodales del Qwen4 original, incluyendo visión, tool calling y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections (4 streams, rank 256), capas de atención, GDN, QSA y shared expert |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos por capa, 40 capas enrutadas) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurable con `--max-context`); benchmark local a 16.720 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y head), FP8 E4M3 (hyper-connections), Q8_0 (tabla PLE), Q8_0/BF16/Q2_0 (drafter MTP), BF16 (vision tower) |
| Idiomas soportados | no disponible (el modelo base Qwen4 es multilingüe, pero no se especifica lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`--one-copy`, 20 secciones), fichero único `.basalt` de 44,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de expertos enrutados (256 expertos por capa, top-8 activos), proyecciones densas con mecanismos de atención estándar, GDN (Gated Delta Net) y QSA (Query-Sparse Attention), además de un shared expert. Incorpora hyper-connections con 4 streams y rank 256, y una tabla de n-gramas por capa (PLE) que actúa como memoria asociativa. El pack Basalt preserva los expertos NVFP4 calibrados con GPTQ error-feedback del checkpoint jesdga/Qwen4-35B-A3B-Basalt, que reducen el KLD en 0,0225 ± 0,0013 y elevan el Top-1 en +0,99 ± 0,08 puntos frente al redondeo estándar de Model Optimizer.

El proceso de uncensoring de Heretic v3 modifica únicamente 44 tensores densos 2D (ffn_down_shexp, ssm_out, attn_output) en las capas 18–39, dejando los 40 expertos enrutados bit-idénticos al stock. Según OS-Software, esto produce un KL de 0,0462 (JA) / 0,0581 (EN), MMLU de 81,51% (-0,07 pt, p=0,693), HumanEval de 92,48% y 0/47 rechazos con thinking activado. El pack incluye dos drafters para decodificación especulativa: DFlash 2 (por defecto, single-GPU) y MTP nativo de Qwen (2026-12-07), con salida greedy idéntica. La tabla PLE se redondea a Q8_0 desde los shards BF16 originales (20,27 GiB), la máxima precisión soportada por Basalt.

## Capacidades

- Generación de texto y razonamiento multi-step con modo thinking (etiquetas think).
- Generación de código y matemáticas (HumanEval reportado en 92,48% en el checkpoint upstream).
- Capacidades multimodales image-text-to-text: vision tower BF16 mmproj y tokenizer Qwen4.
- Tool calling / function calling (heredado del modelo base Qwen4).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües (heredadas del modelo base; lista concreta no disponible).
- Decodificación especulativa con DFlash 2 y MTP para acelerar la inferencia.
- Contexto largo configurable hasta 1.048.576 tokens con KV int8.
- Modelo "uncensored": sin rechazos en modo thinking (0/47 según upstream).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de la interacción sin truncamiento, gracias a la ventana configurable y al KV int8 que reduce el coste de memoria.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar tests, con HumanEval de 92,48% en el checkpoint upstream y decodificación especulativa que acelera la generación de código.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto, usando el vision tower BF16 y el tokenizer Qwen4.
- Asistentes de investigación sin restricciones: el proceso de uncensoring elimina los rechazos en modo thinking, lo que lo hace adecuado para exploración de temas sensibles, análisis de contenido controvertido o investigación académica que requiera respuestas sin filtros.
- Despliegue en estaciones de trabajo Blackwell: el pack NVFP4 está optimizado para GPUs sm_120/sm_121, permitiendo ejecutar un MoE de 35B en un portátil con 16 GB VRAM mediante offload parcial de expertos (11,4 GiB VRAM / 5,5 GiB RAM en el benchmark local).
- Razonamiento agéntico multi-paso: con tool calling y contexto largo, puede orquestar flujos de agentes que requieran múltiples llamadas a herramientas y mantener estado a lo largo de la conversación.
- Generación de texto creativo y prosa: el drafter MTP nativo suele ser más rápido en prosa, y el modo uncensored permite generar contenido sin restricciones temáticas.

## Benchmarks y rendimiento

Datos reportados por los autores upstream (no re-medidos en este repack):

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 81,51% | -0,07 pt vs stock, p=0,693 |
| HumanEval | 92,48% | Upstream Heretic v3 |
| KL divergencia (JA) | 0,0462 | vs stock UD-Q4_K_XL |
| KL divergencia (EN) | 0,0581 | vs stock UD-Q4_K_XL |
| Rechazos thinking-on | 0/47 | Upstream Heretic v3 |
| KLD expertos GPTQ | 0,0966 vs 0,1191 | -0,0225 ± 0,0013 vs redondeo estándar |
| Top-1 expertos GPTQ | 91,86% vs 90,87% | +0,99 ± 0,08 puntos |

Benchmark local (RTX 5080 Laptop 16 GB, Basalt 0.7.3, contexto 16.720 tokens, DFlash 2, `--spec 8`, `--kv int8`, 3 repeticiones): la información proporcionada se trunca en la tabla de velocidades, por lo que no se dispone de los valores completos de prompt read, generación ni aceptación de draft. Indica "no disponible" para el resto de métricas de velocidad.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 44,6 GB en disco; en el benchmark local con 16 GB VRAM se dividieron los expertos en 11,4 GiB VRAM (67%) + 5,5 GiB RAM (33%) + 0 GiB SSD.
- GPU recomendadas: NVIDIA Blackwell sm_120 / sm_121 (RTX 50xx, B100/B200). El benchmark se realizó en RTX 5080 Laptop 16 GB.
- Cabe en GPU consumer: sí, en RTX 5080 Laptop 16 GB con offload parcial de expertos a RAM (32 GB RAM recomendados; 64 GB+ para `--ple-io ram`).
- Opciones de despliegue: Basalt v0.7.1+ (v0.7.2/v0.7.3 recomendados) mediante `bin/basalt serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible (tabla de benchmark local truncada en la información proporcionada).
- Flags relevantes: `--kv int8`, `--drafter dflash2` o `--drafter mtp`, `--ple-io direct` o `--ple-io ram`, `--max-context` hasta 1.048.576.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt | 35B totales / 3B activos | hasta 1.048.576 | Apache 2.0 | Basalt NVFP4 | Uncensored, Blackwell, DFlash2/MTP |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B / 3B | no disponible | Apache 2.0 | BF16 | Modelo base del pack, uncensored |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B | no disponible | Apache 2.0 | Basalt NVFP4 | Sin uncensoring, expertos GPTQ idénticos |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache 2.0 | BF16 | Modelo stock, con censura |

## Limitaciones y advertencias

- El modelo está "uncensored" (abliterated): elimina los rechazos, lo que implica riesgo de generar contenido inapropiado, sesgado o dañino sin filtros. No apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; el proceso de uncensoring puede aumentar la confianza en respuestas incorrectas al eliminar las negativas.
- Requiere hardware NVIDIA Blackwell (sm_120/sm_121) y Basalt v0.7.1+; no es compatible con GPUs anteriores ni con otros runtimes (vLLM, llama.cpp, etc.).
- El benchmark local se realizó en un portátil con 16 GB VRAM y offload parcial; el rendimiento en configuraciones con menos RAM puede degradarse.
- La tabla PLE Q8_0 de 20,27 GiB se transmite desde SSD por defecto (`--ple-io direct`), lo que puede añadir latencia en almacenamiento lento.
- Los números de benchmarks upstream (MMLU, HumanEval, KL) no han sido re-medidos en este repack; deben tomarse como referencia del checkpoint original.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede violar políticas de plataformas o normativas locales.
- Lista de idiomas soportados no disponible; el modelo base Qwen4 es multilingüe pero no se detalla la cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt
- Modelo base (uncensored): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo stock: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
