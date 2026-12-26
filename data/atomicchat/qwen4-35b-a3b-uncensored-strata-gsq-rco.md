# AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO

## Resumen
AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO es un paquete de cuantizaciones en formato Strata (motor propio de AtomicChat) de un modelo Qwen4 de 35B parámetros totales con arquitectura mixture-of-experts y 3B parámetros activos, en su variante "Uncensored v6". Lo publica AtomicChat, que actúa como cuantizador (`quantized_by`), y el repositorio se distribuye bajo licencia Apache 2.0. El modelo base es AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF, y todas las variantes S8_K de este repositorio incorporan un "Repair LoRA" fusionado, de modo que basta un archivo principal, la tabla PLE compartida y el tokenizador.

La propuesta técnica es una compresión agresiva (desde IQ1_S hasta Q4_K_M) empaquetada en archivos de 36,02 GB, con el objetivo de ejecutar un MoE de 35B en una única GPU de 80 GB manteniendo una fidelidad alta frente al GGUF de origen: en IQ2_XS se alcanza un 93,00 % de acuerdo top-1 y una KL media de 0,03774 sobre 42.987 tokens de validación. El repositorio acumula más de 133.000 descargas y está pensado para consumo en texto generativo local con Strata, no con llama.cpp (que requiere los GGUF GSQ-RCO con LoRA de reparación aparte).

Su relevancia ahora radica en que permite desplegar un MoE de última generación con contexto de 8.192 tokens usado en las pruebas y modo de razonamiento alto en hardware de datacenter único, con una comparativa medida entre variantes GSQ y RCO sobre MMLU-Pro, MATH-500 y BBH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (Qwen4), con tabla PLE separada |
| Parametros totales | 35B (según nombre; recuento sin verificar) |
| Parametros activos | 3B (según nombre) |
| Longitud de contexto | 8.192 tokens usados en las evaluaciones publicadas (límite máximo no disponible) |
| Tipos de cuantizacion | Strata S8_K: IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M, en variantes GSQ y RCO (24 builds) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (archivos `.strata`), más tabla PLE en GGUF (`Qwen4-35B-A3B-PLE-Q4.gguf`) y directorio de tokenizador |

## Arquitectura y entrenamiento
Se trata de un transformer mixture-of-experts de 35B parámetros totales con 3B activos, derivado de Qwen4-35B-A3B y ajustado en su variante "Uncensored v6". El modelo incorpora una tabla PLE (embedding posicional/periférico según la nomenclatura del autor) que se distribuye como archivo compartido en GGUF Q4, independiente de los pesos principales. Cada archivo de esta colección incluye además un adaptador "Repair LoRA" fusionado en los pesos, por lo que no se necesita un adaptador externo en tiempo de inferencia.

No hay información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO o métodos de razonamiento reforzado. Las únicas cifras de ajuste disponibles son las de cuantización: cada build S8_K se compara frente al GGUF de origen (GSQ-RCO) sobre 42.987 tokens reservados, con métricas de acuerdo top-1 y divergencia KL. La variante RCO y la GSQ difieren en la política de reconstrucción de la cuantización; según la tabla, la fidelidad es prácticamente idéntica (diferencias de 0,01 puntos porcentuales en IQ1_S o IQ2_XS) y se requiere un estudio propio para reproducir el efecto.

## Capacidades
- Generación de texto y razonamiento de múltiples pasos, con modo de razonamiento de alta intensidad ("high reasoning effort") usado en las evaluaciones.
- Resolución de problemas matemáticos (MATH-500) y tareas de razonamiento complejo (BBH, MMLU-Pro) con precisión medida en el propio repositorio.
- Códing y uso como base de asistente técnico, aunque no se han publicado benchmarks de código en la información disponible.
- Decodificación de múltiples tokens (MTP) soportada por la arquitectura, aunque las pruebas se hicieron con MTP desactivado.
- Comportamiento "uncensored" según autoría: menos rechazos en prompts sensibles, con los riesgos asociados.
- Capacidades multilingües no disponibles: no se especifica lista de idiomas soportados.
- No se reporta soporte de visión, audio ni tool calling en la información disponible.

## Casos de uso
- Inferencia local de un MoE de 35B en una única GPU de 80 GB: con el bucket de 36,02 GB cabe íntegramente en una H100 SXM o PCIe, permitiendo despliegue sin sharding.
- Evaluación de razonamiento matemático y benchmark interno: el propio autor mide MATH-500 y BBH sobre un subconjunto de 300 preguntas, apto como base reproducible para comparar builds GSQ/RCO en Strata 0.2.29.
- Investigación sobre cuantización extrema: la fidelidad publicada (92–93 % de acuerdo top-1 en IQ2_XS/IQ2_S frente al GGUF de origen) permite a investigadores comparar la pérdida de calidad entre niveles de compresión.
- Asistentes con rechazos reducidos: la variante Uncensored reduce filtros de negativa en dominios como escritura creativa, roleplay o tesis controversiales, con la advertencia de que el despliegue debe incluir filtros propios en producción.
- Generación de texto a largo plazo con razonamiento alto: el modo "high reasoning effort" y el límite de 2.048 tokens por respuesta medido en los benchmarks (3–4 respuestas de 300 alcanzan el límite) lo hacen adecuado para tareas con cadena de pensamiento y refinamiento iterativo.
- Prototipado de motores propios: las variantes Strata + Repair LoRA son útiles para probar el formato en arquitecturas de cuantización novedosas antes de migrar a GGUF estándar.
- Despliegue con contexto de 8.192 tokens en tareas de lectura y resumen de documentos: corresponde al valor máximo de contexto usado en las pruebas publicadas, aunque no se confirma que sea el límite técnico del modelo.

## Benchmarks y rendimiento

| Variante (Strata 0.2.29, H100 SXM 80 GB) | MMLU-Pro | MATH-500 | BBH | Total | Hit limit |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-RCO | 115/140 | 96/100 | 58/60 | 269/300 (89,7 %) | 3 |
| Q5_K_M-GSQ | 114/140 | 95/100 | 58/60 | 267/300 (89,0 %) | 4 |

Configuración de medición: Strata 0.2.29 (Control 0.1.78, CUDA engine 0.1.79), driver 580.105.08, 8.192 tokens de contexto, una petición concurrente, MTP desactivado, reasoning effort alto, temperatura 0,7, top-k 20, top-p 0,9, semilla 42.

Fidelidad de cuantización frente al GGUF GSQ-RCO (42.987 tokens):

| Cuantización | Top-1 agreement | Mean KL | Tamaño |
|---|---:|---:|---:|
| IQ1_S-GSQ | 86,07 % | 0,11498 | 36,02 GB |
| IQ1_S-RCO | 86,06 % | 0,11501 | 36,02 GB |
| IQ2_XXS-GSQ | 92,03 % | 0,04470 | 36,02 GB |
| IQ2_XXS-RCO | 92,02 % | 0,04470 | 36,02 GB |
| IQ2_XS-GSQ | 93,00 % | 0,03774 | 36,02 GB |
| IQ2_XS-RCO | 92,94 % | 0,03774 | 36,02 GB |
| IQ2_S-GSQ | 92,19 % | no disponible | 36,02 GB |

Nota: los dos cuantizadores (IQ1_S y IQ2_XXS, IQ2_XS, IQ2_S) ocupan todos 36,02 GB en la tabla del autor; la diferencia de tamaño no se publicó. El repositorio completo ocupa 877,1 GB (24 builds más archivos compartidos).

## Requisitos de hardware

| Escenario | VRAM / requisito |
|---|---|
| Inferencia en Strata S8_K | Archivo principal de 36,02 GB + tabla PLE compartida |
| H100 SXM 80 GB | Validado: ambas variantes Q5_K_M evaluadas sin patches ni adaptador externo |
| H100 PCIe 80 GB | Validado para IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M en GSQ y RCO, con MTP desactivado |
| GPU consumidora | No verificado. Con archivos de 36,02 GB no cabe en tarjetas de 24 GB sin offloading o sharding |
| Despliegue | Strata 0.2.29 (con Control 0.1.78 y CUDA engine 0.1.79). llama.cpp no se soporta directamente (el autor remite a los GGUF GSQ-RCO con LoRA separado). Atomic Chat Desktop 2.6.11 en Linux rechazó este layout durante una carga IQ3_S-GSQ |
| Latencia y throughput | No medidos con valores absolutos; la configuración de referencia es una petición concurrente |

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Formato / cuantización | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO (este) | 35B / 3B | 8.192 tokens en evaluación | Strata S8_K, 36,02 GB | Apache-2.0 | 89,7 % (RCO) y 89,0 % (GSQ) en 300 preguntas |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF (modelo base del repo) | 35B / 3B | no disponible | GGUF + Repair LoRA separado | Apache-2.0 | Referencia de KL (el GGUF es el patrón de comparación) |
| Qwen4-35B-A3B-Uncensored-Basalt | no disponible | no disponible | Basalt (Blackwell) | no disponible | No disponible |

No hay terceros modelos comparables con datos publicados en la información disponible.

## Limitaciones y advertencias
- Modelo "uncensored": se ha reducido deliberadamente el alineamiento de seguridad. En producción, cualquier filtro de contenido debe implementarse en la aplicación; no se puede confiar en la política de rechazo del modelo.
- Riesgo de alucinación no evaluado en los benchmarks publicados (MMLU-Pro, MATH-500 y BBH miden precisión, no fidelidad factual).
- Los benchmarks se ejecutaron sobre 300 preguntas, con un contexto de 8.192 tokens, una sola petición concurrente y MTP desactivado; no miden el rendimiento en batch ni con contexto más largo, que no se ha validado.
- Contradicción en el tamaño de las cuantizaciones: la tabla del autor lista 36,02 GB para IQ1_S, IQ2_XXS, IQ2_XS e IQ2_S, lo que choca con la expectativa razonable de que IQ1_S sea muy inferior a IQ2_S. Esta discrepancia no se explica en la model card y debe verificarse antes de planificar memoria.
- Incompatibilidad documentada con llama.cpp: para ese backend hay que usar los GGUF GSQ-RCO con un Repair LoRA independiente, no estos archivos.
- Atomic Chat Desktop 2.6.11 en Linux rechazó este layout al intentar cargar IQ3_S-GSQ; ahora mismo el único cliente validado es Strata 0.2.29.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo derivado de etiqueta "uncensored", el despliegue debe asumir los riesgos de seguridad y las obligaciones de aviso de la propia licencia; no se documenta model card base, ni auditoría de datos, ni responsables humanos de la modificación.
- No se publican idiomas soportados, lo que impide garantizar calidad en castellano.
- La ficha del repositorio no informa sobre sesgos, números de tokens de entrenamiento ni pruebas de robustez adversarial.
- El recuento de parámetros del nombre del modelo está sin verificar por el autor.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Modelo base en GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Tabla PLE compartida (GGUF Q4): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/resolve/main/Qwen4-35B-A3B-PLE-Q4.gguf?download=true
- Directorio del tokenizador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/tree/main/tokenizer
- Variantes Strata (muestra): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/resolve/main/Qwen4-35B-A3B-Uncensored-v6-IQ2_XS-GSQ-Repair.strata?download=true
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Web de AtomicChat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Comunidad Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API gestionada (aimlapi): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Variantes Blackwell (Basalt): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
