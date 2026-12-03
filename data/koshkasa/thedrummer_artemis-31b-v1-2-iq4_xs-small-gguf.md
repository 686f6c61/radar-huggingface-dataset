# Koshkasa/TheDrummer_Artemis-31B-v1.2-IQ4_XS-small-GGUF

## Resumen

TheDrummer_Artemis-31B-v1.2-IQ4_XS-small es una cuantizacion GGUF de precision mixta del modelo base TheDrummer/Artemis-31B-v1.2, publicada por el usuario Koshkasa. No se trata de un modelo nuevo, sino de una redistribucion optimizada para inferencia local con llama.cpp, orientada a ajustar el uso de memoria a un presupuesto concreto (14,8 GB) manteniendo el mayor numero posible de pesos en precision util. El resultado es un fichero de aproximadamente 15.307,8 MiB (unos 15,3 GB) que representa los 30.697.345.596 parametros del modelo original con una media de 4,18 bits por peso (bpw).

La relevancia de esta ficha reside en que documenta una receta de cuantizacion no uniforme: en lugar de aplicar un unico tipo de cuantizacion a todas las capas, el autor combina distintos niveles de precision por bloque (entre 3,41 y 4,25 bpw en las capas internas), restaura los embeddings a Q5_K y reserva el presupuesto de memoria segun el PR #15550 de llama.cpp. Esto permite ejecutar un modelo denso de ~31B en hardware de consumo de gama alta, algo imposible con los pesos originales en bf16/fp16.

El modelo base pertenece a la familia Artemis de TheDrummer, etiquetada con el tag "gemma4" en la model card, aunque la informacion disponible no confirma la arquitectura exacta ni los datos de entrenamiento. La licencia declarada es Apache 2.0. La model card advierte explicitamente de que solo se reclaman los resultados medidos y de que esta cuantizacion puede no superar en rol (RP), adherencia a contexto largo o rendimiento a otras cuantizaciones uniformes del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como "gemma4"; transformer denso presumiblemente) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de precision mixta, media 4,18 bpw; embeddings en Q5_K; capas entre 3,41 y 4,25 bpw; recipe basada en imatrix y PR #15550 de llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base TheDrummer/Artemis-31B-v1.2. El tag "gemma4" en la model card sugiere una relacion con la familia Gemma, pero no se confirma si se trata de un fine-tune, una destilacion o una arquitectura propia. El recuento de parametros (30,7B) y la estructura de 60 bloques (blk.0 a blk.59) indican un transformer denso con 60 capas, sin mezcla de expertos.

Respecto al entrenamiento, no se dispone de datos sobre numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la cuantizacion: el autor aplica una receta de precision mixta guiada por imatrix, asigna presupuestos de bits distintos por capa (las capas 3 y 4 bajan a 3,41 y 3,66 bpw, mientras las capas 16 y 17 suben a 4,25 y 3,97 bpw), restaura los embeddings a Q5_K (924 MiB) y ajusta el total al presupuesto de 14,8 GB del PR #15550 de llama.cpp. El objetivo declarado es maximizar la fidelidad al modelo original dentro de un limite de memoria concreto, no mejorar el rendimiento respecto a otras cuantizaciones.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation con tag "conversational", orientado a dialogos multi-turno.
- Razonamiento y generacion de texto general: capacidades heredadas del modelo base Artemis-31B-v1.2, si bien no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Inferencia local eficiente: al ser un GGUF de 15,3 GB con media de 4,18 bpw, esta disenado para ejecutarse en llama.cpp con requisitos de VRAM moderados para su tamano.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en llama.cpp para mantener conversaciones multi-turno en una maquina de consumo con GPU de 16-24 GB, gracias a su tamano de 15,3 GB y su receta de cuantizacion ajustada a presupuesto.
- Roleplay y escritura creativa: la familia Artemis de TheDrummer esta orientada a generacion narrativa y conversacional; esta cuantizacion permite ejecutarla localmente, aunque la model card advierte de que no se garantiza que supere a otras cuantizaciones en RP.
- Prototipado de aplicaciones de texto sin dependencia de la nube: al ser Apache 2.0 y formato GGUF, se puede integrar en entornos de desarrollo sin GPU dedicada usando llama.cpp con offload parcial a CPU.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de una receta de precision mixta frente a IQ4_XS uniforme o mezclas de 3-5 bits en tareas de generacion y adherencia a contexto.
- Generacion de texto por lotes en servidores modestos: con 15,3 GB de pesos, cabe en GPUs de 24 GB (RTX 3090/4090) dejando margen para cache KV, lo que permite servir peticiones concurrentes con llama.cpp o vLLM (si soporta GGUF).
- Fine-tuning ligero o experimentacion con LoRA: el modelo base en precision completa esta disponible por separado; esta version GGUF sirve para validar comportamiento antes de invertir en entrenamiento sobre los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que solo se reclaman los resultados medidos y que esta cuantizacion puede no ser mejor en RP, NIHS, rendimiento o adherencia a contexto largo que IQ4_XS uniforme de llama.cpp, la mezcla de 3-5 bits de bartowski del mismo tamano (IQ3_M) u otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,3 GB solo para los pesos; con cache KV y overhead de llama.cpp, se recomienda reservar 17-20 GB para contexto moderado.
- GPU recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 4080 (16 GB, con contexto corto), A100 40 GB, H100 80 GB para despliegues de produccion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con contexto limitado; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) requiere reducir contexto o hacer offload parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio, text-generation-webui; vLLM y TGI solo si soportan GGUF en la version correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TheDrummer_Artemis-31B-v1.2-IQ4_XS-small (esta ficha) | 30,7B | No disponible | GGUF mixto 4,18 bpw | Apache 2.0 | 15,3 GB, receta de precision mixta con imatrix |
| TheDrummer/Artemis-31B-v1.2 (base) | 30,7B | No disponible | Safetensors (bf16/fp16 presumible) | Apache 2.0 | Pesos originales, requiere ~60 GB en bf16 |
| IQ4_XS uniforme de llama.cpp (mismo base) | 30,7B | No disponible | GGUF 4,25 bpw uniforme | Apache 2.0 | Referencia de cuantizacion estandar citada en la model card |
| Mezcla 3-5 bits de bartowski (IQ3_M, mismo tamano) | 30,7B | No disponible | GGUF mixto | Apache 2.0 | Alternativa de cuantizacion citada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que esta cuantizacion puede no superar a IQ4_XS uniforme, a la mezcla de bartowski u otras cuantizaciones en RP, NIHS, rendimiento o adherencia a contexto largo.
- Al ser una cuantizacion a 4,18 bpw, existe perdida de fidelidad respecto a los pesos originales; tareas sensibles a precision (matematicas complejas, codigo de baja tolerancia) pueden degradarse.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su composicion de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo de forma documentada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; la model card no declara ventana de contexto ni idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales antes de desplegar en produccion.
- El autor de la cuantizacion no es el autor del modelo base; la responsabilidad sobre el comportamiento del modelo recae en TheDrummer.
- La fecha de creacion del repositorio (2026-12-02) es posterior a la fecha actual en muchos entornos; conviene verificar la integridad y procedencia del fichero antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Koshkasa/TheDrummer_Artemis-31B-v1.2-IQ4_XS-small-GGUF
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- PR de llama.cpp referenciado en la model card: PR #15550 (no se dispone de URL directa en la informacion proporcionada)
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- No se dispone de enlaces a papers, blogs o demos en la informacion proporcionada.
