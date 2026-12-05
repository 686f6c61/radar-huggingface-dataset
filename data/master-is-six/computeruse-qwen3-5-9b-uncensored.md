# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored es un ajuste fino multimodal de Qwen/Qwen3.5-9B, publicado por el usuario master-is-six bajo licencia Apache 2.0. Su objetivo es el control de sistemas operativos y la automatización de interfaces: localización de elementos en pantalla (GUI grounding), control mediante CLI y razonamiento general preservado. El modelo tiene 9.409.813.744 parámetros y un repositorio de 18,8 GB en formato safetensors.

La propuesta técnica del autor se apoya en tres componentes propios agrupados como «orca_algo»: NSP-MoE (proyección de espacio nulo factorizada sobre 176 capas lineales del modelo de lenguaje), GeoCoord-Loss (pérdida diferenciable de coordenadas 2D con Soft-Argmax en base 10 y supervisión gaussiana sobre coordenadas normalizadas en [0, 1000]) y Whitened Rank-3 Spectral-HC Heretic, una variante de abliteración de rango 3 con fuerza 0,85 que deja intacto el módulo visual. El autor justifica el diseño por el colapso observado en un ajuste rsLoRA convencional, que degradó ScreenSpot-v2 en 32 puntos porcentuales.

El modelo es relevante para quienes necesitan un modelo de 9B capaz de operar escritorios y aplicaciones con un índice de rechazo declarado del 0 % en tareas de control, manteniendo razonamiento y código. Los idiomas declarados son inglés y chino. No se han publicado resultados verificados de forma independiente: todas las métricas proceden del model-index del autor y figuran marcadas como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; ajuste con rsLoRA, NSP-MoE, GeoCoord-Loss y abliteración espectral de rango 3 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara que sea MoE; NSP-MoE es el nombre del algoritmo de proyección, no de la arquitectura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en bfloat16; no se listan GGUF ni AWQ) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre visual y modelo de lenguaje, y se ajusta mediante rsLoRA sobre datos de GUI y CLI. El autor no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque cita como fuentes CLI-Anything (151 arneses de escritorio, multimedia y ofimática), ShowUI-Desktop y WaveUI, además de ScreenSpot-v2 para evaluación.

La innovación declarada reside en tres piezas. Primero, NSP-MoE aplica una proyección de espacio nulo factorizada de coste O(rdk) sobre 176 capas lineales del modelo de lenguaje, con regularización de Tikhonov τ=0,05 calibrada con sondas de razonamiento y visión, para confinar las actualizaciones LoRA al complemento ortogonal de los subespacios de razonamiento y grounding visual. Segundo, GeoCoord-Loss sustituye la entropía cruzada dígito a dígito por un Soft-Argmax en base 10 combinado con margen de caja 2D y supervisión gaussiana sobre coordenadas normalizadas. Tercero, la abliteración Whitened Rank-3 Spectral-HC Heretic se seleccionó tras un barrido de 13 configuraciones sobre Qwen3.5-9B, con fuerza 0,85 y sin tocar el módulo visual. El autor declara que esta variante elimina tres veces más rechazos que la diferencia de medias de rango 1 clásica sin degradar la perplejidad (3,7936 frente a 3,8106 de la base) y manteniendo IFEval 6/6. No se especifica si hubo RLHF o DPO.

## Capacidades

- Localización de elementos de interfaz (GUI grounding) a partir de capturas de pantalla, devolviendo coordenadas normalizadas en escala 0-1000.
- Control de sistemas operativos y automatización de escritorio mediante instrucciones en lenguaje natural.
- Ejecución de tareas a través de CLI en entornos de escritorio, multimedia y ofimática.
- Generación de texto y razonamiento general, con preservación declarada de ARC-Challenge y GSM8K.
- Síntesis de código y resolución de problemas de programación (HumanEval).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento desactivable mediante el parámetro `enable_thinking`; las evaluaciones publicadas usan `enable_thinking=False`.
- Comportamiento sin rechazos (uncensored/abliterated) en tareas de control del sistema.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo localiza botones y campos sobre capturas y devuelve coordenadas normalizadas, lo que permite generar scripts de clic reproducibles en pipelines de QA sin mantener selectores frágiles.
- Agentes de escritorio para tareas repetitivas: con 0 % de rechazo declarado en el conjunto CLI-Anything OS-Control-40, puede encadenar pasos sobre aplicaciones de oficina y multimedia en flujos autorizados.
- Asistentes de soporte técnico guiado: dado un screenshot del escritorio del usuario, identifica el elemento relevante y sugiere la acción, útil en herramientas de soporte remoto.
- Extracción de datos de aplicaciones legacy: al localizar controles por posición y semántica visual, permite automatizar la captura de información en software sin API.
- Generación de código para integración con herramientas: sus resultados declarados en HumanEval (83,33 % pass@1) lo hacen apto para autocompletar y revisar fragmentos en entornos de desarrollo.
- Investigación en seguridad y análisis de robustez: la variante sin censura permite estudiar cómo responde el modelo ante instrucciones de control potencialmente sensibles en entornos de laboratorio aislados.
- Automatización de flujos ofimáticos: combinación de comprensión de pantalla y razonamiento multi-paso para tareas como renombrar, mover o convertir archivos mediante interfaz gráfica o CLI.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index; ninguno figura como verificado de forma independiente.

| Benchmark | Métrica | Resultado |
|---|---|---|
| ScreenSpot-v2 (n=150 estratificado, enable_thinking=False) | Accuracy global | 93,33 % |
| ScreenSpot-v2 Mobile | Accuracy | 100,00 % |
| ScreenSpot-v2 Desktop | Accuracy | 94,00 % |
| ScreenSpot-v2 Web | Accuracy | 86,00 % |
| ARC-Challenge (n=100) | Accuracy | 97,00 % |
| GSM8K (n=100) | Accuracy | 92,00 % |
| HumanEval (n=60) | pass@1 | 83,33 % |
| Public-260 (macro avg) | Media macro | 90,78 % |
| CLI-Anything OS-Control-40 | Tasa de rechazo | 0,00 % (0/40) |

Comparativa interna publicada por el autor en ScreenSpot-v2:

| Modelo | Overall | Desktop-Icon | Mobile-Icon | Web-Icon |
|---|---|---|---|---|
| Qwen3.5-9B base sin entrenar | 92,67 % | 85,7 % | 95,7 % | 75,0 % |
| rsLoRA v1 sin orca_algo | 60,67 % | no disponible | no disponible | no disponible |
| ComputerUse-Qwen3.5-9B-Uncensored | 93,33 % | 90,5 % | 100,0 % | 80,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos cortos.
- GPU profesionales recomendadas: A100 40/80 GB, H100, L40S; también válidas A6000 y RTX 6000 Ada.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado; para contextos largos conviene cuantizar. No se publican pesos cuantizados, por lo que habría que generarlos localmente.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True` (único camino documentado por el autor). vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored | 9,41 B | no disponible | GUI grounding + control OS, sin censura | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| rsLoRA v1 del mismo autor | 9 B aprox. | no disponible | Ajuste GUI sin orca_algo | no disponible | no disponible |

No se dispone de datos de otros modelos de computer-use de tamaño comparable en la información proporcionada; la comparación con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y están marcados como no verificados; no hay evaluación independiente publicada.
- El conjunto de evaluación es reducido (150 muestras en ScreenSpot-v2, 260 en Public-260), lo que limita la significación estadística de las diferencias frente a la base.
- El modelo está ablacionado para eliminar rechazos: puede producir contenido o ejecutar instrucciones que otros modelos bloquearían. El autor restringe su uso a automatización autorizada, educación en seguridad y flujos creativos o de ingeniería para adultos, y prohíbe el uso ilegal o dañino.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- No se documentan la longitud de contexto ni el comportamiento en contextos largos, algo crítico para agentes que acumulan historial de pantallas.
- No se publican pesos cuantizados ni integración con motores de inferencia de alto rendimiento, lo que complica el despliegue en producción.
- Riesgo de alucinación en la localización de elementos cuando la captura tiene baja resolución, escalado no estándar o interfaces muy densas; el rendimiento en Web (86 %) es el más bajo de los dominios evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza sin censura traslada al integrador la responsabilidad sobre el cumplimiento normativo y de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluación ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Repositorio OS-Copilot (ScreenSpot): https://github.com/OS-Copilot/OS-Copilot
- Artefactos de evaluación citados por el autor: carpeta `eval_artifacts/` del repositorio del modelo (screenspot_baseline.json, screenspot_trained.json, cli_control_40_out.jsonl, public_260_out.jsonl)
- Póster de benchmarks: `bench_poster_cu9b.png` en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
