# Eyesix/gemma-4-12B-it-eoc-min-GGUF

## Resumen
Eyesix/gemma-4-12B-it-eoc-min-GGUF es una cuantizacion GGUF compacta del modelo google/gemma-4-12b-it, distribuida por el usuario Eyesix. Pertenece a la serie EoC-Min, cuyo objetivo declarado es reducir el peso del modelo hasta el minimo que mantenga una generacion coherente en varios dominios sobre hardware local restringido.

El modelo base tiene 11.907.350.576 parametros y es conversacional, de tipo text-generation. El repositorio pesa 4,3 GB y contiene un unico archivo GGUF de 4.295,1 MB, con lo que un modelo de cerca de 12B queda en un rango de memoria que puede ejecutarse en GPU de consumo medianas y altas mediante llama.cpp u Ollama.

La relevancia es practica: ofrece una via para desplegar en local un modelo de la familia Gemma 4 sin requerir infraestructura de datacenter. La model card no detalla el esquema de cuantizacion empleado ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base google/gemma-4-12b-it (no se detalla en la model card) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (esquema exacto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (metadatos); la model card remite a la Gemma 4 License del modelo original |
| Formato de pesos | GGUF (un archivo: gemma-4-12B-it-eoc-min.gguf, 4.30 GB) |

## Arquitectura y entrenamiento
El modelo es una conversion a GGUF del base google/gemma-4-12b-it, de aproximadamente 11,9 mil millones de parametros. La model card no describe la arquitectura interna del base (tipo de atencion, capas, cabeceras) ni datos de entrenamiento, tokens vistos, composicion del dataset o metodos de alineacion como RLHF o DPO.

Tampoco se especifica el proceso de cuantizacion de la serie EoC-Min: no se indica si es Q4, Q3 o una mezcla de precisiones, solo que busca el menor peso viable con coherencia multi-dominio. La model card menciona una build equilibrada por defecto en el repositorio hermano gemma-4-12B-it-eoc-GGUF, sugeriendo que esta variante -min prioriza el tamano sobre la calidad.

## Capacidades
- Generacion de texto conversacional (pipeline_tag: text-generation).
- Instrucciones en formato chat ("-it" en el nombre del base).
- Compatible con llama.cpp y Ollama, lo que permite ejecucion local.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de codigo, matematicas, vision o tool calling: no disponibles en la informacion.
- Idiomas: no disponibles en la informacion.

## Casos de uso
- Asistente conversacional local en equipos con 8-16 GB de VRAM: el GGUF de 4,3 GB cabe en memoria de GPU de consumo, permitiendo ejecutar el modelo sin conexion a la nube para chat de proposito general.
- Prototipado offline con Ollama: la instruccion `ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF` simplifica pruebas rapidas de prompts en portatiles y equipos de sobremesa.
- Evaluacion de la compresion EoC-Min como linea de investigacion: comparar esta build con el repositorio hermano equilibrado permite medir la relacion entre tamano y calidad subjetiva.
- Integracion en pipelines de llama.cpp: el comando documentado con `-ngl 99 -fa on` permite evaluar offloading completo en GPU y activacion de flash attention en servidores de pruebas.
- Aplicaciones de texto en entornos aislados (laboratorio, embedded, sin red): el formato GGUF y el tamano reducido facilitan despliegues sobre CPU con llama-cli.
- Base para generacion de texto en prototipos de herramientas conversacionales donde no se requiere baja latencia ni contexto muy largo, pero si reproducibilidad local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 4-6 GB para el archivo GGUF de 4.3 GB, dependiendo del offload y del contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para carga completa del archivo; A100, H100 o RTX 4090 sobran para este tamano.
- Compatibilidad con GPU de consumo: probablemente cabe en RTX 3060 12GB, RTX 4070, RTX 4090 y gamas similares; no hay datos oficiales de consumo.
- Despliegue: llama.cpp (documentado en la model card) y Ollama (documentado); otros motores GGUF no se mencionan.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/gemma-4-12B-it-eoc-min-GGUF (este) | 11.907.350.576 | no disponible | GGUF (4,3 GB) | apache-2.0 / Gemma 4 License | Hugging Face, llama.cpp, Ollama |
| Eyesix/gemma-4-12B-it-eoc-GGUF (build equilibrada) | 11.907.350.576 (herencia) | no disponible | GGUF (tamano no disponible) | apache-2.0 | Hugging Face |
| google/gemma-4-12b-it (modelo base) | ~12B | no disponible | pesos originales, no disponible | Gemma 4 License | Hugging Face |

## Limitaciones y advertencias
- Es una cuantizacion agresiva orientada al minimo tamano; la perdida de calidad frente al modelo base y frente a la build equilibrada no esta cuantificada.
- No se publican evals ni benchmarks; no hay garantia documentada de rendimiento en tareas concretas.
- Riesgo de alucinacion no evaluado en la model card.
- Idiomas soportados no declarados; no se garantiza soporte de castellano.
- Longitud de contexto no disponible; aplicaciones que requieran ventanas largas deben validarse antes de produccion.
- La model card remite a la Gemma 4 License del modelo original pese a los metadatos apache-2.0; conviene revisar los terminos exactos antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; sin validacion de la comunidad.
- Sin informacion sobre sesgos conocidos.

## Enlaces
- Hugging Face: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Build equilibrada de la serie: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
