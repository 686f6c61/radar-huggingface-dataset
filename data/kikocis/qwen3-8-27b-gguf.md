# KikoCis/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una colección de cuantizaciones en formato GGUF del modelo denso Qwen3.8-27B, publicado por el usuario KikoCis bajo licencia Apache 2.0. El repositorio no aporta pesos originales ni un modelo nuevo, sino una selección de seis niveles de cuantización (desde Q4_K_M hasta IQ1_M-compact) acompañada de una evaluación empírica del punto en el que la cuantización degrada la capacidad agéntica del modelo, es decir, su habilidad para emitir llamadas a herramientas correctas en tareas de múltiples pasos.

La relevancia del repositorio reside en su enfoque metodológico: mide cada nivel de cuantización con un benchmark objetivo de 40 tareas de uso de herramientas, verificado ejecutando el artefacto producido y sin juez LLM, y documenta explícitamente la varianza entre ejecuciones. Concluye que el umbral de rotura se sitúa entre 2,66 y 2,23 bits por peso, y que IQ2_M (2,93 bpw, 10,00 GB) mantiene un rendimiento del 98,8 % con un 28 % menos de tamaño que la build de 3,40 bpw.

El modelo base emplea una arquitectura híbrida con 65 bloques, de los cuales 48 son SSM o atención lineal, 16 son atención completa (uno de cada cuatro) y 1 es una cabeza MTP. Esta proporción reduce el coste de la caché KV a 64 KB por token, frente a los aproximadamente 256 KB/token de un modelo denso equivalente con atención completa en todos los bloques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 bloques SSM/atención lineal, 16 de atención completa, 1 cabeza MTP (65 bloques en total) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens declarados de forma nativa (no verificados con needle-in-a-haystack) |
| Tipos de cuantizacion | Q4_K_M (16,81 GB), IQ4_XS (15,31 GB), Q3_K_M (13,50 GB, 3,40 bpw), IQ2_M (10,00 GB, 2,93 bpw), IQ2_XS (9,09 GB, 2,66 bpw), IQ1_M-compact (6,46 GB, 1,94 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 149,8 GB |
| Descargas | 6.667 |
| Creado / actualizado | 2026-08-17 / 2026-11-27 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer híbrido que combina capas de espacio de estados (SSM) o atención lineal con capas de atención completa intercaladas cada cuatro bloques. De los 65 bloques, 48 son SSM/lineales, 16 son de atención completa y 1 corresponde a una cabeza de predicción multi-token (MTP). Solo las 16 capas de atención completa mantienen una caché KV que crece con la longitud de secuencia: 16 capas × 4 cabezas KV × (256 + 256) × 2 bytes = 64 KB por token. Un modelo denso con atención completa en los 65 bloques pagaría aproximadamente 256 KB/token, cuatro veces más.

El repositorio de KikoCis no documenta los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esa información no está disponible en la información proporcionada. La contribución técnica del repositorio es la cuantización y su evaluación: los archivos se generaron con el formato GGUF y se midieron a través de Ollama con el perfil de muestreo declarado en los metadatos del modelo (temperatura 1, top_p 0,95, top_k 20). El autor advierte que cada cifra está ligada a un backend concreto: la misma build IQ1_M-compact medida con llama-server obtiene 19/40 (47,5 %) frente a los 30,6 % obtenidos con Ollama.

## Capacidades

- Generación de texto conversacional y continuaciones de prompt en formato GGUF.
- Uso de herramientas (tool calling / function calling) en tareas agénticas de múltiples pasos, con rendimiento dependiente del nivel de cuantización.
- Razonamiento multi-paso y ejecución de bucles de agente, siempre que se utilicen cuantizaciones de 2,93 bpw o superiores.
- Capacidad multimodal heredada del modelo base, no operativa en este repositorio al no incluir archivo `mmproj`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el pipeline de text-generation.
- Idiomas soportados no documentados en la información disponible.

## Casos de uso

- Agentes autónomos con uso de herramientas en producción: la build IQ2_M (2,93 bpw, 10,00 GB) alcanza 79/80 tareas agénticas y permite desplegar un modelo de 27B en hardware con 12-16 GB de VRAM, manteniendo la emisión fiable de llamadas a herramientas.
- Automatización de tareas de ingeniería en local: con Q3_K_M (3,40 bpw, 13,50 GB) se obtiene un 100 % en el benchmark agéntico, adecuado para pipelines que requieren ejecutar código generado y verificar el artefacto resultante.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens y el bajo coste de caché KV (64 KB/token) permiten mantener conversaciones o análisis sobre contextos extensos con un consumo de memoria contenido, aunque el prefill sea lento en llama.cpp.
- Despliegue en navegador sin instalación: la build IQ1_M-compact (6,46 GB) se carga en WebGPU mediante Elffuss Engine a través de peticiones por rangos sobre HTTP, útil para demostraciones de texto donde no se requiere uso de herramientas.
- Evaluación de umbrales de cuantización: el repositorio sirve como referencia metodológica para equipos que necesitan decidir hasta qué nivel comprimir un modelo antes de que deje de invocar herramientas correctamente.
- Asistente conversacional de bajo coste: las builds de 1 bit permiten generar texto fluido en hardware muy limitado, siempre que no se dependa de tool calling.
- Prototipado de agentes en estaciones de trabajo con una sola GPU consumer: IQ2_XS (9,09 GB) ofrece un 90 % en tareas agénticas, suficiente para entornos de desarrollo donde se tolera cierta pérdida de fiabilidad.

## Benchmarks y rendimiento

| Bits/peso | Archivo | Tareas agénticas | Veredicto |
|---|---|---|---|
| 3,40 | Q3_K_M | 40/40 — 100 % | Funciona |
| 2,93 | IQ2_M | 79/80 — 98,8 % | Mejor relación calidad/tamaño |
| 2,66 | IQ2_XS | 72/80 — 90,0 % | Peor de forma medible, apenas ahorra espacio |
| 2,23 | IQ1_M (uniforme) | 60/160 — 37,5 % | Roto para agentes |
| 1,94 | IQ1_M-compact | 49/160 — 30,6 % | Roto para agentes |

Notas metodológicas publicadas por el autor: una misma build reejecutada cuatro veces sobre las mismas 40 tareas arroja 17, 12, 16 y 15 aciertos, una dispersión de cinco tareas superior a la mayoría de diferencias entre builds. La build de 3,40 bpw discrepa del original BF16 en el argmax del siguiente token en el 9,5 % de las posiciones y aun así obtiene 40/40, lo que indica que la fidelidad (perplejidad, divergencia KL) no predice la capacidad. En la comparación pareada IQ2_M frente a IQ2_XS, la primera gana en 6 tareas y no pierde en ninguna (p = 0,031). Para IQ1_M-compact no se detectan diferencias estadísticamente significativas frente a la referencia comunitaria (p = 0,473) ni frente a la build de 1 bit más grande (p = 0,424), aunque queda última en las tres estimaciones centrales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB para IQ2_M, 9 GB para IQ2_XS, 13,5 GB para Q3_K_M, 15,3 GB para IQ4_XS y 16,8 GB para Q4_K_M, sin contar la caché KV adicional.
- Caché KV: 64 KB por token gracias a las 16 capas de atención completa; 32.768 tokens de contexto suponen unos 2 GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las builds de 3-4 bits con contexto amplio; RTX 4080, 4070 Ti Super o GPUs de 12-16 GB para IQ2_M e IQ2_XS; A100 o H100 para despliegues con contexto máximo y concurrencia.
- Cabe en GPU consumer: sí, todas las builds caben en GPUs de 12 GB o más; IQ1_M-compact (6,46 GB) cabe incluso en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (backend usado en las mediciones), y Elffuss Engine para ejecución en navegador vía WebGPU. El autor señala que el flag `-no-cnv` es importante en llama-cli.
- Latencia y throughput: no se publican cifras de tokens por segundo. El autor advierte que el prefill es lento en llama.cpp debido a la arquitectura híbrida, y que en bucles agénticos multi-turno, donde la conversación se reprocesa en cada turno, el modelo emplea mucho más tiempo en prefill que un modelo denso del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-GGUF (este repo) | 26,9 B densos | 262.144 | GGUF, Apache 2.0 | Evaluación agéntica por nivel de cuantización; sin `mmproj` |
| Qwen/Qwen3.8-27B (base) | 26,9 B densos | 262.144 | Safetensors, Apache 2.0 | Pesos originales en BF16; multimodal completo |
| Qwen3.6-27B-GGUF (KikoCis) | 27 B (aproximado) | No disponible | GGUF, licencia no especificada en la información | Release con tabla de fidelidad medida por nivel frente a BF16 |
| Otras builds GGUF de Qwen3.8-27B | 26,9 B densos | 262.144 | GGUF | Incluyen `mmproj` para visión; sin benchmark agéntico publicado en la información disponible |

## Limitaciones y advertencias

- La ventana de 262.144 tokens es la declarada por el modelo, no verificada: el autor no completó ninguna prueba de needle-in-a-haystack.
- El repositorio es solo texto: no incluye archivo `mmproj`, por lo que las entradas de visión del modelo base no funcionan.
- Las builds de 1 bit (IQ1_M uniforme e IQ1_M-compact) están rotas para uso agéntico: el fallo dominante no es una respuesta incorrecta, sino la ausencia total de llamada a herramienta.
- Los resultados están ligados al backend: la misma build medida con Ollama y con llama-server difiere en siete tareas, fuera de la banda de ruido de cinco tareas.
- Una sola ejecución no es fiable: la dispersión entre repeticiones de la misma build alcanza cinco tareas sobre 40.
- La fidelidad frente al BF16 (perplejidad, divergencia KL) no predice la capacidad agéntica; no debe usarse como sustituto de una evaluación de tareas.
- El prefill es lento en llama.cpp por la arquitectura híbrida, lo que penaliza los bucles agénticos multi-turno.
- El autor no documenta sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas; se aplican los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantía alguna.
- El repositorio tiene 6.667 descargas y 1 like, con un tamaño de 149,8 GB; conviene descargar solo el archivo GGUF necesario en lugar del repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KikoCis/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de contexto del autor: https://huggingface.co/KikoCis/Qwen3.8-27B-GGUF/blob/main/CONTEXT.md
- Release con fidelidad medida por nivel: https://huggingface.co/KikoCis/Qwen3.6-27B-GGUF
- Elffuss Engine (Apache 2.0): https://github.com/KikoCis/elffuss-engine
- Demo en navegador Elffuss Claw: https://claw.elffuss.com
