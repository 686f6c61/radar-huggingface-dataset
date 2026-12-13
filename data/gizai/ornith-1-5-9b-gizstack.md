# gizai/Ornith-1.5-9B-gizstack

## Resumen

Ornith-1.5-9B-gizstack es un paquete de pesos preconvertidos del modelo multimodal ornith-ai/Ornith-1.5-9B, publicado por gizai para su propio stack de inferencia GizStack. No es un checkpoint estándar en safetensors, GGUF ni FP8: emplea un formato propietario (gizstack) con linears en 4 bits mediante codebook, cabeza LM en 6 bits, torre de visión nativa y decodificación especulativa MTP integrada. El objetivo declarado es ejecutar un agente de código de 9B de parámetros en GPUs de consumo de 8 GB de VRAM, sin conversión en el momento de la descarga.

El modelo base, Ornith-1.5-9B, se presenta como un modelo visión-lenguaje orientado a agentes de programación, con resultados citados de 70,6 % en SWE-bench Verified y 47,0 % en Terminal-Bench 2.1 (Claude Code). La ficha de Hugging Face declara 5.425.826.960 parámetros reales en safetensors y un repositorio de 7,4 GB, mientras que la model card habla de "9B"; la discrepancia entre ambas cifras no se explica en la información disponible.

La relevancia actual del paquete es doble: por un lado, demuestra un pipeline de cuantización agresiva (Q4 con rotación Hadamard) que permite servir contexto largo en hardware modesto; por otro, su motor de inferencia `@giz/llm` es un binario cerrado y gratuito, mientras que el compilador, runtime, IR de kernels y CLI son de código abierto. Esa asimetría es el punto crítico a evaluar antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); tag `qwen3_5`; decodificación especulativa MTP nativa |
| Parametros totales | 5.425.826.960 (safetensors); la model card indica "9B" |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | Hasta 131.072 tokens en configuración recomendada (`--context 131072`); 65.536 en GPUs de 8 GB |
| Tipos de cuantizacion | Linears 4 bits con codebook + rotación Hadamard; cabeza LM 6 bits; KV cache 4 u 8 bits (`--kv 4` / `--kv 8`) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | gizstack (propietario, por ramas: `cb4` en `main`); no compatible con vLLM, Transformers ni llama.cpp |

## Arquitectura y entrenamiento

La información disponible describe el paquete de cuantización, no el entrenamiento del modelo base. Se sabe que el modelo subyacente es un transformer multimodal con torre de visión nativa (pipeline `image-text-to-text`), etiquetado internamente como `qwen3_5`, y que incorpora multi-token prediction (MTP) para decodificación especulativa, con una tasa de aceptación reportada del 56 % en el borrador nativo. El paquete gizstack aplica cuantización de 4 bits con codebook y rotación Hadamard sobre las capas lineales, mantiene la cabeza LM en 6 bits y separa la torre de visión (912 MB) para carga bajo demanda.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se detalla la innovación arquitectónica del modelo base más allá de los tags. La innovación del paquete es el propio formato: pesos precompilados a IR de kernels GPU (`GizHW`), sin necesidad de toolchain CUDA ni PyTorch en tiempo de ejecución, con descarga verificada por SHA-256 y reanudable.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación y edición de código orientada a agentes (tag `coding-agent`).
- Tool calling / function calling, con reporte de capacidades en `/v1/models` (`tool_calling`, `vision`, `video`, `reasoning`).
- Visión: entrada de imágenes mediante torre nativa; entrada de vídeo añadida en v0.2.2.
- Modo de razonamiento con etiquetas think (según tags del modelo base).
- Decodificación especulativa MTP nativa para acelerar la generación.
- Compatibilidad de API con OpenAI y Anthropic (permite apuntar Claude Code al servidor local vía `ANTHROPIC_BASE_URL`).
- Soporte de MCP (Model Context Protocol).
- Multilingüe: inglés, chino, coreano, japonés y categoría multilingüe.
- `--script-guard` para evitar fugas entre sistemas de escritura preservando código en backticks.

## Casos de uso

- Agente de código local en portátil: con 6,51 GB de pesos y 122.500 posiciones de KV en 4 bits dentro de 8 GB de VRAM, se puede ejecutar un agente tipo Claude Code en una RTX 4060 Laptop sin conexión a la nube, manteniendo 193 tok/s en decodificación de un solo flujo.
- Automatización de tareas de terminal: el modelo base reporta 47,0 % en Terminal-Bench 2.1, por lo que encaja en pipelines que ejecutan comandos, interpretan salidas de herramientas de 1.500 palabras por turno y encadenan pasos con 65K de contexto.
- Revisión y edición de código en CI/CD: la compatibilidad con API OpenAI y Anthropic permite sustituir un endpoint remoto por `http://127.0.0.1:8000` en herramientas existentes, con tool calling para leer diffs, ejecutar tests y proponer parches.
- Asistente multimodal de documentación técnica: la torre de visión permite procesar capturas de pantalla, diagramas o imágenes de errores junto a texto, útil para soporte de desarrollo.
- Servicio multiusuario ligero: con `--slots 4` y KV en 4 bits se obtienen 359 tok/s agregados en dos flujos concurrentes, suficiente para un equipo pequeño con un solo GPU de 8 GB.
- Procesamiento de contexto largo: 118.100 posiciones de KV en 8 GB con `--context 65536 --kv 4` permiten analizar repositorios o logs extensos sin truncar, algo inusual en hardware de consumo.
- Despliegue en hardware AMD o Apple Silicon: hay soporte ROCm/HIP (48 tok/s en Radeon 8060S) y Metal, lo que amplía los escenarios fuera de NVIDIA.

## Benchmarks y rendimiento

Los únicos datos de calidad citados provienen del modelo base, no de mediciones propias del paquete:

| Benchmark | Ornith-1.5-9B (modelo base, citado) |
|---|---|
| SWE-bench Verified | 70,6 % |
| Terminal-Bench 2.1 (Claude Code) | 47,0 % |

Rendimiento de inferencia medido por el autor en gizstack:

| Hardware | Configuración | Decodificación | Prefill | KV en VRAM |
|---|---|---:|---:|---:|
| RTX 4060 Laptop 8 GB (`sm_89`) | 1 flujo, `--kv 4`, MTP 56 % | 193 tok/s (3,8× vs. 51 tok/s sin draft) | 1.532 tok/s (1K) | 122.500 posiciones |
| RTX 4060 Laptop 8 GB | 2 flujos, `--slots 4` | 359 tok/s total | 1.530 tok/s | 118.100 posiciones |
| RTX 4060 Laptop 8 GB | Agente de 6 turnos, 65K ctx | 409 tok/s (1 agente) / 314 tok/s (2 agentes) | TTFT 3,3–3,6 s en turnos tardíos | Sin OOM |
| Radeon 8060S (Strix Halo, `gfx1151`) | ROCm/HIP, greedy | 48,0 tok/s | 886–895 tok/s (1K) | UMA completa |

No se han publicado resultados de benchmarks propios del paquete gizstack (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,51 GB de pesos + 912 MB de torre de visión bajo demanda; cabe en 8 GB con ~1,47 GB libres para KV en 4 bits.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop (8 GB); en 12–24 GB se habilita mayor concurrencia y KV en 8 bits.
- Cabe en GPU de consumo: sí, con 8 GB como objetivo de diseño; también en AMD Radeon 8060S (Strix Halo) vía ROCm/HIP y en Apple Silicon vía Metal.
- Opciones de despliegue: exclusivamente GizStack (`giz serve`, CLI `@gizai/cli` vía npm o instalador binario). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 193 tok/s de decodificación y 1.532 tok/s de prefill en RTX 4060 Laptop; TTFT de 3,3–3,6 s en turnos tardíos con 3.700 tokens nuevos; 48 tok/s en Strix Halo.
- Requisitos de software: ninguno de Python, PyTorch ni CUDA toolkit; el binario se descarga verificado por SHA-256 en `~/.giz/bin/gizlang`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ornith-1.5-9B-gizstack | 5,43B (safetensors) / "9B" declarado | Hasta 131K | gizstack (propietario) | MIT | Solo GizStack |
| ornith-ai/Ornith-1.5-9B | "9B" declarado | no disponible | safetensors | no disponible en esta ficha | Estándar (Transformers, vLLM) |
| gizai/Qwen4-35B-A3B-gizstack | MoE 35B (3B activos, según nombre) | no disponible | gizstack | no disponible en esta ficha | Solo GizStack |

La comparación con alternativas de la misma categoría (modelos de código de ~7–9B en GGUF, como Qwen2.5-Coder o DeepSeek-Coder) no está disponible en la información proporcionada, ya que no se aportan sus cifras de rendimiento ni contexto.

## Limitaciones y advertencias

- Formato propietario: vLLM, Transformers y llama.cpp no cargan estos pesos; la portabilidad queda atada al stack GizStack.
- Motor de inferencia cerrado: `@giz/llm` es un binario gratuito pero de código cerrado bajo GizStack Inference Free License; solo el compilador, runtime, IR y CLI son Apache-2.0. Esto limita la auditabilidad y la independencia del proveedor.
- Discrepancia de tamaño: 5,43B parámetros reales frente a "9B" en la model card; conviene verificar la cifra antes de dimensionar hardware.
- Idiomas: no se declara soporte de español ni de otras lenguas europeas; los idiomas listados son en, zh, ko, ja y multilingüe.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinación en la información disponible.
- Los benchmarks de calidad (SWE-bench, Terminal-Bench) corresponden al modelo base, no a esta cuantización de 4 bits; el impacto de la cuantización en la precisión de código no está medido.
- Dependencia de MTP: la aceleración de 193 tok/s depende de la decodificación especulativa nativa; sin draft la cifra cae a 51 tok/s.
- Uso comercial: la licencia MIT cubre los pesos, pero el uso del motor de inferencia se rige por su licencia propia, que debe revisarse por separado.
- Fecha de creación del repositorio (2026-12-13) y cero descargas: no hay evidencia de adopción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-gizstack
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Rama de formato `cb4`: https://huggingface.co/gizai/Ornith-1.5-9B-gizstack/tree/cb4
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del motor de inferencia: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo MoE alternativo: https://huggingface.co/gizai/Qwen4-35B-A3B-gizstack
- Instalador: https://gizstack.com/install y https://gizstack.com/install.ps1
- Sitio del proveedor: https://giz.ai
