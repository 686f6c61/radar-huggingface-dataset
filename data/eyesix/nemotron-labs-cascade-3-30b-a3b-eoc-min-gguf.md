# Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF es una cuantizacion GGUF de muy baja precision (2,818 bits por peso) del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Eyesix. El modelo base lo desarrolla NVIDIA y, por su nomenclatura, es un transformer con mezcla de expertos (MoE) de 30.000 millones de parametros totales y unos 3.000 millones activos, aunque la model card de la cuantizacion no detalla la arquitectura.

La publicacion pertenece a la serie EoC-Min de su autor, cuyo objetivo declarado es llevar la compresion de pesos abiertos al minimo espacio de memoria viable manteniendo generacion coherente en varios dominios sobre hardware local limitado. El archivo pesa 11,13 GB y representa una reduccion del 82,4 % frente a los pesos en BF16, lo que permite ejecutar un modelo de 31.577.940.288 de parametros en equipos de consumo con 12 GB de VRAM o incluso menos con offload.

Es relevante ahora porque ofrece una alternativa de despliegue local compatible con llama.cpp y Ollama, publicada bajo licencia OpenMDW-1.1 y orientada a entornos con memoria muy restringida. No obstante, la cuantizacion a 2,818 bpw implica una perdida de calidad presumiblemente apreciable frente al modelo original en BF16, no documentada con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; no se detalla en la model card de la cuantizacion |
| Parametros totales | 31.577.940.288 (31,6 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones, segun la denominacion A3B; cifra no confirmada en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta calibrada de 2,818 bits por peso (eoc-min); existen variantes eoc y eoc-hq en repositorios hermanos |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (license: other; license_name: openmdw-1.1) |
| Formato de pesos | GGUF (archivo unico Nemotron-Labs-Cascade-3-30B-A3B-eoc-min.gguf, 11,13 GB) |

## Arquitectura y entrenamiento

La cuantizacion deriva directamente de los pesos oficiales en BF16 de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, procesados con la version upstream de llama.cpp mediante asignacion personalizada de precision mixta y cuantizacion calibrada. El resultado tiene una huella efectiva de 2,818 bits por peso y una reduccion del 82,4 % respecto a 16 bits.

La model card de esta cuantizacion no aporta informacion sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco describe innovaciones tecnicas especificas del modelo original. La unica informacion tecnica verificable es la derivada de la nomenclatura del modelo base: MoE con 30B totales y 3B activos, y una etiqueta de pipeline text-generation.

## Capacidades

- Generacion de texto conversacional (tag conversational) y completado de prompts.
- Ejecucion local mediante llama.cpp y Ollama, con soporte de offload de capas a GPU (-ngl 99) y atencion flash (-fa on).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas; no se listan idiomas en los metadatos.
- Otras capacidades especiales (modo pensamiento, audio, etc.): no disponibles.

## Casos de uso

- Despliegue local en equipos con 12-16 GB de VRAM: el archivo GGUF de 11,13 GB cabe completo en una GPU de consumo o en una GPU de 8 GB con offload parcial, permitiendo inferencia de un modelo de 31,6 mil millones de parametros sin servidor externo.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF` permite levantar un asistente conversacional en minutos sin configuracion adicional.
- Entornos sin conexion o con datos sensibles: al ejecutarse con llama.cpp en local, el texto del usuario no sale de la maquina, adecuado para documentacion interna o borradores que no deben salir de la organizacion.
- Integracion en pipelines de linea de comandos: llama-cli acepta prompts por argumento y puede encadenarse en scripts para transformar texto, resumir ficheros o generar variaciones de contenido.
- Validacion de la serie EoC-Min: util para investigadores que quieran medir la degradacion de calidad de una cuantizacion a 2,818 bpw frente a las variantes eoc y eoc-hq mas grandes del mismo modelo base.
- Educacion y demostraciones offline: permite ensenar conceptos de cuantizacion, MoE y ejecucion local en un aula sin GPU de datacenter, con un unico archivo de 11 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-12 GB para cargar todos los pesos en GPU; con offload parcial de capas puede funcionar con 8 GB de VRAM y memoria de sistema adicional, a mayor coste de latencia.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en datacenter, A100, H100 o L40S sin problemas.
- Compatibilidad con GPU de consumo: si, en GPUs de 12 GB o superiores; en tarjetas de 8 GB es viable con offload, a costa de velocidad.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; la model card solo documenta llama.cpp y Ollama.
- Latencia y throughput: no disponibles; dependen en gran medida de la GPU, del offload y de la ventana de contexto empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,6 B (MoE, ~3 B activos) | No disponible | BF16 safetensors | OpenMDW-1.1 | Referencia de calidad; requiere ~63 GB en BF16 |
| Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF | 31,6 B | No disponible | GGUF EoC | OpenMDW-1.1 | Variante de mayor tamano en la misma serie |
| Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF | 31,6 B | No disponible | GGUF EoC-HQ | OpenMDW-1.1 | Variante de mayor calidad en la misma serie |
| Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF (este) | 31,6 B | No disponible | GGUF 2,818 bpw (11,13 GB) | OpenMDW-1.1 | Minimo espacio de memoria de la serie |

## Limitaciones y advertencias

- La cuantizacion a 2,818 bits por peso es extremadamente agresiva; es de esperar perdida de calidad frente al modelo en BF16, aunque no se han publicado mediciones de esa degradacion.
- No hay datos de contexto maximo, idiomas soportados ni licencia de uso comercial detallada en la model card; la licencia OpenMDW-1.1 debe consultarse en su texto integro antes de uso en produccion.
- Riesgo de alucinacion: no evaluado; al tratarse de una cuantizacion de baja precision, el riesgo es mayor que en el modelo base.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta: no existe validacion comunitaria ni evidencia de uso en produccion.
- Sin soporte de tokenizador o plantilla de chat documentado en la ficha; conviene revisar los metadatos del GGUF para conocer la plantilla de conversacion.
- Al ser una derivacion de NVIDIA, la calidad final depende del modelo base; los errores propios de aquel no estan caracterizados en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante EoC: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF
- Variante EoC-HQ: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
