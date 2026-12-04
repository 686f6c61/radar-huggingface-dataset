# Nagi-ovo/rc-vla-pi05

## Resumen

rc-vla-pi05 es un modelo de visión-lenguaje-acción (VLA) publicado en Hugging Face por el usuario Nagi-ovo bajo el nombre "Reality Check PI0.5 VLA Weights". Se trata de un ajuste fino (fine-tuning) del modelo base `lerobot/pi05_base`, que a su vez es la implementación de LeRobot del modelo pi0.5 de Physical Intelligence. El modelo está pensado para control robótico: recibe observaciones visuales (imágenes de cámara) y una instrucción en lenguaje natural, y produce acciones motoras para un robot.

El modelo cuenta con aproximadamente 4.140 millones de parámetros en formato safetensors, lo que lo sitúa en la gama de los 4B, coherente con su origen en PaliGemma (un VLM de 3B) combinado con una cabeza de acción. El repositorio ocupa 9,4 GB y se distribuye con licencia Gemma, heredada del tokenizer de PaliGemma incluido en el paquete.

La relevancia de esta ficha es acotada: se trata de un peso ajustado con muy poca tracción (27 descargas, 0 likes) y documentación mínima. No obstante, resulta útil como ejemplo de la familia pi0.5 aplicada a tareas de manipulación robótica, y como punto de partida para quienes quieran reproducir o adaptar un VLA sobre LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en pi0.5; backbone VLM tipo PaliGemma con cabeza de acciones |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `lerobot/pi05_base`, la implementación de Physical Intelligence pi0.5 integrada en LeRobot. La arquitectura es un VLA: un backbone de visión-lenguaje (PaliGemma 3B, según el tokenizer empaquetado `google/paligemma-3b-pt-224`) que procesa la imagen y la instrucción, y una cabeza que emite acciones motoras. El ajuste fino se realizó sobre ese checkpoint base, presumiblemente con datos de demostraciones robóticas del autor, aunque la model card no detalla el dataset, el número de tokens ni si hubo RLHF/DPO.

No se dispone de información sobre innovaciones técnicas específicas de este ajuste (decodificación especulativa, atención lineal, etc.). El paquete incluye el tokenizer de PaliGemma y los términos legales de Gemma (`GEMMA-TERMS.md`, `Notice`, `upstream/`), lo que confirma la dependencia del ecosistema Gemma.

## Capacidades

- Percepción visual: procesa imágenes de cámara como entrada para condicionar la acción.
- Comprensión de instrucciones en lenguaje natural: traduce una orden textual en una secuencia de acciones.
- Generación de acciones motoras: salida de comandos de control para robots (manipulación).
- Ajuste específico sobre pi0.5: hereda las capacidades del modelo base de LeRobot.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.
- No se documentan capacidades de audio ni de generación de texto libre más allá del pipeline VLA.

## Casos de uso

- Manipulación robótica de laboratorio: usar el modelo para controlar un brazo robot a partir de instrucciones como "coge el cubo rojo", aprovechando la entrada visual y la cabeza de acciones.
- Investigación en VLA: servir como checkpoint de referencia para comparar ajustes finos sobre pi0.5 en tareas de imitación.
- Reproducción de experimentos LeRobot: integrar el modelo en un pipeline de LeRobot para evaluar políticas de acción en entornos simulados.
- Prototipado de tareas pick-and-place: el modelo puede emitir secuencias de acción condicionadas por imagen, adecuado para demostraciones de bajo coste.
- Evaluación de robustez visual: al ser un ajuste fino, permite estudiar cómo varía el comportamiento ante cambios de iluminación o punto de vista.
- Base para nuevos ajustes: dado su tamaño de 4B, puede servir de punto de partida para fine-tuning con datos propios de un robot concreto.
- Docencia: ejemplo práctico de cómo se compone un VLA (VLM + cabeza de acción) en el ecosistema LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 8-9 GB solo para pesos (4,14B parámetros), más overhead de activaciones y del tokenizer visual; en la práctica, 12-16 GB para inferencia cómoda.
- Cuantización: no se documentan versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para despliegues con mayor batch; una RTX 3090 (24 GB) también sería suficiente en fp16 para una sola instancia.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 16 GB o más en fp16; en 8 bits podría caber en 12 GB, aunque no hay pesos cuantizados publicados.
- Opciones de despliegue: no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama; al ser un VLA, el despliegue típico sería vía LeRobot o PyTorch directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rc-vla-pi05 (este) | 4,14B | no disponible | gemma | Hugging Face, 27 descargas |
| lerobot/pi05_base | no disponible en la información | no disponible | Apache-2.0 (según model card) | Hugging Face |
| google/paligemma-3b-pt-224 | ~3B | no disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe dataset, hiperparámetros ni evaluación; difícil de validar.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, no a una licencia permisiva; conviene revisar `GEMMA-TERMS.md` antes de producción.
- Riesgo de alucinación y acciones erróneas: como VLA, puede generar secuencias de acción no válidas o inseguras en entornos reales; requiere supervisión y límites de seguridad.
- Sesgos: no documentados; al ser un ajuste fino con datos desconocidos, pueden persistir sesgos del modelo base y del dataset de ajuste.
- Idiomas: no se especifican; se desconoce si las instrucciones en castellano funcionan correctamente.
- Contexto: no disponible; no se puede planificar con ventanas largas.
- Tracción baja: 27 descargas y 0 likes sugieren poca validación por la comunidad.
- Sin garantías de soporte: el autor no ofrece documentación adicional ni issues resueltos.

## Enlaces

- Hugging Face: https://huggingface.co/Nagi-ovo/rc-vla-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Tokenizer/backbone: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Physical Intelligence (pi0.5): https://www.physicalintelligence.company/
