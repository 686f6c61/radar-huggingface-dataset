# dionaditya/lfm25-8b-a1b-plateau-qlora-beatsprom

## Resumen

`dionaditya/lfm25-8b-a1b-plateau-qlora-beatsprom` es un adaptador LoRA (PEFT) con una rama recurrente adicional denominada Plateau, injertada sobre el modelo base `LiquidAI/LFM2.5-8B-A1B` (8,47 B de parámetros totales, arquitectura híbrida MoE con capas de convolución corta). El autor, `dionaditya`, lo ha entrenado con QLoRA de 4 bits (NF4) y precisión fp32 para la rama Plateau en una única NVIDIA V100 SXM3 de 32 GB, lo que demuestra que el ajuste fino de un modelo de este tamaño es viable en hardware Volta sin bf16 nativo.

El objetivo declarado es el ajuste supervisado (SFT) en tareas de código para sistemas autónomos: kernels de GPU en Triton y CUDA, eBPF/XDP en el kernel de Linux, compiladores LLVM/MLIR, diseño RTL en Verilog y refactorización multiarchivo estilo SWE-bench. La rama Plateau añade un estado recurrente con compuertas de retención (`hold`, `reset`, `cand`) a cada una de las 18 capas de convolución corta, con 226,6 M de parámetros entrenables adicionales.

Es relevante porque documenta una receta reproducible de QLoRA sobre MoE con expertos congelados y una innovación arquitectónica concreta (Plateau RNN) que, con `h_scale = 0`, es numéricamente idéntica a la capa original, lo que permite activarla o desactivarla sin romper el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base híbrido MoE con capas de convolución corta (`Lfm2MoeShortConv`) y rama recurrente Plateau injertada en las 18 capas conv |
| Parametros totales | 8,47 B (modelo base); rama Plateau: 226,6 M (fp32); LoRA: 5,70 M |
| Parametros activos | 1 B (según el sufijo A1B del modelo base; dato no desglosado en la model card) |
| Longitud de contexto | Entrenamiento con secuencias de 2048 tokens; longitud máxima del modelo base no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; pesos del adaptador en safetensors; rama Plateau en fp32 (`plateau_state.pt`); expertos MoE congelados en fp16 (14,44 GiB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (pesos base); datos de entrenamiento con licencias propias (Apache-2.0 en las tres suites autónomas) |
| Formato de pesos | PEFT/safetensors (`adapter_model.safetensors`), `plateau_state.pt` (906 MB, fp32), `plateau_config.json`, tokenizer y `chat_template.jinja`; opcionalmente `merged/` en FP16 |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM2.5-8B-A1B` es un transformer híbrido con capas MoE y convoluciones cortas. Sobre cada una de las 18 capas `Lfm2MoeShortConv` se injerta una proyección fp32 que genera `hold`, `reset`, `cand` y un parámetro aprendible `h_scale`, con la recurrencia:

```
h_t = hold_t * h_{t-1} + (1 - hold_t) * tanh(cand_t + 0.25 * reset_t * h_{t-1})
y   = C * (conv_out + h_scale * h_seq)
```

Con `h_scale = 0` la capa es numéricamente idéntica a la convolución original. La rama se guarda aparte en `plateau_state.pt` y requiere las funciones `plateau_rnn_lfm25.graft_plateau()` y `load_plateau_state()` del repositorio de entrenamiento.

El ajuste se realizó con QLoRA 4-bit NF4, LoRA con r=16 y alpha=32 sobre 66 hojas `nn.Linear` (`out_proj` x24, `in_proj` x18, `q_proj`/`k_proj`/`v_proj` x6 cada uno, `w1`/`w2`/`w3` x2 cada uno), secuencia de 2048 tokens, batch 1 con acumulación de gradiente 8, checkpointing de gradiente, optimizador `paged_adamw_8bit`, lr 1,5e-5 con coseno y warmup del 3 %, `max_grad_norm` 0,3, precisión fp16 (Volta no tiene bf16 nativo) y atención SDPA. Los 32 expertos por capa MoE quedan congelados en fp16 porque bitsandbytes no los cuantiza y LoRA no los adapta. El conjunto de entrenamiento tiene 6.365 conversaciones (335 de validación), normalizadas a formato chat con pérdida solo en el turno del asistente, bloques think limitados a 384 tokens y un 10 % de filas truncadas en el límite de 2048.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de cadena de pensamiento (etiquetas think).
- Generación y depuración de código especializado en sistemas: kernels Triton y CUDA, eBPF/XDP para el kernel de Linux, LLVM/MLIR, Verilog/RTL y refactorización multiarchivo.
- Tool calling y function calling: no documentado explícitamente en la model card; no disponible.
- Razonamiento multi-paso y agentes: soportado de forma implícita por el formato de conversaciones con bloques think, sin evaluación específica publicada.
- Multilingüe: limitado a inglés según el campo `language`.
- Capacidad de estado recurrente opcional (rama Plateau) que puede desactivarse con `h_scale = 0`.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Generación de kernels Triton y CUDA: el adaptador se ha entrenado con 2.800 filas de las suites `autonomous-gpu-kernel-triton-cuda-suite-2026` y `cuda-triton-gpu-kernels-2026`, por lo que puede proponer kernels optimizados y explicar su razonamiento paso a paso en bloques think.
- Desarrollo de programas eBPF/XDP: con 1.500 filas de la suite `autonomous-linux-kernel-ebpf-xdp-suite`, es adecuado para escribir filtros de paquetes, programas de trazabilidad y validaciones en el kernel de Linux.
- Trabajo con LLVM/MLIR: las 1.500 filas de `autonomous-llvm-mlir-compiler-suite` permiten usarlo como asistente para pases de compilador, dialectos MLIR y transformaciones de IR.
- Diseño RTL en Verilog: las 800 filas de `semiconductor-rtl-verilog-chip-design-2026` lo orientan a módulos RTL, testbenches y razonamiento sobre temporización.
- Refactorización multiarchivo tipo SWE-bench: las 100 filas de `swe-bench-multi-file-refactoring-sft-dpo-2026` (lado chosen de DPO) lo hacen útil para tareas de edición coordinada entre varios ficheros.
- Investigación sobre recurrencia en modelos híbridos: la rama Plateau con `h_scale` aprendible y conmutador exacto a la capa original sirve como banco de pruebas para estudiar el efecto del estado recurrente en modelos MoE con convoluciones cortas.
- Ajuste fino reproducible en hardware Volta: la receta QLoRA con pico de 19,48 GiB de VRAM documenta cómo adaptar un MoE de 8,47 B en una V100 de 32 GB, útil como referencia para equipos con GPUs sin bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de entrenamiento y evaluación de la pérdida:

| Metrica | Valor |
|---|---|
| Pérdida final de entrenamiento | 0,2521 (400 pasos, 8.044 s) |
| Pérdida de evaluación (335 conversaciones retenidas) | 0,1100 (precisión 97,3 %) |
| VRAM pico | 19,48 GiB |
| Rendimiento | ~20 s por paso de optimizador con secuencia 2048, batch 1 x acumulación 8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento con QLoRA 4-bit alcanzó un pico de 19,48 GiB, por lo que la inferencia cuantizada en 4 bits debería situarse por debajo de esa cifra, pero no hay medición publicada.
- GPU recomendadas: NVIDIA V100 SXM3 de 32 GB es la GPU usada para el entrenamiento; para inferencia se asume cualquier GPU con al menos ~20 GB de VRAM en 4 bits, aunque no está verificado.
- GPU de consumo: no hay datos publicados sobre ejecución en RTX 4090 (24 GB) u otras; el tamaño del repo (18,8 GB) y los expertos MoE en fp16 (14,44 GiB) sugieren que una GPU de 24 GB podría ser ajustada en 4 bits, pero es una estimación no confirmada.
- Opciones de despliegue: la carga requiere el repositorio `lfm25-v100-qlora` y las funciones `graft_plateau()` / `load_plateau_state()`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; solo se reporta ~20 s por paso de optimizador durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dionaditya/lfm25-8b-a1b-plateau-qlora-beatsprom` | 8,47 B base + 226,6 M Plateau + 5,7 M LoRA | 2048 en entrenamiento | LFM Open License v1.0 | Hugging Face, 17 descargas, 0 likes |
| `LiquidAI/LFM2.5-8B-A1B` (modelo base) | 8,47 B | no disponible | LFM Open License v1.0 | Hugging Face, modelo oficial de LiquidAI |
| Adaptadores QLoRA genéricos sobre LFM2.5-8B-A1B | ~5-10 M entrenables | depende del ajuste | según autor | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo con datos técnicos en inglés, el dominio queda muy restringido a código de sistemas.
- Riesgo de alucinación: no evaluado; el ajuste con 6.365 conversaciones y pérdida de evaluación de 0,1100 no garantiza corrección factual en código generado, que debe validarse con compiladores y tests.
- Limitaciones de contexto e idioma: secuencias de entrenamiento limitadas a 2048 tokens, con un 10 % de filas truncadas; solo inglés.
- Restricciones de licencia: los pesos base están bajo LFM Open License v1.0, que debe revisarse antes de uso comercial; los datos de entrenamiento tienen licencias propias (Apache-2.0 en las tres suites autónomas, otras en el resto).
- Dependencia de código externo: la carga requiere clonar `lfm25-v100-qlora` y ejecutar `graft_plateau()` y `load_plateau_state()`; sin `plateau_state.pt` (906 MB, obligatorio) el adaptador no funciona correctamente.
- Los expertos MoE están congelados en fp16, por lo que el adaptador no modifica su comportamiento y el repo ocupa 18,8 GB.
- El entrenamiento se hizo en fp16 por limitaciones de Volta; no se ha verificado el comportamiento en bf16 ni en otras arquitecturas de GPU.
- Repositorio con muy poca adopción (17 descargas, 0 likes) y creado en diciembre de 2026; no hay validación externa ni resultados de benchmarks independientes.

## Enlaces

- Hugging Face: https://huggingface.co/dionaditya/lfm25-8b-a1b-plateau-qlora-beatsprom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Código de entrenamiento: https://github.com/dionaditya/lfm25-v100-qlora
- Trabajo Plateau original (LFM3): https://github.com/dionaditya/lfm3-plateau
