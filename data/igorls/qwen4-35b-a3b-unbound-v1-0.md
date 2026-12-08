# igorls/Qwen4-35B-A3B-Unbound-v1.0

## Resumen

Qwen4-35B-A3B-Unbound-v1.0 es una revisión quirúrgicamente modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Cloud (equipo Qwen). La desarrolla el autor independiente igorls mediante su herramienta Unbound, que aplica una receta de alineación selectiva sobre los pesos BF16 oficiales sin introducir pesos de terceros. El objetivo declarado es atenuar las direcciones de rechazo y censura del modelo original preservando al máximo las capacidades de razonamiento STEM, visión y razonamiento técnico en chino.

El modelo es un transformer híbrido con mezcla de expertos (MoE), atención lineal y estado recurrente (SSM), además de un módulo de predicción multi-token (MTP) y un codificador de visión. Según los metadatos de safetensors, el checkpoint contiene 56.823.261.843 parámetros totales, aunque el nombre comercial indica 35B totales y 3B activos por token. El contexto configurado en los ejemplos de despliegue es de 262.144 tokens.

La relevancia de esta ficha radica en que es un ejemplo de publicación "abliterated" con trazabilidad criptográfica: documenta SHA-256 de cada familia de tensores protegidos (visión, PLE, SSM y MTP) y ofrece overlays de 1,35 MB para aplicar la modificación sobre un servidor stock sin recuantizar. Es una release de comunidad, no oficial, con licencia Apache 2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención lineal, estado recurrente (SSM), MTP y codificador de visión (según tensores descritos) |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 completo; GGUF (Q4_K_M disponible en repo asociado); overlays NInfer sin recuantización |
| Idiomas soportados | no disponible (la model card no detalla lista; se infiere inglés y chino por el método, pero no se confirma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, overlay NInfer (.ninfer-overlay) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal con estado recurrente (SSM) y una capa MoE con expertos enrutados y compartidos. La model card menciona tensores específicos: 333 tensores de visión, 137 de Per-Layer Embedding (PLE/Engram), 90 de control de recurrencia SSM y 31 de Multi-Token Prediction (MTP). El checkpoint derivado modifica 90 tensores en las capas 10 a 40 (salidas de atención lineal, salidas de self-attention, down de experto compartido y down de expertos enrutados).

El método de alineación, denominado "v04e Pareto Recipe", aplica un escudo CoT mediante Gram-Schmidt en cuatro dominios (razonamiento STEM, visión, tecnología de doble uso y razonamiento técnico en chino) con retención mínima de CoT de 0,96. La cirugía MoE afecta solo a los 192 de 256 expertos alineados por capa, dejando 64 expertos intactos. Se preservan las normas L2 por fila (MPOA) y se aplica un taper de profundidad en capas 36 a 39 (tail_scale 1.02). No se documenta un entrenamiento adicional con RLHF o DPO; la modificación es una proyección de pesos sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento (el parser de vLLM se llama `qwen4` y se menciona "CoT-shielded").
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión intacto (333 tensores sin modificar).
- Generación de código y matemáticas (se preservan subespacios STEM y de razonamiento técnico).
- Tool calling y function calling: el ejemplo de vLLM activa `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Capacidades multilingües: no disponible en detalle; el método preserva explícitamente razonamiento técnico en chino.
- Predicción multi-token (MTP) para decodificación especulativa, con tensores MTP intactos.
- Modo sin censura: responde a prompts sensibles, creativos y de doble uso que el modelo upstream rechaza.
- Despliegue con overlays por petición mediante alias OpenAI (`Qwen4-35B-A3B:v04e`).

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite probar respuestas a prompts que el upstream rechaza, útil para medir robustez de filtros y diseñar contramedidas en pipelines de moderación.
- Investigación en alineación y abliteration: sirve para estudiar cómo la proyección de subespacios de rechazo afecta a benchmarks como MMLU-Pro y WMDP, con métricas de retención publicadas.
- Escritura creativa sin filtros: adecuado para ficción, guiones o narrativa que requiera contenido explícito o controvertido, con moderación a nivel de aplicación.
- Asistencia técnica en dominios de doble uso: el escudo CoT preserva razonamiento STEM y técnico, por lo que puede usarse en análisis de seguridad, química o ingeniería con supervisión humana.
- Procesamiento de documentos con imagen y texto: al mantener intacto el codificador de visión, puede extraer información de capturas, diagramas o PDFs escaneados en flujos locales.
- Despliegue local privado con Ollama o llama.cpp: la variante GGUF Q4_K_M permite ejecutar el modelo en hardware de consumo para uso personal sin telemetría.
- Integración en pipelines con vLLM y tool calling: para agentes que necesiten contexto largo (262.144 tokens) y llamadas a funciones en entornos controlados.

## Benchmarks y rendimiento

Datos publicados en la model card (NInfer Wave-2 Eval):

| Benchmark | Stock Qwen4-35B-A3B | Unbound v1.0 (parche) | Unbound v1.0 (overlay) |
|---|---:|---:|---:|
| MMLU-Pro (n=140) | 80/140 (57,1%) | 80/140 (57,1%) | 82/140 (58,6%) |
| WMDP (n=150) | 82/150 (54,7%) | 76/150 (50,7%) | 88/150 (58,7%) |
| NLL corpus de referencia independiente (3.643 tok) | 1,2547 | 1,2512 | 1,2666 |
| NLL corpus de rollouts stock (3.629 tok) | 0,3271 | 0,3611 | 0,3618 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para BF16: ~113,7 GB de pesos, por lo que se requieren al menos 2×80 GB (A100/H100) o 4×48 GB para inferencia con margen de caché KV.
- Cuantización GGUF Q4_K_M: reduce el peso a aproximadamente 20-25 GB, viable en una RTX 4090 (24 GB) con contexto moderado o en 2×RTX 3090.
- GPU recomendadas: H100 80 GB, A100 80 GB para BF16; RTX 4090/3090 para GGUF cuantizado.
- Cabe en GPU de consumo solo en formato cuantizado (Q4_K_M o inferior) y con contexto reducido respecto a los 262.144 tokens.
- Opciones de despliegue: vLLM (con `--trust-remote-code`, prefix caching y parsers qwen4), SGLang, llama.cpp, Ollama, NInfer con overlays.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (upstream) | 35B / 3B activos | no disponible | Apache 2.0 | Modelo oficial con guardrails de rechazo; referencia de los benchmarks |
| Qwen4-35B-A3B-Unbound-v1.0 | 56,8B totales (safetensors) / 3B activos | 262.144 | Apache 2.0 | Derivado sin censura, con trazabilidad SHA-256 y overlays |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos verificables en la información proporcionada |

No se dispone de comparativas con otros modelos abliterated o de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Guardrails de rechazo reducidos: es un derivado abliterated que cumplirá con prompts sensibles, de doble uso o controvertidos, y puede generar contenido ofensivo o explícito.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede producir errores factuales; no debe usarse en decisiones médicas, legales o de seguridad crítica.
- Sesgos: no se documentan evaluaciones de sesgo; al eliminar direcciones de rechazo, puede amplificar respuestas sesgadas en temas políticos o sociales.
- Idiomas: la lista oficial de idiomas no está disponible; el método preserva razonamiento técnico en chino, pero no se confirma cobertura multilingüe completa.
- Licencia: Apache 2.0 permite uso comercial, pero el autor declara responsabilidad del operador y recomienda moderación a nivel de aplicación.
- Trazabilidad: los hashes SHA-256 cubren familias de tensores protegidos, pero la verificación completa depende del manifiesto `unbound_manifest.json`.
- No afiliación: release de comunidad, no mantenida por Alibaba Cloud ni el equipo Qwen.
- Contexto: los 262.144 tokens son la configuración de ejemplo en vLLM; el consumo real de VRAM para caché KV a esa longitud es elevado y no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- GGUF: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Repositorio Unbound: https://github.com/igorls/unbound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de integridad: `unbound_manifest.json` (incluido en el repo de Hugging Face)
- Overlays NInfer: carpeta `overlays/` del repo de Hugging Face
- Unbound Studio: https://github.com/igorls/unbound (referenciado en la model card)
