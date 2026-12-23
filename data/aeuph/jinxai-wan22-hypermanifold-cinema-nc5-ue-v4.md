# AEUPH/jinxai-wan22-hypermanifold-cinema-nc5-ue-v4

## Resumen

Wan2.2 HyperManifold-v4 Ultimate Cinema Realism (Rank-128) es un adaptador (LoRA de rango 128) para el modelo de generación de vídeo Wan 2.2, publicado por el usuario AEUPH bajo el identificador `jinxai-wan22-hypermanifold-cinema-nc5-ue-v4`. Según la model card, el adaptador se ha entrenado durante 2.400 pasos con un esquema que el autor denomina "Phase-Preserving Quantum Fidelity (Op1a/Op1b) + Semantic Centered Coupling (Op6)" y EMA de 8 bloques, con el objetivo declarado de mejorar el realismo cinematográfico en la generación de vídeo.

El artefacto pesa 4,03 MB en safetensors FP16, lo que confirma que se trata de un conjunto de pesos delta (adaptador) y no de un modelo base completo. La información pública disponible es muy limitada: el repositorio de Hugging Face figura con 0 GB de tamaño, 0 descargas y 0 likes, y no incluye pipeline declarado, idiomas soportados ni detalles sobre el modelo base sobre el que se aplica.

Su relevancia es dudosa en el estado actual: las métricas comunicadas (reducción de pérdida de validación del 95,56 %, PSNR de 39,6 dB, coseno de 0,99978) proceden únicamente de la model card del autor y no están respaldadas por benchmarks públicos, evaluación independiente ni comparaciones con adaptadores equivalentes de Wan 2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (LoRA, Rank-128) sobre Wan 2.2; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (peso del adaptador: 4,03 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de tipo LoRA con rango 128 destinado a modificar el comportamiento de un modelo de generación de vídeo Wan 2.2. La model card describe el entrenamiento en 2.400 pasos con EMA de 8 bloques y dos componentes técnicos propietarios del autor: "Phase-Preserving Quantum Fidelity" (operadores Op1a/Op1b) y "Semantic Centered Coupling" (operador Op6). No se documenta la composición del dataset, el número de tokens o frames vistos, la resolución de entrenamiento, el hardware exacto (solo se menciona telemetría de una NVIDIA A16) ni si se emplearon técnicas de alineación como RLHF o DPO.

La única verificación técnica publicada es el hash SHA-256 parcial (`4410980590f3290c...`) del fichero de pesos. No hay información sobre la arquitectura interna de Wan 2.2 en la documentación proporcionada (tipo de transformer, mecanismo de atención, compresión latente del vídeo), por lo que cualquier descripción adicional sería especulativa.

## Capacidades

- Generación de vídeo: el adaptador está orientado a modificar la salida de Wan 2.2 hacia un estilo cinematográfico, según la model card.
- Realismo fotorrealista: el autor declara mejoras en PSNR y fidelidad de fase en validación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe (los idiomas figuran como no disponibles).
- No se documentan modos especiales (thinking, visión, audio) más allá de la generación de vídeo inherente al modelo base.

## Casos de uso

- Post-procesado estilístico de vídeo generado con Wan 2.2: aplicar el adaptador sobre el modelo base para desplazar la estética de salida hacia un look cinematográfico, siempre que se valide cualitativamente el resultado.
- Prototipado de pipelines de vídeo generativo: usar el adaptador como componente experimental en un flujo de generación texto-a-vídeo para evaluar si la mejora de PSNR declarada se traduce en calidad perceptual.
- Investigación en adaptadores LoRA para modelos de difusión de vídeo: el fichero sirve como ejemplo reproducible de un LoRA de rango 128 con EMA de 8 bloques y un hash verificable.
- Integración en el espacio de demostración del autor: el enlace a "Live Video Studio" en Hugging Face Spaces permite probar el adaptador sin infraestructura propia, si el Space está operativo.
- Evaluación de la técnica "Phase-Preserving Quantum Fidelity": investigadores interesados en operadores de preservación de fase pueden comparar el adaptador frente a LoRAs estándar de Wan 2.2.
- Uso como base para fine-tuning posterior: al ser un adaptador Apache-2.0 de pequeño tamaño, puede combinarse o continuar entrenándose en entornos con GPU de gama media.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card, sin evaluación independiente:

| Metrica | Valor declarado |
|---|---|
| Reduccion de val loss (held-out) | -95,56 % (0,002468 -> 0,00011) |
| Val PSNR | 39,6 dB |
| Val Cosine | 0,99978 |
| Op1a Phase-Quantum Fidelity | 0,99975 |
| Pasos de entrenamiento | 2.400 |
| Hardware de telemetria | NVIDIA A16 |

No se han publicado resultados de benchmarks estandarizados (FVD, CLIP score, VBench, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (4,03 MB en FP16); el requisito real viene determinado por el modelo base Wan 2.2, cuyas especificaciones no se detallan en la documentación proporcionada.
- GPU recomendadas: no disponibles para el modelo base; el autor menciona una NVIDIA A16 para el entrenamiento del adaptador.
- Compatibilidad con GPU de consumo: no disponible; depende íntegramente del modelo base Wan 2.2.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI); al tratarse de un adaptador de difusión de vídeo, el despliegue dependería del runtime del modelo base.
- Latencia y throughput: no disponibles.
- Alternativa sin infraestructura: el autor enlaza un Space de Hugging Face y un gateway MCP 2.0 para probar el adaptador de forma remota.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye adaptadores LoRA comparables para Wan 2.2 ni métricas de modelos de generación de vídeo de referencia (como los propios Wan 2.2 base, HunyuanVideo o CogVideoX) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Métricas no verificadas: todos los valores de rendimiento proceden exclusivamente de la model card del autor y no han sido replicados por terceros.
- Repositorio sin tracción: 0 descargas, 0 likes y un tamaño de repo declarado de 0 GB en la API de Hugging Face, lo que sugiere que los pesos pueden no estar correctamente subidos o indexados.
- Modelo base no especificado: no se indica la versión concreta de Wan 2.2 ni los requisitos de compatibilidad, lo que impide garantizar que el adaptador cargue correctamente.
- Riesgo de alucinación y artefactos visuales: como cualquier adaptador de difusión de vídeo, puede introducir artefactos temporales, parpadeo o incoherencias de movimiento no detectadas por PSNR o similitud coseno.
- Sesgos: no se documenta la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos, culturales o de estilo.
- Idiomas: no disponibles; no se documenta el comportamiento con prompts en castellano u otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Wan 2.2 tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue en producción.
- Enlaces externos: el gateway MCP (`mcp.dubwarz.live`) y el Space del autor no están auditados; deben tratarse como no confiables hasta verificar su contenido y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-hypermanifold-cinema-nc5-ue-v4
- Space de demostración: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
