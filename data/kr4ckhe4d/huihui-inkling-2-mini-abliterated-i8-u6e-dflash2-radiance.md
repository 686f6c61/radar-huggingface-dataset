# kr4ckhe4d/huihui-inkling-2-mini-abliterated-i8-u6e-dflash2-radiance

## Resumen

Huihui Inkling 2 Mini abliterated para Radiance es un contenedor de inferencia en formato `.rad` que empaqueta una versión sin filtros de seguridad del modelo multimodal Inkling 2 Mini, originalmente desarrollado por Thinking Machines. El autor de la publicación, kr4ckhe4d, ha aplicado la receta de cuantización del modelo base (atención int8 rotada, expertos enrutados a 6 bits, torre de visión en bf16) sobre el checkpoint abliterado de huihui-ai, e incorpora el drafter DFlash2 de incoai para decodificación especulativa.

El resultado es un artefacto de 20,55 GiB (22,07 GB) pensado para ejecutarse en el motor Radiance 2.9.0 sobre ROCm, con soporte de entrada imagen-texto y una ventana de contexto máxima de 200.000 tokens (limitada a 131.072 en la configuración de ejemplo). La relevancia actual es doble: por un lado demuestra un pipeline completo de cuantización mixta (int8 en atención y cabeza de salida, 6 bits en expertos) con pérdida de calidad medida; por otro, ofrece una alternativa de alto rendimiento en GPUs AMD consumer frente a llama.cpp.

La publicación tiene cero descargas y cero likes en el momento de la consulta, y el propio autor advierte de que el archivo `.rad` aún estaba subiéndose el 2026-12-13, por lo que la disponibilidad efectiva del binario no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y torre de visión; decodificación especulativa con drafter DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 200.000 tokens en conversión (`--max-ctx 200000`); 131.072 en la configuración de servicio de ejemplo |
| Tipos de cuantizacion | Atención y cabeza de salida: int8 rotado (Hadamard sobre cada 128 de K, escala bf16 por 128 columnas); expertos enrutados: 6 bits IQR (trellis `codes=u6 tcq=16`, rotación Hadamard, forma GPTQ con Hessiano identidad); drafter: 4 bits IQR con proyecciones MLP down en int8; torre de visión: bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), más un archivo `.recipe` con la receta de conversión |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini de Thinking Machines, una arquitectura de mezcla de expertos con capacidad multimodal (entrada de texto e imagen) que en esta publicación se distribuye ya cuantizada, no en pesos originales. Sobre el checkpoint abliterado de huihui-ai se aplica la misma receta que el autor usó para el modelo stock: atención y cabeza de salida en int8 con rotación Hadamard y búsqueda de escala, expertos enrutados en 6 bits mediante códigos trellis IQR en forma GPTQ sin datos de calibración (Hessiano identidad), y torre de visión conservada en bf16 añadida con `rad-convert --add-vision`.

La innovación técnica principal es la integración del drafter DFlash2 de incoai, entrenado sobre el Inkling stock, a 4 bits IQR con proyecciones MLP down en int8, que habilita decodificación especulativa con 7 tokens de borrador y ventana adaptativa. El autor reporta que el checkpoint de huihui conserva el layout exacto de la release y que el conversor produjo el mismo error de cuantización que en el modelo stock (expertos 2,24e-2; atención 6,3e-3). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original; la abliteración es un post-procesado de huihui-ai, no un reentrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort` con presupuestos bajo, medio y alto de 2.048, 8.192 y 12.288 tokens).
- Comprensión de imágenes junto a texto (pipeline `image-text-to-text`), con torre de visión incluida en el contenedor.
- Decodificación especulativa mediante DFlash2, con 7 tokens de borrador y ventana adaptativa.
- Servicio de API compatible con OpenAI en el puerto 8060 bajo el nombre `huihui-inkling2-mini`, aceptando texto e imágenes.
- Soporte de contexto largo: hasta 131.072 tokens en la configuración de servicio de ejemplo y 200.000 en la conversión.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Al ser una versión abliterated, el filtrado de seguridad está significativamente reducido, lo que cambia el perfil de respuestas del modelo.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un sistema con filtrado reducido en entornos controlados, comparando sus respuestas con las del Inkling 2 Mini stock para analizar el efecto de la abliteración.
- Evaluación de cuantización mixta: sirve como banco de pruebas para medir el impacto de int8 en atención y 6 bits en expertos, con la divergencia KL reportada (0,00266) como referencia frente al BF16 de huihui.
- Despliegue multimodal en GPUs AMD: al ejecutarse sobre ROCm con Radiance 2.9.0, encaja en laboratorios con Radeon AI PRO R9700 o RX 9070 XT que necesiten entrada de imagen y texto sin depender de CUDA.
- Procesamiento de documentos largos con imágenes: la ventana de 131.072 tokens en servicio permite ingerir informes, capturas o diagramas junto a texto extenso en una sola petición.
- Generación asistida con decodificación especulativa: los 238,6 tok/s medidos en dos tarjetas lo hacen adecuado para prototipos interactivos donde la latencia de decodificación es crítica.
- Experimentación con razonamiento de esfuerzo variable: los presupuestos de `reasoning_effort` permiten ajustar el coste computacional entre tareas simples y consultas que requieren cadenas de razonamiento más largas.
- Comparación de motores de inferencia: útil para contrastar Radiance frente a llama.cpp en el mismo hardware, dado que el autor publica cifras de ambos (238,6 frente a 52,0 tok/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de calidad de cuantización y velocidad:

| Metrica | Este archivo | Q8_0 GGUF de huihui (llama.cpp) |
|---|---:|---:|
| KLD media frente a BF16 de huihui | 0,00266 ± 0,00009 | 0,00189 ± 0,00007 |
| Mismo token top-1 | 98,23% | 98,63% |
| Decodificación (R9700 + RX 9070 XT, 128K, 2 tarjetas) | 238,6 tok/s | 52,0 tok/s |

La misma receta aplicada al Inkling stock puntúa 0,00272 de KLD frente a su BF16. El build del modelo stock midió 229,5-230,9 tok/s en el mismo setup y 163,7 tok/s solo en la R9700, con prefill de aproximadamente 8,6K tok/s a 8K en dos tarjetas. La medición de KLD se hizo con 32 prompts de chat respondidos de forma greedy y top-20 logprobs.

## Requisitos de hardware

- VRAM: 14,7 + 15,3 GB en dos tarjetas (unos 31,5 GB en una sola), con `gpu-headroom-mib: 768`.
- RAM de host: bloquea aproximadamente 4,7 GiB.
- GPUs probadas: Radeon AI PRO R9700 (32 GB) y RX 9070 XT (16 GB) en tándem con `tp: 2`; una sola R9700 de 32 GB basta con `tp: 1`.
- Cabe en GPU consumer AMD de 16 GB solo en configuración multi-tarjeta; no se reportan pruebas en GPUs NVIDIA ni en consumer de gama baja.
- Despliegue: Radiance 2.9.0 en Docker sobre ROCm (`stilldeadcode/radiance:2.9.0`), con API compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este contenedor `.rad`; el GGUF Q8_0 de huihui sí se ejecuta en llama.cpp.
- Latencia y throughput: 238,6 tok/s de decodificación con DFlash2 en dos tarjetas a 128K de contexto y KV en bf16; prefill de referencia del build stock de aproximadamente 8,6K tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (huihui Inkling 2 Mini abliterated, int8/u6e + DFlash2) | no disponible | 131.072 en servicio (200.000 en conversion) | KLD 0,00266; 98,23% top-1 | Apache-2.0 | Publicacion con 0 descargas; `.rad` en subida el 2026-12-13 |
| huihui-ai/Huihui-Inkling-2-Mini-abliterated (BF16) | no disponible | no disponible | Referencia de calidad | Apache-2.0 | Disponible en Hugging Face |
| huihui Q8_0 GGUF (llama.cpp) | no disponible | no disponible | KLD 0,00189; 98,63% top-1 | Apache-2.0 | Disponible; 52,0 tok/s en el mismo hardware |
| kr4ckhe4d/inkling-2-mini-i8-u6e-dflash2-radiance (stock, sin abliterar) | no disponible | no disponible | KLD 0,00272 frente a BF16 stock | Apache-2.0 | Disponible; 229,5-230,9 tok/s en el mismo setup |

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido por la abliteración: pueden aparecer salidas sensibles o controvertidas, inadecuadas para entornos públicos, menores o aplicaciones con requisitos estrictos de moderación.
- El autor recomienda uso experimental y de investigación, no producción ni aplicaciones comerciales de cara al público.
- La responsabilidad legal y ética del uso recae enteramente en el usuario, que debe verificar el cumplimiento normativo local.
- Riesgo de alucinación: no cuantificado en la información disponible; es inherente a los modelos generativos y no se han publicado evaluaciones específicas.
- Idiomas soportados no documentados, lo que impide garantizar calidad fuera del idioma de entrenamiento original.
- La ventana de 200.000 tokens corresponde a la conversión; la configuración de servicio la limita a 131.072, y no se especifica el rendimiento a máxima longitud.
- El checkpoint de huihui carece de la carpeta `tiktoken/`, tomada de la release stock; posibles inconsistencias de tokenizador deben verificarse.
- La publicación registra 0 descargas y el archivo `.rad` seguía subiéndose en la fecha de creación, por lo que la integridad del binario (sha256 `8465d5b9...`) no puede confirmarse hasta completarse la subida.
- Dependencia estricta de Radiance 2.9.0 y ROCm; no hay ruta de despliegue documentada para CUDA ni para otros motores.
- Los parámetros totales y activos no se publican, lo que dificulta estimar coste computacional por token fuera de las mediciones empíricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kr4ckhe4d/huihui-inkling-2-mini-abliterated-i8-u6e-dflash2-radiance
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Build del modelo stock con la misma receta: https://huggingface.co/kr4ckhe4d/inkling-2-mini-i8-u6e-dflash2-radiance
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `stilldeadcode/radiance:2.9.0`
