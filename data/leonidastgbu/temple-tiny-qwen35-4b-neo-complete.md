# LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete

## Resumen

Temple-Tiny-Qwen35-4B-Neo-Complete es un paquete de publicación autocontenido de un modelo de generación de texto de 4.205.751.296 parámetros, derivado de la arquitectura Qwen3_5ForCausalLM y empaquetado por el usuario LeonidasTGBU el 25 de diciembre de 2026. Se distribuye como un "bundle" que incluye los pesos en precisión bfloat16 (un único shard safetensors de 7,83 GiB), parches de motor de inferencia para vLLM, kernels de cuantización de 5 trits (H-Tern) y sidecars de "engram" con cartuchos Cuckoo.

El modelo resuelve la necesidad de un checkpoint pequeño, desplegable en una sola GPU consumer o incluso en CPU con memoria DDR5, con artefactos de cuantización y una integración de serving ya empaquetada. La arquitectura es un transformer denso de 32 capas, dimensión oculta 2560, 16 cabezas de atención y 4 cabezas KV (GQA), sin mezcla de expertos.

Es relevante porque incluye recibos de evaluación verificados (IFEval y GSM8K) y una estimación de roofline de serving que permite anticipar el rendimiento antes de desplegar. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, lo que limita su uso en producción sin una revisión legal adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3_5ForCausalLM), 32 capas, GQA con 16 cabezas y 4 KV heads |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso, sin MoE) |
| Longitud de contexto | 204.800 tokens (según el recibo de roofline; configuración recomendada en vLLM: 16.384) |
| Tipos de cuantizacion | H-Tern de 5 trits (artefactos incluidos en `htern/` y kernel `packed_5trit_kernel.py`); no se detallan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16, un shard de 7,83 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la familia Qwen3_5 con un transformer denso de 32 capas y dimensión oculta de 2560, 16 cabezas de atención, 4 cabezas KV (GQA con head_dim de 256) y 0 expertos. El tamaño del repo es de 9,5 GB frente a los 7,83 GiB del shard de pesos, lo que indica que el resto del espacio lo ocupan los parches de motor, kernels de cuantización, sidecars y manifiesto de integridad.

El paquete incluye dos componentes de "engram" separados: un sidecar Quad/Tri-Donor con `base_nll=3.378386`, `true_engram_nll=3.236585` y `shuffled_hash_nll=3.380177`, y un cartucho Cuckoo v2 con `base_nll=2.898826`, `plugged_nll=0.314448` y `nll_gain=2.584378`. También incorpora artefactos cuantizados H-Tern de 5 trits y el kernel `packed_5trit_kernel.py`. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (task: text-generation, pipeline: text-generation).
- Seguimiento de instrucciones según el recibo de IFEval (prompt_level_strict_acc de 0,717 y loose de 0,750 sobre 541 muestras).
- Razonamiento matemático con resultados en GSM8K (exact_match flexible-extract de 0,823 sobre 1319 muestras; strict-match de 0,014, lo que sugiere un formato de salida que requiere extracción flexible).
- Compatibilidad con endpoints de la librería transformers y vLLM con `temple_vllm_plugin`.
- Soporte de cuantización de 5 trits mediante kernel empaquetado.
- Sidecars de "engram" con ganancia de NLL medible para rescoring.
- Tool calling, agentes, multilingüismo, visión y audio: no disponible en la información proporcionada.

## Casos de uso

- **Servicio de chat conversacional en una sola GPU**: el modelo cabe en bfloat16 (7,83 GiB de pesos) y el plugin de vLLM permite servir con `--max-model-len 16384` y `--gpu-memory-utilization 0.85` en una RTX 3090. La ventana de 16K cubre conversaciones multi-turno de varias decenas de mensajes.
- **Generación de texto en servidores sin GPU**: los recibos de roofline estiman un techo de 9,4 tps en DDR5 y 5,4 tps en DDR4 a 32K de contexto, lo que permite desplegar como alternativa basada en CPU para cargas blandas.
- **Evaluación de capacidades con sidecars "engram"**: los cartuchos Cuckoo y Quad registran ganancias de NLL (`nll_gain=2.584378`), útiles como capa de rescoring o filtrado de salidas en pipelines de generación con verificación.
- **Cuantización de 5 trits para dispositivos con memoria limitada**: el kernel `packed_5trit_kernel.py` y los artefactos `htern/` permiten generar variantes cuantizadas para reducir huella de memoria en despliegues con poca VRAM.
- **Prototipado rápido de pipelines transformers**: la llamada estándar con `trust_remote_code=True` y `device_map="auto"` permite integrar el modelo en una libreta o script sin configuración específica del plugin de vLLM.
- **Investigación sobre mecanismos de memoria externa**: el bundle expone NLL base vs. NLL con engram enchufado, lo que facilita validar experimentos de aumentación de memoria en modelos de 4B.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (541 muestras) | prompt_level_strict_acc | 0,717 |
| IFEval | prompt_level_loose_acc | 0,750 |
| IFEval | inst_level_strict_acc | 0,787 |
| IFEval | inst_level_loose_acc | 0,815 |
| GSM8K (1319 muestras, 5-shot) | exact_match strict-match | 0,014 |
| GSM8K | exact_match flexible-extract | 0,823 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

En cuanto a roofline (RTX 3090, bfloat16): a 4096 de contexto el techo es de 109,5 tps; a 32768 baja a 98,7 tps; a 204800 cae drásticamente (el valor exacto no aparece en el recorte). En CPU, el techo a 32K es de 9,4 tps en DDR5 y 5,4 tps en DDR4.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los pesos ocupan 7,83 GiB más el espacio de KV cache (32 KiB por token). Para 16K de contexto, sumar unos 512 MiB de KV.
- GPU recomendadas: RTX 3090 (referencia del recibo de roofline) con techo de ~98 tps a 32K; cualquier GPU con 16 GiB o más de VRAM es apropiada en bfloat16.
- Cabe en consumer GPU: sí, en RTX 3090, RTX 4080/4090 y GPUs con ≥16 GiB. En 12 GiB requeriría cuantización o contexto reducido.
- Despliegue: vLLM con el plugin `engine_patches/temple_vllm_plugin`; transformers con `trust_remote_code=True`. La información no menciona soporte de llama.cpp, Ollama, TGI.
- Latencia y throughput: techos estimados de 98–109 tps en RTX 3090, 9,4 tps en DDR5 (32K) y 5,4 tps en DDR4 (32K). Las mediciones reales frente al techo están en 0,39–0,77, es decir, operación entre el 39% y el 77% de la roofline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Tiny-Qwen35-4B-Neo-Complete | 4,2 B | 204.800 (roofline) / 16.384 recomendado en vLLM | no disponible | Hugging Face, 0 descargas |
| Qwen3 4B (referencia nominal de la familia qwen3_5) | ~4 B | no disponible | no disponible | no disponible |
| Llama 3.2 3B | 3,2 B | 128K | Llama 3.2 Community License | Hugging Face |
| Phi-3.5 Mini | 3,8 B | 128K | MIT | Hugging Face |

Los datos de los modelos comparativos son valores de referencia conocidos de la industria; no están en la información proporcionada y se incluyen solo como contexto. El modelo analizado no declara licencia ni idiomas, y no hay benchmarks comparativos directos con los alternativos en el bundle.

## Limitaciones y advertencias

- **Licencia no disponible**: no se puede confirmar el uso comercial ni la redistribución; requiere contacto con el autor antes de cualquier despliegue en producción.
- **Idiomas no declarados**: solo hay evidencia de inglés en los benchmarks (IFEval, GSM8K); no hay evaluación multilingüe.
- **GSM8K strict-match anormalmente bajo (0,014)**: aunque flexible-extract alcanza 0,823, el formato de salida no cumple con el patrón estricto, lo que puede exigir postprocesado.
- **Modelo sin tracción**: 0 descargas y 0 likes en el momento de la consulta, sin versión previa conocida.
- **Trust remote code**: la carga exige `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de producción.
- **Kernels y sidecars incluidos**: el bundle incorpora código Python personalizado (plugin de vLLM, kernel de 5 trits, cartuchos) sin pruebas externas publicadas; requiere revisión de seguridad.
- **Riesgo de alucinación**: no hay información sobre alineación (RLHF/DPO); el recibo de IFEval moderado (0,717 strict) sugiere adherencia razonable a instrucciones, pero no garantiza precisión factual.
- **Rendimiento real por debajo de la roofline**: las ratios medidas (0,39–0,77) indican que la implementación no exprime el hardware al máximo.
- **Contexto largo**: los techos a 204.800 se hunden; no se recomienda superar 16.384 sin validación empírica.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
