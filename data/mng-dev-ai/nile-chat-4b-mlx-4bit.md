# Mng-dev-ai/Nile-Chat-4B-MLX-4bit

## Resumen

Nile-Chat-4B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo MBZUAI-Paris/Nile-Chat-4B, un modelo conversacional especializado en arabe egipcio (arz) construido sobre Gemma 3 4B. Lo publica el usuario Mng-dev-ai y su proposito es ofrecer una version ligera ejecutable en Apple Silicon mediante el framework MLX, con un peso aproximado de 2,2 GB.

El modelo resuelve un nicho concreto: la generacion de texto y la traduccion en arabe egipcio conversacional, un dialecto con poca cobertura en los modelos generalistas. La cuantizacion a 4 bits con grupo de 64 reduce el consumo de memoria respecto al modelo original de 4B parametros, manteniendo el pipeline de text-generation y la plantilla de chat del modelo base.

Es relevante para desarrolladores que despliegan asistentes o aplicaciones de dictado en macOS sobre chips Apple, como la propia app Masry Dictate del autor, que lo utiliza como motor. No se dispone de datos de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (gemma3_text), segun el tag del modelo |
| Parametros totales | 4B (heredados del modelo base Nile-Chat-4B; recuento de parametros no verificado en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | arz (arabe egipcio), ar (arabe estandar), en (ingles) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | MLX safetensors (repo de ~2,2 GB) |

## Arquitectura y entrenamiento

El modelo deriva de MBZUAI-Paris/Nile-Chat-4B, que a su vez se basa en Gemma 3 4B. La arquitectura corresponde a la familia gemma3_text, un transformer decoder-only con atencion por ventanas deslizantes en algunas capas, aunque la model card no detalla la configuracion exacta de capas ni la longitud de contexto.

El ajuste fino del modelo base se realizo sobre el dataset MBZUAI-Paris/Egyptian-SFT-Mixture, orientado a instrucciones y conversacion en arabe egipcio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta solo aplica cuantizacion post-entrenamiento con `mlx_lm.convert --quantize --q-bits 4 --q-group-size 64` (mlx-lm 0.32), sin otros cambios respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en arabe egipcio, arabe estandar e ingles.
- Traduccion entre arabe egipcio e ingles mediante prompts especificos del autor.
- Seguimiento de instrucciones en arabe egipcio; segun la model card, ignora instrucciones escritas en ingles.
- Soporte de plantilla de chat mediante `apply_chat_template` de mlx-lm.
- Capacidades de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Dictado y transcripcion en macOS: el modelo se usa en Masry Dictate, una app de dictado para arabe egipcio, gracias a su formato MLX optimizado para Apple Silicon y su peso de 2,2 GB.
- Traduccion de arabe egipcio a ingles: enviando un mensaje de usuario con el formato `ترجم من المصري للإنجليزي:` seguido del texto, el modelo produce la traduccion, util en atencion al cliente o soporte local.
- Asistentes conversacionales en dialecto egipcio: para chatbots dirigidos a usuarios que se comunican en arz, donde los modelos generalistas suelen responder en arabe estandar.
- Prototipado local en portatiles Apple: permite probar un modelo de 4B cuantizado sin GPU dedicada, con carga rapida desde disco.
- Aplicaciones de accesibilidad en dispositivos Apple: integracion en apps nativas de macOS que requieran generacion de texto en arabe egipcio sin conexion a la nube.
- Filtrado y normalizacion de texto dialectal: clasificacion o reescritura de mensajes en arz dentro de pipelines de datos, aprovechando el ajuste fino sobre Egyptian-SFT-Mixture.
- Educacion y aprendizaje de arabe egipcio: generacion de ejemplos y traducciones para materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~2,2 GB de pesos en 4 bits, mas overhead de KV cache y runtime; el consumo real depende de la longitud de contexto, no disponible.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente.
- Compatibilidad con GPU NVIDIA o AMD: no disponible; el formato MLX esta orientado a Apple Silicon.
- Cabe en consumer GPU: si, en equipos Apple con al menos 8 GB de memoria unificada (estimacion basada en el tamano del repo).
- Opciones de despliegue: mlx-lm (libreria nativa del formato), con carga mediante `load` y generacion con `generate`; vLLM, llama.cpp, Ollama o TGI no soportan MLX de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nile-Chat-4B-MLX-4bit | 4B (base) | No disponible | arz, ar, en | Gemma | MLX 4-bit |
| MBZUAI-Paris/Nile-Chat-4B | 4B | No disponible | arz, ar, en | Gemma | Safetensors (full precision) |
| Gemma 3 4B | 4B | No disponible | Multilingue (incluye arabe) | Gemma | Safetensors, GGUF |

La diferencia principal frente al modelo base es el formato y la cuantizacion: esta version ocupa 2,2 GB y esta pensada para Apple Silicon, mientras que el original de MBZUAI-Paris conserva los pesos sin cuantizar. Frente a Gemma 3 4B, Nile-Chat esta ajustado especificamente para arabe egipcio, aunque no hay datos de benchmarks que cuantifiquen la mejora.

## Limitaciones y advertencias

- Segun la model card, el modelo sigue instrucciones en arabe egipcio e ignora las escritas en ingles; esto limita su uso con prompts en ingles.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base sin cuantizar; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La longitud de contexto no esta documentada, lo que dificulta planificar usos con conversaciones largas.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el repo incluye un boton de aceptacion de licencia (gated).
- Los derechos del modelo original pertenecen a MBZUAI-Paris y Google.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El recuento de parametros no esta verificado en el repo; el tamano de 4B se infiere del nombre y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mng-dev-ai/Nile-Chat-4B-MLX-4bit
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Dataset de ajuste: https://huggingface.co/datasets/MBZUAI-Paris/Egyptian-SFT-Mixture
- Repositorio MLX: https://github.com/ml-explore/mlx
- App Masry Dictate: https://github.com/Mng-dev-ai/masry-dictate
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
