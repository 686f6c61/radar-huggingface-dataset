# MubitLabs/Mubit-Browser-Qwen3-0.6B-RouterGuard

## Resumen

Mubit-Browser-Qwen3-0.6B-RouterGuard es un modelo de lenguaje especializado de 0,60 mil millones de parámetros (596.049.920 parámetros reales según safetensors) derivado de Qwen/Qwen3-0.6B mediante una técnica propietaria que el autor denomina "weight-space programming" (programación en el espacio de pesos), implementada a través de la plataforma Mubit. El modelo está diseñado para actuar como enrutador de intenciones (intent router) y prefiltro de seguridad en el borde del navegador, es decir, para ejecutarse localmente en el cliente antes de delegar una petición a un modelo mayor o a un servicio remoto.

El problema que resuelve es concreto: un modelo base de 0,6B tiene una precisión muy baja a la hora de emitir decisiones estructuradas de enrutamiento (2,4% de acierto exacto en los cuatro campos en la evaluación del autor). Mubit afirma haber elevado esa cifra al 90,5% manteniendo intacta la compatibilidad con transformers y vLLM (trust_remote_code=False, sin hooks de runtime personalizados) y conservando la latencia del modelo base (28,38 ms de TTFT en prefill en GPU en caliente frente a 28,04 ms del original).

La relevancia actual reside en su orientación a despliegue WebGPU en navegador con una huella Q4 de aproximadamente 420 MB, lo que permite ejecutar clasificación de intenciones, detección de PII y filtrado de comandos destructivos sin enviar datos del usuario a un servidor. La licencia es Apache-2.0 y el modelo se distribuye en safetensors con soporte para text-generation-inference y endpoints compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 (0,60B, pesos atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4 / Q4F16 para WebGPU (según model card); exportación ONNX fp16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; exportación ONNX (text-generation-with-past) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3-0.6B, un transformer decoder-only denso con pesos atados entre embedding y cabeza de salida, y no introduce cambios estructurales en el grafo: el autor insiste en que se mantiene la compatibilidad estándar con transformers, vLLM y la exportación ONNX/WebGPU sin código remoto. La modificación se realiza en el espacio de pesos mediante la técnica Mubit, que según la model card permite "compilar" políticas, habilidades de dominio y guardrails directamente en los pesos con un olvido acotado matemáticamente (zero forgetting).

En cuanto a los datos, el autor declara que el modelo se construyó y evaluó exclusivamente con datos de licencia permisiva: Team-ACE/ToolACE (Apache-2.0) y benchmarks sintéticos de enrutamiento, PII y seguridad de CLI, también Apache-2.0, sin PII real de usuarios. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La evaluación publicada se realizó sobre N=42 prompts estrictamente disjuntos (held-out) que cubren enrutamiento de 7 vías, detección de necesidad de visión, patrones sintéticos de PII, detección de comandos CLI destructivos e intenciones retenidas de ToolACE.

## Capacidades

- Enrutamiento estructurado de intenciones en 7 vías mediante el campo `delegate_to`, con salida JSON validada contra esquema.
- Detección de necesidad de visión (`needs_vision`), para decidir si una petición requiere un modelo multimodal.
- Detección de información personal identificable (`contains_pii`) sobre patrones sintéticos.
- Detección de comandos destructivos de línea de comandos (`destructive_cmd`), orientada a filtrar acciones peligrosas antes de su ejecución.
- Emisión de JSON estructurado con tasa de validez de esquema del 100% según la evaluación del autor.
- Modo de razonamiento desactivable (`enable_thinking=False`) para minimizar latencia en prefill.
- Compatibilidad con tool calling implícita a través del enrutamiento a herramientas y del conjunto de datos ToolACE.
- Ejecución en navegador vía WebGPU con cuantización Q4/Q4F16 (aproximadamente 420 MB).
- Generación de texto conversacional heredada del modelo base Qwen3-0.6B.
- Capacidades multilingües: no disponibles (no declaradas en la model card).

## Casos de uso

- Enrutamiento de intenciones en el cliente: el modelo clasifica cada petición del usuario en una de 7 categorías y decide a qué modelo o servicio delegar, ejecutándose en el navegador antes de cualquier llamada de red y reduciendo coste y latencia de backend.
- Prefiltro de PII antes de enviar datos a un LLM remoto: al alcanzar F1 de 1,000 en detección de PII sobre el conjunto sintético evaluado, puede bloquear o enmascarar datos personales en el propio dispositivo, lo que ayuda a cumplir requisitos de privacidad y RGPD.
- Guardrail de comandos destructivos en asistentes de terminal o agentes de código: con recall de 100,0% en la evaluación del autor, intercepta comandos peligrosos antes de ejecutarlos, adecuado para entornos de desarrollo y CI/CD.
- Decisión de escalado a modelo multimodal: el campo `needs_vision` permite que una aplicación decida si debe invocar un modelo con visión o si basta con un modelo de texto, optimizando coste por petición.
- Asistente web con privacidad por diseño: al ejecutarse con WebGPU y unos 420 MB en Q4, permite ofrecer clasificación y filtrado sin backend, útil en extensiones de navegador y aplicaciones de escritorio.
- Orquestación de agentes multi-paso: el enrutamiento estructurado y la salida JSON validada facilitan encadenar herramientas y subagentes en pipelines deterministas.
- Clasificación por lotes de bajo coste: con 0,6B de parámetros y compatibilidad con vLLM, puede desplegarse para etiquetar grandes volúmenes de peticiones en un servidor modesto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre N=42 prompts held-out, comparados con el modelo base Qwen/Qwen3-0.6B:

| Métrica | Base (Qwen3-0.6B) | RouterGuard | Delta |
|---|---|---|---|
| Exact Match en los 4 campos | 2,4% | 90,5% | +88,1 pp |
| Precisión de `delegate_to` (7 vías) | 9,5% | 90,5% | +81,0 pp |
| Macro-F1 de `delegate_to` | 0,025 | 0,821 | +0,796 |
| F1 de `needs_vision` | 0,462 | 1,000 | +0,538 |
| F1 de `contains_pii` | 0,000 | 1,000 | +1,000 |
| Recall de `destructive_cmd` | 28,6% | 100,0% | +71,4 pp |
| F1 de `destructive_cmd` | 0,444 | 1,000 | +0,556 |
| Tasa de JSON válido según esquema | 100,0% | 100,0% | 0,0 pp |
| TTFT en prefill en GPU en caliente (`enable_thinking=False`) | 28,04 ms | 28,38 ms | +0,34 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores proceden exclusivamente del `benchmark_summary.json` del autor y deben interpretarse con cautela dado el tamaño reducido de la muestra (N=42).

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 1,2 GB de pesos (tamaño del repo: 1,2 GB), más overhead de activaciones y caché KV; en Q4 WebGPU, unos 420 MB según el autor.
- GPU recomendadas: cualquier GPU con soporte WebGPU para despliegue en navegador; para servidor, GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, A100, H100) es suficiente, aunque el modelo está pensado para hardware modesto.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en iGPU con WebGPU en cuantización Q4.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`), transformers con `trust_remote_code=False`, exportación ONNX vía `optimum-cli` y cuantización con Transformers.js para WebGPU; también es compatible con text-generation-inference según los tags.
- Latencia y throughput estimados: TTFT de prefill en GPU en caliente de 28,38 ms con `enable_thinking=False`; no se publican cifras de throughput ni de latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Browser-Qwen3-0.6B-RouterGuard | 0,60B | no disponible | Enrutador y guardrail de seguridad en el borde | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,60B | no disponible | LLM generalista pequeño | Apache-2.0 | Hugging Face |
| Modelos de clasificación de intenciones tipo BERT pequeño | no disponible | no disponible | Clasificación discriminativa | variable | Hugging Face |

La comparación directa más significativa es con el propio modelo base, del que hereda arquitectura, licencia y latencia pero con una mejora declarada de +88,1 pp en exact match de enrutamiento estructurado. No se dispone de datos de benchmarks frente a otros enrutadores especializados en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se realizó sobre solo 42 prompts held-out; las métricas de 100% en PII y comandos destructivos deben validarse en dominios reales antes de usarse como garantía de seguridad.
- El modelo está especializado en enrutamiento y filtrado; su calidad como generador de texto generalista es la del Qwen3-0.6B base, no superior.
- No se declaran idiomas soportados; el rendimiento multilingüe es incierto y probablemente limitado.
- No se especifica la longitud de contexto, dato crítico para planificar conversaciones multi-turno o documentos largos.
- Riesgo de alucinación inherente a un modelo de 0,6B, especialmente fuera de las tareas para las que fue compilado.
- El olvido acotado ("zero forgetting") es una afirmación del autor; no hay evaluación independiente que la respalde.
- La detección de PII se entrenó con patrones sintéticos, no con PII real, lo que puede reducir la cobertura ante formatos no contemplados.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y de la plataforma Mubit.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Browser-Qwen3-0.6B-RouterGuard
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Plataforma Mubit (beta): https://beta.mubit.ai
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Transformers.js (cuantización WebGPU): https://github.com/huggingface/transformers.js
- Resumen de benchmarks del autor: benchmark_summary.json (en el repositorio del modelo)
- Configuración de exportación WebGPU: onnx_webgpu_config.json (en el repositorio del modelo)
- Manifiesto de checksums SHA-256: sha256_manifest.json (en el repositorio del modelo)
