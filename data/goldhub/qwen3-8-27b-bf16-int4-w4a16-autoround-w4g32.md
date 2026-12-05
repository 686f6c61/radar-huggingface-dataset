# goldhub/Qwen3.8-27B-BF16-INT4-W4A16-AutoRound-W4G32

## Resumen

Qwen3.8-27B-INT4-W4A16-AutoRound es una versión cuantizada a 4 bits del modelo multimodal Qwen3.8-27B, publicada por el usuario goldhub sobre la arquitectura base del equipo Qwen. El modelo conserva las capacidades de visión y vídeo del original (procesa texto, imagen y vídeo de forma nativa) y mantiene la ventana de contexto de hasta 256K tokens. La cuantización se ha realizado con AutoRound v0.15.0 en esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), con tamaño de grupo 32 y calibración de 1000 iteraciones, preservando en FP16/BF16 las capas críticas (encoder visual, proyecciones `linear_attn` y embeddings) para evitar degradación multimodal y colapso de la atención.

El resultado es un checkpoint de aproximadamente 28,3 GB que, según el autor, cabe en configuraciones de 2x RTX 3090 (24 GB) con tensor-parallel de 2, y que mantiene soporte de Multi-Token Prediction (MTP) para acelerar la inferencia. El autor reporta una velocidad de generación de aproximadamente 56,6 tok/s en hardware de consumo.

La relevancia actual del modelo radica en que permite ejecutar localmente un VLM de gran contexto con calidad cercana al original, a costa de un peso mayor que un INT4 convencional (el autor indica que un INT4 estándar rondaría 15-18 GB, mientras que este repo ocupa ~27 GB). El modelo se presenta además con un alineamiento "semi-uncensored" que elimina rechazos corporativos, lo que tiene implicaciones importantes para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con atención lineal (`linear_attn`) y Multi-Token Prediction (MTP) |
| Parametros totales | 11.575.659.760 (según safetensors del repo cuantizado); el modelo base se etiqueta como "27B" |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens (`max_position_embeddings: 262144`) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), AutoRound v0.15.0, group size 32, simétrica, 1000 iteraciones; formato `auto_round:auto_gptq` |
| Idiomas soportados | en, zh, ru, uk, el, he |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 28,3 GB; capas críticas en FP16/BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa texto, imagen y vídeo de forma nativa (temporal patch size 2 para vídeo). Incorpora capas de atención lineal (`linear_attn` con proyecciones `in_proj_a/b/qkv/z` y `out_proj`) y soporte de Multi-Token Prediction (MTP), una técnica que permite predecir varios tokens por paso para acelerar la decodificación. La ventana de contexto alcanza 262.144 posiciones.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card sí detalla el proceso de cuantización: AutoRound v0.15.0 con 1000 iteraciones de calibración, esquema W4A16 simétrico con group size 32, y preservación explícita en FP16/BF16 de `embed_tokens`, `model.visual.*` y todas las proyecciones `linear_attn.*`. Esta decisión de diseño explica el tamaño del repo (~27-28 GB frente a los 15-18 GB de un INT4 convencional) y busca mantener la estabilidad en contexto largo y la calidad del encoder visual. El autor describe además un alineamiento "Heretic" o semi-uncensored que elimina los rechazos estándar del modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso con formato paso a paso (el autor reporta resolución de problemas de matemáticas y acertijos con LaTeX).
- Comprensión de imágenes (image-text-to-text) y de vídeo (video-text-to-text) de forma nativa.
- Generación de código: el autor reporta código Python compatible con PEP-8, incluyendo implementaciones optimizadas con análisis de complejidad.
- Contexto largo: síntesis y resumen de documentos extensos hasta 256K tokens.
- Multi-Token Prediction (MTP) para acelerar la generación.
- Capacidades multilingües en inglés, chino, ruso, ucraniano, griego y hebreo.
- Escritura creativa y ensayo filosófico sin filtros de rechazo (alineamiento "semi-uncensored").
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte explícito de agentes: no disponible en la documentación proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes intercaladas: informes técnicos, contratos o papers de cientos de páginas que combinan texto y figuras, aprovechando la ventana de 256K tokens y el encoder visual preservado en FP16.
- Descripción y análisis de vídeo: inspección de clips con patch temporal 2 para resumir escenas, detectar eventos o generar subtítulos descriptivos en pipelines de postproducción.
- Asistente de código local: generación y revisión de código Python en entornos con requisitos de privacidad, desplegado con vLLM o SGLang en 2x RTX 3090.
- Razonamiento matemático y tutoría técnica: resolución de problemas con desarrollo paso a paso y notación LaTeX, útil en herramientas educativas o de validación de cálculos.
- Investigación en alineamiento y seguridad: el carácter "semi-uncensored" lo hace útil para estudiar comportamientos sin rechazo, red teaming y evaluación de sesgos en entornos controlados.
- Procesamiento multilingüe en Europa del Este y Oriente Próximo: atención a usuarios en ruso, ucraniano, griego y hebreo dentro de una misma aplicación, sin cambiar de modelo.
- Generación creativa y narrativa: escritura de ficción, guiones o ensayo filosófico con contexto largo para mantener coherencia en obras extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor únicamente reporta pruebas internas cualitativas y una métrica de velocidad:

| Metrica | Valor | Fuente |
|---|---|---|
| Velocidad de generación | ~56,6 tok/s en hardware de consumo | Model card (prueba interna) |
| Tamaño del repo | ~27-28,3 GB | Model card / Hugging Face |
| Retención de contexto | 128K-256K estable según el autor | Model card (sección en ruso) |

## Requisitos de hardware

- VRAM estimada: el repo pesa ~28,3 GB; con overhead de activaciones y caché KV para contexto largo, se recomienda un mínimo de 48 GB agregados.
- Configuración recomendada por el autor: 2x RTX 3090 (24 GB) con `--tensor-parallel-size 2`.
- GPU empresariales: A100 80 GB, H100 80 GB o L40S 48 GB permiten ejecución en una sola GPU con contexto reducido.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) a contexto completo; requeriría tensor-parallel en dos GPU o reducir `--max-model-len`.
- Despliegue: vLLM (`vllm serve ... --trust-remote-code`), SGLang (`python -m sglang.launch_server ... --trust-remote-code`) y Transformers con `AutoModelForCausalLM` y `trust_remote_code=True`.
- El autor recomienda `--max-model-len 131072` y `--max-num-seqs 2` en la configuración de 2x RTX 3090 para mantener estabilidad.
- Throughput: ~56,6 tok/s reportados en hardware de consumo; no se proporcionan datos de latencia ni de throughput con batching en GPU empresarial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goldhub/Qwen3.8-27B-INT4-W4A16-AutoRound | 11,58B (repo cuantizado; base "27B") | 256K | Texto, imagen, vídeo | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | "27B" (no confirmado) | 256K | Texto, imagen, vídeo | Apache 2.0 | Hugging Face |
| Cuantizaciones INT4 convencionales del mismo base | ~15-18 GB según el autor | 256K (posible degradación) | Texto, imagen, vídeo | Apache 2.0 | No disponible en la información |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El alineamiento "semi-uncensored" o "Heretic" elimina los rechazos de seguridad del modelo original; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual.
- El autor advierte que un INT4 convencional degrada el modelo en contexto largo; esta variante mitiga el problema preservando capas en FP16, pero no hay benchmarks que lo confirmen de forma independiente.
- Idiomas soportados limitados a seis (en, zh, ru, uk, el, he); el castellano no figura entre ellos, por lo que el rendimiento en español no está garantizado.
- Requiere `trust-remote-code=True` en Transformers, vLLM y SGLang, lo que implica ejecutar código del repositorio del autor.
- El repositorio es de un tercero (goldhub), no del equipo Qwen; no hay garantías de mantenimiento ni de que la cuantización sea fiel al original.
- La discrepancia entre la etiqueta "27B" y los 11,58B declarados en safetensors debe verificarse antes de dimensionar infraestructura.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre los contenidos generados sin filtros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goldhub/Qwen3.8-27B-INT4-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AutoRound (herramienta de cuantización): no disponible en la información proporcionada
- Paper o blog del modelo base Qwen3.8: no disponible en la información proporcionada
- Repositorio vLLM: no disponible en la información proporcionada
- Repositorio SGLang: no disponible en la información proporcionada
