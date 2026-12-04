# Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake es una cuantización de 6.00 bits por peso (bpw) del modelo drafter RadixArk/Qwen4-35B-A3B-Dflash2, publicada por el usuario Morrowmake. No se trata de un modelo de lenguaje autónomo, sino de un componente auxiliar de decodificación especulativa diseñado para emparejarse con el modelo objetivo Qwen4-35B-A3B y acelerar su inferencia en el motor TensorFold. El drafter original es un transformer de 5 capas causales GQA con 395,2 millones de parámetros, y esta versión lo comprime a un único fichero de 455,7 MB en formato FITQ.

La relevancia de esta ficha es acotada: el artefacto es una pieza de infraestructura de inferencia, no un modelo generativo que pueda desplegarse por sí solo. TensorFold lo carga junto al checkpoint objetivo mediante el flag `--drafter` y verifica cada bloque propuesto contra el modelo grande, de modo que las salidas finales coinciden con las del objetivo. Su interés práctico reside en reducir el coste de memoria del drafter (de 790,3 MB en BF16 a 455,7 MB) manteniendo la fidelidad de la decodificación especulativa.

El modelo base pertenece a la familia Qwen4, concretamente a la variante MoE de 35B con 3B de parámetros activos, según la nomenclatura A3B. La cuantización se realizó con la herramienta FITQ del propio autor y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas causales GQA, hidden size 2.048, 16 cabezas de consulta, 2 cabezas KV, ventana deslizante de 2.048 tokens |
| Parametros totales | 395,2 M (drafter); el modelo objetivo Qwen4-35B-A3B no se incluye en este repo |
| Parametros activos | no disponible (el drafter no es MoE; el objetivo A3B declara 3B activos por nomenclatura) |
| Longitud de contexto | ventana deslizante de 2.048 tokens en el drafter; contexto del objetivo no disponible en esta ficha |
| Tipos de cuantizacion | FITQ 6.00 bpw (t6) en las 47 capas lineales; 1D norms, biases y pesos del selector en precisión exacta (34 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (fichero único de 455.691.776 bytes, 128 tensores) |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas causales con atención GQA (16 cabezas de consulta y 2 cabezas KV), tamaño oculto de 2.048 y ventana de atención deslizante de 2.048 tokens. Emite propuestas de decodificación especulativa con anchura de verificación de 8 tokens (1 ancla más 7 propuestas), emplea un selector top-16 de rango 256 y consume taps auxiliares de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Comparte con el objetivo el embedding, el `lm_head`, el tokenizador y la plantilla de chat, lo que evita duplicar esos tensores.

La innovación técnica de esta publicación es la cuantización FITQ a 6.00 bpw sobre las 47 capas lineales, manteniendo exactos los 34 tensores sensibles (norms 1D, biases y pesos del selector). El emparejamiento con el objetivo se valida automáticamente mediante `model_type=qwen4_moe` y el hash `config_sha256=14f1a7430d1af641`. No se dispone de información sobre el dataset de entrenamiento del drafter original, el número de tokens utilizados ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone bloques de hasta 8 tokens que el modelo objetivo verifica, preservando exactamente las salidas del objetivo.
- Aceleración de inferencia sobre el objetivo Qwen4-35B-A3B en el motor TensorFold.
- Compatibilidad con los checkpoints objetivo Qwen4-35B-A3B-FITQ-5.00bpw y Qwen4-35B-A3B-FITQ-2.90bpw, así como con futuros tamaños FITQ del mismo modelo.
- Verificación de integridad mediante SHA-256 del fichero `.fitq`.
- No soporta generación de texto autónoma, tool calling, agentes, visión ni audio por sí mismo: hereda las capacidades del modelo objetivo con el que se empareja.
- Capacidades multilingües: no disponibles en la información del drafter.

## Casos de uso

- Aceleración de inferencia en producción: desplegar Qwen4-35B-A3B con TensorFold y `--drafter` apuntando a este fichero para reducir la latencia de generación manteniendo la fidelidad de las salidas del objetivo.
- Servicio de chat de alto rendimiento: el drafter comparte tokenizador y plantilla de chat con el objetivo, lo que simplifica la integración en pipelines de conversación multi-turno sin retokenización adicional.
- Despliegue con restricciones de memoria: el drafter ocupa 455,7 MB frente a 790,3 MB en BF16, lo que libera unos 335 MB de VRAM útiles para el checkpoint objetivo o para el KV cache.
- Experimentación con decodificación especulativa: comparar el rendimiento del mismo objetivo con y sin drafter en TensorFold para medir la ganancia de throughput en el hardware disponible.
- Validación de integridad en CI: verificar el SHA-256 del fichero `.fitq` en pipelines de despliegue antes de cargarlo en producción.
- Investigación sobre cuantización de drafters: analizar el impacto de FITQ 6.00 bpw en la tasa de aceptación de propuestas frente al drafter original en BF16.
- Compatibilidad con distintas cuantizaciones del objetivo: reutilizar el mismo drafter con los checkpoints objetivo de 5.00 bpw y 2.90 bpw, gracias a la comprobación automática de emparejamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 455,7 MB en disco y en memoria al cargarlo; se suma a la VRAM del checkpoint objetivo Qwen4-35B-A3B.
- GPU recomendadas: no disponibles en la información proporcionada; dependen del checkpoint objetivo y del soporte de TensorFold.
- Cabe en GPU de consumo: el drafter por sí solo sí (menos de 0,5 GB); el objetivo MoE de 35B requiere evaluar su cuantización y el hardware disponible.
- Opciones de despliegue: TensorFold con el flag `--drafter` es el motor indicado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.fitq`.
- Latencia y throughput: no disponibles; la ganancia depende de la tasa de aceptación del drafter y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake | 395,2 M (drafter) | ventana 2.048 | `.fitq` 6.00 bpw | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (upstream) | 395,2 M | ventana 2.048 | BF16 (790,3 MB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake (objetivo) | 35B (MoE, 3B activos) | no disponible | `.fitq` 5.00 bpw | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-2.90bpw-Morrowmake (objetivo) | 35B (MoE, 3B activos) | no disponible | `.fitq` 2.90 bpw | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse junto a un checkpoint objetivo compatible en TensorFold; no puede usarse con vLLM, llama.cpp u otros motores convencionales.
- El emparejamiento con el objetivo está restringido por `model_type=qwen4_moe` y `config_sha256=14f1a7430d1af641`; un objetivo con configuración distinta fallará la comprobación.
- La cuantización a 6.00 bpw puede reducir la tasa de aceptación de propuestas frente al drafter en BF16, aunque las salidas finales se preservan por la verificación contra el objetivo.
- Sesgos y riesgo de alucinación: no evaluables en el drafter; dependen del modelo objetivo con el que se empareje.
- Idiomas soportados: no disponibles en la información del drafter; heredados del objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint objetivo y del motor TensorFold.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria conocida.
- El tamaño del repo (0,5 GB) corresponde únicamente al drafter; el objetivo debe descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake
- Modelo base (drafter upstream): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo FITQ 5.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Objetivo FITQ 2.90 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-2.90bpw-Morrowmake
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Motor TensorFold: https://github.com/ashhart/TensorFold
