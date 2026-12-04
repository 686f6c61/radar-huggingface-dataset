# bartowski/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B es un modelo de lenguaje y visión (vision-language) desarrollado por Microsoft, afinado a partir de Qwen3.5-4B, especializado en operar teléfonos Android. A partir de capturas de pantalla, el modelo genera un razonamiento y emite una única acción estructurada (tap, type, scroll o navigate) orientada a completar la tarea del usuario. Está pensado para investigación y automatización de agentes de interfaz gráfica en dispositivos Android.

La versión aquí descrita es la cuantización GGUF publicada por bartowski, que facilita su ejecución en llama.cpp y entornos de inferencia local. El modelo base es multimodal (texto e imagen) y requiere un fichero mmproj para procesar imágenes. Cuenta con aproximadamente 4.205 millones de parámetros según los pesos en safetensors, aunque la model card del autor cita 5B para el checkpoint de origen.

Su relevancia radica en la combinación de tamaño reducido (apto para hardware de consumo), licencia MIT y enfoque específico en control de dispositivos móviles mediante visión, lo que lo convierte en una pieza útil para prototipos de agentes computer-use sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (fine-tune de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (safetensors); la model card cita 5B para el checkpoint de origen |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S, IQ4_XS, IQ3_M (imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero mmproj para visión); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal construido sobre Qwen3.5-4B, adaptado mediante fine-tuning para la tarea de agente de interfaz gráfica. Recibe texto e imágenes (capturas de pantalla) y produce un bloque de razonamiento seguido de una acción estructurada. La model card indica que usa un formato de prompt tipo chat con etiquetas think para el razonamiento previo a la acción, y que no emplea decodificación especulativa.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las cuantizaciones publicadas por bartowski emplean imatrix y fueron generadas con llama.cpp release b12969, lo que preserva mejor la calidad en los pesos sensibles a baja precisión.

## Capacidades

- Generación de razonamiento textual previo a la acción (etiquetas think).
- Comprensión de capturas de pantalla (visión) mediante fichero mmproj.
- Emisión de acciones estructuradas de GUI: tap, type, scroll y navigate.
- Soporte de tool calling / function calling con formato XML específico.
- Operación como agente de un solo paso por turno, orientado a tareas de automatización en Android.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de audio ni de visión general más allá de capturas de pantalla.

## Casos de uso

- Automatización de pruebas en Android: el modelo puede leer capturas de pantalla de una app y emitir la siguiente acción (tap, scroll, type) para recorrer flujos de UI en pipelines de QA.
- Agentes de accesibilidad: interpretar la pantalla y sugerir o ejecutar acciones para usuarios con dificultades motoras, aprovechando su salida estructurada y su tamaño reducido para ejecución local.
- Prototipos de asistentes computer-use: integrar el modelo en un bucle de agente que observe la pantalla y actúe, con la ventaja de correr en hardware de consumo gracias a las cuantizaciones Q4.
- Investigación en agentes GUI: servir como baseline reproducible con licencia MIT para experimentos de razonamiento y acción sobre interfaces móviles.
- RPA móvil ligera: sustituir scripts frágiles basados en coordenadas por un agente que interpreta la pantalla y decide la acción, desplegable en un servidor modesto con llama.cpp.
- Automatización de tareas repetitivas en dispositivos: rellenar formularios, navegar menús o desplazarse por listas emitiendo acciones type, scroll y navigate de forma secuencial.
- Evaluación de modelos vision-language en entornos con recursos limitados: al disponer de versiones desde IQ3_M (~2,27 GB), permite comparar calidad frente a tamaño en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2,3 GB (IQ3_M) hasta ~8,4 GB (bf16); la opción recomendada Q4_K_M ocupa 2,74 GB.
- GPU recomendadas: RTX 3060/4060 o superiores para cuantizaciones Q4-Q5; RTX 4090, A100 o H100 para bf16 y Q8_0 con margen.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4-8 GB de VRAM según la cuantización elegida.
- Opciones de despliegue: llama.cpp (release b12969 o posterior), Ollama y otros runners compatibles con GGUF; requiere fichero mmproj para el procesamiento de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sico-GUI-4B (esta ficha) | ~4,2B | no disponible | MIT | GGUF, safetensors | Especializado en GUI Android, multimodal |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | safetensors | Modelo generalista del que deriva |
| Alternativas GUI-agent de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en control de GUI Android; su rendimiento en tareas generales de texto o visión fuera de ese dominio no está documentado.
- Idioma limitado al inglés según los metadatos; el soporte de otros idiomas no está garantizado.
- Riesgo de alucinación en la interpretación de pantallas y en la elección de acciones; requiere validación en producción.
- Emite una sola acción por turno, lo que implica bucles de agente con múltiples llamadas y posible acumulación de errores.
- No se documentan sesgos específicos, pero al derivar de un modelo generalista puede heredar sesgos de su entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-4B.
- La ejecución multimodal exige el fichero mmproj; sin él, el modelo no procesa imágenes.
- La diferencia entre los parámetros reportados (4,2B en safetensors frente a 5B en la model card) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
