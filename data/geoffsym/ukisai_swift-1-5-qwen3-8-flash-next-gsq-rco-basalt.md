# geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-basalt

## Resumen
Swift 1.5 Qwen3.8 Flash Next GSQ-RCO en formato Basalt es un empaquetado de inferencia del modelo ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF, a su vez derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario geoffsym y no se trata de un modelo entrenado desde cero, sino de una conversion al formato propietario Basalt a partir de los pesos GGUF cuantizados en IQ3_S. El paquete incorpora el proyector de vision, el tokenizer y las secciones del drafter MTP copiadas del pack jesdga/Qwen3.8-Flash-Next-Basalt, lo que habilita entrada image-text-to-text y decodificacion especulativa.

La relevancia del artefacto es fundamentalmente de infraestructura: demuestra como servir un modelo multimodal de tipo MoE con ventana de contexto de 262.144 tokens en una GPU de consumo (RTX 5060 Ti de 16 GB) gracias a una combinacion de cuantizacion agresiva, KV cache en int8 y reparto de la fase de prefill entre CPU y GPU. El repositorio ocupa 87,8 GB y el unico fichero de pesos declarado pesa 81,74 GiB, coherente con un modelo de gran tamano cuantizado a baja precision.

No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento ni los idiomas soportados mas alla de lo que se deduce de su ancestro Qwen. La licencia es la Swift Open License v1.0, mientras que el modelo base Qwen conserva la Qwen Community License 1.0, lo que introduce obligaciones adicionales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3.8-Flash-Next), con proyector de vision y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, ratio de activacion no publicado) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen); KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (modelo base bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt (pack propietario); origen GGUF IQ3_S en dos shards |
| Tamano del pack | 81,74 GiB (87.771.840.453 bytes) |
| SHA-256 | 23ec53c2baeb96556eef0e0f193da505878f26caa13a9ccdf85a5dacb975ef80 |
| Motor de inferencia | Basalt 0.6.0+ (probado con 0.6.2.271.g695c8ab7f) |
| Hardware requerido | NVIDIA Blackwell (sm_120) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer de mezcla de expertos (MoE) segun la etiqueta del autor, con capacidad multimodal image-text-to-text gracias al proyector de vision heredado de jesdga/Qwen3.8-Flash-Next-Basalt. El pack incluye ademas un drafter MTP (multi-token prediction) que actua como modelo especulativo para acelerar la decodificacion, con una tasa de aceptacion medida del 74,8 % en la configuracion de referencia. El contexto maximo configurado es de 262.144 tokens, con KV cache cuantizada en int8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar. El autor no documenta el proceso de entrenamiento del modelo original; la model card se limita a describir el proceso de conversion y empaquetado mediante `tools/convert/convert.py`, que toma los shards GGUF IQ3_S y copia las secciones de vision, tokenizer y MTP desde otro pack Basalt con `--sections-from`.

## Capacidades
- Generacion de texto y razonamiento en contexto largo, con ventana de hasta 262.144 tokens.
- Entrada multimodal image-text-to-text mediante proyector de vision (modo `--vision dynamic`).
- Decodificacion especulativa con drafter MTP integrado, que acelera la generacion.
- Procesamiento de prompts profundos (probado con profundidad de prefill de 2.048 tokens).
- Soporte de cuantizacion de KV cache en int8 para reducir huella de VRAM.
- Capacidades de codigo, matematicas y tool calling: no documentadas explicitamente en la informacion disponible, aunque plausibles por herencia de Qwen3.8-Flash-Next.
- Idiomas: no disponible.

## Casos de uso
- Analisis de documentos extensos con imagenes intercaladas: la ventana de 262.144 tokens permite ingerir manuales, informes o expedientes completos junto con sus figuras en una sola pasada, sin trocear el contexto.
- Asistencia sobre capturas y diagramas tecnicos: el pipeline image-text-to-text admite consultas sobre diagramas de arquitectura, graficos o tablas escaneadas, util en soporte de ingenieria.
- Despliegue en estaciones de trabajo con GPU de consumo: el ejemplo de servicio en una RTX 5060 Ti de 16 GB demuestra que es viable ejecutar un MoE multimodal grande con cuantizacion IQ3_S y reparto de prefill a CPU (`--prefill-cpu-share 0.55`).
- Procesamiento por lotes de imagenes y texto en pipelines internos: el throughput de prefill de 449,1 t/s y decodificacion de 49,0 t/s permiten lotes moderados en hardware modesto.
- Prototipado de agentes multimodales con contexto largo: la combinacion de vision, contexto extendido y decodificacion especulativa encaja en flujos de razonamiento multi-paso que alternan capturas de pantalla y texto.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para comparar Basalt frente a llama.cpp u otros runners sobre el mismo modelo cuantizado.
- Archivado y replicabilidad de pesos cuantizados: el SHA-256 publicado y el proceso de build documentado facilitan la verificacion de integridad en entornos regulados.

## Benchmarks y rendimiento
Los unicos datos publicados son mediciones de inferencia del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.6.2.271.g695c8ab7f:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 449,1 | 49,0 | 74,8 % | 14,04 | 52,54 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 14,04 GiB en la configuracion de referencia con contexto de 262.144 tokens y KV int8; el pack completo pesa 81,74 GiB, por lo que el resto de pesos se reparte en RAM del sistema.
- RAM del sistema: 52,54 GiB en la configuracion medida (equipo con 64 GB DDR4).
- GPU recomendadas: NVIDIA Blackwell con compute capability sm_120; el motor Basalt 0.6.0+ exige esta arquitectura. La RTX 5060 Ti de 16 GB es el caso validado.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB con reparto de prefill a CPU (`--prefill-cpu-share 0.55`) y reserva de VRAM de 1.024 MiB.
- Opciones de despliegue: `basalt-inference serve` del proyecto Basalt; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este pack concreto.
- Latencia y throughput: prefill de 449,1 t/s y decodificacion de 49,0 t/s a 262.144 tokens de contexto y 2.048 de profundidad de prompt, con 74,8 % de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (Swift 1.5 Qwen3.8 Flash Next GSQ-RCO Basalt) | no disponible | 262.144 | image-text-to-text | Swift Open License 1.0 | Basalt | Hugging Face, 13.106 descargas |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF (origen) | no disponible | no disponible | image-text-to-text | no disponible | GGUF IQ3_S | Hugging Face |
| jesdga/Qwen3.8-Flash-Next-Basalt (fuente de secciones) | no disponible | no disponible | image-text-to-text | no disponible | Basalt | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (modelo raiz) | no disponible | no disponible | image-text-to-text | Qwen Community License 1.0 | safetensors (presumible) | Hugging Face |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan publicados en la informacion disponible.

## Limitaciones y advertencias
- Dependencia de hardware: requiere GPU NVIDIA Blackwell (sm_120) y Basalt 0.6.0 o superior; no funciona en generaciones anteriores ni en otros motores sin conversion adicional.
- Licencia dual: el pack se distribuye bajo Swift Open License v1.0, pero el modelo base Qwen conserva la Qwen Community License 1.0; es necesario revisar ambas antes de un uso comercial.
- El autor no documenta sesgos, riesgos de alucinacion ni evaluaciones de seguridad; se heredan los del modelo Qwen subyacente, no caracterizados aqui.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- La cuantizacion IQ3_S es agresiva y puede degradar la calidad respecto a los pesos originales en tareas sensibles a precision, como matematicas o codigo.
- El rendimiento medido corresponde a un unico equipo (RTX 5060 Ti, 64 GB DDR4); el throughput y la VRAM pueden variar en otros sistemas.
- El repositorio tiene muy poca traccion social (1 like) y un unico mantenedor, lo que reduce la garantia de soporte a largo plazo.
- El contexto de 262.144 tokens exige 52,54 GiB de RAM en el caso medido; configuraciones menores de memoria obligan a reducir contexto o precision de KV.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-basalt
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo raiz: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
