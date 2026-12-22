# AEUPH/jinxai-lfm3-1.7b-nc5-ue-pro

## Resumen

JINXAI NC5-UE-Pro es una compilación cuantizada del modelo LiquidAI/LFM3-1.7B, publicada por el usuario AEUPH en Hugging Face bajo licencia Apache 2.0. El modelo base es LFM3-1.7B, un transformer de 1.700 millones de parámetros desarrollado por LiquidAI, y la variante aquí descrita aplica un esquema de cuantización propio denominado NC5-UE-Pro (Unclamped Edges + Packed 4-bit Outlier-Free Bulk) que reduce el tamaño de los pesos de 3,22 GB a 1,28 GB, una reducción de 2,51x, con una similitud coseno media de 0,995295 respecto al modelo original.

La propuesta técnica del autor es preservar en FP16 los pesos considerados "super-edges" (aproximadamente el 2% de los parámetros, que concentran los valores atípicos) y empaquetar el resto en 4 bits, evitando así la degradación típica de las cuantizaciones agresivas. El repositorio incluye además referencias a un espacio de Hugging Face ("Interactive Agent Studio"), un gateway MCP 2.0 y benchmarks verificados en GPU.

Es relevante ahora porque ofrece una alternativa de despliegue de un modelo de 1,7B en entornos con VRAM limitada, manteniendo una fidelidad numérica alta frente al original, y porque integra soporte declarado para MCP (Model Context Protocol), orientado a flujos de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B) |
| Parámetros totales | 1.700 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NC5-UE-Pro: FP16 en ~2% de pesos (super-edges) + 4 bits empaquetado en el resto (4,647 bpw en capas lineales) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,4 GB; pesos cuantizados de 1,28 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LiquidAI/LFM3-1.7B, un transformer denso de 1,7B parámetros. La model card no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens utilizados ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la ficha del modelo original de LiquidAI.

La innovación técnica de esta variante reside en el esquema de cuantización NC5-UE-Pro: se identifican los pesos con valores atípicos ("super-edges") y se mantienen en FP16 sin recorte (retención del 100%), mientras que el resto se empaqueta en 4 bits con un formato libre de outliers. El autor reporta una similitud coseno media de 0,995295 frente al modelo original, lo que indica una pérdida numérica muy baja. El repositorio incluye un hash SHA-256 de verificación (865b5d93b2780b99c229ea854d2ac1e94628544c705b1627c039161cc0e89b03) y etiquetas que mencionan soporte MCP y "custom_code", lo que sugiere código personalizado para cargar los pesos cuantizados.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base LFM3-1.7B.
- Soporte declarado de MCP (Model Context Protocol) mediante el gateway del autor, orientado a integración con herramientas y agentes.
- Capacidad de ejecución en flujos de agentes multi-paso, según las etiquetas del repositorio ("mcp", "Interactive Agent Studio").
- Capacidades multilingües: no disponibles (la model card no especifica idiomas).
- Capacidades de visión, audio o modo "thinking": no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado explícitamente en la model card; el soporte MCP sugiere integración con herramientas, pero no se detalla el mecanismo.

## Casos de uso

- Despliegue en GPU de consumo: con 1,28 GB de pesos cuantizados, el modelo cabe en tarjetas con 4-6 GB de VRAM, lo que permite ejecutar un modelo de 1,7B en portátiles o equipos de gama media para prototipado y pruebas locales.
- Agentes con MCP: el autor proporciona un gateway MCP 2.0 y un espacio "Interactive Agent Studio", por lo que el caso natural es conectar el modelo a herramientas externas mediante el protocolo MCP en flujos de automatización.
- Servicio de generación de texto de bajo coste: al reducir el tamaño 2,51x respecto al original, es adecuado para servir respuestas en entornos con memoria limitada o para escalar múltiples instancias en una sola GPU.
- Evaluación de técnicas de cuantización: investigadores pueden comparar la fidelidad del esquema NC5-UE-Pro (coseno 0,995295) frente a cuantizaciones estándar de 4 bits sobre el mismo modelo base.
- Integración en pipelines de CI/CD para pruebas de modelos: el tamaño reducido facilita descargar y cargar el modelo en runners con recursos limitados.
- Fine-tuning ligero o adaptación con LoRA: al conservar los pesos atípicos en FP16, el modelo cuantizado puede servir como base para adaptaciones de bajo rango en tareas específicas, aunque no se documenta soporte explícito.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor enlaza a una página de benchmarks verificados en GPU (https://mcp.dubwarz.live/benchmarks), pero los valores no están incluidos en la información proporcionada.

| Métrica | Valor |
|---|---|
| Reducción de tamaño | 3,22 GB → 1,28 GB (2,51x) |
| Bits por peso (capas lineales) | 4,647 bpw |
| Similitud coseno media vs. original | 0,995295 |
| Retención de super-pesos atípicos | 1,0 (100% sin recorte) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para los pesos cuantizados (1,28 GB) más overhead de activaciones y KV cache; con contexto largo la cifra puede crecer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para mayor throughput, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050 (8 GB), RTX 4060, RTX 3060 o superiores; también en GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: no se especifican en la model card; al tratarse de un formato safetensors con código personalizado ("custom_code"), es probable que requiera el código del autor o adaptación a llama.cpp/vLLM, pero no está confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AEUPH/jinxai-lfm3-1.7b-nc5-ue-pro | 1,7B | No disponible | Apache 2.0 | Cuantización NC5-UE-Pro, 1,28 GB, coseno 0,995295 |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | Apache 2.0 (según etiqueta del repo) | Modelo base sin cuantizar, 3,22 GB |
| Otras cuantizaciones 4-bit del mismo base (p. ej. GGUF Q4) | 1,7B | No disponible | Apache 2.0 | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el comportamiento del modelo base, los sesgos del original se mantienen.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 1,7B suelen presentar mayor tasa de alucinación que modelos de mayor tamaño.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están especificados, lo que impide garantizar su idoneidad para tareas multilingües o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye etiquetas "custom_code", por lo que conviene revisar el código personalizado incluido antes de usarlo en producción.
- Caveat de producción: la cuantización es una técnica experimental del autor (NC5-UE-Pro) sin validación independiente publicada; los benchmarks enlazados no están verificados en esta ficha. El modelo tiene 33 descargas y 0 likes, lo que indica adopción muy baja y escasa revisión comunitaria.
- El formato de pesos con código personalizado puede dificultar la integración con frameworks estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-lfm3-1.7b-nc5-ue-pro
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Interactive Agent Studio (Space): https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks verificados en GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
