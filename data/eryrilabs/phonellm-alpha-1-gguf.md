# EryriLabs/phonellm-alpha-1-GGUF

## Resumen

PhoneLLM Alpha 1 es un modelo de lenguaje especializado en conversaciones telefónicas y agentes de voz, desarrollado por Pipecat AI como un ajuste fino de NVIDIA-Nemotron-3-Nano-30B-A3B. El modelo base es una arquitectura híbrida Nemotron-H que combina capas Mamba con mecanismos de atención y un diseño de mezcla de expertos (MoE), con 30B parámetros totales y aproximadamente 3B parámetros activos por token. Esta ficha describe la conversión no oficial a GGUF publicada por EryriLabs, pensada para su uso con llama.cpp.

La relevancia de este modelo radica en su enfoque específico: está optimizado para conversaciones de voz y teléfono, con soporte nativo de tool calling y function calling, lo que lo hace adecuado para integrarse en pipelines de agentes conversacionales como Pipecat. Al ser un MoE con solo ~3B parámetros activos, ofrece un equilibrio interesante entre capacidad y eficiencia computacional, aunque su tamaño total de pesos (31.6B parámetros) implica requisitos de memoria considerables.

La conversión GGUF de EryriLabs facilita el despliegue local y en entornos con llama.cpp, con cuantizaciones que van desde F16 (63.2 GB) hasta Q3_K_M (19.8 GB). Es importante señalar que esta es una conversión comunitaria no afiliada con Pipecat AI ni con NVIDIA, y que las cuantizaciones tienen peculiaridades técnicas derivadas de la arquitectura del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida (Mamba + atención) con mezcla de expertos (MoE) |
| Parametros totales | 31.577.940.288 (~31.6B) |
| Parametros activos | ~3B (según model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q3_K_M (con mezclas reales de tensores documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | BSD 2-Clause (con licencia NVIDIA Nemotron Open Model License para el trabajo subyacente) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-3-Nano-30B-A3B, emplea una arquitectura híbrida Nemotron-H que combina capas Mamba (modelos de espacio de estados) con mecanismos de atención tradicionales, junto con un diseño de mezcla de expertos (MoE) que activa aproximadamente 3B parámetros de los 30B totales por token. Esta combinación busca reducir el coste computacional de la atención cuadrática mientras mantiene la capacidad de modelado de secuencias largas.

PhoneLLM Alpha 1 es un ajuste fino realizado por Pipecat AI sobre este modelo base, orientado específicamente a conversaciones telefónicas y agentes de voz, con énfasis en tool use y function calling. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se emplearon técnicas de RLHF o DPO. La conversión a GGUF fue realizada por EryriLabs con llama.cpp release b10672, partiendo de los pesos BF16 safetensors de la revisión `8e76aaa` del repositorio oficial.

Una peculiaridad técnica destacable de esta conversión es que los tensores de pesos tienen conteos de columnas de 1856, 2688 y 3712, ninguno divisible por 256 (el tamaño de superbloque que requieren los K-quants de llama.cpp). Por ello, 134 de 401 tensores requieren cuantización de respaldo: Q3_K se sustituye por Q4_0, Q4_K por Q5_0 y Q6_K por Q8_0. Solo 29 tensores con 4096 columnas conservan el tipo K-quant solicitado. Esto implica que los archivos son más grandes de lo que sugieren sus nombres y que la calidad real es superior a la nominal.

## Capacidades

- Generación de texto conversacional orientada a interacciones telefónicas y de voz.
- Soporte de tool calling y function calling, diseñado para integrarse en agentes que ejecutan acciones.
- Capacidades de agente conversacional y razonamiento multi-paso.
- Integración con Pipecat para pipelines de voz.
- Soporte multilingüe limitado al inglés.
- Modo conversacional (`-cnv`) en llama.cpp.
- No se dispone de información sobre capacidades de visión, audio nativo o modo de razonamiento extendido (thinking).

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar bases de datos, verificar identidades o escalar a agentes humanos, gracias a su ajuste específico en conversaciones telefónicas.
- Agentes de voz en pipelines de Pipecat: integración directa con el framework de Pipecat para construir asistentes de voz que combinan reconocimiento de habla, razonamiento del modelo y síntesis de voz.
- Sistemas de reservas y gestión de citas por teléfono: el soporte de function calling permite al modelo invocar APIs de calendario, confirmar disponibilidad y registrar reservas durante una llamada.
- Soporte técnico de primer nivel: el modelo puede diagnosticar problemas comunes mediante preguntas guiadas y ejecutar funciones de diagnóstico o consulta de estado de servicios.
- Encuestas y recogida de datos telefónica: conversaciones estructuradas donde el modelo recopila información del usuario y la estructura mediante llamadas a funciones para su almacenamiento.
- Enrutamiento inteligente de llamadas: el modelo analiza la intención del usuario en lenguaje natural y decide a qué departamento o flujo derivar la llamada mediante tool calling.
- Asistentes de voz para domótica o servicios internos: integración en entornos donde se requiere ejecutar comandos o consultar estado de sistemas a través de conversación telefónica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - F16: ~63.2 GB de pesos, requiere al menos ~70 GB de VRAM para inferencia cómoda.
  - Q8_0: ~33.6 GB de pesos, requiere ~36-40 GB de VRAM.
  - Q4_K_M: ~24.5 GB de pesos, requiere ~28 GB de VRAM.
  - Q3_K_M: ~19.8 GB de pesos, requiere ~22-24 GB de VRAM.
- GPU recomendadas: A100 80GB o H100 para F16 y Q8_0; A100 40GB, RTX 6000 Ada o similar para Q4_K_M; GPUs de 24GB (RTX 4090, RTX 3090) pueden ejecutar Q3_K_M con margen ajustado.
- No cabe en consumer GPU de 16GB o menos en ninguna de las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con soporte de API compatible con OpenAI. Requiere build b10672 o posterior con soporte Nemotron-H.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B parámetros activos, el throughput por token debería ser favorable en relación con el tamaño total de pesos, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhoneLLM Alpha 1 (GGUF) | ~31.6B totales / ~3B activos | no disponible | BSD 2-Clause + NVIDIA Nemotron Open Model License | GGUF en Hugging Face (EryriLabs) |
| NVIDIA-Nemotron-3-Nano-30B-A3B | ~30B totales / ~3B activos | no disponible | NVIDIA Nemotron Open Model License | BF16 safetensors en Hugging Face |
| pipecat-ai/phonellm-alpha-1 | ~31.6B totales / ~3B activos | no disponible | BSD 2-Clause | Pesos originales en Hugging Face |

La comparativa se limita al modelo base y al modelo original, ya que no se dispone de información sobre alternativas de la misma categoría (modelos de voz/agente telefónico con tool calling) en la información proporcionada. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está afiliada ni respaldada por Pipecat AI ni por NVIDIA. Los autores originales no mantienen este repositorio.
- Riesgo de alucinación inherente a los modelos de lenguaje; los outputs no deben usarse como asesoramiento legal, médico, financiero ni en decisiones de alto riesgo.
- Soporte de idiomas limitado al inglés; no se garantiza calidad en otros idiomas.
- Las cuantizaciones K-quant tienen mezclas reales de tensores distintas de sus nombres (por ejemplo, Q4_K_M es 66.7% Q5_0 y 32.5% Q8_0), lo que afecta al tamaño real de los archivos y a las expectativas de calidad.
- No se publica Q6_K porque su respaldo (Q8_0) lo hace casi idéntico en tamaño y calidad al archivo Q8_0.
- Requiere llama.cpp b10672 o posterior con soporte Nemotron-H; versiones anteriores no funcionarán.
- Licencia dual: BSD 2-Clause para las modificaciones de Pipecat AI y el modelo en su conjunto, pero la licencia NVIDIA Nemotron Open Model License sigue aplicando al trabajo subyacente; es necesario cumplir ambas.
- El modelo es un ajuste fino sobre una arquitectura híbrida Mamba-atención; el soporte en herramientas de terceros puede ser limitado en comparación con transformers estándar.
- No se dispone de información sobre sesgos conocidos, longitud de contexto efectiva ni restricciones específicas de uso comercial más allá de las licencias indicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/phonellm-alpha-1-GGUF
- Modelo original: https://huggingface.co/pipecat-ai/phonellm-alpha-1
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio llama.cpp (referencia de build b10672): no disponible como enlace directo en la información proporcionada
- Pipecat (framework): no disponible como enlace directo en la información proporcionada
