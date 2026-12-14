# joshuaswarren/SelfForge-35B

## Resumen

SelfForge-35B es un modelo de lenguaje publicado en Hugging Face por el usuario joshuaswarren bajo el identificador `joshuaswarren/SelfForge-35B`. Segun la model card, se trata de un "modelo local de programacion auto-mejorable" enmarcado en un programa denominado RSI-3 (recursive self-improvement, presumiblemente). El repositorio mantiene en la rama `main` la ultima generacion verificada por compuertas de evaluacion, y cada checkpoint promocionado queda fijado mediante una etiqueta de revision inmutable con el formato `gen-X.Y`.

La informacion publica disponible es muy limitada: no se declara licencia, idiomas soportados, pipeline ni arquitectura. El tamano del repositorio es de 37,0 GB y los tags incluyen `safetensors` y `gguf`, lo que indica que se distribuyen pesos en ambos formatos. El nombre sugiere 35B parametros, aunque el propio repositorio advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de esa cifra.

En el momento de redactar esta ficha el modelo registra 0 descargas y 0 likes, y fue creado y actualizado el 14 de diciembre de 2026 con apenas unos minutos de diferencia. La unica generacion documentada es la gen-3.2, con un resultado medio de 0,7875 en el benchmark interno OptBench-v4 y un canary de codificacion general de 240 muestras sin regresiones. No hay resultados publicados en benchmarks estandar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere 35B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo (tipo de transformer, uso de mezcla de expertos, atencion lineal u otras variantes). La model card no describe la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de promocion por generaciones. Segun la model card, cada generacion se valida mediante "compuertas" (gates) que incluyen una prueba de paridad frente a una base incumbente en el benchmark interno OptBench-v4 y un canary de codificacion general. Para la gen-3.2 se reporta una paridad de 189/240 frente a 174/240 de la base (+15), con verificacion cruzada de 76/87 filas ganadoras, y un enfrentamiento directo pareado de 238/240 frente a 174/240. A partir de la gen-3.3.1 se aplica un canary pre-registrado denominado tsuki-50 bajo un arnes de promocion estricto. Los artefactos de verificacion se remiten a un repositorio privado (`omarchy-mplus-private`), por lo que no son auditables publicamente.

## Capacidades

- Generacion de codigo: el modelo se presenta explicitamente como un modelo de programacion, orientado a tareas de escritura y optimizacion de codigo.
- Auto-mejora por generaciones: el pipeline RSI-3 promociona checkpoints sucesivos validados por compuertas de evaluacion, lo que sugiere un ciclo de entrenamiento iterativo sobre el propio modelo.
- Evaluacion en benchmark interno de optimizacion (OptBench-v4): la model card reporta resultados especificos en esta prueba, lo que indica capacidad orientada a optimizacion de codigo.
- Conversacion: el tag `conversational` sugiere soporte de dialogos multi-turno, aunque no se detalla su alcance.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de infraestructura de endpoints compatible.
- Soporte de tool calling, agentes, vision, audio, modo thinking o capacidades multilingues: no disponible.

## Casos de uso

- Optimizacion de codigo en pipelines internos: el modelo reporta resultados en OptBench-v4, un benchmark orientado a optimizacion, por lo que encaja en tareas de refactorizacion y mejora de rendimiento de fragmentos de codigo dentro de un flujo controlado.
- Asistente de programacion en local: al distribuirse en GGUF, puede desplegarse en entornos sin conexion para autocompletado y generacion de codigo, siempre que se valide su calidad en el dominio concreto.
- Evaluacion de tecnicas de auto-mejora: el modelo es un caso de estudio para investigadores interesados en ciclos de promocion por generaciones con compuertas de paridad, ya que documenta el proceso aunque los artefactos sean privados.
- Prototipado conversacional sobre codigo: gracias al tag `conversational`, puede usarse para experimentar con dialogos tecnicos multi-turno en entornos de desarrollo.
- Despliegue mediante endpoints compatibles: el tag correspondiente permite integrarlo en infraestructuras de serving que expongan una API compatible, util para pruebas de integracion.
- Base para fine-tuning especifico de dominio: al ofrecerse en safetensors, puede servir como punto de partida para ajuste fino en tareas de codigo concretas, sujeto a verificar la licencia.

## Benchmarks y rendimiento

| Generacion | OptBench-v4 (media) | Delta vs anterior | Canary (n / regresiones) |
|---|---|---|---|
| gen-3.2 | 0,7875 | linea base (primera registrada) | 240 / 0 |

No se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de la tabla anterior proceden exclusivamente de la model card y corresponden a un benchmark interno no verificable de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (37,0 GB) incluye pesos en safetensors y GGUF, pero no permite derivar de forma fiable los requisitos de memoria; el propio repositorio advierte que no se infiera el tamano de los pesos a partir del recuento de parametros.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; depende del tamano real de los pesos y de la cuantizacion elegida, datos no publicados.
- Opciones de despliegue: los formatos safetensors y GGUF permiten, en principio, servir el modelo con llama.cpp u Ollama (GGUF) y con frameworks como vLLM o TGI (safetensors), aunque no se confirma compatibilidad ni configuracion recomendada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion publicada no permite identificar modelos comparables de forma rigurosa, ya que se desconocen arquitectura, parametros reales, contexto y licencia. Cualquier comparacion con modelos de codigo de tamano similar seria especulativa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican condiciones de uso, lo que impide determinar si el uso comercial esta permitido. Es un bloqueo para produccion.
- Recuento de parametros no verificado: el nombre del modelo sugiere 35B, pero el repositorio advierte explicitamente que no se infiera el tamano de los pesos ni la VRAM a partir de esa cifra.
- Benchmarks no auditables: los resultados de OptBench-v4 y del canary provienen de un benchmark interno y de artefactos alojados en un repositorio privado, sin verificacion independiente.
- Riesgo de alucinacion: no evaluado; no hay datos publicados sobre tasas de alucinacion en tareas de codigo.
- Idiomas y contexto desconocidos: no se declara soporte multilingue ni longitud de contexto, lo que limita su uso en escenarios que dependan de ventanas largas o de idiomas distintos del ingles.
- Madurez y traccion nulas: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.
- Sesgos: no disponible.
- Trazabilidad del proceso de auto-mejora: el ciclo RSI-3 se describe de forma resumida y remite a un repositorio privado, por lo que no es posible reproducir ni auditar las compuertas de promocion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B
- Repositorio de verificaciones RSI-3 (privado, citado en la model card): omarchy-mplus-private
- Paper, blog, demo o repositorio publico adicional: no disponible
