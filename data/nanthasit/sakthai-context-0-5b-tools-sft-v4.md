# Nanthasit/sakthai-context-0.5b-tools-sft-v4

## Resumen

SakThai Context 0.5B Tools SFT v4 es un adaptador LoRA (rsLoRA, r=16) entrenado mediante SFT con TRL sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Lo desarrolla el usuario Nanthasit dentro de la familia SakThai, orientada al soporte de tool calling y function calling en tailandés e inglés para agentes ligeros. El adaptador ocupa 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

El objetivo es especializar un modelo de 0,5B parámetros en la selección y generación de llamadas a herramientas y argumentos en formato ChatML, manteniendo un despliegue viable en hardware de borde. La model card lo marca explícitamente como obsoleto y lo considera superado por versiones posteriores del mismo autor (v8 como adaptador aceptado y v8.1 merged en 3B).

Es relevante como referencia de un caso real de ajuste fino parámetricamente eficiente con rsLoRA sobre datos propios (sakthai-combined-v13), pero su estado deprecado y la ambigüedad documentada entre dos ejecuciones de entrenamiento y sus métricas recomiendan no desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), adaptador LoRA rsLoRA (r=16, alpha=32, dropout=0,05) sobre todas las proyecciones de atención y MLP |
| Parametros totales | 0,5B en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16; no se documentan cuantizaciones GGUF para el adaptador) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT; librería peft) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-combined-v13 |
| Tamaño del repositorio | 0,1 GB |
| Estado | Deprecado / superado |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA con rsLoRA (r=16, lora_alpha=32, lora_dropout=0,05) aplicado sobre todas las proyecciones de atención y de la MLP de Qwen2.5-0.5B-Instruct. El ajuste se realizó con SFT de TRL usando `completion_only_loss=True`, lo que enmascara los tokens del prompt y calcula la pérdida solo sobre las completions, durante 2 épocas. El formateo de chat sigue la paridad ChatML canónica de `sakthai_render.py`.

La model card advierte que la tarjeta mezcla dos entrenamientos distintos de "v4": uno con sakthai-combined-v13 (93,6% de selección y 45,7% estricto en sakthai-bench-v2) y otro con sakthai-cycle-suite-v1 v1.1.0 (83,2% / 29,3%). Los ficheros publicados no permiten determinar de qué ejecución provienen los pesos, por lo que el autor pide no fiarse de ninguna de las dos puntuaciones. Existe un checkpoint fusionado en bfloat16, sakthai-context-0.5b-merged-v4.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos.
- Llamadas en paralelo (múltiples herramientas en una misma turno), evaluadas en la categoría Parallel del benchmark.
- Manejo de preguntas irrelevantes sin invocar herramientas (categoría Irrel del benchmark, 100% en No Tools).
- Integración de agentes de un solo turno con formato ChatML.
- Razonamiento y matemáticas avanzadas: no documentadas para este adaptador.
- Visión, audio y modo "thinking": no disponibles.

## Casos de uso

- Asistente de atención al cliente en tailandés con acceso a herramientas (consulta de pedidos, estado de envíos): un modelo de 0,5B permite ejecutar el enrutamiento de llamadas en CPU o GPU de gama baja con latencia muy reducida.
- Agente de borde en dispositivos móviles o embebidos: el adaptador pesa 0,1 GB y el base 0,5B, lo que permite incluirlo en aplicaciones locales sin depender de la nube.
- Automatización de flujos con varias APIs en una sola respuesta: la categoría Parallel del benchmark (92,7% de selección / 61,3% de argumentos en la versión merged-v4) valida la generación de llamadas en paralelo.
- Filtrado de intenciones antes de invocar herramientas: la mayoría de los despliegues necesitan decidir cuándo no llamar a ninguna herramienta; el modelo obtiene 100% en No Tools del benchmark.
- Prototipado de pipelines de agentes en entornos con presupuesto limitado: permite validar el formato de llamadas y el prompt antes de migrar a la versión 3B (86,5% BFCL v3 AST) del mismo autor.
- Investigación sobre SFT con LoRA/rsLoRA en idiomas de bajos recursos (tailandés): el autor publica scripts, datasets y una leaderboard comparativa que sirven de referencia metodológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales de BFCL v3 para este modelo. La model card incluye resultados de sakthai-bench-v2 (multiset-selection-v2, 500 filas) para el checkpoint merged-v4, pero con la advertencia de la ambigüedad de ejecución:

| Modelo | Overall Sel | Overall Strict / Args | Simple (Sel / Args) | Parallel (Sel / Args) | Irrel (Tools / No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| sakthai-context-0.5b-merged-v4 (esta versión) | 93,6% | 45,7% | 93,3% / 30,0% | 92,7% / 61,3% | 92,7% / 100,0% | 90,2% (37/41) | 0 |
| sakthai-context-0.5b-merged (baseline) | 91,4% | 45,7% | 93,3% / 38,0% | 84,7% / 53,3% | 93,3% / 100,0% | 90,2% (37/41) | 0 |
| sakthai-context-0.5b-merged-v3 (superado) | 60,8% | 14,7% | 39,3% / 14,7% | 40,7% / 14,7% | 89,3% / 100,0% | 51,2% (21/41) | 0 |

Como referencia del propio autor, su modelo edge recomendado actual (0.5b-merged-v8) obtiene 47,6% BFCL v3 AST, 84,4% en bench-v2 selection y 32,0% strict. La versión v10 fue rechazada en el nivel 0.5B con 44,4% BFCL v3 AST.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para el base en bfloat16 con el adaptador; la card indica ~1 GB para la versión mergada de 0,5B.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; no se documentan requisitos específicos de A100, H100 o RTX 4090 para este tamaño.
- Consumer GPU: sí, cabe en RTX 3060, RTX 4060 y superiores; también en CPU con llama.cpp si se fusiona y cuantiza el base.
- Opciones de despliegue: Transformers + PEFT (la vía documentada en la card), vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el base y, opcionalmente, cuantizar a GGUF. No se documentan comandos concretos para estas alternativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño / tipo | BFCL v3 AST | bench-v2 selection / strict | Licencia | Estado |
|---|---|---:|---:|---|---|
| sakthai-context-0.5b-tools-sft-v4 (este) | 0,5B · adaptador LoRA | no publicado | 93,6% / 45,7% (ambigüedad documentada) | Apache 2.0 | Deprecado |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B · adaptador LoRA | 47,6% | 84,4% / 32,0% | Apache 2.0 | Recomendado edge |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6% | 84,4% / 32,0% | Apache 2.0 | Recomendado 0.5B |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B · adaptador LoRA | 65,6% | 90,6% | Apache 2.0 | Recomendado equilibrado |
| sakthai-context-3b-merged-v8.1 | 3B · pesos completos + GGUF | 86,5% | 86,0% | Apache 2.0 | Flagship |

No se dispone de datos de modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado deprecado: la card recomienda encarecidamente usar sakthai-context-0.5b-tools-sft-v8 en lugar de este adaptador.
- Ambigüedad de procedencia: la tarjeta reconoce que mezcla métricas de dos ejecuciones de entrenamiento ("Run A" y "Run B") y que los ficheros no permiten deducir de cuál provienen los pesos. No se deben tomar ninguna de las dos puntuaciones como fiable.
- Diferencias en los informes de descargas y likes entre la barra de estado de la card (234 descargas, 0 likes) y la información de Hugging Face (518 descargas, 1 like), lo que apunta a detalles de gestión del repositorio.
- Solo tailandés e inglés; cualquier uso en otros idiomas no está validado.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide garantizar diálogos multi-turno largos.
- Riesgo de alucinación y errores de argumentos: el strict / Args es notablemente inferior al de selección (45,7% frente a 93,6%), lo que indica que el modelo elige bien la herramienta pero falla con frecuencia en los parámetros.
- Licencia Apache 2.0: permisiva para uso comercial, pero aplica tanto al adaptador como al base de Qwen sobre el que se construye.
- El uso requiere fusionar o cargar el adaptador junto con el base; no se ofrecen cuantizaciones GGUF listas para usar para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint fusionado v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor recomendado 0,5B (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Sucesor recomendado 0,5B (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión rechazada v10: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Versión 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
