# FWKV/Fables

## Resumen

Fables es un modelo de generacion de texto de 111,7 millones de parametros desarrollado por FWKV (FlameF0X) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo conversacional orientado a la generacion de historias y fabulas, construido sobre la arquitectura FWKV, una variante de red neuronal recurrente (RNN) con codigo personalizado que requiere `trust_remote_code=True` para su carga en `transformers`.

El modelo emplea un pipeline de `text-generation` con una plantilla de chat propia basada en etiquetas `<|system|>`, `<|user|>` y `<|assistant|>`, y esta etiquetado tambien como `feature-extraction`, lo que sugiere que la arquitectura FWKV puede exponer representaciones internas ademas de la generacion autoregresiva. Con un tamano de repositorio de 0,4 GB en formato safetensors, esta disenado para ejecutarse en hardware muy modesto, incluyendo CPU o GPUs de consumo.

Su relevancia radica en ser un ejemplo de arquitectura alternativa a los transformers clasicos (RNN con mecanismo propietario) aplicada a generacion conversacional en ingles, con un peso reducido que facilita experimentacion local. No obstante, la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN con arquitectura propietaria FWKV (custom_code) |
| Parametros totales | 111.727.872 (~111,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

Fables se basa en la arquitectura FWKV, una red neuronal recurrente (RNN) de diseno propio identificada por el tag `fwkv` y el tag `rnn` en la model card. A diferencia de los transformers con atencion cuadratica, las arquitecturas recurrentes procesan secuencias de forma secuencial manteniendo un estado oculto, lo que en principio reduce el coste computacional por token y la huella de memoria en inferencia. El modelo requiere codigo personalizado (`custom_code`), por lo que no funciona con una instalacion estandar de `transformers` sin `trust_remote_code=True`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La unica informacion sobre el entrenamiento se deduce de la plantilla de chat, que indica que el modelo fue ajustado para responder como un asistente que escribe historias y fabulas cuando se le solicita, con un prompt de sistema fijo que lo describe como "Fables, a helpful assistant made by FlameF0X on HuggingFace built on top of the FWKV architecture".

## Capacidades

- Generacion de texto autoregresiva en ingles, con enfasis en narrativa, historias y fabulas.
- Formato conversacional con roles `system`, `user` y `assistant` mediante plantilla de chat propia.
- Extraccion de caracteristicas (`feature-extraction`), segun los tags del repositorio.
- Generacion con parametros de muestreo configurables (`temperature`, `top_k`, `max_new_tokens`, `do_sample`).
- Uso mediante `pipeline("text-generation")` de `transformers` con `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Generacion de fabulas e historias cortas: el modelo esta explicitamente ajustado para responder a peticiones como "Write a fable about a fox and a crow", usando la plantilla de chat con prompt de sistema que lo orienta a la narrativa. Adecuado para prototipos de generacion creativa en ingles.
- Prototipado de asistentes conversacionales ligeros: su tamano de ~111,7 M de parametros permite desplegar un chatbot basico en CPU o en una GPU de consumo para pruebas de concepto, evaluando la plantilla de chat y el flujo multi-turno antes de migrar a modelos mayores.
- Experimentacion con arquitecturas recurrentes: investigadores interesados en comparar RNN frente a transformers en tareas de generacion de texto pueden usar Fables como caso de estudio reproducible con pesos abiertos y licencia permisiva.
- Educacion y demostraciones locales: el modelo cabe en 0,4 GB de repositorio y se carga con el pipeline de `transformers`, lo que lo hace util para ensenar conceptos de generacion autoregresiva, plantillas de chat y muestreo en entornos sin GPU.
- Extraccion de caracteristicas para tareas auxiliares: el tag `feature-extraction` sugiere que las representaciones internas del modelo pueden emplearse en clasificacion o clustering de texto en ingles, aunque no se documenta el procedimiento.
- Generacion de contenido narrativo para juegos o prototipos: con `temperature` y `top_k` ajustables, puede integrarse en prototipos de ficcion interactiva o generacion de dialogos de personajes en ingles, siempre con supervision humana por el riesgo de alucinacion.
- Evaluacion de codigo personalizado en `transformers`: util como banco de pruebas para desarrolladores que quieran validar el flujo `trust_remote_code=True` y el empaquetado de arquitecturas no estandar en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 111,7 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 0,45 GB; en fp16/bf16 alrededor de 0,22 GB. La memoria adicional depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs integradas son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")` y `trust_remote_code=True` es el metodo documentado. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura RNN con codigo personalizado, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de categoria (modelos de ~100-150 M de parametros para generacion de texto en ingles), podrian citarse alternativas como GPT-2 (124 M, licencia MIT, arquitectura transformer), pero no se han encontrado datos comparativos publicados para Fables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Arquitectura |
|---|---|---|---|---|
| Fables (FWKV) | 111,7 M | no disponible | Apache 2.0 | RNN (FWKV) |
| GPT-2 | 124 M | 1024 tokens | MIT | Transformer |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo entrenado solo en ingles y de tamano reducido, es probable que presente sesgos de genero, culturales y de dominio.
- Riesgo de alucinacion: alto en modelos de este tamano; no se documenta ningun mecanismo de mitigacion ni evaluacion de fidelidad.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada, lo que impide planificar despliegues con conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso de `trust_remote_code=True` implica ejecutar codigo del autor, lo que anade un riesgo de seguridad en produccion que debe evaluarse.
- Caveats para produccion: el modelo depende de codigo personalizado no auditado, no tiene benchmarks publicados, no se documentan versiones cuantizadas ni soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama), y su ajuste esta orientado a fabulas e historias, por lo que su comportamiento fuera de ese dominio es incierto.
- La plantilla de chat incluye un prompt de sistema fijo que puede no ser adecuado para todos los casos de uso; conviene revisarla antes de desplegar.
- El numero de descargas (73) y likes (5) indica una adopcion muy baja, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/FWKV/Fables
- Banner del modelo: https://huggingface.co/FWKV/Fables/resolve/main/banner.png
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
