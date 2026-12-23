# gorpix/Hieronymus-2.4M

## Resumen

Hieronymus-2.4M es un modelo de lenguaje de tipo transformer de 2,4 millones de parametros (2.436.674 exactamente, segun los metadatos del Hub) desarrollado por el usuario gorpix. Su proposito declarado es funcionar como asistente de texto completamente offline bajo Windows 3.1 sobre un procesador 486, lo que lo convierte en un ejercicio de retroinformatica mas que en un modelo de proposito general.

El modelo se distribuye en FP32 (safetensors) junto con un componente adicional denominado Engram, una memoria de n-gramas de 2.109.442 parametros que el autor marca como opcional, y versiones cuantizadas propietarias en formato BIN destinadas a su propio motor de inferencia. Incluye un tokenizador BPE de 1.024 tokens. La model card lo etiqueta explicitamente como trabajo en curso y anuncia que los benchmarks llegaran mas adelante.

Su relevancia es acotada pero clara: demuestra que es posible ejecutar generacion de texto con pesos de pocos megabytes en hardware de principios de los anos noventa, con una licencia MIT permisiva. No es un modelo competitivo frente a LLMs modernos, sino una pieza de ingenieria extrema de bajo consumo de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone) con memoria de n-gramas auxiliar (Engram); detalles internos no disponibles |
| Parametros totales | 2.436.674 (backbone) + 2.109.442 (Engram, opcional) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (original); IQ4_NL_M propietario (~5,0 bits por peso, 6,9 almacenados) para el backbone; 4-bit para Engram; imagenes de disquete de 1,44 MB con empaquetado Huffman (4,76 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32) y BIN propietario para el motor Hieronymus |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo consta de un backbone transformer de 2,4 millones de parametros y un modulo complementario llamado Engram, descrito como memoria de n-gramas de 2,1 millones de parametros y marcado como opcional. El tokenizador es un BPE de 1.024 tokens, definido en el fichero `bpe1024.json`, y la configuracion de arquitectura reside en `config.json`.

No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas en atencion o decodificacion. La cuantizacion IQ4_NL_M es una etiqueta propia del proyecto, no un tipo de llama.cpp: combina codigos de 4 bits no uniformes en la entrada de la FFN, 5 bits no uniformes en atencion y salida de la FFN, y 7 bits uniformes en embeddings y ultima capa, con escalas por fila. Estos ficheros solo se ejecutan en el motor Hieronymus, no en llama.cpp.

## Capacidades

- Generacion de texto en ingles, unica tarea declarada en el pipeline (`text-generation`).
- Tokenizacion BPE con vocabulario de 1.024 tokens, muy reducido para estandares actuales.
- Ejecucion offline en Windows 3.1 sobre hardware 486, segun la model card.
- Memoria de n-gramas opcional (Engram) para complementar el backbone.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Demostracion de inferencia en retroinformatica: ejecutar generacion de texto en un 486 con Windows 3.1 usando los ficheros BIN cuantizados (2,10 MB el backbone y 1,19 MB Engram), que caben en disquete de 1,44 MB.
- Educacion sobre cuantizacion extrema: estudiar el esquema IQ4_NL_M y el empaquetado Huffman como ejemplo practico de compresion de pesos por debajo de 5 bits por peso.
- Experimentos de investigacion sobre modelos diminutos: emplear el backbone de 2,4 M de parametros como banco de pruebas para estudiar escalado, tokenizacion de vocabulario reducido o memorias de n-gramas.
- Prototipado de motores de inferencia propios: los ficheros `config.json` y `bpe1024.json` permiten reimplementar el pipeline en C o ensamblador para entornos sin dependencias modernas.
- Arte generativo y demos retro: integrar el modelo en emuladores de DOS/Windows 3.1 o en instalaciones de computacion vintage.
- Docencia sobre licencias y publicacion de modelos: caso de estudio de un repositorio con licencia MIT y artefactos de bajo peso para distribucion en medios fisicos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni tareas que requieran contexto largo o multilingue, dado su tamano y la ausencia de datos de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que es un trabajo en curso y que los benchmarks llegaran proximamente.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las configuraciones. El backbone FP32 ocupa 9,75 MB y Engram 8,44 MB; las versiones cuantizadas suman 3,29 MB (2,10 MB + 1,19 MB).
- GPU recomendadas: no se requiere GPU. El objetivo declarado es un 486 con Windows 3.1, es decir, CPU sin aceleracion.
- Cabe en cualquier GPU de consumo, incluida una iGPU o una GPU integrada de hace mas de una decada, aunque el modelo no esta pensado para ellas.
- Opciones de despliegue: motor Hieronymus propietario para los ficheros BIN. Los safetensors FP32 pueden cargarse con PyTorch o cualquier runtime que los soporte, pero no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI; los BIN no son compatibles con llama.cpp.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de la misma categoria. A modo de referencia estructural, se comparan modelos diminutos de generacion de texto:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hieronymus-2.4M | 2,44 M (+2,11 M Engram) | no disponible | MIT | Orientado a Windows 3.1 en 486; cuantizacion propietaria |
| SmolLM-135M | 135 M | no disponible en esta ficha | Apache 2.0 | Modelo pequeno moderno, ejecutable en CPU |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Referencia historica de 2019 |
| TinyStories (modelos de ~1-10 M) | variable | no disponible | variable | Orientados a investigacion de lenguaje en modelos minimos |

La comparativa de rendimiento no es posible porque Hieronymus-2.4M no publica benchmarks.

## Limitaciones y advertencias

- Modelo en desarrollo: la model card lo declara trabajo en curso y sin benchmarks, por lo que no hay evidencia publicada de calidad.
- Tamano extremadamente reducido (2,4 M de parametros) y vocabulario BPE de solo 1.024 tokens: la coherencia y la riqueza lexica seran muy limitadas.
- Solo ingles; no hay soporte multilingue.
- Riesgo alto de alucinacion y de texto incoherente, esperable en esta escala.
- Contexto maximo no documentado, lo que impide planificar usos que dependan de ventanas largas.
- Los ficheros cuantizados BIN solo funcionan en el motor Hieronymus; no son portables a llama.cpp ni a otros runtimes.
- La cuantizacion IQ4_NL_M es una etiqueta del proyecto, no un estandar reconocido; su reproducibilidad fuera del motor original no esta garantizada.
- Licencia MIT permisiva para uso comercial, pero la ausencia de datos de entrenamiento impide evaluar procedencia y posibles sesgos del corpus.
- No apto para produccion en tareas de usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/gorpix/Hieronymus-2.4M
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
