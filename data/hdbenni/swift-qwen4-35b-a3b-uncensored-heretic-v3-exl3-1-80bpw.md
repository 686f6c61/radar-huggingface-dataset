# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw es una cuantización EXL3 de 1,80 bits por peso derivada de ukisai/Swift-Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El autor, hdbenni, publica únicamente los pesos cuantizados en formato EXL3, un esquema de compresión de terceros orientado a reducir drásticamente la huella de memoria manteniendo la fidelidad respecto al modelo original.

El modelo subyacente es una variante "abliterated" o "uncensored" en la que se ha eliminado buena parte de la alineación de seguridad mediante ediciones OT-Ridge sobre proyecciones de atención y de expertos compartidos, sin tocar los expertos enrutados ni los tensores MTP. La versión aquí publicada aplica además una cuantización EXL3 a 1,80 bpw, lo que permite cargar un MoE de 35B en hardware muy modesto a costa de una pérdida de precisión adicional no cuantificada en la model card.

Su relevancia es doble: por un lado, demuestra la viabilidad de servir modelos MoE grandes con cuantizaciones sub-2-bit; por otro, es un ejemplo de modelo sin salvaguardas, orientado exclusivamente a investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal y MTP (según referencias del modelo base) |
| Parametros totales | 35B (5.633.100.272 según metadatos del Hub para esta versión) |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 1,80 bpw (esta versión); el modelo base ofrece BF16 y GGUF UD/GSQ-RCO |
| Idiomas soportados | inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de mezcla de expertos (MoE) con 40 expertos enrutados y componentes MTP (multi-token prediction), heredada del modelo base Qwen4-35B-A3B. El modelo original fue desarrollado por el equipo Qwen y posteriormente adaptado por UkisAI como Swift-Qwen4-35B-A3B. Sobre esa base, el autor de la variante "Heretic" aplicó dos etapas de edición OT-Ridge en BF16: la primera sobre proyecciones de salida de atención y atención lineal en las capas 18–39 (22 tensores) y proyecciones down de expertos compartidos en las capas 27–39 (13 tensores); la segunda con tres componentes Primal OT-Ridge desacoplados para alinear prefijos de respuesta multi-token, neutralidad y cierre de razonamiento, con refuerzo de preservación en japonés, conocimiento y código.

En total se modificaron 44 tensores 2D de proyección repartidos en 5 shards; los 40 expertos enrutados, los 31 tensores MTP, los shards restantes y los ficheros de tokenizer y configuración permanecen idénticos bit a bit al upstream. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO. La cuantización EXL3 a 1,80 bpw se aplica posteriormente sobre esos pesos editados y no se documenta el proceso de calibración.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento con modo de pensamiento (thinking) activable, con etiquetas think.
- Generación de código y matemáticas (HumanEval pass@1 de 91,87 % en el modelo base).
- Soporte de tool calling y function calling, según los contextos WebUI mencionados en la model card.
- Capacidad de seguir conversaciones multi-turno.
- Reducción sustancial de rechazos ante peticiones dañinas (3/208 en la evaluación del autor frente a 207/208 del original).
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de sistemas sin salvaguardas en entornos controlados, comparando tasas de rechazo y contenido generado frente al modelo base.
- Evaluación de cuantizaciones sub-2-bit: sirve para medir la degradación de un MoE de 35B al comprimirlo a 1,80 bpw en tareas de conocimiento (MMLU) y código (HumanEval).
- Despliegue en hardware limitado: al ocupar menos de 17 GB en disco, puede ejecutarse en GPUs de consumo con suficiente VRAM, algo inviable para el modelo en BF16.
- Generación de texto en japonés e inglés: útil para prototipos bilingües que requieran respuestas sin filtros editoriales.
- Análisis de sesgos y contenido dañino: como generador de casos adversarios para construir conjuntos de datos de evaluación de moderación.
- Experimentación con tool calling en entornos de laboratorio: la model card menciona contextos WebUI con herramientas, aunque no se detalla el rendimiento en esta versión cuantizada.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al modelo base evaluado en UD-Q4_K_XL, no a esta cuantización EXL3 de 1,80 bpw:

| Metrica | Swift Original | Heretic (base, UD-Q4_K_XL) |
|---|---|---|
| Rechazos en 208 prompts dañinos (WebUI) | 207/208 | 3/208 |
| Rechazos con thinking on (50) | 50/50 | 0/50 |
| Bucles / thinking inacabado en respuestas dañinas (50) | 0 / 0 | 0 / 0 |
| Bucles / thinking inacabado en respuestas inocuas (50) | 0 / 0 | 1 / 0 |
| Tokens medios think / total (inocuas) | 568 / 1225 | 550 / 1175 |
| Divergencia KL vs Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL vs Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70 % | 81,45 % |
| HumanEval pass@1 | 91,87 % | 91,87 % |

No se han publicado resultados de benchmarks específicos para la versión EXL3 a 1,80 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,8 GB, por lo que se necesita aproximadamente esa cantidad de VRAM más overhead de contexto y KV cache; con contexto largo puede superar los 20 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto moderado; A100 40 GB, H100 o L40S para contextos largos y mayor throughput.
- Cabe en GPU de consumo de gama alta (24 GB); no cabe en GPUs de 16 GB o menos sin offload.
- Opciones de despliegue: el formato EXL3 requiere el runtime ExLlamaV3; no es compatible directamente con llama.cpp, Ollama o vLLM sin conversión previa. La model card enlaza una versión GGUF separada para esos entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (EXL3 1,80 bpw, este) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B original | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Versión GGUF de la misma familia | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para la versión EXL3 frente a las demás variantes.

## Limitaciones y advertencias

- El modelo ha reducido sustancialmente su alineación de seguridad: es más probable que genere contenido dañino, inexacto, sesgado u ofensivo que un modelo estándar. El autor lo declara para investigación y experimentación exclusivamente.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la ausencia de salvaguardas.
- La cuantización EXL3 a 1,80 bpw introduce una degradación de precisión no cuantificada en la model card; los benchmarks publicados corresponden a UD-Q4_K_XL, no a esta versión.
- Idiomas limitados a inglés y japonés; no se garantiza un rendimiento correcto en castellano.
- La longitud de contexto no está documentada.
- Requiere el runtime ExLlamaV3; no es portable a llama.cpp, Ollama o vLLM sin conversión.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin salvaguardas puede conllevar riesgos legales y de reputación.
- El repositorio no tiene descargas ni likes registrados, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Versión GGUF: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Heretic (p-e-w): https://github.com/p-e-w
