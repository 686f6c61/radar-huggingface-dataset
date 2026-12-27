# asf0/flint-v1.1-GSQ-W4A16

## Resumen

`flint-v1.1-GSQ-W4A16` es una cuantización mixta de precisión del modelo `RecursiveSI/flint-v1.1`, realizada por el usuario `asf0`. El modelo base es un transformer MoE de 49 capas con 256 expertos enrutados más un experto compartido por capa, y emplea una arquitectura híbrida de atención deslizante y atención completa sin RoPE con attention sinks aprendidos. La cuantización reduce el checkpoint BF16 de 75 GB a 25,0 GB (23,55 GiB de VRAM en vLLM), lo que permite ejecutarlo en una única GPU de 24 GB.

La relevancia de esta versión radica en que es compatible con vLLM estándar mediante el formato `compressed-tensors` (`pack-quantized`), sin necesidad de kernels personalizados. Según la model card, la cuantización MoE v4 reduce el BOS-KLD un 45,0 % respecto a la versión v1 (de 0,3849 a 0,2117) y eleva la coincidencia top-1 con BF16 en 9,23 puntos porcentuales (de 76,76 % a 85,99 %). En GSM8K emparejado obtiene 204/250 (81,6 %) frente a 201/250 (80,4 %) del BF16 de referencia (p = 0,7011).

El modelo está publicado bajo licencia Apache 2.0 y hereda la licencia del modelo base. Su contexto máximo declarado en el ejemplo de despliegue es de 262 144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención deslizante y atención completa sin RoPE con attention sinks aprendidos), 49 capas, 256 expertos enrutados + 1 experto compartido por capa |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; tamaño del repo: 25,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens (según el ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | W4A16-g32 (`uint4b8`, simétrico, grupo 32) para expertos enrutados; W8A16-g128 (`uint8b128`, simétrico, grupo 128) para backbone denso y 3 capas MoE promovidas; BF16 sin cuantizar para embeddings, lm_head, attention sinks y routers |
| Idiomas soportados | no disponible (el calibrado usó WikiText-103, código Python, GSM8K y Wikipedia en francés y español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato `compressed-tensors` (`pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base `RecursiveSI/flint-v1.1` es un transformer MoE de 49 capas con 256 expertos enrutados y 1 experto compartido por capa. Utiliza una combinación de atención deslizante y atención completa sin RoPE, con attention sinks aprendidos (`softmax_offset`). La cuantización se aplica sobre esta arquitectura en tres etapas:

- **Etapa 1 (GPTQ dinámico con suavizado SwiGLU):** los 47 × 256 expertos MoE enrutados (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a W4A16-g32 con calibración sobre 256 secuencias de 1024 tokens de múltiples dominios (WikiText-103, código Python, GSM8K, Wikipedia en francés y español), con suavizado diagonal `up`/`down` por capa, acumulación `H_dn` con `gate_up` cuantizado, Hessians con contracción Empirical Bayes, escalas dinámicas ponderadas por Hessian y rango simétrico completo `[-8, 7]` en `uint4b8`.
- **Etapa 2 (RCO normalizado por varianza):** se ordenan las capas MoE por error relativo de salida normalizado por varianza (`mse / var(y)`) y se promueven las 3 capas más sensibles (L10, L11 y L45, 768 expertos) a W8A16-g128.
- **Etapa 3 (KL-QAD con bin de cola exacto):** con las rejillas enteras congeladas, se ajustan durante 160 pasos todas las escalas densas, los pesos RMSNorm y las escalas factorizadas de rango 4 de los expertos enrutados (12 032 expertos) frente a logprobs top-64 del profesor BF16 en caché, más un bin explícito de probabilidad de cola residual (`p_tail * log(p_tail / q_tail)`). Las escalas se pliegan en tensores `weight_scale` BF16 estándar en la exportación.

El backbone denso (343 proyecciones lineales: `qkv_proj`, `o_proj`, MLP de las capas densas 0–1 y MLPs de expertos compartidos en las 49 capas) se promueve íntegramente a W8A16-g128. Permanecen en BF16 `embed_tokens`, `lm_head`, los attention sinks y los routers MoE (`mlp.gate`).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking, con parser de razonamiento `glm45` configurable en vLLM.
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser `glm45`.
- Razonamiento matemático (evaluado en GSM8K con modo thinking desactivado).
- Generación de código (el calibrado incluyó código Python).
- Capacidades multilingües parciales: el calibrado incluyó Wikipedia en francés y español, aunque la lista oficial de idiomas no está disponible.
- Decodificación especulativa compatible con `incoai/Flint-DFlash2` (`method: dflash`, 3 tokens especulativos).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo).

## Casos de uso

- **Atención al cliente automatizada:** conversaciones multi-turno con contexto de hasta 262 144 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- **Asistentes de código en producción:** soporta tool calling con parser `glm45` en vLLM, integrable en pipelines de CI/CD para generación y revisión de código.
- **Razonamiento matemático y resolución de problemas:** el modelo mantiene rendimiento en GSM8K (81,6 % en la versión cuantizada, por delante del 80,4 % del BF16 de referencia), adecuado para tareas de cálculo paso a paso.
- **Despliegue en una única GPU de 24 GB:** al ocupar 23,55 GiB de VRAM en vLLM, permite servir el modelo en estaciones de trabajo con RTX 4090 o GPUs de consumo de gama alta, sin infraestructura multi-GPU.
- **Inferencia en GPUs AMD ROCm y memoria unificada:** la model card declara compatibilidad con ROCm y GPUs de memoria unificada; en AMD Strix Halo (Radeon 8060S) se midieron 49,9 tok/s de decode y 2 862 tok/s de prefill con `libstrix`.
- **Agentes multi-paso con decodificación especulativa:** combinando tool calling con `dflash` (`incoai/Flint-DFlash2`, 3 tokens especulativos) se reduce la latencia en flujos agénticos.
- **Procesamiento de documentos largos:** la ventana de 262 144 tokens permite resumir o consultar documentos extensos en una sola pasada.

## Benchmarks y rendimiento

Evaluado en vLLM V1 sobre WikiText-2 retenido (`depth=2048` con `<bos>`) frente al BF16 de referencia `RecursiveSI/flint-v1.1`, más GSM8K emparejado con decodificación greedy (`n=250`, thinking desactivado):

| Checkpoint | Disco | VRAM (vLLM) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 vs BF16 (↑) | PPL vs BF16 (`7.053`) | GSM8K emparejado (`n=250`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `RecursiveSI/flint-v1.1` (BF16 ref) | 75 GB | 74,9 GiB | 0,00000 | 0,0000 | 100,0 % | 7,053 | 201/250 (80,4 %) |
| `GSQ-W4A16` (v1 baseline) | 22 GB | 22,40 GiB | 0,38489 | 1,6732 | 76,76 % | 6,857 (-2,78 %) | 192/250 (76,8 %) |
| `GSQ-W4A16` (MoE v4) | 25,0 GB | 23,55 GiB | 0,21170 (0,21462 stock) | 0,7449 | 85,99 % | 6,965 (-1,25 %) | 204/250 (81,6 %) |

- GSM8K emparejado: 204/250 (81,6 %) frente a 201/250 (80,4 %) del BF16; McNemar bilateral exacto p = 0,7011.
- v4 frente a v1: BOS-KLD -45,0 %, p95 KLD -55,5 %, coincidencia top-1 +9,23 puntos.
- Verificado en vLLM estándar (`STRIX_DISABLE=all`, KLD 0,21462, sin NaN) y en `libstrix`.
- No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** 23,55 GiB en vLLM para el checkpoint cuantizado; el BF16 de referencia requiere 74,9 GiB.
- **GPU recomendadas:** cualquier GPU NVIDIA de 24 GB o más con soporte Marlin (por ejemplo RTX 4090, A100, H100); GPUs AMD con ROCm; GPUs de memoria unificada.
- **Consumer GPU:** sí, cabe en una GPU de 24 GB (RTX 4090 y similares).
- **Despliegue:** vLLM estándar (NVIDIA Marlin, AMD ROCm, memoria unificada); imagen `ghcr.io/asf0/strix-vllm:latest` para AMD Strix Halo con `libstrix`. No se mencionan otras opciones como llama.cpp, Ollama o TGI.
- **Rendimiento medido:** en AMD Strix Halo (Radeon 8060S), `depth=2048`, 49,9 tok/s de decode (+16,6 % frente a vLLM estándar con 42,8) y 2 862 tok/s de prefill (2,02× frente a 1 415 de vLLM estándar). Con flags `--attention-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`, y opcionalmente `STRIX_ENABLE=moe_w4a16_decode`.
- **Decodificación especulativa:** compatible con `incoai/Flint-DFlash2` y `num_speculative_tokens=3`.

## Comparativa con modelos similares

| Modelo | Tipo | Disco | VRAM vLLM | BOS-KLD @ 2k | Top-1 vs BF16 | GSM8K (`n=250`) |
|---|---|---:|---:|---:|---:|---:|
| `RecursiveSI/flint-v1.1` (BF16) | Referencia | 75 GB | 74,9 GiB | 0,00000 | 100,0 % | 201/250 (80,4 %) |
| `GSQ-W4A16` v1 | Cuantizado | 22 GB | 22,40 GiB | 0,38489 | 76,76 % | 192/250 (76,8 %) |
| `asf0/flint-v1.1-GSQ-W4A16` MoE v4 | Cuantizado | 25,0 GB | 23,55 GiB | 0,21170 | 85,99 % | 204/250 (81,6 %) |

No se dispone de información sobre modelos externos comparables de otros autores en la documentación proporcionada; la comparativa se limita a las tres variantes de la misma familia. Todos comparten licencia Apache 2.0 y disponibilidad en Hugging Face.

## Limitaciones y advertencias

- **Degradación de fidelidad:** la cuantización introduce divergencia respecto al BF16; BOS-KLD de 0,2117 y coincidencia top-1 del 85,99 %, no del 100 %.
- **Capas sensibles:** las capas MoE L10, L11 y L45 requirieron promoción a W8A16 para limitar el error; el resto de expertos opera a W4A16-g32.
- **Sesgos conocidos:** no disponibles; la model card no documenta sesgos.
- **Riesgo de alucinación:** presente como en cualquier modelo generativo; no se han publicado evaluaciones de factualidad específicas para esta cuantización.
- **Idiomas:** la lista oficial de idiomas soportados no está disponible; el calibrado cubrió inglés, francés y español, pero no se garantiza el rendimiento en otros idiomas.
- **Licencia:** Apache 2.0, que permite uso comercial, pero hereda las condiciones del modelo base `RecursiveSI/flint-v1.1`; conviene revisar la model card del base para restricciones adicionales.
- **Compatibilidad:** solo se menciona despliegue verificado en vLLM y `libstrix`; no hay confirmación de soporte en llama.cpp, Ollama u otros runners.
- **Recuento de parámetros no verificado:** el tamaño del repo (25,0 GB) no debe usarse para inferir el número de parámetros del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/flint-v1.1-GSQ-W4A16
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Decodificador especulativo: https://huggingface.co/incoai/Flint-DFlash2
- Repositorio `libstrix`: https://github.com/asf0/libstrix
- Imagen de contenedor para AMD Strix Halo: ghcr.io/asf0/strix-vllm:latest
