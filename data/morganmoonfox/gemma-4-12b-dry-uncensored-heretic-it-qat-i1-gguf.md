# MorganMoonfox/Gemma-4-12B-Dry-Uncensored-Heretic-IT-QAT-i1-GGUF

## Resumen
Gemma 4 12B Dry Uncensored es un merge GGUF derivado de Gemma 4 12B IT, un modelo multimodal any-to-any que combina entradas de texto e imagen. El autor, MorganMoonfox, parte de una versión ya alterada (ablated) de cuantización QAT Q4_0, a la que el llama Heretic V3, y le aplica mediante fusión un LoRA que elimina el sesgo de adulación (sycophancy) y la positividad artificial. El resultado es un modelo de 12.000 millones de parámetros densos que conserva el razonamiento y el conocimiento del base, lo que permite mantener sesiones largas sin los defectos típicos de los ajustes finos agresivos.

Se publica como dos variantes con fuerza diferente (escala 1.0 y 0.75) además de un archivo de proyección multimodal (mmproj) y uno de decodificación especulativa (MTP). El objetivo es usar el modelo en conversación diaria, compañera (companion), rol y escritura creativa con un estilo neutro que respete el prompt del usuario, así como en mejora de prompts e image captioning sin las florituras características de los modelos base.

Su relevancia ahora es que ofrece una build lista para ejecutar, sin adaptadores, y que conserva la ventaja de QAT (cuantización consciente del entrenamiento) y la decodificación especulativa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, multimodal any-to-any (Gemma 4); las ediciones Heretic V3 y Desiccated solo tocan tensores down_proj y o_proj |
| Parametros totales | 12.000 millones (según nombre del modelo; el recuento oficial no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (GGUF, QAT); imatrix i1 de Mradermacher |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con licencia vinculada de Gemma 4 de Google) |
| Formato de pesos | GGUF (Q4_0) |

## Arquitectura y entrenamiento
El modelo base es Gemma 4 12B IT, un transformer denso multimodal de 12.000 millones de parámetros entrenado por Google con QAT hasta cuantización Q4_0, lo que permite inferir a 4 bits con baja pérdida de calidad. El pipeline declarado es any-to-any, con entrada de texto e imagen y salida de texto; el repositorio incluye un archivo mmproj para la parte visual y un archivo MTP para decodificación especulativa.

Sobre esa base se han aplicado dos ediciones. La primera es Heretic V3 (de OS-Software), que reduce drásticamente el rechazo (modelo abliterado) modificando únicamente tensores down_proj y o_proj en las capas 23 a 31; el autor de esa versión declara una KLD de 0.0032 frente al base QAT. La segunda es el LoRA Desiccated de UnstableLlama, rango 128, que también actúa solo sobre down_proj y o_proj y elimina el sesgo de positividad y adulación. Ambas se fusionaron con llama-export-lora a escalas 1.0 y 0.75 y se recuantizaron a Q4_0 con el imatrix original de Mradermacher para permanecer sobre la rejilla QAT. No se dispone de datos sobre tokens de entrenamiento ni de técnicas de RLHF o DPO adicionales.

## Capacidades
- Generación de texto conversacional, razonamiento y conocimiento heredados del Gemma 4 12B IT.
- Capacidad multimodal: entrada de imagen para captioning y visión.
- Escritura creativa, rol (roleplay) y compañía con un tono más neutro que el base, gracias a la reducción de adulación.
- Mejora de prompts de imagen sin prosa florida, adecuada para ComfyUI.
- Compatibilidad con SillyTavern y con endpoints compatibles.
- Decodificación especulativa mediante el archivo MTP incluido.
- Reducción de rechazos: el modelo abliterado genera menos negativas.
- No se ha confirmado soporte de tool calling, agentes, modo de razonamiento explícito u otras capacidades específicas en la información disponible.

## Casos de uso
- **Conversación diaria y acompañante**: el modelo conserva el contexto conversacional del 12B denso, lo que permite sesiones largas sin la derivación típica de los ajustes finos; la escala 0.75 mantiene calidez moderada.
- **Roleplay en SillyTavern**: la versión de etiquetas compatibles y el tono neutro evitan que el modelo imponga su propia voz, respetando el personaje del sistema; conviene prompter de forma más explícita si el modelo se muestra seco.
- **Mejora de prompts para ComfyUI**: genera descripciones de imagen concisas y sin floritura, lo que reduce el riesgo de introducir confusión en los modelos de imagen.
- **Image captioning**: con el archivo mmproj, el modelo puede describir imágenes de forma objetiva para etiquetar conjuntos de datos.
- **Investigación sobre seguridad y alineación**: la reducción de alineación facilita estudiar comportamiento de rechazo, sesgo y estilos de respuesta en condiciones controladas.
- **Generación creativa controlada**: la versión 1.0 produce prosa más escueta y factual, útil para guiones, resúmenes o ficción sobria; la 0.75 para estilo más oscuro o íntimo.
- **Evaluación comparada de cuantizaciones QAT**: permite medir la pérdida de calidad real que supone fusionar LoRAs sobre un modelo ya cuantizado en Q4_0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: con Q4_0 y 12.000 millones de parámetros, el archivo de pesos ocupa aproximadamente 7-8 GB; sumando mmproj y overhead de ejecución, la inferencia cabría en aproximadamente 9-12 GB de VRAM.
- **GPU recomendadas**: tarjetas con 12-16 GB o más, como RTX 4070 Ti, RTX 4080 o RTX 4090; en centros de datos, A100, H100 o L40S para mayor concurrencia.
- **GPU de consumo**: sí, cabe en RTX 3060 de 12 GB, 4070, 4080 y 4090; en tarjetas de 8 GB requeriría offload parcial de capas.
- **Despliegue**: llama.cpp, Ollama, vLLM (si soporta la arquitectura Gemma 4 en GGUF), TGI con adaptadores GGUF, o endpoints compatibles con GGUF.
- **Latencia y throughput**: no disponibles; el archivo MTP puede mejorar la velocidad mediante decodificación especulativa.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 12B Dry Uncensored (este) | 12B densos | No disponible | Apache 2.0 | GGUF Q4_0, 2 escalas, mmproj y MTP |
| Gemma 4 12B IT (base) | 12B densos | No disponible | Apache 2.0 | Google, GGUF y otros |
| Gemma 4 12B Heretic V3 (OS-Software) | 12B densos | No disponible | Apache 2.0 | GGUF Q4_0, abliterado sin LoRA Desiccated |
| Gemma 4 12B IT + Desiccated LoRA (UnstableLlama) | 12B densos | No disponible | Apache 2.0 | LoRA r128, adapter separado |

## Limitaciones y advertencias
- La alineación de seguridad se ha reducido sustancialmente; el modelo puede generar contenido dañino, ofensivo o factualmente incorrecto, por lo que está indicado solo para entretenimiento, investigación y experimentación.
- El LoRA Desiccated también atenúa emociones, humor y calidez; la versión 1.0 puede resultar fría y concisa, y ambos puntos están sujetos a gusto.
- Como modelo de 12B, presenta riesgo de alucinación, especialmente en tareas de conocimiento específico.
- No se dispone de información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación de cargas de producción.
- El recuento de parámetros no está verificado.
- La licencia Apache 2.0 declarada va vinculada a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial antes de desplegarlo en producto.
- Los pesos están cuantizados a Q4_0, por lo que hay pérdida de precisión frente al modelo de 16 bits, aunque QAT la mitiga.

## Enlaces
- Hugging Face: https://huggingface.co/MorganMoonfox/Gemma-4-12B-Dry-Uncensored-Heretic-IT-QAT-i1-GGUF
- Base Heretic V3: https://huggingface.co/OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3
- Cuantización imatrix de Mradermacher: https://huggingface.co/mradermacher/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3-i1-GGUF
- LoRA Desiccated: https://huggingface.co/UnstableLlama/gemma-4-12B-it-desiccated-LoRA
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
