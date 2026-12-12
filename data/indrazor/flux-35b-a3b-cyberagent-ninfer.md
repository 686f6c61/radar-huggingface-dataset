# indrazor/Flux-35B-A3B-CyberAgent-NInfer

## Resumen

Flux-35B-A3B-CyberAgent-NInfer es un artefacto nativo de un solo archivo (dividido en dos piezas por el límite de 32 GB del conversor) generado con NInfer v3 a partir del modelo j4n4/Flux-35B-A3B-CyberAgent, un fine-tune de ciberseguridad y operaciones red-team/blue-team con capacidades de tool calling. El autor del artefacto, indrazor, lo ha convertido específicamente para NInfer-volta, el port `sm_70` de NInfer que permite ejecutar el modelo en una única Tesla V100 de 32 GB, hardware sin tensor cores de FP4 ni FP8.

El modelo base hereda la arquitectura nativa `Qwen4MoeForCausalLM`: 40 capas híbridas que combinan Gated DeltaNet (30 capas) con Qwen Sparse Attention (10 capas), residuales gated de 4 flujos, 256 expertos enrutados con top-8 (unos 3B parámetros activos sobre 35B totales), una tabla PLE de n-gramas de 10M filas y 20B parámetros, un encoder de visión de 27 capas, MTP nativo de 1 capa y un drafter DFlash2 causal de ventana deslizante de 5 capas.

La relevancia de este artefacto es doble: por un lado, demuestra que es posible servir un modelo MoE multimodal de 35B con decodificación especulativa y contexto de 32K en GPUs Volta mediante cuantización mixta agresiva (nvfp4 para expertos, fp8 para lineales, nf4 para la tabla PLE); por otro, ofrece un empaquetado autocontenido con licencia Apache-2.0 orientado a investigación de vulnerabilidades, ejercicios de red-team y respuesta a incidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM: 40 capas híbridas (30 Gated DeltaNet + 10 Qwen Sparse Attention), residuales gated de 4 flujos, MoE con 256 expertos enrutados (top-8), MTP nativo de 1 capa, encoder de visión de 27 capas, drafter DFlash2 de 5 capas |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (top-8 sobre 256 expertos) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de servicio (`--max-context 32768`); pool de contexto de ~737K tokens FP8 KV en dispositivo |
| Tipos de cuantizacion | nvfp4 (expertos enrutados), fp8_e4m3fn (lineales GDN/QSA/HC/shared-expert/MTP, embedding, head), nf4_g16_e4m3fn (tabla PLE), q8_g32_fp16 (drafter), q4/q5/q6_g64_fp16 (encoder de visión), bf16/fp32/int32 (norms, routers, controles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (artefacto nativo NInfer v3, dividido en dos archivos: `flux_35b_a3b_cyberagent.ninfer` y `.part-0001`) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune LoRA en BF16 (r=32, 250 módulos lineales del tronco) sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es un Qwen4 con ablación direccional de rango 2. La arquitectura nativa combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), lo que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación exacta en una fracción de las capas. El componente MoE enruta cada token a 8 de 256 expertos, activando aproximadamente 3B parámetros por token.

El artefacto NInfer no modifica los pesos codificados respecto a la receta `qwen4_35b_a3b`; la única diferencia es la receta `qwen4_35b_a3b_a16`, que establece permisos de activación `A16Only` en lugar de `AllowA4`. Esta decisión se justifica porque la V100 (`sm_70`) carece de tensor cores FP4/FP8, de modo que la ruta W4A4 que habilitaría `AllowA4` es inalcanzable, y además `AllowA4` requiere artefactos de calibración offline que esta conversión no incluye. El artefacto incorpora decodificación especulativa mediante el drafter DFlash2 (ventana deslizante W=2048), con 7 tokens de borrador por paso y cabeza de propuesta completa.

## Capacidades

- Generación de texto conversacional multi-turno con modo dual: modo directo rápido (`reasoning_effort: "off"`) y modo de razonamiento profundo (`reasoning_effort: "high"`, por defecto), con presets `off`/`low`/`high`/`xhigh`.
- Tool calling y function calling nativo, orientado a flujos de agentes y razonamiento multi-paso.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`) mediante encoder ViT de 27 capas y procesadores de imagen y vídeo incluidos como recursos.
- Especialización en ciberseguridad: casos de red-team, blue-team, análisis de vulnerabilidades, respuesta a incidentes y CTFs.
- Decodificación especulativa integrada (DFlash2) y MTP nativo para acelerar la generación.
- Etiquetas think para modo de razonamiento, con preservación opcional mediante `--preserve-thinking`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Pentesting autorizado: el modelo puede generar y razonar sobre payloads, técnicas de explotación y vectores de ataque dentro de un alcance escrito de autorización, apoyándose en su modo de razonamiento profundo para encadenar pasos.
- Ejercicios red-team/blue-team: simulación de adversario y generación de hipótesis de detección, con soporte de tool calling para integrarse en plataformas de simulación que expongan acciones como funciones.
- Investigación de vulnerabilidades: análisis de código y descripción de CWEs con contexto de hasta 32K tokens, suficiente para módulos y trazas relevantes.
- Respuesta a incidentes: resumen y correlación de evidencia multi-turno con contexto largo, usando el pool de ~737K tokens FP8 KV para mantener historiales extensos en una sola sesión.
- CTFs y formación en seguridad: asistente interactivo en modo directo rápido para iterar sobre retos, con latencia de decodificación de ~188 tok/s en V100.
- Automatización de triaje de alertas: integración como backend de agente con tool calling para consultar SIEM, enriquecer IOCs y proponer acciones, desplegado con `ninfer-serve` sobre V100 existentes en el entorno.
- Análisis de capturas y documentos con imágenes: al ser multimodal, puede procesar diagramas de red o capturas de pantalla junto con texto, con un presupuesto de memoria de visión configurable (`--vision-memory-budget 1GiB`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia en el host de conversión (V100-32GB, relojes de fábrica, límite de 180 W, contexto 32K, CUDA graph, DFlash2 K=7, visión activada):

| Carga de trabajo | Resultado |
|---|---|
| Decodificación, prompt corto, 400 tokens generados | 188,4 tok/s mediana (3 ejecuciones) |
| Prefill, prompt de ~9,9K tokens | 4.204 tok/s |
| Decodificación tras prefill de 8K, 400 tokens | 186,6 tok/s |
| Aceptación del borrador DFlash2 | 253–266 / 649–700 (~39%) |
| Pesos residentes | 20,2 GiB |
| Pool de contexto | 9,22 GiB en dispositivo, ~737K tokens KV en FP8 |
| Carga en frío hasta listo | ~5 min 50 s (incluye calibración de CUDA graph) |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,2 GiB de pesos residentes más 9,22 GiB de pool de contexto en la configuración de referencia, lo que encaja en una única GPU de 32 GB.
- GPU recomendada: Tesla V100 de 32 GB (`sm_70`), único hardware soportado por NInfer-volta según la model card. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el artefacto está pensado para Volta profesional y no se indica compatibilidad con GPUs consumer.
- Despliegue: compilar NInfer-volta con el preset `v100-release` y servir con `apps/ninfer-serve`. Bajo Podman o Docker requiere `--security-opt seccomp=unconfined` (io_uring) y `--ulimit memlock=-1:-1` (pinning del contexto en host de 8,56 GiB). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 188,4 tok/s de decodificación en prompt corto y 4.204 tok/s de prefill a ~9,9K tokens en la configuración medida; concurrencia máxima 1 en el ejemplo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el modelo base j4n4/Flux-35B-A3B-CyberAgent y su predecesor OpenUncensored/Qwen4-35B-A3B-Uncensored comparten arquitectura y tamaño, pero no se aportan cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente autorizado: la model card restringe el uso a pentesting autorizado, ejercicios red/blue-team, investigación de vulnerabilidades, CTFs, respuesta a incidentes y formación en seguridad; el usuario es responsable del cumplimiento legal y del alcance de la autorización escrita.
- El modelo base es un fine-tune "uncensored" con ablación direccional, lo que implica mayor probabilidad de generar contenido sensible o dañino sin rechazo; requiere mitigaciones adicionales en producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error en la información disponible.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- Contexto máximo configurado de 32.768 tokens en el ejemplo; superarlo excede la configuración de referencia.
- Dependencia de hardware muy específica (V100 `sm_70` y NInfer-volta); no es portable a otros runtimes ni GPUs sin reconversión.
- El artefacto está dividido en dos archivos y el loader debe recibir solo la ruta de entrada, manteniendo ambos en el mismo directorio; el incumplimiento provoca fallo de carga.
- Concurrencia máxima 1 en la configuración medida, lo que limita el throughput agregado en despliegues multiusuario.
- Carga en frío de casi 6 minutos, incompatible con escalado horizontal rápido sin instancias precalentadas.
- Bajo contenedores requiere flags no evidentes (seccomp y memlock); su omisión produce errores poco informativos.
- Licencia Apache-2.0 permite uso comercial, pero las restricciones de uso de la model card y la naturaleza del fine-tune deben evaluarse jurídicamente antes de producción.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/indrazor/Flux-35B-A3B-CyberAgent-NInfer
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Modelo upstream del base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio NInfer-volta: https://github.com/drcain1/ninfer-volta
- Instrucciones de compilación: https://github.com/drcain1/ninfer-volta#build
