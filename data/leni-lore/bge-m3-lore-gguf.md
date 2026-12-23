# leni-lore/bge-m3-lore-GGUF

## Resumen

`leni-lore/bge-m3-lore-GGUF` es un modelo de extraccion de caracteristicas (embeddings) derivado de `BAAI/bge-m3`, afinado por el autor `leni-lore` para funcionar como componente auxiliar del mod **Lore** de The Sims 4. Su funcion concreta es convertir en vectores las frases que el jugador escribe a un Sim, de modo que el mod pueda clasificar la intencion de la frase (preguntar, invitar, disculparse, etc.) y su tema. No genera texto en ningun caso.

El modelo es un encoder puro cuantizado a Q8_0 en formato GGUF, con 566.703.104 parametros de pesos completos y un repositorio de 0,6 GB. Esta entrenado sobre conversaciones cortas escritas para Lore en italiano, ingles y espanol, junto con frases sinteticas generadas con modelos de lenguaje; no se usaron datos de jugadores.

Su relevancia es acotada pero clara: es un ejemplo de modelo de embeddings pequeno, local y con licencia MIT pensado para ejecutarse en el equipo del usuario dentro de un flujo de juego, sin enviar texto a servidores externos. No obstante, el propio autor advierte de que el archivo solo produce embeddings y que la logica que los convierte en intencion y tema vive dentro del mod, por lo que su utilidad fuera de Lore es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de BAAI/bge-m3), solo embeddings |
| Parametros totales | 566.703.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor usado en el ejemplo de ejecucion con `-c 512`) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Italiano, ingles y espanol |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-m3`, un encoder de la familia BERT orientado a recuperacion y embeddings multilingues, y se ha afinado manteniendo unicamente la parte encoder. La salida es un vector por frase, con pooling de tipo CLS segun el comando de referencia (`--pooling cls`). El archivo distribuido esta cuantizado a Q8_0 para su uso con llama.cpp.

Los datos de entrenamiento consisten en conversaciones cortas escritas especificamente para Lore en italiano, ingles y espanol, complementadas con frases sinteticas generadas por modelos de lenguaje. El autor indica explicitamente que no se emplearon datos de jugadores. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de alineacion como RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Generacion de embeddings de frases cortas en italiano, ingles y espanol.
- Clasificacion implicita de intencion y tema, siempre que se combine con la logica de post-procesado que reside en el mod Lore.
- Ejecucion local con llama.cpp en modo servidor de embeddings (`llama-server --embedding`).
- No genera texto: el autor lo indica de forma explicita.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada a los tres idiomas declarados (it, en, es).

## Casos de uso

- Clasificacion de intenciones en el mod Lore para The Sims 4: el modelo vectoriza la frase del jugador y el mod la mapea a una intencion (preguntar, invitar, disculparse) y a un tema, permitiendo conversaciones mas naturales con los Sims.
- Ejecucion local en el equipo del jugador: al ser un GGUF de 0,6 GB, la inferencia ocurre en la maquina del usuario sin enviar texto a servicios externos, lo que encaja con el requisito de privacidad descrito en la model card.
- Integracion en aplicaciones de escritorio con llama.cpp: cualquier aplicacion que necesite embeddings multilingues de frases cortas en it/en/es puede cargar el archivo con `llama-server --embedding --pooling cls -c 512`.
- Prototipado de pipelines de recuperacion o similitud semantica en tres idiomas: al estar bajo licencia MIT y en formato GGUF, sirve como base para experimentos de busqueda semantica de baja latencia en entornos sin GPU dedicada.
- Filtrado y agrupacion de mensajes cortos en espanol, italiano e ingles: util para deduplicar o clusterizar entradas breves de usuario en aplicaciones de chat o formularios.
- Evaluacion de tecnicas de cuantizacion Q8_0 sobre encoders bge-m3: el archivo permite comparar la calidad de embeddings cuantizados frente al modelo base original en tareas de similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB con la cuantizacion Q8_0 publicada (tamano del archivo: 634.553.664 bytes).
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la aplicacion Lore Advanced Conversations ofrece la descarga si la tarjeta grafica tiene al menos 12 GB de memoria, aunque ese umbral parece referirse al conjunto de la aplicacion y no solo a este archivo.
- Cabe en GPU de consumo: si, por el tamano del archivo es viable en tarjetas consumer con varios GB de VRAM; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server -m bge-m3-lore-Q8_0.gguf --embedding --pooling cls -c 512`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leni-lore/bge-m3-lore-GGUF | 566.703.104 | 512 tokens (segun ejemplo de ejecucion) | Encoder de embeddings, GGUF Q8_0 | MIT | Hugging Face |
| BAAI/bge-m3 (modelo base) | no disponible en la informacion | no disponible en la informacion | Encoder de embeddings multilingue | MIT (segun la model card) | Hugging Face |
| Otras alternativas de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base `BAAI/bge-m3`, del que este archivo es una version afinada y cuantizada a Q8_0. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- El archivo solo produce embeddings; la parte que transforma esos vectores en intencion y tema esta dentro del mod Lore, por lo que el modelo es de poca utilidad por si solo.
- Entrenado exclusivamente con conversaciones cortas en italiano, ingles y espanol; no hay garantia de comportamiento en otros idiomas.
- Ventana de contexto de 512 tokens segun el ejemplo de ejecucion: no es adecuado para documentos largos.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si existe riesgo de clasificacion erronea de intencion o tema en frases ambiguas.
- Los datos de entrenamiento incluyen frases sinteticas generadas por modelos de lenguaje, lo que puede introducir sesgos o artefactos de esos modelos.
- Licencia MIT: permite uso comercial, pero el autor recuerda que bge-m3 fue creado por BAAI y que Lore es un mod hecho por fans, no respaldado por Electronic Arts, BAAI ni Hugging Face.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/leni-lore/bge-m3-lore-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-m3
- llama.cpp: https://github.com/ggml-org/llama.cpp
