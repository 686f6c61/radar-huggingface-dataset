# 1bit-MONSTER/gpt-oss-120b-GGUF

## Resumen

1bit-MONSTER/gpt-oss-120b-GGUF es un repositorio mirror que redistribuye, sin modificaciones, la cuantizacion Dynamic 2.0 UD-Q4_K_XL en formato GGUF de OpenAI gpt-oss-120b publicada por Unsloth. El modelo base es un MoE de aproximadamente 117.000 millones de parametros (116.829.156.672 pesos segun los metadatos del Hub) desarrollado por OpenAI y liberado bajo licencia Apache 2.0. El repositorio lo mantiene la organizacion 1bit-MONSTER para su uso con el motor 1bit, que sirve GGUF mediante la ruta de llama.cpp y soporta ejecucion en GPUs HRX y en plataformas AMD Strix Halo.

La relevancia practica de este repo es el empaquetado: ofrece dos shards GGUF (~63 GiB en total) listos para inferencia local de un modelo MoE de gran tamano, con la misma huella de memoria residente que la cuantizacion original. El autor declara explicitamente que no ha recuantizado, convertido ni reescrito la model card, por lo que la calidad numerica corresponde a la version de Unsloth en la revision fijada (ff1a82da6ad466e32284fa3d2b86694db3204789).

No hay informacion en los datos proporcionados sobre arquitectura interna detallada, contexto, idiomas o resultados de benchmarks de este repositorio concreto; los datos disponibles se limitan a metadatos del Hub, la card del mirror y los enlaces de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repo; detalle interno no disponible) |
| Parametros totales | 116.829.156.672 (~117B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Dynamic 2.0 de Unsloth) en 2 shards |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de openai/gpt-oss-120b) |
| Formato de pesos | GGUF (2 ficheros: 00001-of-00002 y 00002-of-00002) |

Datos adicionales de metadatos: tamano del repositorio 63,0 GB; 866 descargas; 0 likes; etiquetados como conversacional, endpoints_compatible, region:us; creado el 2026-09-26 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo base es gpt-oss-120b de OpenAI, un transformer de tipo mixture-of-experts con ~117B de parametros totales, segun los tags `moe` y `base_model:openai/gpt-oss-120b`. Este repositorio no entrena ni afina nada: es un mirror de los bytes de `unsloth/gpt-oss-120b-GGUF` en la revision `ff1a82da6ad466e32284fa3d2b86694db3204789`, cuantizados con la receta Dynamic 2.0 UD-Q4_K_XL de Unsloth.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo base. Tampoco se documenta en esta card la politica de cuantizacion por capas de UD-Q4_K_XL (solo el nombre de la receta).

## Capacidades

- Generacion de texto y conversacion multi-turno: el repo esta etiquetado como `conversational`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el repositorio esta preparado para servirse mediante endpoints compatibles con la API de inferencia.
- Ejecucion mediante llama.cpp: el GGUF puede cargarse con llama.cpp y con el motor 1bit (`1bit serve --device hrx`), apuntando al primer shard.
- Ejecucion en GPU HRX del motor 1bit y en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S y NPU XDNA 2) segun la documentacion enlazada.
- Capacidades adicionales (tool calling, razonamiento multi-paso, codigo, matematicas, vision, audio, modo de razonamiento o etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de ~117B en memoria unificada AMD Strix Halo: el repo incluye guia y comandos para servir el GGUF con el motor 1bit en plataformas Ryzen AI MAX+ 395, lo que permite ejecutar el modelo sin GPU dedicada de datacenter.
- Servidor conversacional autoalojado: al estar etiquetado como `conversational` y `endpoints_compatible`, el GGUF puede exponerse tras una API compatible para aplicaciones de chat internas con requisitos de privacidad.
- Laboratorio de evaluacion de cuantizaciones GGUF: al ser un mirror verbatim de Unsloth, sirve para reproducir mediciones y comparar la huella de memoria (~63 GiB) frente a otras recetas Q4 con llama.cpp.
- Integracion en pipelines llama.cpp sobre Linux: el reparto en dos shards permite cargar el modelo apuntando al primer fichero, facilitando su incorporacion en contenedores o scripts de arranque.
- Prototipado de agentes sobre MoE local: un MoE de ~117B sin coste de API es util para validar flujos de razonamiento y generacion en entornos aislados, aunque las capacidades de tool calling no estan documentadas en esta card.
- Benchmarking de motores de inferencia: la documentacion de 1bit incluye paginas de modelos medidos y metodologia de medicion, por lo que el repo encaja en comparativas de throughput/latencia entre motores con el mismo peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card del mirror remite a la pagina de modelos medidos de 1bit (`https://1bit.gg/models.html`) y a la metodologia (`https://1bit.gg/bench.html`), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria residente: aproximadamente 63 GiB, segun la propia card ("Needs a comparable amount of resident memory to run"). Es el tamano del GGUF UD-Q4_K_XL, no una estimacion de pico.
- GPU recomendadas: no se especifican en la informacion proporcionada. La card menciona GPU HRX como dispositivo del motor 1bit y AMD Strix Halo (Radeon 8060S, 128 GB de memoria unificada en el caso del Ryzen AI MAX+ 395) como plataforma documentada.
- Cabe en GPU de consumo: no disponible; con ~63 GiB residentes no encaja en GPUs de consumo con 24 GB (p. ej. RTX 4090) sin descarga a RAM del sistema.
- Opciones de despliegue: motor 1bit (`1bit serve -m <shard1>.gguf --device hrx`), llama.cpp como ruta GGUF subyacente, y servidores con soporte de GGUF compatibles con endpoints no detallados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| 1bit-MONSTER/gpt-oss-120b-GGUF | ~117B (MoE) | GGUF UD-Q4_K_XL, 2 shards (~63 GiB) | Apache 2.0 | Mirror verbatim, 866 descargas, 0 likes |
| unsloth/gpt-oss-120b-GGUF | ~117B (MoE) | GGUF (varias cuantizaciones) | Apache 2.0 | Origen de los bytes; revision fijada ff1a82da... |
| openai/gpt-oss-120b | ~117B (MoE) | pesos originales | Apache 2.0 | Modelo base oficial |

Comparativa de contexto y rendimiento: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un mirror, no una cuantizacion propia: el autor no ha recuantizado ni convertido; cualquier problema de calidad numerica proviene de UD-Q4_K_XL de Unsloth y del modelo base.
- Huella de memoria elevada: ~63 GiB residentes obligan a hardware con memoria unificada o GPU de gran capacidad; no apto para GPUs de consumo.
- Repositorio servido por un tercero: la disponibilidad, integridad y continuidad dependen de 1bit-MONSTER y de la revision fijada de Unsloth.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene verificar la card de `openai/gpt-oss-120b`, no listada aqui, para avisos adicionales de politicas de uso.
- Idiomas, contexto y sesgos: no disponibles en la informacion proporcionada; no deben asumirse capacidades no documentadas en esta card.
- Riesgo de alucinacion y uso en produccion: no evaluado en los datos disponibles; falta informacion de benchmarks y de evaluaciones de seguridad.
- No hay informacion sobre tool calling, modo de razonamiento ni manejo de etiquetas think; si se requiere, debe consultarse la card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-oss-120b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Cuantizacion de origen: https://huggingface.co/unsloth/gpt-oss-120b-GGUF
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia AMD Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
