# Mng-dev-ai/Nile-Chat-4B-MLX-8bit

## Resumen

Nile-Chat-4B-MLX-8bit es una conversion cuantizada a 8 bits del modelo Nile-Chat-4B, desarrollado por MBZUAI-Paris y basado en Gemma 3 4B, especializado en arabe egipcio (arz). La version que nos ocupa la publica Mng-dev-ai para ejecucion en Apple Silicon mediante MLX, con un tamano de repositorio de 4,2 GB.

El modelo resuelve el problema de la baja cobertura del dialecto egipcio en los LLM generalistas: esta ajustado con el dataset Egyptian-SFT-Mixture y responde a instrucciones redactadas en arabe egipcio. Su relevancia practica radica en que permite desplegar un asistente conversacional de arabe egipcio en local sobre hardware Apple, sin depender de servicios en la nube.

Al estar construido sobre Gemma 3 4B, hereda la arquitectura Gemma 3 (modelo de texto) y la licencia Gemma, con contexto de 128K tokens en el modelo base. Esta variante concreta solo cambia la cuantizacion: 8 bits con grupo de 64, sin otras modificaciones respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B, tipo `gemma3_text`) |
| Parametros totales | 4B (segun nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | Arabe egipcio (arz), arabe (ar), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors en formato MLX (`mlx_lm`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 3 4B en su variante de texto (`gemma3_text`), un transformer denso de 4.000 millones de parametros. Sobre esa base, MBZUAI-Paris realizo un ajuste supervisado (SFT) con el dataset Egyptian-SFT-Mixture para especializar el modelo en arabe egipcio conversacional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version publicada por Mng-dev-ai es una conversion mecanica: `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64` con mlx-lm 0.32, sin cambios adicionales en pesos ni tokenizador. El proposito es reducir el peso a unos 4,2 GB para inferencia en Apple Silicon. No se documentan innovaciones tecnicas propias de esta variante.

## Capacidades

- Generacion de texto conversacional en arabe egipcio, arabe estandar e ingles.
- Instrucciones: el modelo sigue instrucciones escritas en arabe egipcio e ignora las escritas en ingles, segun la model card.
- Traduccion desde arabe egipcio a ingles mediante un prompt especifico de un solo turno de usuario, sin mensaje de sistema.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Dictado por voz en macOS: es el caso de uso declarado por el autor, que lo integra en Masry Dictate, una aplicacion de dictado para arabe egipcio. El modelo transcribe y procesa el texto dictado en local sobre Apple Silicon.
- Traduccion de arabe egipcio a ingles: con el prompt de traduccion documentado, puede usarse para traducir mensajes, subtitulos o contenido informal en dialecto egipcio.
- Atencion al cliente en dialecto egipcio: permite conversaciones multi-turno en el dialecto que usan los usuarios reales, algo que los modelos generalistas suelen resolver mal o derivando a arabe estandar.
- Procesamiento de contenido en redes sociales: analisis y respuesta a comentarios escritos en arabe egipcio coloquial, donde el modelo esta especializado.
- Asistente local sin conexion: al ejecutarse con MLX en un Mac, permite un chatbot privado que no envia datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de aplicaciones de voz o texto para el mercado egipcio: integrable via `mlx_lm` en pipelines de Python para pruebas de concepto de productos dirigidos a ese mercado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 4,2 GB de pesos en 8 bits; con overhead de contexto y runtime, se recomienda al menos 6-8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), requisito del runtime MLX.
- No es ejecutable directamente en GPU NVIDIA con este formato; para ello habria que usar el modelo base en safetensors o convertirlo a GGUF.
- Despliegue: `mlx_lm` (libreria declarada); tambien podria convertirse a GGUF para llama.cpp u Ollama, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nile-Chat-4B-MLX-8bit | 4B | no disponible | arz, ar, en | Gemma | MLX 8-bit |
| MBZUAI-Paris/Nile-Chat-4B (base) | 4B | no disponible | arz, ar, en | Gemma | safetensors |
| Gemma 3 4B (Google) | 4B | 128K (segun documentacion de Gemma 3) | multilingue | Gemma | safetensors, GGUF |

La ventaja de esta variante frente al modelo base es el menor consumo de memoria y la ejecucion nativa en Apple Silicon; frente a Gemma 3 4B, la especializacion en arabe egipcio a costa de un ajuste menos generalista.

## Limitaciones y advertencias

- El modelo ignora instrucciones en ingles segun la model card; no es adecuado como asistente general en ingles.
- Riesgo de alucinacion inherente a un modelo de 4B ajustado con SFT; no se documentan evaluaciones de fiabilidad.
- La cuantizacion a 8 bits puede degradar ligeramente la calidad respecto al modelo base en 16 bits.
- Licencia Gemma: sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; es necesario aceptar la licencia (gate) y revisar las restricciones de uso comercial antes de desplegar.
- Solo ejecutable con MLX en Apple Silicon; no hay soporte documentado para otros runtimes.
- El contexto efectivo no se documenta; no asumir la ventana del modelo base sin verificar.
- Solo 19 descargas y 0 likes: ecosistema minimo, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Mng-dev-ai/Nile-Chat-4B-MLX-8bit
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Dataset de ajuste: MBZUAI-Paris/Egyptian-SFT-Mixture (referenciado en la model card)
- Aplicacion que lo usa: https://github.com/Mng-dev-ai/masry-dictate
- MLX: https://github.com/ml-explore/mlx
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
