# ImAXISOG/iris-qwen-3.5-2b-gguf

## Resumen

Iris Qwen 3.5 2B (GGUF) es un modelo de lenguaje especializado en corrección gramatical y reescritura de tono, desarrollado por ImAXISOG como parte de la aplicación Iris, una herramienta de escritura que funciona en local. Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B de Alibaba, con 1.942.653.248 parámetros totales, distribuido en formato GGUF y licencia Apache 2.0. Su propósito es doble y deliberadamente acotado: la función "Fix" corrige ortografía, gramática, mayúsculas y puntuación sin alterar el registro del usuario, mientras que la función "Tones" reescribe un mensaje en tono profesional, amable, más corto, más claro o divertido.

El modelo está pensado para equipos con recursos limitados: la variante Q4_K_S ocupa 1,21 GB en disco y un conjunto de trabajo de aproximadamente 1,53-1,58 GB en Windows 11, lo que lo sitúa como la opción por defecto de Iris en PCs con 8 GB o más de RAM y en Macs de 8 GB. Lee inglés, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés.

Su relevancia actual radica en que demuestra que un modelo de 2B ajustado con LoRA y cuantizado con una matriz de importancia calibrada puede igualar a alternativas más grandes en tareas de escritura acotadas, con una huella de memoria tres veces menor que la de Gemma 4 E2B y una velocidad 1,4 veces superior en Windows 11. Es, por tanto, un caso práctico de destilación de capacidades específicas para despliegue en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B), ajuste fino con LoRA |
| Parámetros totales | 1.942.653.248 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q6_K con imatrix de 600 bloques; Q4_K_S (v0.8.0, 1,21 GB); Q4_K_S legacy v0.7.0 (1,25 GB); MLX 4-bit (1,08 GB) |
| Idiomas soportados | Entrada: inglés, hindi (devanagari), hinglish; salida: solo inglés |
| Licencia | Apache 2.0 (versión modificada de Qwen 3.5 2B) |
| Formato de pesos | GGUF (llama.cpp); MLX 4-bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2.000 millones de parámetros, y se ajusta mediante LoRA para dos tareas concretas: corrección de borradores (Fix) y reescritura de tono (Tones). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que se entrenó con datos equilibrados de Fix en modo solo-edición y de tono, y que incorpora una innovación denominada "Hybrid Edit-only Fix" con la etiqueta `✓` más `§k`: los borradores limpios devuelven un único token `✓`, lo que acelera entre 4,0 y 4,7 veces el procesamiento de borradores largos sin errores en CPU x86 con AVX2.

La cuantización emplea una imatrix calibrada específicamente para Iris con 600 bloques y la opción `--no-mtp`, lo que permite reducir el tamaño a 1,21 GB en Q4_K_S manteniendo la calidad de las tareas objetivo. No se menciona en la información disponible el uso de RLHF o DPO, ni detalles sobre la composición lingüística del corpus de entrenamiento más allá de la cobertura de inglés, hindi y hinglish.

## Capacidades

- Corrección gramatical y ortográfica (Fix): corrige ortografía, gramática, mayúsculas y puntuación sin modificar el vocabulario, las abreviaturas, el argot ni el registro casual del usuario.
- Detección de borradores limpios: devuelve el token `✓` cuando no hay errores, con aceleración de 4,0-4,7 veces en borradores largos.
- Reescritura de tono: genera versiones Professional, Friendly, Shorter, Clearer y Funny conservando todos los puntos, quién hace qué y las preguntas como preguntas.
- Multilingüe de entrada: comprende inglés, hindi en devanagari y hinglish, aunque siempre responde en inglés.
- Ejecución en dispositivo: diseñado para llama.cpp y MLX, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` en Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de correos en entornos corporativos: el modelo recibe un borrador y devuelve la versión corregida sin alterar el tono del remitente, lo que encaja en clientes de correo que necesitan una pasada rápida de gramática antes del envío.
- Reescritura de mensajes de soporte al cliente: la función Professional convierte respuestas internas o coloquiales en comunicaciones formales manteniendo cada punto y cada pregunta, útil en mesas de ayuda con agentes que escriben rápido.
- Adaptación de mensajes para mensajería instantánea: la función Shorter reduce la longitud de textos largos para Slack, Teams o WhatsApp, con un 62 % de respuestas consideradas enviables en la prueba ciega del autor.
- Localización de contenido hinglish a inglés: permite a equipos que trabajan en hindi romanizado producir versiones en inglés para documentación o comunicación externa, aunque con una tasa de aceptación más baja (49 % en Fix y 16 % en tonos).
- Asistente de escritura integrado en aplicaciones de escritorio: al ocupar 1,21 GB en disco y 1,53-1,58 GB de memoria en Windows 11, puede embeberse en suites ofimáticas o editores para PCs de 8 GB sin depender de la nube.
- Procesamiento por lotes de borradores en CI/CD de documentación: la detección de borradores limpios con el token `✓` permite filtrar rápidamente textos ya correctos y procesar solo los que necesitan cambios, reduciendo el coste computacional.
- Aplicaciones móviles o de borde con MLX: la variante MLX 4-bit de 1,08 GB y 1,4 GB de pico permite ejecutar la corrección en Macs de 8 GB y en entornos Apple Silicon con memoria unificada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (prueba ciega Iris, no verificados de forma independiente):

| Tarea | Conjunto de prueba | Métrica | Valor |
|---|---|---|---|
| English Fix | 50 borradores | accepted (%) | 74 |
| Professional and Friendly | 100 respuestas | would send (%) | 75 |
| Shorter and Clearer | 100 respuestas | would send (%) | 62 |
| Funny | 50 respuestas | would send (%) | 26 |
| Hindi and Hinglish, Fix (into English) | 82 borradores | accepted (%) | 49 |
| Hindi and Hinglish, tones (into English) | 120 respuestas | would send (%) | 16 |

En la comparación directa citada en la model card, Fast (Qwen 3.5 2B) empató con Gemma 4 E2B en 250 ítems de Fix y tono en inglés (174/250 cada uno), superó a Gemma 4 E2B en Shorter + Clearer (+5 puntos) y resultó 1,4 veces más rápido en Windows 11 con la mitad de huella en disco.

## Requisitos de hardware

- VRAM/RAM estimada: 1,53-1,58 GB de conjunto de trabajo en Windows 11 con Q4_K_S (1,21 GB de descarga); 1,4 GB de pico en MLX 4-bit (1,08 GB de descarga).
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está orientado a CPU (x86 con AVX2) y a Apple Silicon mediante MLX.
- GPU de consumo: cabe en PCs con 4-8 GB de RAM; en el segmento de 4 GB se recomienda la variante Tiny (Qwen 3.5 0.8B) con 0,79-0,85 GB de conjunto de trabajo.
- Opciones de despliegue: llama.cpp (formato GGUF), MLX para Mac, y compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la model card indica una aceleración de 4,0-4,7 veces en borradores limpios largos sobre CPU x86 AVX2 y una velocidad 1,4 veces superior a Gemma 4 E2B en Windows 11.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Huella |
|---|---|---|---|---|---|
| Iris Qwen 3.5 2B (GGUF) | 1,94 B | No disponible | Fix y tono en inglés/hindi/hinglish | Apache 2.0 | 1,21 GB disco; 1,53-1,58 GB RAM |
| Iris Gemma 4 E2B (GGUF) | No disponible | No disponible | Fix y tono, versión anterior | No disponible | 2,8-3,8 GB |
| Iris Gemma 4 E4B (GGUF) | No disponible | No disponible | Fix y tono, máxima calidad | No disponible | 4,58 GB descarga; ~5,5 GB en memoria |
| Iris Qwen 3.5 0.8B (GGUF) | No disponible | No disponible | Fix y tono, versión Tiny | No disponible | 471 MB descarga; 0,79-0,85 GB RAM |

## Limitaciones y advertencias

- El modelo solo responde en inglés, aunque acepte entradas en hindi y hinglish; no genera salida en otros idiomas.
- El rendimiento en hindi y hinglish es notablemente inferior al inglés: 49 % de aceptación en Fix y 16 % en tonos, frente al 74 % y 75 % en inglés.
- La función Funny obtiene solo un 26 % de respuestas consideradas enviables, por lo que no es fiable para producción sin revisión humana.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; la model card los marca explícitamente como no verificados.
- Riesgo de alucinación y de introducir cambios no solicitados en la función Fix, especialmente en textos con argot o formatos atípicos, aunque el entrenamiento busca preservar el registro original.
- La licencia Apache 2.0 se aplica a una versión modificada de Qwen 3.5 2B; conviene revisar los términos del modelo base para uso comercial.
- No se documentan sesgos específicos ni evaluación de robustez frente a contenido sensible.
- El contexto máximo no está especificado, lo que limita la planificación de cargas con documentos largos.
- El modelo no soporta tool calling ni razonamiento multi-paso, por lo que no debe emplearse en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Variante Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Variante Gemma 4 E2B: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Variante Gemma 4 E4B: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Colección de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
