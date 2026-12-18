# gizai/Ornith-1.5-9B-Gizlang-Q4

## Resumen

Ornith-1.5-9B-Gizlang-Q4 es un paquete de pesos cuantizados de 4 bits del modelo multimodal ornith-ai/Ornith-1.5-9B, publicado por el usuario gizai en formato propietario gizstack (rama `cb4`, `main`). El modelo base es un vision-language de 9B parámetros (5.425.826.960 parámetros en los pesos del checkpoint) orientado a agentes de programación, con arquitectura qwen3_5, torre de visión nativa y decodificación especulativa MTP. Su relevancia actual radica en que permite ejecutar un agente de código con contexto de hasta 65K-131K tokens en una GPU de consumo de 8 GB (RTX 4060 Laptop), con 193-409 tok/s de decodificación y 122.5K posiciones de caché KV en 4 bits dentro de la VRAM.

El paquete no es un checkpoint estándar NVFP4/FP8/GGUF: solo se carga con el motor `@giz/llm` de GizStack, binario cerrado gratuito bajo la GizStack Inference Free License, mientras que el compilador, runtime, IR de kernels GPU y CLI son abiertos (Apache-2.0) en github.com/gizai/gizlang. El modelo base declara 70.6% en SWE-bench Verified y 47.0% en Terminal-Bench 2.1 (Claude Code) con solo 9B parámetros, y la licencia del paquete es MIT.

La model card destaca soporte de tool calling, visión, vídeo, etiquetas think y compatibilidad con APIs OpenAI y Anthropic (MCP incluido), lo que permite apuntar Claude Code directamente a una GPU local de 8 GB sin conversión previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen3_5, vision-language (image-text-to-text), con MTP para decodificación especulativa |
| Parametros totales | 5.425.826.960 (~9B según el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens (recomendado 65.536 en 8 GB; 131.072 con KV en 8 bits en 12-24 GB) |
| Tipos de cuantizacion | Q4 (linears 4-bit codebook + Hadamard, LM head 6-bit); KV cache 4-bit o 8-bit; formato gizstack `cb4` |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | MIT (pesos); motor de inferencia bajo GizStack Inference Free License (cerrado); toolchain Apache-2.0 |
| Formato de pesos | gizstack (rama `cb4`/`main`); no compatible con safetensors estándar, GGUF, NVFP4 ni FP8 |
| Tamano del repo | 7.4 GB (pesos 6.51 GB + torre de visión 912 MB bajo demanda) |
| Pipeline | image-text-to-text |
| Fecha de creacion / actualizacion | 2026-12-07 / 2026-12-17 |
| Descargas / likes | 148 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer qwen3_5 multimodal con torre de visión nativa (912 MB en este paquete) que procesa texto e imagen, y con soporte de entrada de vídeo añadido en la versión v0.2.2 del runtime. El paquete gizstack aplica cuantización de 4 bits con codebook y transformada de Hadamard en las capas lineales, mantiene el LM head en 6 bits y conserva el módulo MTP (multi-token prediction) para decodificación especulativa nativa, con una tasa de aceptación del 56% medida en RTX 4060 Laptop.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO al modelo base. El runtime GizStack incluye optimizaciones específicas: `--script-guard` para evitar fugas entre alfabetos manteniendo intactos el código en backticks, las etiquetas think y el borrador MTP; cancelación instantánea al desconectar clientes; descargas verificadas con SHA-256; y fallback de CPU más rápido.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen; vídeo desde v0.2.2).
- Programación y agentes de código: orientado a tareas tipo SWE-bench y Terminal-Bench con flujos de varios turnos.
- Tool calling / function calling, con reporte de capacidades en `/v1/models` (`tool_calling`, `vision`, `video`, `reasoning`) para autodetección por clientes de código.
- Modo de razonamiento con etiquetas think (mencionado en la model card).
- Soporte de agentes multi-paso con contexto largo (hasta 65K-131K tokens).
- Multilingüe: inglés, chino, coreano, japonés y otros.
- Compatibilidad con APIs OpenAI y Anthropic, más MCP, permitiendo integrarse con Claude Code (`ANTHROPIC_BASE_URL`).
- Decodificación especulativa nativa mediante MTP.

## Casos de uso

- Agente de código local en portátil con GPU de 8 GB: ejecutar Claude Code apuntando a `http://127.0.0.1:8000` con `--context 65536 --kv 4`; cabe el modelo más 122.5K posiciones de KV en una RTX 4060 Laptop sin OOM, con 193-409 tok/s.
- Revisión y refactorización de repositorios medianos: ventana de 65K-131K tokens permite cargar múltiples archivos y salidas de herramientas de 1.500 palabras por turno en agentes de 6 turnos con TTFT de 3.3-3.6 s.
- Asistente de terminal / CLI: Terminal-Bench 2.1 al 47.0% con Claude Code indica capacidad para tareas de shell y automatización de comandos.
- Atención a desarrolladores con capturas de pantalla: la torre de visión nativa procesa imágenes (diagramas, errores de consola, UI) junto con texto en el mismo prompt.
- Servicio multi-cliente en estación de trabajo: con `--slots 16 --context 131072 --kv 8` en GPUs de 12-24 GB para servir a varios desarrolladores simultáneamente.
- Despliegue en hardware AMD o Apple Silicon: ROCm/HIP en Radeon 8060S (48 tok/s greedy, 886-895 tok/s prefill) y Metal en Apple Silicon con `--context 32768 --kv 4`.
- Integración MCP en pipelines internos: al exponer una API compatible con OpenAI/Anthropic, se puede conectar a orquestadores de agentes existentes sin adaptadores propios.

## Benchmarks y rendimiento

Rendimiento del modelo base (citado del repo ornith-ai/Ornith-1.5-9B):

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 70.6% |
| Terminal-Bench 2.1 (Claude Code) | 47.0% |

Rendimiento medido del paquete gizstack en RTX 4060 Laptop (8 GB, `sm_89`, temperatura 0, compositor consumiendo 0.8 GB):

| Carga | Configuracion | Decode | Prefill | KV en VRAM |
|---|---|---|---|---|
| Stream único | `--kv 4`, MTP 56% accept | 193 tok/s (3.8x vs. 51 tok/s sin draft) | 1.532 tok/s (1K) | 122.5K posiciones, 1.47 GB libres |
| 2 streams concurrentes | `--slots 4` | 359 tok/s total | 1.530 tok/s | 118.1K posiciones (`--context 65536 --kv 4`) |
| Agente de código de 6 turnos | 1.500 palabras de tool output/turno, 65K ctx | 409 tok/s (1 agente) / 314 tok/s (2 agentes) | TTFT 3.3-3.6 s en turnos tardíos | Sin OOM |
| AMD Radeon 8060S (Strix Halo, `gfx1151`) | ROCm/HIP | 48.0 tok/s greedy | 886-895 tok/s (1K) | Contexto UMA completo |

No se han publicado resultados de benchmarks independientes del paquete cuantizado Q4 frente al modelo base en la información disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB para el paquete completo (6.51 GB pesos + 912 MB torre de visión bajo demanda) con KV en 4 bits y contexto de 65.536 tokens.
- GPU recomendadas para 8 GB: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop (`sm_89`).
- GPU recomendadas para 12-24 GB: usar `--slots 16 --context 131072 --kv 8` con KV en 8 bits y mayor concurrencia.
- AMD ROCm/HIP: Radeon 8060S (Strix Halo, `gfx1151`), 48 tok/s greedy.
- Apple Silicon: soporte Metal con `--context 32768 --kv 4`.
- Despliegue: exclusivamente mediante GizStack (`giz serve`), instalable vía `npm install -g @gizai/cli` o binario directo (Linux x86-64, macOS, Windows x64). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.4 s reducido a 0.07 s en `/monitor` en RTX 4060 Laptop; TTFT de 3.3-3.6 s en turnos tardíos de agente con 3.7K tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Gizlang-Q4 | ~9B (5.43B en checkpoint) | 65K-131K | 70.6% SWE-bench Verified; 47.0% Terminal-Bench 2.1 | MIT (pesos) | Solo motor GizStack |
| ornith-ai/Ornith-1.5-9B (base) | ~9B | no disponible | 70.6% SWE-bench Verified; 47.0% Terminal-Bench 2.1 | no disponible | Hugging Face, formato estándar |
| gizai/Qwen4-35B-A3B-Gizlang-NV4 | 35B MoE (A3B) | no disponible | no disponible | no disponible | Solo motor GizStack |

No se dispone de datos de otros modelos comparables de 9B orientados a agentes de código en la información proporcionada.

## Limitaciones y advertencias

- El paquete no se carga con vLLM, Transformers ni llama.cpp: requiere el motor cerrado `@giz/llm` de GizStack, lo que limita la portabilidad y la auditoría del código de inferencia.
- El motor de inferencia es un binario cerrado bajo GizStack Inference Free License; aunque la toolchain es Apache-2.0, el componente crítico de ejecución no es auditable.
- La cuantización Q4 con codebook y Hadamard puede degradar la precisión frente al modelo base; no se han publicado benchmarks del paquete cuantizado en la información disponible.
- Riesgo de alucinación y sesgos no evaluados en la model card; no hay datos sobre sesgos conocidos.
- Idiomas soportados limitados a en, zh, ko, ja y multilingüe genérico; no se declara español entre los idiomas principales.
- En 8 GB de VRAM el contexto práctico es de 65.536 tokens; el contexto completo de 131.072 requiere KV en 8 bits y GPUs de 12-24 GB.
- El rendimiento en AMD (48 tok/s) es sustancialmente inferior al de NVIDIA (193-409 tok/s).
- El repositorio tiene solo 148 descargas y 0 likes, con fecha de creación en diciembre de 2026; la madurez y el soporte comunitario son limitados.
- Las mediciones de rendimiento fueron realizadas por el propio autor del paquete, no por terceros independientes.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4
- Rama cb4: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4/tree/cb4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo MoE relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Instalador: https://gizstack.com/install
- Plataforma: https://giz.ai
