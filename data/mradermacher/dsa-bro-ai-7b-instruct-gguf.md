# mradermacher/DSA-BRO-AI-7B-Instruct-GGUF

## Resumen

DSA-BRO-AI-7B-Instruct es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) afinado por instrucciones sobre una base Qwen2.5, según indican las etiquetas de la model card. El modelo original fue publicado por el usuario UX4567 en Hugging Face y esta ficha describe concretamente la versión cuantizada en formato GGUF publicada por mradermacher, un conocido empaquetador de cuantizaciones para llama.cpp. El modelo está orientado a tareas de programación (coding) y conversación instruct, con soporte declarado de inglés (en) e hindi (hi), además de menciones a hinglish en las etiquetas.

La relevancia de esta ficha es doble: por un lado documenta un modelo pequeño (7B) pensado para ejecución local en hardware de consumo gracias a sus cuantizaciones GGUF; por otro, sirve como ejemplo de la cadena de publicación típica en el ecosistema open source, donde un modelo base afinado con Unsloth y TRL/SFT es posteriormente cuantizado por un tercero para facilitar su despliegue. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para prototipado e integración en productos.

No se dispone de información publicada sobre la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks en la información proporcionada. La model card del repositorio GGUF es fundamentalmente una ficha de cuantizaciones, no una model card técnica completa del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5, según etiquetas) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (estáticas); versiones imatrix en repo i1 |
| Idiomas soportados | en, hi (hinglish mencionado en etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es UX4567/DSA-BRO-AI-7B-Instruct, afinado sobre una arquitectura Qwen2.5 de 7B parámetros según las etiquetas del repositorio (qwen2.5, unsloth, trl, sft). Esto sugiere un proceso de supervised fine-tuning (SFT) realizado con las librerías Unsloth y TRL, técnicas habituales para afinar modelos pequeños con bajo coste computacional. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La versión descrita aquí es una cuantización estática en formato GGUF generada por mradermacher, con cuantizaciones que van desde Q2_K (3,1 GB) hasta f16 (15,3 GB). El autor también publica cuantizaciones ponderadas/imatrix en el repositorio DSA-BRO-AI-7B-Instruct-i1-GGUF, que suelen ofrecer mejor relación calidad/tamaño que las estáticas equivalentes. No se documentan innovaciones arquitectónicas adicionales más allá de las propias de la familia Qwen2.5.

## Capacidades

- Generación de texto conversacional en formato instruct (multi-turno).
- Generación y asistencia en código, dado el etiquetado explícito como modelo de coding.
- Soporte multilingüe limitado a inglés e hindi (con hinglish en las etiquetas).
- Razonamiento básico y respuesta a instrucciones derivado del fine-tuning SFT.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo thinking, visión, audio ni capacidades multimodales.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en editores o IDE mediante llama.cpp u Ollama para autocompletado y explicación de código, aprovechando su tamaño de 7B y las cuantizaciones Q4_K_M (4,8 GB) que caben en GPUs de consumo.
- Prototipado de chatbots en inglés e hindi: útil para aplicaciones dirigidas a usuarios del subcontinente indio, con la salvedad de que no se ha validado la calidad multilingüe en benchmarks públicos.
- Generación de código en pipelines de CI/CD: puede emplearse para tareas de revisión automática de parches o generación de tests, aunque sin soporte documentado de tool calling habría que orquestar las llamadas externas manualmente.
- Fine-tuning posterior y experimentación: al ser Apache 2.0 y estar disponible en safetensors (modelo base) y GGUF, sirve como punto de partida para ajustes específicos de dominio en entornos con recursos limitados.
- Educación y demos offline: su ejecución en CPU o GPU modesta mediante llama.cpp lo hace adecuado para talleres y demostraciones sin conexión.
- Traducción y asistencia bilingüe en/hi: para tareas de redacción o resumen entre inglés e hindi, con verificación humana dada la ausencia de evaluaciones publicadas.
- Despliegue en dispositivos edge: la cuantización Q2_K (3,1 GB) permite ejecución en equipos con poca VRAM o incluso CPU, aunque con pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,1 GB
  - Q3_K_M: ~3,9 GB
  - Q4_K_M: ~4,8 GB
  - Q5_K_M: ~5,5 GB
  - Q6_K: ~6,4 GB
  - Q8_0: ~8,2 GB
  - f16: ~15,3 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M con contexto amplio; RTX 4090 para Q8_0 o f16 con contexto largo; A100/H100 solo si se requiere alto throughput en producción.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando cuantizaciones Q4 o inferiores; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI si se convierte a safetensors (modelo base).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DSA-BRO-AI-7B-Instruct (este) | 7,6B | no disponible | Apache 2.0 | GGUF, safetensors | Base Qwen2.5, foco coding, en/hi |
| Qwen2.5-7B-Instruct | 7,6B | 32K (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo de referencia de la familia |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa popular en 7B |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Contexto mayor, licencia con restricciones |

Nota: los datos de contexto de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta ficha; verificar antes de usar en producción.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación para este modelo.
- El modelo está afinado principalmente para inglés e hindi; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La ausencia de benchmarks impide comparar su calidad real frente a Qwen2.5-7B-Instruct original; el fine-tuning SFT puede degradar capacidades generales si el dataset era estrecho.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia del dataset de fine-tuning por posibles problemas de copyright en datos de código.
- No se documenta soporte de tool calling, por lo que integraciones con agentes requerirán prompting manual o wrappers.
- El modelo tiene 785 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DSA-BRO-AI-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/UX4567/DSA-BRO-AI-7B-Instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DSA-BRO-AI-7B-Instruct-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#DSA-BRO-AI-7B-Instruct-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
