# luispoveda93/MiniCPM5-2B-catalan-chat-lora

## Resumen

MiniCPM5-2B-catalan-chat-lora es un ajuste fino mediante LoRA del modelo base openbmb/MiniCPM5-2B, desarrollado por el usuario luispoveda93 y publicado en Hugging Face. El objetivo declarado por el nombre del repositorio es adaptar el modelo base a conversaciones en catalan mediante entrenamiento supervisado (SFT) con la libreria TRL de Hugging Face. El repositorio ocupa 0,4 GB, lo que es coherente con un adaptador LoRA y no con los pesos completos del modelo base.

El modelo se distribuye en formato safetensors y es compatible con la libreria transformers, ademas de estar marcado como compatible con endpoints. La model card es una plantilla autogenerada por TRL que no documenta el dataset de entrenamiento, el numero de pasos, la licencia efectiva ni los idiomas soportados mas alla de lo que sugiere el nombre. Se trata, por tanto, de un artefacto experimental de ajuste de idioma sin evaluacion publicada.

Su relevancia es limitada pero ilustrativa: muestra el flujo habitual de adaptacion de un modelo pequeno (2B) a un idioma de recursos medios como el catalan usando LoRA y SFT, un patron replicable para desarrolladores que quieran especializar modelos abiertos sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de openbmb/MiniCPM5-2B; no documentada en la model card) |
| Parametros totales | aproximadamente 2B (segun el nombre del modelo base; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el nombre indica catalan, pero la card no lo declara) |
| Licencia | no disponible (la card incluye el campo `licence: license`, sin valor concreto) |
| Formato de pesos | safetensors (adaptador LoRA; tamano del repo 0,4 GB) |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna en la informacion disponible. El modelo es un ajuste fino del base openbmb/MiniCPM5-2B, por lo que hereda la arquitectura de dicho modelo base, que no se describe en la card proporcionada. El entrenamiento se realizo con SFT (supervised fine-tuning) usando TRL 1.12.0, Transformers 5.16.1, PyTorch 2.14.0, Datasets 5.0.1 y Tokenizers 0.23.2, segun las versiones listadas en la model card. El tag `hf_jobs` indica que el entrenamiento se ejecuto mediante Hugging Face Jobs.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni hiperparametros del LoRA (rango, alpha, modulos objetivo). Tampoco se indica si el adaptador se fusiono con el modelo base o si debe cargarse por separado; el ejemplo de uso con `pipeline` sugiere que el repositorio se carga directamente, aunque no se aclara el mecanismo.

## Capacidades

- Generacion de texto conversacional en el idioma objetivo declarado (catalan), segun el nombre del repositorio; no hay evaluacion que lo confirme.
- Formato de chat con roles (`user`, `assistant`), tal como muestra el ejemplo de `pipeline` con una lista de mensajes.
- Compatibilidad con la libreria transformers y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la card no declara idiomas.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en catalan: el adaptador puede cargarse con `transformers.pipeline` para experimentar con respuestas en catalan sobre el modelo base MiniCPM5-2B, util en fases tempranas de desarrollo antes de invertir en un ajuste mayor.
- Evaluacion de la viabilidad de LoRA para idiomas de recursos medios: sirve como referencia reproducible del flujo TRL + SFT + Hugging Face Jobs para adaptar un modelo de 2B a una lengua concreta.
- Generacion de texto de bajo coste en entornos con GPU consumer: al partir de un modelo de aproximadamente 2B parametros, la inferencia es viable en tarjetas de gama media si se dispone de los pesos base y el adaptador.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para experimentos de DPO o RLHF sobre conversaciones en catalan, aunque no se documenta su calidad.
- Experimentos academicos de comparacion de tecnicas de fine-tuning: el repositorio registra versiones exactas de TRL, Transformers y PyTorch, lo que facilita reproducir el entorno.
- Integracion en pipelines de generacion de texto con la API de transformers: el ejemplo de la card muestra como invocar el modelo con mensajes estructurados y `max_new_tokens`, adecuado para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la card. Como referencia orientativa para un modelo de aproximadamente 2B en precision bf16, se situaria en torno a 4-5 GB de VRAM, y en torno a 1,5-2,5 GB con cuantizacion de 4 bits, pero estos valores no estan confirmados para este adaptador concreto.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar funcionamiento en GPU consumer como RTX 3060, RTX 4060 Ti o RTX 4090, y en GPU de datacenter como A100 o H100, pero no hay datos publicados.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base, aunque no confirmado.
- Opciones de despliegue: transformers (confirmado por la card); vLLM, llama.cpp, Ollama y TGI no estan documentados. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| luispoveda93/MiniCPM5-2B-catalan-chat-lora | ~2B (base) | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes | Adaptador LoRA SFT para catalan, sin evaluacion |
| openbmb/MiniCPM5-2B | ~2B | no disponible | no disponible | Hugging Face (modelo base) | Modelo base del que deriva este adaptador |
| Alternativas de ajuste al catalan de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada por TRL; no hay documentacion sobre el dataset, la calidad del ajuste ni el alcance real del soporte de catalan.
- Licencia no definida de forma explicita: el campo `licence: license` no concreta terminos, lo que impide determinar si el uso comercial esta permitido. Habria que consultar la licencia del modelo base openbmb/MiniCPM5-2B.
- Riesgo de alucinacion: no evaluado; al ser un ajuste SFT sobre un modelo de 2B, es esperable un comportamiento similar al del base, pero no hay datos.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no documentadas; el nombre sugiere catalan, pero no se especifica si el modelo mantiene capacidades en castellano, ingles u otros idiomas tras el ajuste.
- Al ser un adaptador LoRA, es posible que requiera cargar el modelo base por separado; la card no aclara el procedimiento exacto ni si los pesos estan fusionados.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/luispoveda93/MiniCPM5-2B-catalan-chat-lora
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio TRL: https://github.com/huggingface/trl
