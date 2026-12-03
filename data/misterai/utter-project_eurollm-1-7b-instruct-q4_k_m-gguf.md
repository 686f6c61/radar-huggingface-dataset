# MisterAI/Utter-Project_EuroLLM-1.7B-Instruct-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF del modelo EuroLLM-1.7B-Instruct, publicada por el usuario MisterAI mediante el espacio GGUF-my-repo de ggml.ai. No se trata de un modelo original, sino de una conversión a Q4_K_M del checkpoint instructivo desarrollado por el proyecto EuroLLM (utter-project), un consorcio europeo de investigación cuyo objetivo es construir modelos de lenguaje abiertos con cobertura amplia de las lenguas oficiales de la Unión Europea. El modelo base cuenta con 1.656.850.432 parámetros (aproximadamente 1,7 mil millones), lo que lo sitúa en la gama de modelos pequeños aptos para hardware de consumo.

La relevancia de esta ficha radica en su formato: al estar cuantizado a 4 bits y empaquetado como GGUF, permite ejecutar inferencia local en CPU y GPU de gama media mediante llama.cpp, Ollama u otros motores compatibles, sin necesidad de infraestructura de datacenter. El repositorio ocupa aproximadamente 1 GB, lo que facilita su distribución y despliegue en entornos con recursos limitados.

La licencia del modelo base es Apache 2.0, lo que habilita uso comercial sin restricciones adicionales significativas, siempre que se respeten las condiciones de atribución de dicha licencia. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original no se detalla en la model card de esta conversión, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según modelo base; no detallado en la model card) |
| Parámetros totales | 1.656.850.432 (~1,7 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de la model card usan `-c 2048`) |
| Tipos de cuantización | Q4_K_M (esta conversión); el repositorio base ofrece otros formatos no detallados aquí |
| Idiomas soportados | en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `eurollm-1.7b-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La model card de esta conversión no aporta detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO, etc.) empleadas en el modelo base EuroLLM-1.7B-Instruct. La información disponible se limita a la naturaleza del checkpoint: es un modelo instructivo (sufijo `-Instruct`), lo que implica que ha pasado por alguna fase de ajuste supervisado o alineación para seguir instrucciones, aunque no se especifica el método.

La innovación técnica destacable de este repositorio es la propia cuantización: la conversión a Q4_K_M mediante llama.cpp reduce el peso del modelo a aproximadamente 1 GB, permitiendo su ejecución en equipos con recursos modestos. El proceso se realizó con la herramienta GGUF-my-repo de ggml.ai, que automatiza la conversión desde safetensors a GGUF. No se documentan en la información proporcionada innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional en 35 idiomas, con especial orientación a las lenguas europeas (alemán, español, francés, italiano, portugués, polaco, neerlandés, entre otras) y cobertura adicional de chino, ruso, coreano, japonés, árabe e hindi.
- Seguimiento de instrucciones en formato chat, gracias a su naturaleza instructiva.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por su tamaño de 1,7 B parámetros.
- Capacidades multilingües amplias, incluyendo lenguas de menor recursos como gaélico irlandés, maltés, gallego, esloveno, eslovaco, estonio, letón y lituano.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidad de ejecución local en CPU y GPU mediante llama.cpp, con la CLI y el servidor incluidos en la documentación.

## Casos de uso

- Asistente conversacional local multilingüe: el modelo puede gestionar diálogos multi-turno en lenguas europeas de forma privada, ejecutándose en un portátil con llama.cpp y sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de soberanía del dato.
- Traducción entre lenguas europeas de bajos recursos: su cobertura de 35 idiomas, incluyendo gaélico, maltés o esloveno, permite construir pipelines de traducción para pares de idiomas poco atendidos por modelos comerciales, con la ventaja de la licencia Apache 2.0.
- Prototipado rápido de aplicaciones de chat: al ocupar ~1 GB y ejecutarse con `llama-server`, sirve como backend de pruebas para validar interfaces conversacionales antes de migrar a modelos mayores.
- Generación de texto en entornos embebidos o de borde: su tamaño reducido permite desplegarlo en dispositivos con poca VRAM o incluso solo CPU, útil para aplicaciones de escritorio o kioscos interactivos.
- Filtrado y clasificación de texto multilingüe: puede emplearse para tareas de etiquetado, resumen o extracción de información en corpus multilingües europeos, aprovechando su licencia permisiva para uso comercial.
- Educación y experimentación académica: investigadores pueden estudiar el comportamiento de un modelo multilingüe pequeño y cuantizado sin necesidad de GPUs de datacenter, facilitando la reproducibilidad en laboratorios con presupuesto limitado.
- Atención al cliente básica en varios idiomas: para consultas frecuentes y de baja complejidad, el modelo puede gestionar respuestas en múltiples lenguas europeas con latencia baja en hardware de consumo, aunque con limitaciones de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB con la cuantización Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en Apple Silicon mediante Metal.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Ejecución solo en CPU: viable con llama.cpp, con throughput moderado (decenas de tokens por segundo en CPUs modernas, aunque no se dispone de cifras oficiales).
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (importando el GGUF), y cualquier motor compatible con GGUF; la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM-1.7B-Instruct (esta conversión Q4_K_M) | ~1,7 B | No disponible | 35 | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 768 | ~29 | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B-it | ~2,6 B | 8 192 | ~24 | Gemma Terms | safetensors, GGUF |
| Llama-3.2-1B-Instruct | ~1,2 B | 131 072 | 8 | Llama 3.2 Community | safetensors, GGUF |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de datos de rendimiento comparativo del EuroLLM-1.7B-Instruct en la información proporcionada. La principal ventaja diferencial de EuroLLM es su cobertura de lenguas europeas de bajos recursos y su licencia Apache 2.0, frente a licencias más restrictivas como las de Gemma o Llama.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como todo modelo entrenado con corpus web, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: elevado en un modelo de 1,7 B parámetros, especialmente en tareas de razonamiento complejo, matemáticas o conocimiento factual especializado.
- Limitaciones de contexto: la longitud de contexto no se especifica; los ejemplos de la model card usan 2048 tokens, lo que sugiere que valores superiores pueden no estar soportados o degradar el rendimiento.
- Limitaciones de idioma: aunque cubre 35 idiomas, la calidad puede variar significativamente entre lenguas mayoritarias y de bajos recursos; no se aportan métricas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al proyecto EuroLLM; verificar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas aquí.
- Caveat de producción: esta es una conversión no oficial realizada por un tercero (MisterAI); para producción se recomienda validar la fidelidad de la cuantización frente al checkpoint original y considerar el modelo base en safetensors si se requiere precisión máxima.
- Al ser una cuantización Q4_K_M, existe una pérdida de calidad respecto al modelo en precisión completa (FP16/BF16), que puede ser notable en tareas sensibles.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/MisterAI/Utter-Project_EuroLLM-1.7B-Instruct-Q4_K_M-GGUF
- Modelo base EuroLLM-1.7B-Instruct: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
