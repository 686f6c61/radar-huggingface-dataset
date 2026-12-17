# CWTchen/drama-3-zhen-p95-GGUF

## Resumen

Drama 3 zh/en P95 es una version podada a nivel de expertos del modelo de sintesis de voz Fish Audio Drama 3, un TTS de arquitectura MoE con 35.000 millones de parametros totales. El autor, CWTchen, ha perfilado que expertos enrutados activa realmente el router al sintetizar mandarin taiwanes y texto con alternancia de codigo zh/en, y ha conservado en cada capa el conjunto minimo de expertos que cubre el 95 % de los aciertos de enrutamiento. El resultado elimina el 35 % de los expertos enrutados (de 10.240 a 6.670) sin reentrenar ningun peso.

El modelo se distribuye en formato GGUF cuantizado Q4_K_S con un unico archivo de 18,3 GB, pensado para ejecutarse integramente en una GPU de 24 GB como la RTX 3090, donde la version completa requeria descargar capas de expertos a CPU. Incluye tokenizer y codec DAC embebidos y se ejecuta con el runtime audio.cpp (familia `fish_drama3`). Su relevancia radica en que demuestra que el podado guiado por trazas de enrutamiento permite reducir requisitos de memoria y mejorar la velocidad de generacion (RTF de 0,44 a 0,30) manteniendo practicamente intacta la calidad percibida en los idiomas perfilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados por capa, top-8 routing) |
| Parametros totales | 35.000 millones (modelo base Drama 3) |
| Parametros activos | no disponible (top-8 de 256 expertos por capa; tras podado, entre 132 y 223 expertos conservados por capa) |
| Longitud de contexto | 2048 (configurado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q4_K_S (unica cuantizacion publicada en este repo) |
| Idiomas soportados | zh (mandarin, perfilado sobre mandarin taiwanes), en |
| Licencia | Fish Audio Community License v1.0 (licencia `other` en HF) |
| Formato de pesos | GGUF (audio.cpp `fish_drama3`; tokenizer y codec DAC embebidos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Fish Audio Drama 3: un transformer MoE de 35.000 millones de parametros con 40 capas, 256 expertos enrutados por capa y enrutamiento top-8. El autor no ha reentrenado los pesos: ha partido del GGUF cuantizado `drama-3-backbone-8bit-experts-Q4_K_S.gguf` publicado por Jmica y ha aplicado un podado estructurado de expertos basado en el perfilado de trazas de enrutamiento durante la sintesis de voz en mandarin taiwanes y texto mixto zh/en.

En cada capa se conservo el conjunto mas pequeno de expertos que cubre el 95 % de los aciertos de enrutamiento, lo que se traduce en entre 132 y 223 expertos por capa y un total de 6.670 expertos enrutados frente a los 10.240 originales. No hubo reajuste del router ni destilacion. El repo incluye `keep_p95.json` con los identificadores de expertos conservados por capa, lo que permite auditar o reproducir el podado. La generacion de audio usa un codec DAC embebido y produce salida a 44,1 kHz mono.

## Capacidades

- Sintesis de voz (text-to-speech) en mandarin y en ingles, incluido texto con alternancia de codigo zh/en.
- Clonacion de voz a partir de una referencia de audio de 8 a 12 segundos con transcripcion exacta.
- Generacion de audio a 44,1 kHz mono.
- Ejecucion en modo offline y en modo batch (`--batch-text-file`), cargando el modelo una sola vez para procesar multiples frases.
- Soporte de backend CUDA en audio.cpp (binarios Windows CUDA disponibles).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Clonacion de voz para doblaje zh/en: dada una referencia de 8-12 s con transcripcion exacta, el modelo sintetiza nuevas frases con la misma voz, util en localizacion de contenido donde el texto mezcla mandarin e ingles.
- Produccion de audiolibros o narracion en mandarin taiwanes: el perfilado de expertos se hizo especificamente sobre ese acento, por lo que es el escenario donde el podado conserva mejor la calidad.
- Prototipado de asistentes de voz en local: al caber en una RTX 3090 (18,1 GiB de pico), permite desarrollo sin depender de APIs externas, siempre que se respete la restriccion de no ofrecer servicio alojado.
- Generacion batch de locuciones: en modo batch cada frase tarda 2-3 s tras la carga inicial, adecuado para producir conjuntos de clips de forma reproducible.
- Investigacion en podado de MoE: el repo incluye `keep_p95.json` y variantes 98 % / 90 %, lo que lo convierte en material de referencia para estudiar el impacto del podado guiado por enrutamiento.
- Integracion en flujos ComfyUI: el autor publica un nodo ComfyUI en el repositorio de GitHub, orientado a pipelines creativos de audio.
- Evaluacion comparativa de calidad TTS: las metricas CER y similitud de hablante publicadas permiten reproducir la comparacion entre el modelo completo y el podado.

## Benchmarks y rendimiento

| Metrica | Full Q4_K_S | Este modelo (P95) |
|---|---|---|
| Tamano de archivo | 24,6 GB | 18,3 GB |
| Expertos enrutados | 10.240 | 6.670 |
| Ubicacion en RTX 3090 | 4 capas de expertos en CPU | Todo en GPU |
| VRAM pico | 22,3 GiB | 18,1 GiB |
| RTF de generacion (menor es mas rapido) | 0,44 | 0,30 |
| CER, 60 enunciados (Whisper large-v3) | 1,10 % | 1,26 % |
| Similitud de hablante, ECAPA / CAM++ | 0,756 / 0,851 | 0,755 / 0,855 |

La diferencia de 0,16 puntos de CER equivale aproximadamente a una frase de 60. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: 18,1 GiB de pico con Q4_K_S en una RTX 3090; el archivo ocupa 18,3 GB en disco.
- GPU recomendadas: RTX 3090 (probado), GPU de 24 GB o superior con soporte CUDA; el modelo esta disenado para caber integramente en 24 GB.
- Cabe en GPU de consumo: si, en RTX 3090 y tarjetas de 24 GB equivalentes; no cabe en GPUs de 16 GB o menos con esta cuantizacion.
- Opciones de despliegue: audio.cpp `v0.9.8-mr3-acemusic` o superior, compilado con la familia `fish_drama3`; binarios CUDA para Windows; nodo ComfyUI.
- Latencia y throughput: una peticion en frio tarda unos 14 s con el archivo en cache del sistema operativo y unos 29 s desde SSD (la mayor parte es carga); en modo batch, 2-3 s por frase tras la carga inicial. RTF de 0,30 en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Drama 3 zh/en P95) | 35B MoE, 6.670 expertos enrutados | 2048 | GGUF Q4_K_S (18,3 GB) | Fish Audio Community License v1.0 | Hugging Face (CWTchen) |
| Fish Audio Drama 3 (base) | 35B MoE, 10.240 expertos enrutados | no disponible | pesos originales y GGUF de terceros | Fish Audio Community License v1.0 | Hugging Face (fishaudio/drama-3) |
| Jmica/Drama-3-GGUF (fuente cuantizada) | 35B MoE, 10.240 expertos enrutados | no disponible | GGUF Q4_K_S (24,6 GB) | Fish Audio Community License v1.0 | Hugging Face (Jmica) |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo validado para mandarin y ingles: los expertos de otros idiomas no se perfilaron y pueden haber sido eliminados, con degradacion de calidad esperada.
- Validacion limitada: una unica referencia de voz en mandarin taiwanes y 30 frases por 2 semillas; los resultados pueden variar con otras voces o estilos.
- Sin reajuste del router ni destilacion: el podado es puramente estructural y no corrige posibles desviaciones de enrutamiento.
- Riesgo de alucinacion o artefactos en texto fuera de dominio o en frases muy largas; el contexto configurado en el ejemplo es de 2048.
- Licencia restrictiva: uso comercial solo si los ingresos anuales (con afiliadas) son inferiores a 500.000 USD; las operaciones internas cuentan como uso comercial.
- Prohibido ofrecer servicio alojado: no se puede exponer una API, SDK o producto de TTS/clonacion que permita a terceros generar voz a partir de su propio texto o muestras.
- Se exige consentimiento para imitar la voz de personas identificables; se prohiben la suplantacion enganosa, la eliminacion de marcas de agua y el uso de las salidas para entrenar otros modelos de voz.
- Al redistribuir el modelo o derivados hay que incluir LICENSE y NOTICE, declarar las modificaciones y mostrar "Built with Fish Audio".
- No es una publicacion oficial de Fish Audio; es un trabajo derivado de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CWTchen/drama-3-zhen-p95-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Fuente cuantizada: https://huggingface.co/Jmica/Drama-3-GGUF
- Repositorio de metodo y variantes: https://github.com/zx90316/drama3-zhen-expert-pruning
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
