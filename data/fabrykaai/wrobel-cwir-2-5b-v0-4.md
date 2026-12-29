# FabrykaAI/Wrobel-Cwir-2.5B-v0.4

## Resumen

Wrobel-Cwir-2.5B-v0.4 es un checkpoint experimental de un modelo de lenguaje de 2.458.992.896 parámetros (2,46B), desarrollado por FabrykaAI y SlayerLab (Arkadiusz Słota), especializado en actuar como agente autónomo de ingeniería de software dentro de entornos con tool calling. Deriva de LiquidAI/LFM3-1.7B-Base mediante una cadena de ajustes que incluye expansión de profundidad (de 24 a 36 capas), preentrenamiento continuo con 50,08M de tokens y SFT multi-turno. Su idioma principal es el polaco, con soporte de inglés.

El modelo emplea la arquitectura híbrida Lfm3ForCausalLM: 36 capas que combinan convolución de corto alcance con gate (ShortConv) y atención con consultas agrupadas (GQA), con tamaño oculto de 2048 y embeddings de entrada/salida atados. La ventana de contexto máxima de entrenamiento es de 32.768 tokens. Está pensado para ejecutarse dentro de harnesses tipo agent, específicamente Oh-My-Pi (OMP) o entornos compatibles con la API de tool calling de OpenAI.

Es relevante porque el autor lo publica como checkpoint no superado, incluyendo resultados negativos: alcanzó 3/10 tareas superadas con 2 bucles en un loop real de OMP, por debajo de su umbral interno de 7/10. Se ofrece una mejora medible offline respecto a v0.3 (OMP-VAL +0,116; pass@8 en código de 0,10 a 0,35), pero sin ganancia equivalente en tareas reales. No está destinado a producción y la licencia LFM Open License v1.0 impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (híbrida ShortConv + GQA, 36 capas, hidden size 2048, embeddings atados) |
| Parametros totales | 2.458.992.896 (2,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (máximo de entrenamiento; secuencias más largas filtradas, no truncadas) |
| Tipos de cuantizacion | Pesos bf16 en el repo; GGUF disponible en SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es una expansión en profundidad de SlayerLab/Wrobel-Cwir-1.7B-v0.2, que a su vez desciende de LiquidAI/LFM3-1.7B-Base. Se duplicaron 12 capas interiores (disposición de bloques A:0-17,A:6-23) con inicialización de identidad que preserva la función, hasta alcanzar 36 capas. Tras la expansión se aplicó preentrenamiento continuo con 50,08M tokens empaquetados y un SFT v0.3, dando lugar a SlayerLab/Wrobel-Cwir-2.5B-v0.3. La versión v0.4 solo cambia la etapa de SFT.

El SFT v0.4 es un ajuste completo de todos los parámetros en bf16, con tasa de aprendizaje máxima 2e-5, decaimiento coseno, warmup 0,10, acumulación de gradiente 16 (micro-lote 1), 34 pasos de optimización (2 épocas × 17 pasos), secuencia máxima de 32.768, gradient checkpointing, pérdida de entropía cruzada solo en turnos del asistente y semilla 20261223, sobre 1× NVIDIA H200 por modelo. El dataset congelado consta de 262 conversaciones de entrenamiento y 9 de validación; todas las respuestas del asistente fueron generadas por el modelo profesor de pesos abiertos meta-models/Muse-Glimmer-30B@1b461a26 (Apache-2.0 con su política de uso), sin salidas de modelos cerrados. Las familias de tareas incluyen edición de código en OMP (54 filas), razonamiento general (50), delegación a subagentes (29), preguntas aclaratorias (28), chat en polaco (21), búsqueda web (19), corrección de juegos HTML (15), lectura de instrucciones skill:// (15), identidad del modelo (23) y conversión de chat a tarea (2). La plantilla de chat es dual-think (chat_template.jinja, SHA256 af6f35bc…), usada con enable_thinking=False. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con plantilla dual-think (etiquetas think) desactivada en los datos de entrenamiento.
- Edición de código dentro de loops de agente (herramientas read, edit, test), orientada a OMP.
- Tool calling y function calling en entornos compatibles con la API de OpenAI.
- Delegación de trabajo a subagentes y cierre de los mismos.
- Formulación de preguntas aclaratorias en lugar de responder a ciegas.
- Búsqueda web como herramienta.
- Lectura de instrucciones de tipo skill:// y corrección de juegos HTML.
- Conversión de conversación a tarea estructurada.
- Razonamiento matemático y de sentido común sobre conjuntos tipo gsm8k y ARC, e instrucciones al estilo IFEval.
- Identidad de modelo configurada como "Fabryka AI - Slayer Lab", incluso sin system prompt.
- Multilingüe limitado a polaco e inglés.

## Casos de uso

- Aguente de edición de código local en OMP: el modelo está entrenado específicamente para el bucle read/edit/test de Oh-My-Pi; puede integrarse en un flujo de desarrollo sobre repositorios pequeño y autónomo, aunque su tasa de éxito medida (3/10) aconseja supervisión humana.
- Asistente de preguntas aclaratorias en flujos de especificación: las 28 filas de ask_design lo preparan para pedir aclaraciones en lugar de asumir requisitos, útil en toma de requisitos conversacional.
- Orquestación con subagentes: soporta delegación y cierre de subagentes, por lo que encaja en runtimes con jerarquía de agentes donde conviene repartir tareas.
- Búsqueda web asistida dentro de un harness: puede invocar la herramienta de búsqueda y sintetizar resultados en polaco o inglés, adecuado para tareas de consulta documental.
- Chat en polaco para usuarios locales: con 21 filas dedicadas de chat_pl, puede ofrecer conversación básica en polaco sin salir de un entorno local con pesos abiertos.
- Reparación de juegos HTML en iteraciones cortas: las 15 filas de html_game_fix lo orientan a corregir errores en juegos web con ciclos de edición y prueba.
- Generación de código con tool calling en pipelines internos: con pass@8 de 0,35 en tareas de código, puede usarse como generador de candidatos que una etapa de verificación hitl filtra.
- Evaluación e investigación de expansión de profundidad: con línea base común y resultados publicados, sirve como objeto de estudio de depth up-scaling y SFT agéntico.

## Benchmarks y rendimiento

| Metrica | Wrobel-Cwir-2.5B-v0.4 | Referencia indicada |
|---|---|---|
| OMP-VAL (vs v0.3) | +0,116 (intervalo excluye cero) | no disponible |
| pass@8 tareas de codigo | 0,35 (desde 0,10 en v0.3) | no disponible |
| Sesiones OMP reales completadas | 8/10 | LFM3-1.7B-Instruct: 9/10 tareas superadas |
| Tareas superadas en OMP real | 3/10 | LFM3-1.7B-Instruct: 9/10 |
| Bucles en OMP real | 2 | no disponible |
| MMLU / HumanEval / GSM8K | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. El propio autor señala que v0.4 no alcanzó el umbral interno de 7/10 tareas con cero bucles y que LFM3-1.7B-Instruct de LiquidAI es mejor en uso real de OMP.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2× parámetros en bytes, unos 4,9 GB de pesos más estado de inferencia (KV cache y activaciones); con contexto de 32.768 el consumo real será sensiblemente mayor.
- En cuantización de 8 bits: en torno a 2,5 GB de pesos; en 4 bits, en torno a 1,3–1,5 GB, más overhead. Valores dependen del tipo GGUF, no detallado en la información.
- Cabe en GPU de consumo: sí, en tarjetas con ≥ 8 GB en bf16 para contextos moderados, y en tarjetas de 6–8 GB usando GGUF de 4–8 bits.
- GPU recomendadas: NVIDIA H200 para entrenamiento (usada por el autor, 1 GPU por modelo); para inferencia adecuadas A100, H100, L40S; en consumo, RTX 4090, RTX 3090 y series 4080/4070 con cuantización.
- Opciones de despliegue: transformers con custom_code, llama.cpp/Ollama vía GGUF publicado en SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF, y endpoints compatibles con OpenAI para tool calling; no se garantiza compatibilidad de vLLM ni TGI sin probarla.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en OMP | Licencia | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.4 | 2,46B | 32.768 | 3/10, 2 bucles | LFM Open License v1.0 | WIP, no apto para producción |
| Wrobel-Cwir-1.7B-v0.4 | 1,7B (24 capas) | no disponible | no disponible | LFM Open License v1.0 | Hermano con la misma receta |
| Wrobel-Cwir-2.5B-v0.3 | 2,46B | 32.768 | inferior a v0.4 | LFM Open License v1.0 | Base de la v0.4 |
| LFM3-1.7B-Instruct (LiquidAI) | 1,7B | no disponible | 9/10 tareas | no disponible | Proveedor; claramente superior en OMP real |

## Limitaciones y advertencias

- Checkpoint experimental (wip): el autor indica explícitamente que no superó el umbral interno (7/10 tareas, 0 bucles) y obtuvo 3/10 con 2 bucles; no debe usarse en producción.
- Riesgo de bucles en ejecución agéntica real: se observaron 2 bucles en 10 sesiones reales de OMP.
- Mejora offline (OMP-VAL +0,116, pass@8 0,10→0,35) no se traslada a ganancia en tareas reales; conviene validar en el harness destino antes de confiar.
- Datos de entrenamiento pequeños (262+9 conversaciones) y generados por un modelo profesor; posible sesgo de estilo y cobertura limitada a las familias de tareas listadas.
- Capacidades multilingües limitadas a polaco e inglés; rendimiento en español no demostrado.
- Riesgo de alucinación en búsqueda web y edición de código; se recomienda verificación externa (tests, revisión humana).
- Licencia LFM Open License v1.0 (license: other): revisar términos antes de uso comercial; no es Apache-2.0 ni MIT.
- Requiere custom_code en transformers y plantilla de chat dual-think; versiones de la librería y del tokenizador deben coincidir.
- Secuencias superiores a 32.768 se filtran en entrenamiento; no hay garantía de calidad más allá de esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.4
- Modelo base v0.3: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Pesos GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF
- Hermano 1.7B v0.4: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Modelo origen LFM3-1.7B-Base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Predecesor Wrobel-1.7B-Preview: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Conversión intermedia 1.7B v0.2: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
