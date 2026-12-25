# hanzoai/zen6-nano-9b

## Resumen

Zen 6 Nano (9B) es un modelo de lenguaje multimodal y orientado a agentes con pesos abiertos publicado por Hanzo AI en colaboración con Zen LM y Zoo Labs Foundation. Se distribuye bajo licencia Apache-2.0 y su rasgo más distintivo es el uso de pesos ternarios de 1,58 bits (valores {-d, 0, +d} con rotación Hadamard de Sylvester-Walsh), lo que reduce el peso en disco a entre 1,75 y 2,25 bits por peso y comprime un modelo de la clase 9B a ficheros GGUF de 2,0-2,7 GB.

El modelo combina un backbone híbrido de atención lineal (bloques Gated-DeltaNet intercalados 3:1 con bloques de atención completa con Grouped-Query Attention, más MLP SwiGLU) y un proyector visual multimodal (mmproj) para tareas image-text-to-text. Está especialmente diseñado para flujos agénticos con tool calling sobre MCP (fs, exec, code, git, test, hanzo) y para ejecutarse en hardware modesto, incluyendo runners de CPU en CI/CD.

Su relevancia actual radica en que demuestra que la cuantización ternaria extrema con QAT (entrenamiento consciente de cuantización mediante Straight-Through Estimator) permite modelos multimodales agénticos de 9B en menos de 3 GB, con soporte de decodificación especulativa incorporada (MTP y DFlash2) y runtime propio (hanzo-engine), además de compatibilidad con llama.cpp en la variante Q2_0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated-DeltaNet linear attention (3x) + Grouped-Query Full Attention (1x), SwiGLU MLP, proyector de visión multimodal |
| Parametros totales | 9B (clase); los metadatos del Hub reportan 1.470.621.184 parámetros de pesos completos |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PQ2_0 (2,13 bpw), PTQ1_0 (1,75 bpw), Q2_0 (2,25 bpw); también Q8_0, Q4_0, BF16 y packs MLX 2-bit/4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (PQ2_0, PTQ1_0, Q2_0, MTP, DFlash2, mmproj), MLX 2-bit/4-bit, BF16 |

## Arquitectura y entrenamiento

El backbone es híbrido: intercala tres bloques de atención lineal Gated-DeltaNet (GDN) por cada bloque de atención completa con Grouped-Query Attention, con MLP SwiGLU y un proyector visual (`mmproj`) para entrada imagen-texto. Las matrices lineales y los embeddings de tokens se almacenan en una base ortonormal por bloques de Sylvester-Walsh-Hadamard (H_B[r,c] = (-1)^popcount(r & c) / sqrt(B)), con vectores de signo ±1 por canal embebidos en metadatos GGUF (`prism.hadamard.*`). Esta rotación elimina los outliers de activación, permitiendo que los pesos ternarios agrupados en bloques de 128 conserven una precisión cercana a densa.

El post-entrenamiento se realizó directamente en el espacio ternario mediante QAT con Straight-Through Estimator y optimizadores híbridos Muon + AdamW. El alineamiento primario se hizo sobre maestros BF16 (16 bits) y después se derivaron exportaciones directas Q8_0, Q4_0 y MLX 4-bit, además de recuperación QAT desde profesor BF16 para los formatos ternarios extremos (PTQ1_0, PQ2_0). Se incluyen variantes de decodificación especulativa: MTP (Multi-Token Prediction) y DFlash2 (block-diffusion draft), además de técnicas SA_SPEC (lookup de autómata de sufijos) y GuardedDraft en hanzo-engine.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo agéntico.
- Tool calling y function calling con las etiquetas `tool_call` y `tool_response`, con recuperación de errores y abstención calibrada de herramientas.
- Integración con herramientas MCP: `fs`, `exec`, `code`, `git`, `test`, `hanzo` y herramientas de director de motor de juegos.
- Capacidades multimodales de imagen-texto a texto mediante el proyector visual (mmproj).
- Identidad nativa sin sobrecoste de system-prompt, respetando personas personalizadas definidas por el desarrollador (por ejemplo NPCs de Godot, extractores JSON).
- Decodificación especulativa integrada con variantes MTP y DFlash2.
- Compatibilidad con endpoint OpenAI `/v1/chat/completions` a través de hanzo-engine.
- Capacidad multilingüe: no disponible (no declarada en la ficha).

## Casos de uso

- Agentes de programación autónomos: el modelo puede orquestar `fs`, `exec`, `git`, `code` y `test` sobre un workspace, revisar Cargo.toml, ejecutar tests y corregir errores iterativamente gracias a la recuperación de errores y abstención calibrada de herramientas.
- CI/CD sin coste por token: cargando la variante compacta PTQ1_0 (alrededor de 429 MB en la variante 2B) sobre runners CPU con `llama-server -ngl 0`, es posible ejecutar pruebas end-to-end de integración de LLM y tool calling sin claves de API.
- Extracción estructurada de información: uso de personas JSON-extractor para convertir documentos o páginas en esquemas JSON consistentes aprovechando el soporte de definiciones de herramientas y la obediencia a personas personalizadas.
- NPCs y dirección de juego: el modelo acepta personas definidas por el desarrollador (por ejemplo, NPCs de Godot) e integra herramientas de director de motor de juego para generar diálogo y decisiones en tiempo real en local.
- Asistentes multimodales locales: con el proyector `mmproj` (Q8_0 o BF16), el modelo procesa imágenes y texto para tareas de descripción, respuesta visual a preguntas o soporte a agentes que inspeccionan capturas del entorno.
- Despliegue en Apple Silicon: los packs MLX 2-bit/4-bit ejecutados con `mlx-lm` permiten servir el modelo en portátiles Mac con huella reducida de memoria para prototipos y demos offline.
- Evaluación rápida de agentes MCP: el endpoint compatible con OpenAI en `http://127.0.0.1:36900/v1` permite conectar clientes existentes (por ejemplo el SDK de OpenAI) sin reescribir el código de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor indica estado de pre-release y que los recibos de evaluación (`eval_receipts/*.json`) y `SHA256SUMS` se publicarán tras la certificación completa 12/12 de `hanzo-gate`.

## Requisitos de hardware

- VRAM estimada: en PQ2_0 (2,42 GB de pesos) y PTQ1_0 (2,00 GB) el modelo cabe holgadamente en GPUs de 4-6 GB de VRAM sumando KV cache y overhead del runtime; Q2_0 (2,56 GB) es similar. El proyector visual añade entre 624 MB (Q8_0) y 922 MB (BF16).
- Con decodificación especulativa MTP (2,68 GB) o DFlash2 (1,57 GB extra) se recomiendan 6-8 GB de VRAM para mantener la caché de draft.
- GPUs recomendadas: cualquier GPU consumer de 6-8 GB o superiores (RTX 3060, RTX 4060, RTX 4090) es suficiente; en centros de datos, A100/H100 sobran y permiten mayor batch y longitud de contexto.
- Cabe en GPU consumer: sí, en tarjetas desde 4 GB en cuantizaciones PTQ1_0/PQ2_0 sin proyector, y desde 6 GB con proyector visual y draft.
- Opciones de despliegue: `hanzo-engine` (CUDA, Metal, ROCm, Vulkan, CPU) con MTP, DFlash2, SA_SPEC y GuardedDraft; `llama.cpp` (Q2_0 en upstream b11556 o superior); `mlx-lm` en Apple Silicon para packs 2-bit/4-bit; servidor `llama-server` con flag `-ngl 0` para CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización extrema | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano (9B) | 9B | No disponible | Ternaria 1,58-bit (PTQ1_0 ~2,0 GB) | Apache-2.0 | GGUF/MLX/BF16 en Hugging Face |
| Alternativas de la misma clase 9B (Llama 3.1 8B, Qwen2.5 7B, Mistral 7B) | 7-8B | 32K-128K según modelo | Q2_K, Q3_K, Q4_K_M (cuantización post-hoc) | Licencias permisivas o community | Muy consolidadas |
| Otros modelos ternarios 1,58-bit open-weight (por ejemplo BitNet b1.58) | 1,5B-7B | No disponible en la ficha | Ternaria nativa con QAT | MIT/Apache según proyecto | Repositorios propios |

La información disponible solo describe a fondo Zen 6 Nano. Para el resto de filas de la comparativa se citan como referencia de categoría sin datos verificados en la información suministrada. La singularidad de Zen 6 Nano es el soporte multimodal (mmproj) y agéntico MCP dentro de un modelo ternario de 9B.

## Limitaciones y advertencias

- Estado de publicación: pre-release pendiente de certificación completa 12/12 de `hanzo-gate`; los recibos de evaluación y sumas de verificación todavía no están publicados.
- Sesgos conocidos: no disponibles en la ficha; al ser un modelo pre-release sin benchmarks publicados no hay evidencia pública sobre sesgos por idioma o dominio.
- Riesgo de alucinación: no medido en la información disponible; no hay resultados de MMLU, HumanEval ni GSM8K que lo acoten.
- Idiomas soportados: no declarados; no se garantiza rendimiento fuera de los idiomas de entrenamiento (desconocidos).
- Contexto máximo: no disponible; no se debe asumir una ventana mayor que la documentada internamente por el runtime.
- Licencia: Apache-2.0 sin restricciones de uso comercial, pero los avisos de atribución de `NOTICE` deben conservarse.
- La ingeniería ternaria extreme (PTQ1_0 a 1,75 bpw) puede degradar tareas sensibles a precisión fina (cálculo aritmético, razonamiento numérico de cadena larga) frente a cuantizaciones Q4_0 o BF16; conviene validar la cuantización elegida con pruebas propias.
- Para ejecutar sin hanzo-engine puede ser necesario compilar llama.cpp reciente (b11556 o posteriores) y la variante Q2_0; PQ2_0 y PTQ1_0 dependen del runtime de Hanzo.
- La etiqueta de pipeline `image-text-to-text` requiere cargar el proyector `mmproj` adicional; en despliegues solo-texto hay que omitirlo y ajustar la memoria esperada.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen6-nano-9b
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio del runtime hanzo-engine: https://github.com/hanzoai/engine
- Perfiles de liderazgo citados en la ficha: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/
