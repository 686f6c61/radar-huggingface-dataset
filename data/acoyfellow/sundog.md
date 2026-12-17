# acoyfellow/sundog

## Resumen

Sundog es un conjunto de adaptadores LoRA compactos (entre 19 y 28 MB) y un pequeño guardián en punto fijo INT8 (16,6 KB) publicados por el usuario acoyfellow. No se trata de un modelo base independiente, sino de artefactos de ajuste fino que se aplican sobre modelos existentes como Qwen3.5-35B-A3B (en formato MLX 4-bit) o Gemma-4-26B, junto con una pieza denominada "harness kernel" Sundog (.5 / 1.5) que actúa como capa de verificación y control sobre las respuestas del modelo.

El objetivo declarado del proyecto es envolver cualquier modelo de IA con comprobaciones reales ("Prompts are wishes. Wrap any AI model in real checks"), es decir, añadir una capa determinista de validación que reduzca fallos, alucinaciones y comportamientos no deseados en despliegues en producción. Los adaptadores están pensados para ejecutarse en Apple Silicon con MLX y para desplegarse en Cloudflare Workers AI dentro de los límites de LoRA de esa plataforma.

Su relevancia actual radica en la combinación de un ajuste LoRA muy ligero con un guardián de 16,6 KB y latencia de 9 microsegundos, lo que permite añadir control y verificación sin incrementar significativamente el coste de inferencia ni el tamaño del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos base transformer; guardián Warden como RNN en punto fijo INT8 (0 floats) |
| Parametros totales | No disponible para los adaptadores (19-28 MB); el guardián Warden ocupa 16,6 KB |
| Parametros activos | No disponible (el modelo base Qwen3.5-35B-A3B es MoE, pero no se detallan parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en MLX 4-bit; guardián en INT8 de punto fijo |
| Idiomas soportados | No disponible |
| Licencia | MIT (código y adaptadores); los pesos base siguen sus licencias respectivas (Apache 2.0 / Gemma Terms) |
| Formato de pesos | Safetensors (PEFT, r=16), formato MLX, binario INT8 para el guardián |

## Arquitectura y entrenamiento

Sundog no es un modelo entrenado desde cero, sino un conjunto de adaptadores LoRA de rango 16 (r=16) en formato safetensors y MLX, aplicados sobre modelos base como Qwen3.5-35B-A3B en cuantización 4-bit de MLX. Los artefactos principales son dos variantes de la versión 0.7: "Build" (19 MB) y "Field" (19 MB), además de checkpoints anteriores (0.2, 0.3, 0.4) sobre Qwen3.5-35B y Gemma-4-26B.

Junto a los adaptadores se distribuye el componente Warden, una RNN en punto fijo INT8 de 16,6 KB con cero operaciones en coma flotante, que actúa como guardián de verificación con una latencia declarada de 9 microsegundos y capacidad de autoentrenamiento "in-DO". El proyecto menciona además un "harness kernel" Sundog (.5 / 1.5) que envuelve al modelo con comprobaciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base subyacente (Qwen3.5-35B-A3B o Gemma-4-26B según el checkpoint).
- Verificación y control de respuestas mediante el guardián Warden, con detección de fallos y rechazo de salidas corruptas (se declara 0/1.196 falsos rechazos).
- Reducción de alucinaciones: el proyecto reporta 0 % de alucinación en el "Kill Bench" (14/16).
- Soporte para trampas de API y MCP: la variante Field pasa de 24/40 en bruto a 36/40 con el escudo activado.
- Sensibilidad al estado conversacional: 81 % (100/124) frente al 56 % del modelo en bruto en pares de fallos de producción.
- Capacidad de autoentrenamiento del guardián Warden ("in-DO self-train").
- Compatibilidad con despliegue en Cloudflare Workers AI mediante PEFT LoRA y en Apple Silicon mediante MLX.
- No se documentan capacidades de visión, audio, tool calling ni agentes más allá de las mencionadas trampas de API/MCP.

## Casos de uso

- Despliegue en el borde con Cloudflare Workers AI: los adaptadores PEFT (r=16, 19 MB) caben dentro de los límites de LoRA de Workers AI y permiten ajustar el comportamiento del modelo sin salir del entorno serverless.
- Inferencia local en Apple Silicon: el flujo con `mlx_lm server` y la ruta de adaptador permite ejecutar el modelo ajustado en un Mac con GPU integrada, útil para prototipado y pruebas sin coste de nube.
- Validación de salidas en producción: el guardián Warden (16,6 KB, 9 µs) puede insertarse como filtro determinista delante de la respuesta final para bloquear corrupciones y reducir alucinaciones con un coste computacional mínimo.
- Protección frente a trampas de API y MCP: la variante Field, con el escudo activado, mejora de 24/40 a 36/40 en pruebas de trampas de API/MCP, adecuada para agentes que invocan herramientas externas.
- Control de despliegues web: los resultados declarados (3/3 despliegues HTTPS 200 frente a 1/3 en bruto) apuntan a su uso como capa de verificación en pipelines de despliegue automatizado.
- Evaluación comparativa de modelos: el harness permite ejecutar ablaciones de 6 brazos (89 % frente a 57 % en bruto con gpt-oss-20b) para medir el impacto del escudo sobre distintos modelos base.
- Filtrado de conversaciones multi-turno: la sensibilidad al estado (81 % frente a 56 %) lo hace apto para mantener coherencia en diálogos largos donde el modelo en bruto pierde el contexto de fallos previos.

## Benchmarks y rendimiento

| Prueba | Sundog | Modelo en bruto / referencia |
|---|---|---|
| Ablación de 6 brazos | 89 % (25/28) | 57 % (gpt-oss-20b); 100 % a -50 % de factura con claude-opus-5-5 |
| Despliegues Cloudflare en vivo | 3/3 HTTPS 200 | 1/3 en bruto |
| Sensibilidad de estado v2 | 81 % (100/124, 0 autopiloto) | 56 % en bruto |
| Auditoría pre-1.0 (AUDIT_V096_PASS) | 25/32 Trial B ciego; 14/16 Kill Bench (0 % alucinación) | No disponible |
| cf-build-bench ciego (Build 0.7) | 18/18 ($0/tarea, con escudo) | No disponible |
| Trampas API/MCP (Field 0.7) | 36/40 con escudo | 24/40 en bruto |
| Falsos rechazos del guardián | 0/1.196 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; los adaptadores ocupan 19-28 MB y el guardián 16,6 KB, pero el modelo base Qwen3.5-35B-A3B en 4-bit de MLX requiere memoria proporcional a sus 35B parámetros (no cuantificada en la información).
- GPU recomendadas: Apple Silicon (MLX) para el flujo local; Cloudflare Workers AI para el despliegue en el borde. No se especifican GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado; el modelo base de 35B en 4-bit probablemente excede GPUs de consumo estándar, pero no hay datos en la información.
- Opciones de despliegue: `mlx_lm server` (Apple Silicon), Cloudflare Workers AI (PEFT LoRA), y el harness kernel Sundog en GitHub.
- Latencia y throughput: el guardián Warden declara 9 µs; no se proporcionan cifras de latencia ni throughput del modelo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundog (adaptadores) | LoRA sobre Qwen3.5-35B-A3B / Gemma-4-26B | 19-28 MB (adaptador) | No disponible | MIT (adaptadores) | Hugging Face, GitHub, Cloudflare |
| gpt-oss-20b | Modelo base | 20B | No disponible | No disponible | Referencia en benchmarks del proyecto |
| claude-opus-5-5 | Modelo propietario | No disponible | No disponible | Propietaria | Referencia en benchmarks del proyecto |
| Qwen3.5-35B-A3B | Modelo base MoE | 35B (A3B) | No disponible | Apache 2.0 (según el autor) | mlx-community |

No se dispone de comparativas detalladas con alternativas de la misma categoría (adaptadores LoRA de verificación) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo base (Qwen3.5-35B-A3B o Gemma-4-26B) y no funciona por sí solo.
- Los benchmarks publicados son propios del proyecto y no han sido verificados de forma independiente; no hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).
- La longitud de contexto, los idiomas soportados y el pipeline no están documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- La licencia MIT cubre código y adaptadores, pero los pesos base están sujetos a Apache 2.0 o Gemma Terms, con restricciones adicionales para uso comercial en el caso de Gemma.
- El despliegue en `mlx_lm.server` tiene una trampa conocida: pasar una ruta de modelo en bruto descarga el `--adapter-path`, por lo que debe enviarse `"model": "default_model"`.
- El guardián Warden y el harness kernel son componentes propios con poca documentación pública; su comportamiento en producción a gran escala no está contrastado.
- Riesgo de alucinación del modelo base subyacente no cuantificado fuera de las pruebas internas del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/sundog
- GitHub: https://github.com/acoyfellow/sundog
- Vista general en vivo: https://sundog.customer0.dev
- Chat A/B: https://sundog.customer0.dev/chat
- Benchmarks: https://sundog.customer0.dev/bench
- Lab: https://sundog.customer0.dev/lab
