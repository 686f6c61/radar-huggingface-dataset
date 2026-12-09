# cutie0124/gemma-2b-brain-v4

## Resumen

gemma-2b-brain-v4 es un modelo de lenguaje conversacional derivado de la familia Gemma 2 de Google, publicado por el usuario cutie0124 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, realizado con la libreria Unsloth y posteriormente convertido a formato GGUF para su despliegue con llama.cpp. Con 2.614.341.888 parametros reales (segun los pesos en safetensors), se situa en la gama de modelos pequenos optimizados para inferencia en hardware modesto.

El modelo se distribuye con licencia Apache 2.0 y esta etiquetado para la pipeline image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card solo documenta uso conversacional de texto. El repositorio incluye un unico archivo GGUF cuantizado en Q4_K_M y un Modelfile de Ollama, lo que facilita su despliegue local sin infraestructura GPU dedicada.

Su relevancia actual radica en la combinacion de tamano reducido, cuantizacion lista para produccion y compatibilidad con el ecosistema llama.cpp/Ollama, lo que lo hace adecuado para prototipos, entornos con recursos limitados y experimentacion con ajustes finos sobre la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, segun model card) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 2, un transformer decoder-only desarrollado por Google. El modelo base declarado es unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, un ajuste de instrucciones cuantizado en 4 bits publicado por Unsloth. Sobre ese punto de partida, el autor realizo un fine-tuning adicional y convirtio los pesos a GGUF, ajustando el comportamiento del token BOS para garantizar la compatibilidad con llama.cpp.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta version. Tampoco se documentan innovaciones arquitectonicas adicionales mas alla de las propias de Gemma 2 y del pipeline de Unsloth, que el autor menciona como responsable de un entrenamiento "2 veces mas rapido". La informacion sobre el proceso de entrenamiento es, por tanto, escasa y limitada a la cadena de herramientas utilizada.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, heredado del ajuste it del modelo base.
- Soporte multimodal potencial (pipeline image-text-to-text declarada), aunque no se documenta en la model card ni se incluyen archivos de vision en el repositorio.
- Compatibilidad con llama.cpp mediante el flag --jinja para plantillas de chat.
- Despliegue con Ollama mediante el Modelfile incluido.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio explicitos: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el modelo cabe en GPU de consumo tras la cuantizacion Q4_K_M y se ejecuta con llama-cli u Ollama, lo que permite validar flujos de chat sin coste de API.
- Experimentacion educativa con fine-tuning: al estar construido sobre el pipeline de Unsloth y publicarse en GGUF, sirve como ejemplo reproducible de ajuste fino y cuantizacion de un modelo Gemma 2.
- Despliegue en entornos con recursos limitados: su tamano de 2.6B parametros y la cuantizacion Q4_K_M permiten ejecutarlo en equipos sin GPU dedicada o con VRAM reducida.
- Generacion de texto en ingles para tareas de resumen o reescritura: adecuado para pipelines sencillos donde no se requiere razonamiento complejo ni contexto muy largo.
- Integracion en aplicaciones de escritorio o herramientas CLI: la compatibilidad con llama.cpp y Ollama facilita su inclusion en utilidades locales sin dependencia de servicios en la nube.
- Base para ajustes finos posteriores: al publicarse con licencia Apache 2.0, puede reutilizarse como punto de partida para especializaciones en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5-2 GB con la cuantizacion Q4_K_M (2.6B parametros a ~4 bits), aunque no se proporcionan mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para margen de contexto; RTX 3060, RTX 4060 o superiores son suficientes. En A100 o H100 el modelo estaria infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y potencialmente en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja), llama-mtmd-cli para uso multimodal, Ollama mediante el Modelfile incluido, y transformers para los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-2b-brain-v4 | 2.614.341.888 | no disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Gemma 2 2B (Google) | 2.6B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face oficial |
| Qwen2.5 1.5B Instruct | 1.5B | no disponible en esta ficha | Apache 2.0 | Hugging Face, multiples cuantizaciones |
| Phi-3-mini | 3.8B | no disponible en esta ficha | MIT | Hugging Face, multiples cuantizaciones |

La comparativa se limita a parametros, licencia y disponibilidad porque no se han publicado benchmarks del modelo que permitan contrastar rendimiento. Frente a Gemma 2 2B oficial, este ajuste cambia la licencia a Apache 2.0 y anade artefactos GGUF listos para usar, pero carece de documentacion sobre calidad o contexto.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La model card es muy escasa: no documenta dataset de entrenamiento, contexto, evaluaciones ni limitaciones conocidas.
- Riesgo de alucinacion inherente a modelos pequenos de 2.6B parametros, especialmente en tareas de conocimiento factual.
- La etiqueta image-text-to-text sugiere capacidades multimodales, pero el repositorio solo incluye un GGUF de texto y no se documenta el uso de vision; tratarlo como modelo multimodal es arriesgado.
- Aunque la licencia es Apache 2.0, el modelo base declarado es un ajuste de Gemma 2; conviene verificar la compatibilidad de licencias antes de uso comercial.
- El unico archivo publicado es Q4_K_M; no hay versiones de mayor precision ni safetensors completos distribuidos en el repo (aunque el conteo de parametros proviene de safetensors).
- Ajuste del token BOS para compatibilidad GGUF: puede provocar diferencias de comportamiento respecto al modelo original si se usa con otras herramientas.
- Sin likes ni adopcion significativa (0 likes, 266 descargas): no hay validacion comunitaria del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cutie0124/gemma-2b-brain-v4
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
