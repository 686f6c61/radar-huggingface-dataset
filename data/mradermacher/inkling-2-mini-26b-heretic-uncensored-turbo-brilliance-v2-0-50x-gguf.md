# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF es una cuantizacion estatica en formato GGUF del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X, publicada por el usuario mradermacher. El modelo base es un fine-tune de tipo "uncensored" y "roleplay" orientado a conversacion, derivado de un modelo de 26.070.385.152 parametros (aproximadamente 26B). El repositorio contiene unicamente los pesos cuantizados en GGUF, no los pesos originales en safetensors.

La relevancia de esta ficha es acotada: se trata de una conversion de pesos para inferencia local, no de un modelo con paper, benchmarks publicados ni documentacion tecnica detallada. La model card del repositorio se limita a metadatos de la herramienta de cuantizacion (quants disponibles, tipo de conversion hf) y a un enlace al modelo original. No se especifican arquitectura exacta, datos de entrenamiento, licencia ni idiomas soportados.

Por tanto, esta ficha documenta lo que es verificable (tamano, formato, cuantizaciones disponibles, procedencia) y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier uso en produccion deberia partir de la revision del modelo base original en DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ~26B; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 27,9 GB; incluye x-f16 y varias cuantizaciones) |

## Arquitectura y entrenamiento

No hay informacion publicada en el repositorio sobre la arquitectura interna del modelo base. El nombre y el tamano (~26B parametros) sugieren un transformer decoder-only de gran escala, pero no se confirma ni el tipo de atencion, ni si emplea mezcla de expertos, ni la longitud de contexto nativa. El sufijo "50X" del nombre del modelo base es una convencion del autor original (DavidAU) que no se documenta en este repositorio.

Respecto al entrenamiento, no se dispone de datos sobre numero de tokens, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas. Lo unico verificable es que el modelo base es un fine-tune etiquetado como "uncensored" y orientado a conversacion, y que esta publicacion es una conversion de pesos realizada con una herramienta de cuantizacion (metadatos `quantize_version: 2`, `convert_type: hf`). No se aportan detalles sobre el proceso de cuantizacion mas alla de la lista de tipos generados.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el nombre del modelo base indican un ajuste orientado a dialogo multi-turno.
- Roleplay y narrativa: el sufijo "Heretic-Uncensored" del modelo base apunta a un fine-tune sin los filtros de rechazo habituales, pensado para ficcion y roleplay.
- Razonamiento y codigo: no disponible; no se documentan capacidades especificas mas alla de la conversacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Roleplay y ficcion interactiva local: el modelo base esta ajustado para conversacion sin censura, por lo que encaja en entornos de escritura creativa y simulacion de personajes ejecutados en local con llama.cpp u Ollama.
- Prototipado de chatbots conversacionales en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~26B en GPU de consumo, lo que facilita iterar sobre prompts y flujos conversacionales sin depender de APIs.
- Investigacion sobre alineacion y filtros de rechazo: al ser un fine-tune "uncensored", sirve para estudiar el comportamiento de modelos sin RLHF restrictivo y comparar respuestas frente a variantes alineadas.
- Generacion de dialogos para videojuegos o narrativa ramificada en entornos offline: la ausencia de dependencia de red y el formato GGUF permiten integrarlo en pipelines de generacion de contenido por lotes.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece hasta doce variantes (desde Q2_K hasta x-f16), lo que permite medir la degradacion de calidad y el ahorro de memoria en un mismo modelo.
- Despliegue en servidores con `llama.cpp` o `llama-server`: el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo OpenAI, util para pruebas de integracion internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26B parametros, aproximada segun cuantizacion):
  - Q2_K: ~10-11 GB
  - Q3_K_M: ~13-14 GB
  - Q4_K_M: ~16-17 GB
  - Q5_K_M: ~19-20 GB
  - Q6_K: ~22-23 GB
  - Q8_0: ~28-29 GB
  - x-f16: ~52-55 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas; A100 40/80 GB o H100 para Q8_0 y x-f16.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M con 24 GB de VRAM; las cuantizaciones Q6_K y Q8_0 requieren GPU profesional o reparto CPU/GPU.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se dispone de confirmacion para vLLM o TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF | ~26B | no disponible | no disponible | GGUF | Cuantizacion de un fine-tune uncensored de DavidAU |
| Modelo base DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X | ~26B | no disponible | no disponible | safetensors (presumible) | Fuente de esta conversion |
| Alternativas de ~26B en GGUF (p. ej. Gemma 2 27B, Mistral Small) | 24-27B | 32K-128K segun modelo | licencias permisivas | GGUF | Modelos generalistas con benchmarks publicados y licencia clara |

La comparacion con alternativas generalistas es solo orientativa: no se dispone de benchmarks del modelo de esta ficha que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se publican arquitectura, contexto, datos de entrenamiento ni evaluaciones.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible revisar el modelo base original antes de cualquier despliegue en produccion.
- Modelo "uncensored": el fine-tune elimina filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado sin restricciones; requiere moderacion externa.
- Riesgo de alucinacion: no cuantificado por el autor; al no haber benchmarks, no hay evidencia de robustez factica.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del que se uso en el fine-tune.
- Contexto desconocido: no se puede planificar el uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validacion independiente de la calidad de las cuantizaciones.
- Fecha de creacion futura (2026-12-09): metadato anomalo que conviene verificar en la plataforma antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Paper, blog o demo: no disponible.
