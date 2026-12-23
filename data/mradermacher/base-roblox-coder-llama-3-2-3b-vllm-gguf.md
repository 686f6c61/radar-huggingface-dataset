# mradermacher/Base-Roblox-coder-Llama-3.2-3B-vLLM-GGUF

## Resumen

Base-Roblox-coder-Llama-3.2-3B-vLLM-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo Pinkstack/Base-Roblox-coder-Llama-3.2-3B-vLLM. Se trata de un modelo de 3.212.749.888 parametros derivado de Llama 3.2 3B, ajustado mediante SFT (supervised fine-tuning) con el corpus Roblox/luau_corpus para especializarse en generacion de codigo Luau, el lenguaje de scripting de Roblox. La arquitectura subyacente es la de Llama 3.2 3B (transformer decoder-only), con licencia Llama 3.2 y soporte unicamente para ingles.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas (desde Q2_K de 1,5 GB hasta f16 de 6,5 GB) de un modelo especializado en un dominio muy concreto (Luau/Roblox) que puede ejecutarse en hardware de consumo. El repositorio ocupa 29,3 GB e incluye 12 variantes GGUF estaticas, lo que facilita el despliegue local con llama.cpp, Ollama o vLLM sin necesidad de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B, un transformer decoder-only de 3.212.749.888 parametros. Sobre el se aplico un ajuste supervisado (SFT) documentado en las etiquetas del repositorio (unsloth, llama, trl, sft) utilizando el dataset Roblox/luau_corpus, orientado a codigo Luau. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de este repositorio no es arquitectonica sino practica: mradermacher ha generado cuantizaciones estaticas GGUF con distintos niveles de compresion (de 1,5 GB en Q2_K a 6,5 GB en f16) para facilitar la inferencia local. El autor indica que las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion. El modelo base fue entrenado con soporte para text-generation-inference y es compatible con endpoints.

## Capacidades

- Generacion de codigo especializado en Luau (lenguaje de scripting de Roblox).
- Generacion de texto en ingles orientada a tareas de programacion.
- Ajuste SFT sobre corpus de codigo Luau, lo que mejora la sintaxis y patrones del dominio.
- Compatible con transformers y text-generation-inference segun las etiquetas del repositorio.
- Conversacional (etiqueta "conversational" en el repositorio).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de scripts Luau en editores de Roblox Studio: el modelo puede sugerir fragmentos de codigo Luau coherentes con el contexto gracias a su ajuste SFT sobre el corpus Roblox/luau_corpus.
- Generacion de scripts de gameplay para desarrolladores de Roblox: util para crear plantillas de comportamiento de NPCs, eventos o logica de inventario en Luau.
- Asistente de refactorizacion de codigo Luau: el modelo puede reescribir funciones o corregir patrones sintacticos especificos del lenguaje.
- Prototipado rapido de modulos Roblox: permite generar esqueletos de scripts para servicios y modulos en un entorno de desarrollo local sin depender de APIs en la nube.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (2,0 GB) y Q4_K_M (2,1 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp.
- Educacion y aprendizaje de Luau: el modelo puede explicar o generar ejemplos de codigo Luau para quienes aprenden el lenguaje.
- Integracion en pipelines de CI para validacion de sintaxis Luau: como generador de codigo de prueba o sugerencias en revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 6,5 GB (f16) solo para los pesos, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (el modelo base es compatible con text-generation-inference), transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base-Roblox-coder-Llama-3.2-3B-vLLM-GGUF | 3,21B | no disponible | Luau/Roblox | llama3.2 | GGUF en HF |
| Llama 3.2 3B (base) | 3,21B | 128K (segun documentacion de Llama 3.2) | Generalista | llama3.2 | HF |
| Qwen2.5-Coder 3B | ~3B | 32K | Codigo general | Apache 2.0 | HF |

Nota: los datos de contexto de Llama 3.2 3B y Qwen2.5-Coder 3B provienen de conocimiento general y no de la informacion proporcionada en esta ficha; se incluyen como referencia comparativa.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Especializado en Luau: su rendimiento en otros lenguajes de programacion puede ser inferior al de modelos generalistas del mismo tamano.
- Riesgo de alucinacion en APIs de Roblox: al ser un modelo pequeno (3B) ajustado con SFT, puede generar funciones o metodos inexistentes.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; es necesario revisar los terminos antes de uso en produccion.
- No se documenta la longitud de contexto soportada en la informacion disponible; conviene verificar en el modelo base.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del codigo generado.
- No hay benchmarks publicados que permitan validar el rendimiento real frente a alternativas.
- El repositorio tiene 320 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Base-Roblox-coder-Llama-3.2-3B-vLLM-GGUF
- Modelo base: https://huggingface.co/Pinkstack/Base-Roblox-coder-Llama-3.2-3B-vLLM
- Pagina de resumen del autor: https://hf.tst.eu/model#Base-Roblox-coder-Llama-3.2-3B-vLLM-GGUF
- Dataset: Roblox/luau_corpus (referenciado en la model card)
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
