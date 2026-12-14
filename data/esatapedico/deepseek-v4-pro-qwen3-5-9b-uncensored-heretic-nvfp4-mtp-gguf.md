# esatapedico/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-NVFP4-MTP-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-NVFP4-MTP-GGUF es una familia de siete ficheros GGUF publicada por el usuario esatapedico a partir del checkpoint `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`. Se trata de una destilación de DeepSeek-V4-Pro sobre una base Qwen3.5-9B, con un tronco híbrido de 32 bloques (24 de atención lineal y 8 de atención completa) y una cabeza de predicción multi-token (MTP) integrada en cada fichero para decodificación especulativa sin modelo borrador separado.

La particularidad del repositorio es que mantiene un backbone NVFP4 de 224 tensores byte-idéntico en las siete variantes, y solo varía la cuantización de las cabezas (LM head, embeddings y cabeza MTP) según una escalera de calidad que va de VERY-LOW a VERY-HIGH. El objetivo declarado es conservar la densidad nativa NVFP4 para hardware Blackwell y ofrecer un gradiente de tamaño/precisión en los tensores que más afectan a la calidad de salida y a la velocidad de decodificación.

El modelo es solo texto por sí mismo; la visión se habilita emparejando cualquiera de los siete ficheros con el proyector `mmproj-...-f16.gguf` incluido en el repo (334 tensores, 112 F16 y 222 F32). La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El tamaño del repositorio es de 86,4 GB en total y acumula 10.231 descargas y 6 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 32 bloques: 24 de atención lineal + 8 de atención completa; cabeza MTP de predicción multi-token |
| Parametros totales | no disponible (el nombre sugiere 9B; el recuento de parámetros no está verificado) |
| Parametros activos | no aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (backbone de 224 tensores), más cabezas en Q2_K, Q3_K, Q4_K, Q5_0, IQ4_XS, Q6_K, Q8_0 y BF16 según la variante; vectores `ssm_alpha` en F32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (7 ficheros de modelo + 1 proyector `mmproj` en F16) |

## Arquitectura y entrenamiento

El modelo base es una destilación de DeepSeek-V4-Pro sobre Qwen3.5-9B, con un tronco de 32 bloques que combina 24 bloques de atención lineal con 8 bloques de atención completa, e incorpora tensores propios de máquina de estados (vectores `ssm_beta`, `ssm_out`, `ssm_alpha`), lo que apunta a un diseño híbrido entre atención y componentes de tipo SSM. Cada fichero GGUF contiene 666 tensores: 432 en F32 (208 normas, sesgos y vectores SSM, más 224 acompañantes `.scale`) y 224 en NVFP4, de los cuales 128 provienen del checkpoint original byte-idénticos y 96 se recuantizan en el momento de construir cada tier (24 bloques × `attn_gate`, `attn_qkv`, `ssm_beta`, `ssm_out`). Los 24 vectores `ssm_alpha` por capa permanecen en F32 en todas las variantes.

La innovación técnica destacable es doble. Por un lado, la cabeza MTP va horneada en cada fichero, de modo que la decodificación especulativa funciona sin un drafter externo. Por otro, el backbone NVFP4 es byte-idéntico entre las siete variantes, verificado con SHA-256 por tensor, de forma que la única diferencia entre tiers son los diez tensores de cabeza (LM head, token embedding y cabeza MTP), cuantizados según la escalera. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation`.
- Razonamiento multi-paso y decodificación especulativa nativa mediante la cabeza MTP integrada.
- Capacidad de visión al emparejar el modelo con el proyector `mmproj-...-f16.gguf` mediante el flag `--mmproj`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su exposición como servicio.
- Ejecución en llama.cpp, según los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Blackwell con densidad NVFP4 nativa: los siete ficheros conservan el backbone NVFP4 byte-idéntico, por lo que en GPUs Blackwell se aprovecha el formato de 4 bits de forma directa sin recuantizar, reduciendo el ancho de banda de memoria frente a un GGUF convencional de 4 bits.
- Inferencia de bajo consumo en GPUs consumer: la variante VERY-LOW (4,77 GB) permite cargar el modelo completo en tarjetas con 8 GB de VRAM, dejando margen para el contexto y el proyector de visión.
- Servicio de visión-lenguaje ligero: emparejando cualquier tier con el `mmproj` F16 (0,92 GB) se obtiene un modelo multimodal texto-imagen adecuado para tareas de descripción, OCR básico o respuesta a preguntas sobre imágenes en inglés.
- Decodificación especulativa sin drafter: al llevar la cabeza MTP en el propio fichero, se puede activar la decodificación especulativa en llama.cpp sin desplegar un segundo modelo, lo que simplifica la infraestructura en entornos con un solo proceso de servidor.
- Prototipado de pipelines conversacionales: la variante MEDIUM (5,96 GB) con LM head en Q8_0 y embeddings en Q6_K ofrece un equilibrio razonable entre calidad y tamaño para entornos de desarrollo con una RTX 4090 o similar.
- Evaluación comparativa de cuantizaciones: los ficheros `overrides-*.txt` con 570 entradas por variante permiten reproducir exactamente la asignación de cuantización por tensor, útil para estudiar el impacto de la precisión de las cabezas en la perplejidad de salida.
- Experimentación con modelos sin censura en investigación: el sufijo `UNCENSORED-heretic` del modelo base indica un ajuste orientado a reducir rechazos, útil en entornos de investigación controlados, siempre con las cautelas de la sección de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,77 GB (VERY-LOW) y 8,47 GB (VERY-HIGH) solo para los pesos del modelo; hay que sumar el contexto KV-cache y, si se usa visión, 0,92 GB del proyector `mmproj`.
- GPU recomendadas: cualquier GPU Blackwell para aprovechar NVFP4 de forma nativa; en GPUs Ampere o Ada la descompresión NVFP4 se realiza por software y el rendimiento puede degradarse.
- Cabe en GPU consumer: sí, todas las variantes caben en tarjetas de 8 GB o más (RTX 3060 Ti, 4060, 4070, 4080, 4090), y las variantes LOW y COMPACT-LOW en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (soporte declarado en los tags) y cualquier runtime compatible con GGUF; vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-NVFP4-MTP-GGUF | no disponible (9B en el nombre) | no disponible | Apache 2.0 | GGUF NVFP4 + cabezas variables | Familia de 7 tiers, MTP integrado, visión opcional vía mmproj |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (modelo base) | no disponible | no disponible | no disponible | safetensors (presumible) | Checkpoint original sin cuantizar; sirve de referencia de calidad |
| esatapedico/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-NVFP4 | no disponible | no disponible | no disponible | NVFP4 | Checkpoint NVFP4 del que se derivan los GGUF; sin MTP GGUF ni escalera de tiers |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea deficiente.
- El sufijo `UNCENSORED-heretic` indica que el ajuste reduce los rechazos de contenido; esto implica un mayor riesgo de generar contenido dañino, ofensivo o inexacto sin filtros, y requiere moderación externa en producción.
- Riesgo de alucinación: no hay benchmarks publicados que permitan cuantificarlo; al ser una destilación de un modelo mayor sobre una base de 9B, es esperable una fidelidad inferior a la del modelo profesor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint intermedio pueden tener condiciones adicionales no reflejadas en la información disponible; conviene verificar la cadena de licencias antes de desplegar.
- La cuantización NVFP4 del backbone es fija e idéntica en todas las variantes; no se puede aumentar la precisión del tronco sin recurrir al checkpoint NVFP4 original o al modelo base.
- El soporte de NVFP4 está optimizado para Blackwell; en GPUs anteriores el rendimiento puede ser peor que el de un GGUF Q4_K_M equivalente.
- La ventana de contexto no está documentada, lo que impide planificar despliegues con prompts largos sin pruebas empíricas.
- El recuento de parámetros no está verificado; el tamaño de pesos no debe usarse para inferir el número de parámetros ni la VRAM necesaria con contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-NVFP4-MTP-GGUF
- Checkpoint NVFP4 de origen: https://huggingface.co/esatapedico/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-NVFP4
- Modelo base: xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (referenciado en la model card; sin URL completa en la información disponible)
- Sitio del autor: https://www.esatapedico.com
