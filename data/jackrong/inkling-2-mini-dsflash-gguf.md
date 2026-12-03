# Jackrong/Inkling-2-Mini-DSFlash-GGUF

## Resumen

Inkling-2-Mini-DSFlash es una ficha experimental publicada por el desarrollador independiente Jackrong que parte de `thinkingmachines/Inkling-2-Mini` y aplica un ajuste fino por destilación de trazas de razonamiento (chain-of-thought) procedentes de un modelo profesor de la familia DeepSeek Flash. El resultado se ha fusionado en BF16 y se ha exportado a GGUF para su uso con llama.cpp, manteniendo la arquitectura original de transformer con bucles y mezcla de expertos (`inkling2_loop`). Se trata, por tanto, de un derivado de investigación más que de un modelo de producción estable.

El modelo resuelve el problema de validar una canalización completa de destilación de razonamiento sobre una arquitectura poco convencional: 24 capas físicas con pesos compartidos que se ejecutan como 48 visitas lógicas por token, con atención híbrida 5:1 y MoE disperso. El checkpoint contiene 26.070.385.152 parámetros totales (unos 26,1 mil millones) y, según la model card, activa aproximadamente 3,4 mil millones por pasada y 5,4 mil millones efectivos considerando las tres pasadas por el núcleo compartido.

Es relevante ahora porque demuestra que herramientas de ajuste fino como Unsloth pueden operar sobre arquitecturas con bucles y porque publica pesos en GGUF listos para inferencia local, algo poco habitual en derivados experimentales de modelos multimodales. La licencia Apache 2.0 facilita su reutilización, aunque el carácter experimental y el escaso volumen de descargas aconsejan tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucles de pesos compartidos (`inkling2_loop`), atención híbrida 5:1 y MoE disperso SwiGLU |
| Parametros totales | 26.070.385.152 (26,1 B); la model card cita 26,4 B y 24 capas físicas |
| Parametros activos | 3,4 B por pasada; 5,4 B efectivos en las 3 pasadas del núcleo (MoE Top-8 de 128 expertos) |
| Longitud de contexto | 1.048.576 tokens (1M) según la model card |
| Tipos de cuantizacion | GGUF (el repositorio es una exportación GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportado desde checkpoint BF16 fusionado); el repositorio ocupa 41,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con un diseño de bucle: 24 capas físicas se despliegan en 48 visitas lógicas por token. Las capas 0-5 (preludio) se ejecutan una vez, las capas 6-17 se ejecutan tres veces con pesos compartidos y las capas 18-23 (cola) una sola vez. Cada pasada por el núcleo arranca desde la salida guardada del preludio y cada capa del núcleo consulta dos bloques residuales de 6 capas de la pasada anterior mediante atención en profundidad con 4 consultas aprendidas, mezclando mensajes Q, K, V y MoE a través de controladores de gating de rango 64. Cada una de las 48 visitas mantiene su propia caché KV y de convolución corta.

La atención es híbrida en proporción 5:1: cada bloque de 6 capas combina 5 capas de atención local con ventana deslizante de 1.024 tokens y 1 capa de atención causal completa con convoluciones cortas dinámicas de clave/valor (kernel 4), 24 cabezas de consulta y 8 de KV (GQA), logits de posición relativa aprendidos y puerta de salida con attention sink. La capa MoE usa enrutamiento Top-8 sobre 128 expertos SwiGLU. El entrenamiento consistió en preparar trazas de razonamiento destiladas de DeepSeek-Flash-1017 y DeepSeek-V4-Pro, aplicar LoRA con Unsloth sobre el formato de pensamiento nativo de Inkling 2 Mini, fusionar el adaptador en BF16 y exportar a GGUF. No se detallan el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat nativo de Inkling 2 Mini.
- Razonamiento explícito en modo pensamiento (chain-of-thought) destilado del modelo profesor.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, etiquetas `vision` y `multimodal`).
- Razonamiento multi-paso y soporte de agentes según las etiquetas del repositorio (`reasoning`, `cot`).
- Generación de código, evidenciada por la demo de Claude Code incluida en la model card.
- Compatibilidad con llama.cpp y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Validación de canalizaciones de destilación de razonamiento: sirve como referencia reproducible para comprobar que Unsloth y el formato de pensamiento de Inkling 2 Mini funcionan de extremo a extremo, incluyendo la fusión en BF16 y la exportación a GGUF.
- Inferencia local con llama.cpp: al estar distribuido en GGUF, permite desplegar el modelo en estaciones de trabajo sin infraestructura de servidores GPU dedicada, aprovechando la ventana de 1M tokens para documentos largos.
- Experimentación con arquitecturas con bucles: investigadores pueden estudiar el comportamiento de las 48 visitas lógicas y las cachés por visita en tareas controladas, comparándolo con transformers estándar del mismo tamaño.
- Asistentes de código en local: la demo con Claude Code y las velocidades reportadas (295 tokens/s de media, 504 de pico en la variante NVFP4) sugieren su uso en flujos de generación de código asistida donde la privacidad impide usar APIs externas.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas en combinación con texto largo.
- Prototipado de agentes con razonamiento explícito: las trazas de pensamiento destiladas facilitan depurar por qué el modelo toma una decisión en tareas de varios pasos antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento reportada es de la demo de Claude Code con la variante NVFP4: 295 tokens/s de media y 504 tokens/s de pico durante 6,4 minutos de generación.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 de 26,1 B parámetros requiere del orden de 52 GB solo en pesos; en cuantizaciones GGUF de 8 bits bajaría a unos 26 GB y en 4 bits a unos 13-15 GB, aunque los niveles concretos publicados no están disponibles.
- GPU recomendadas: A100 80 GB o H100 para BF16; para GGUF cuantizado, RTX 4090 (24 GB) o RTX 3090 en configuraciones de 4-8 bits.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantización de 4 bits, sujeto a los niveles GGUF efectivamente incluidos en el repositorio.
- Despliegue: llama.cpp de forma nativa (formato GGUF); vLLM y TGI no están confirmados para esta arquitectura con bucles.
- Latencia y throughput: no disponibles salvo la referencia de la demo NVFP4 (295 tokens/s medios, 504 de pico).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSFlash | 26,1 B | 3,4 B por pasada / 5,4 B efectivos | 1M | Apache 2.0 | Derivado experimental con destilación CoT y exportación GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B | 3,4 B por pasada | 1M | no disponible en la información | Modelo original sin destilación; referencia directa |
| DeepSeek-Flash-1017 (profesor) | no disponible | no disponible | no disponible | no disponible | Solo citado como fuente de trazas de razonamiento |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental (`experimental` en las etiquetas); no debe asumirse estabilidad para producción.
- El ajuste fino se realizó con LoRA sobre trazas destiladas; puede heredar sesgos y errores del modelo profesor DeepSeek-Flash-1017.
- Riesgo de alucinación inherente a los modelos con razonamiento explícito, especialmente en dominios no cubiertos por los datos de destilación.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- El repositorio tiene un volumen muy bajo de descargas (2) y likes (7), lo que limita la validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor deben verificarse por separado antes de su explotación.
- La arquitectura con bucles y cachés por visita puede no estar soportada por todos los motores de inferencia; llama.cpp es la vía confirmada.
- No se documentan la composición del dataset de destilación ni el número de tokens de entrenamiento, lo que dificulta evaluar la cobertura y los sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Blog de Inkling 2 Mini: https://huggingface.co/blog/inkling2mini
- Cuaderno de ajuste fino: https://github.com/R6410418/Jackrong-llm-finetuning-guide/blob/main/train_code/Inkling_2_Min_Thinking.ipynb
- Guía complementaria: https://github.com/R6410418/Jackrong-llm-finetuning-guide/blob/main/train_code/guides/inkling-2-min-thinking.md
- Guía general de ajuste fino: https://github.com/R6410418/Jackrong-llm-finetuning-guide
- Unsloth: https://github.com/unslothai/unsloth
- Perfil del autor en X: https://x.com/JackrongAI
