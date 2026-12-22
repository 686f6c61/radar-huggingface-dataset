# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw es una cuantización extrema (1,80 bits por peso, formato EXL3-v5) del modelo Swift-Qwen4 v3 "Crystal-Think", un fine-tuning post-entrenamiento sin censura construido sobre la arquitectura Qwen4-35B-A3B (MoE con 35 000 millones de parámetros totales y 3 000 millones activos). Lo publica el usuario hdbenni en Hugging Face a partir del modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, con licencia Apache 2.0.

El objetivo declarado de esta variante es comprimir el modelo hasta 16,72 GB para que quepa en GPU de 12 GB de VRAM manteniendo una ventana de contexto muy larga (256K–360K tokens), priorizando el espacio de la caché KV sobre la precisión de los pesos. La model card reporta mejoras frente al Qwen4 original en claridad de salida en alemán e inglés, reducción del 70,9 % de tokens de razonamiento (etiquetas think) en sesiones multi-turno de 16K, cero rechazos en el conjunto de evaluación "Heretic" y una velocidad de 235,6 tok/s en una RX 7900 XTX con MTP-3.

Es relevante porque demuestra el estado del arte en cuantización de modelos MoE para despliegue local: permite ejecutar un modelo de 35B totales con contexto de cientos de miles de tokens en hardware de consumo, a cambio de una pérdida medible en tareas de razonamiento matemático profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con MTP (multi-token prediction) y modo de razonamiento "crystal-think" |
| Parametros totales | 35B (35 000 millones, nomenclatura del modelo); 5 633 100 272 parámetros de pesos completos según metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 360K tokens en esta variante (256K–360K según la model card); `max-seq-len` de ejemplo 65 536 |
| Tipos de cuantizacion | EXL3-v5 a 1,80 bpw (esta variante); familia disponible a 2,05 bpw, 3,05 bpw y 4,08 bpw |
| Idiomas soportados | Inglés, alemán, japonés (tags de la model card: en, de, ja; el Hub lista en, ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3-v5) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4 con 35B parámetros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Sobre el modelo base se aplicó un post-entrenamiento en dos zonas ("two-zone post-trained") denominado Crystal-Think, orientado a comprimir el razonamiento (etiquetas think) y mejorar la claridad de las respuestas en alemán e inglés, además de eliminar rechazos y preámbulos moralizantes ("uncensored", "heretic"). La variante aquí descrita es la cuantización EXL3-v5 a 1,80 bpw, que reduce los pesos a 16,72 GB.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si se usó RLHF o DPO. Sí documenta innovaciones de despliegue: decodificación especulativa con MTP-3 (`spec_avg=2.24`), caché KV cuantizada (`kvarn-k4v2`) y un servidor propio (`nefon-serve`) con soporte de `--max-seq-len` de hasta 65 536 en el ejemplo de arranque. No se dispone de información sobre la arquitectura interna de los expertos ni sobre la técnica exacta de cuantización EXL3-v5 más allá de su tasa de bits.

## Capacidades

- Generación de texto conversacional y de razonamiento (modo "crystal-think" con etiquetas think comprimidas).
- Programación: la model card reporta resultados en MBPP-3 (91,8 % en la variante Super4) y HumanEval+/MBPP+ (EvalPlus).
- Matemáticas: MATH-500 (87,4 % en Super4) y MGSM-DE (88,8 %); en AIME 24+25 a 16K baja al 61,7 % frente al 83,3 % del base.
- Multilingüe limitado a inglés, alemán y japonés; la model card enfatiza la calidad en DE y EN.
- Razonamiento multi-turno con contexto largo (hasta 360K tokens) y compresión de tokens de pensamiento.
- Modo "uncensored": cero rechazos en el conjunto de evaluación Heretic (0/100) y eliminación de respuestas moralizantes.
- No se documenta soporte de tool calling, function calling, visión, audio ni uso de agentes en la información disponible.

## Casos de uso

- Asistente de programación local en GPU de 12 GB: el modelo cabe en 16,72 GB de pesos con caché KV reducida y puede mantener conversaciones de ingeniería de varias vueltas con hasta 65K tokens de contexto configurados, útil para revisar repositorios o depurar código sin enviar datos a la nube.
- Sesiones multi-turno de ingeniería de software: la model card demuestra sesiones de 6 turnos acumulativos (API distribuida + SQL, workers asíncronos, caché KV + CUDA) con reducción del 51 % en tokens de salida, lo que abarata el coste por sesión.
- Redacción técnica bilingüe alemán/inglés: la mejora de claridad reportada (82,5 frente a 64,7 del base en el conjunto de 48 prompts) lo hace adecuado para documentación técnica, ADR y guías en esos idiomas.
- Despliegue en estaciones de trabajo con RX 7900 XTX o RTX 3060 12 GB: la variante de 1,80 bpw está pensada para contextos ultra-largos (256K–360K) en 12 GB de VRAM, por ejemplo para analizar documentos extensos o logs completos.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible de la familia EXL3-v5 con cuatro niveles de bpw y métricas comparadas frente al modelo base.
- Evaluación de compromisos precisión/velocidad: con 235,6 tok/s en RX 7900 XTX y MTP-3, es apto para prototipos interactivos donde la latencia importa más que el razonamiento matemático profundo.
- Filtrado de contenido sin restricciones editoriales: el modo "uncensored" con 0/100 rechazos puede emplearse en entornos de investigación donde se necesita generar contenido que otros modelos rechazan, asumiendo los riesgos de seguridad correspondientes.

## Benchmarks y rendimiento

Datos reportados en la model card (evaluaciones propias del autor; no son benchmarks independientes):

| Benchmark | Qwen4-35B-A3B (BF16) | Swift-Qwen4 v3 (BF16) | Swift-Qwen4 v3 EXL3 Super4 |
|---|---:|---:|---:|
| Precisión global (held-out, n=1.413) | 86,41 % | 88,46 % | 89,53 % |
| Tokens think medios | 308,4 | 168,3 (-45 %) | 139,6 (-55 %) |
| Tokens totales medios | 517,9 | 247,4 (-52 %) | 221,8 (-57 %) |
| Rechazos Heretic | 13/100 | 0/100 | 0/100 |
| MATH-500 | 83,2 % | 86,0 % | 87,4 % |
| MBPP-3 | 91,8 % | 89,5 % | 91,8 % |
| MGSM-DE | 86,3 % | 89,6 % | 88,8 % |
| AIME 24+25 @ 16K | 83,3 % | 61,7 % | no disponible |
| Claridad DE+EN (n=48) | 64,72 | 82,45 | 88,39 |
| Retención de términos técnicos | 66,7 % | 88,9 % | 95,8 % |

Notas: la columna Super4 corresponde a la cuantización de 4,08 bpw, no a la variante de 1,80 bpw de esta ficha. La model card no publica métricas específicas para la cuantización de 1,80 bpw, por lo que su rendimiento exacto no está disponible. La velocidad reportada (235,6 tok/s, MTP-3, `spec_avg=2.24`) corresponde a Super4 en RX 7900 XTX.

## Requisitos de hardware

- VRAM estimada: 16,72 GB de pesos en EXL3 1,80 bpw; la model card la etiqueta para 12 GB de VRAM con contexto ultra-largo (256K–360K) gracias a la caché KV cuantizada (`kvarn-k4v2`).
- GPU recomendadas: RX 7900 XTX (usada por el autor), RTX 3060 12 GB, RTX 4070 Super/Ti; las variantes superiores de la familia cubren 16–24 GB (RTX 4080/5080, RX 7900 XT/XTX) y 24 GB (RTX 3090/4090).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con la configuración adecuada de caché KV.
- Opciones de despliegue: servidor propio `nefon-serve` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 235,6 tok/s con MTP-3 en RX 7900 XTX (dato de la variante Super4, no de 1,80 bpw).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4 v3 EXL3 1,80 bpw (este) | 35B totales / 3B activos | 256K–360K | Apache 2.0 | EXL3-v5 safetensors | Hugging Face (353 descargas) |
| Swift-Qwen4 v3 EXL3 2,05 bpw | 35B / 3B | 256K | Apache 2.0 | EXL3-v5 | Hugging Face |
| Swift-Qwen4 v3 EXL3 Mid3 3,05 bpw | 35B / 3B | no disponible | Apache 2.0 | EXL3-v5 | Hugging Face |
| Swift-Qwen4 v3 EXL3 Super4 4,08 bpw | 35B / 3B | no disponible | Apache 2.0 | EXL3-v5 | Hugging Face |
| Qwen4-35B-A3B (base original) | 35B / 3B | no disponible | no disponible | BF16 | no disponible |

La comparativa se limita a la propia familia de cuantizaciones y al modelo base; no se dispone de datos de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,80 bpw es agresiva: la model card no publica métricas de precisión para esta variante concreta, solo para Super4 (4,08 bpw), por lo que la degradación real es desconocida.
- Pérdida documentada en razonamiento matemático profundo: AIME 24+25 a 16K cae de 83,3 % (base) a 61,7 % (v3); el propio autor recomienda el modelo base para búsqueda matemática tipo olimpiada.
- Modelo "uncensored" y "heretic": está diseñado para eliminar rechazos y preámbulos moralizantes, lo que implica riesgos de seguridad y de cumplimiento en entornos regulados o de cara al usuario final.
- Idiomas limitados a inglés, alemán y japonés; el resto de idiomas no está evaluado.
- Benchmarks autoinformados por el autor, sin verificación independiente; los conjuntos "held-out gate" y "Clarity Suite" son propios.
- Dependencia de un servidor específico (`nefon-serve`) y de formatos EXL3-v5; la compatibilidad con herramientas estándar (vLLM, llama.cpp) no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías sobre sesgos y alucinaciones exige evaluación propia antes de producción.
- La model card menciona una "honest trade-off": la compresión de pensamiento prioriza velocidad y claridad sobre profundidad de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante Super4 (4,08 bpw): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw
- Variante Mid3 (3,05 bpw): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw
- Variante 2,05 bpw (256K): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw
