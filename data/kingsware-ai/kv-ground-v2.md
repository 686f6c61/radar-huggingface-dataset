# kingsware-ai/KV-Ground-V2

## Resumen

KV-Ground-V2 es un modelo de vision-lenguaje (VLM) especializado en GUI grounding, desarrollado por kingsware (China) como segunda generación de su familia KV-Ground. Su tarea es recibir una captura de pantalla de software profesional (habitualmente en resolución 4K o superior) junto con una instrucción en lenguaje natural y devolver la coordenada exacta donde debe hacerse clic. Se obtiene mediante ajuste fino de Qwen3.8-27B, con 27.000 millones de parámetros y licencia Apache 2.0.

El modelo está optimizado para el caso de uso de agentes de ordenador (computer-use agents) que operan sobre interfaces gráficas densas, donde la precisión de localización es crítica. En la evaluación ScreenSpot-Pro (1.581 muestras) obtiene 78,79 % de precisión en una sola llamada (T1) y 83,45 % con una llamada adicional de zoom-in (T2), situándose por delante de alternativas como Indeed-UI-8B/32B, Holo2-235B-A22B y Duvo Eye-1.

Su relevancia actual radica en que demuestra que un modelo de 27B puede superar a pipelines multi-modelo de mayor tamaño en grounding de alta resolución, con un coste de inferencia mucho menor y una licencia permisiva que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen3.8-27B; arquitectura interna no detallada en la información disponible |
| Parametros totales | 27B (según model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

KV-Ground-V2 es un ajuste fino de Qwen3.8-27B con pipeline `image-text-to-text`, orientado a la tarea de GUI grounding: entrada imagen + texto, salida texto con la coordenada de clic. La model card no detalla la arquitectura interna del backbone (tipo de atención, configuración de capas, mecanismo de visión), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable no está en el entrenamiento sino en el protocolo de inferencia en varios niveles (tiers) que el autor propone sobre los mismos pesos congelados: T1 (una llamada sobre la captura completa), T2 (una llamada más un zoom-in sobre un recorte alrededor del primer clic), T3 (T2 con preescalado ×1,5 para capturas inferiores a 8,4 MP) y T4 (agente de auto-verificación con unas 14 llamadas). El autor recomienda T1 y T2 para uso práctico y presenta T4 únicamente como sonda del techo de capacidad del modelo.

## Capacidades

- GUI grounding de alta resolución: localización de puntos de clic sobre capturas de software profesional, incluidas resoluciones 4K o superiores.
- Comprensión de instrucciones en lenguaje natural para traducirlas a coordenadas sobre la interfaz.
- Pipeline de zoom-in: capacidad de refinar la localización mediante una segunda llamada sobre un recorte de la imagen.
- Auto-verificación (T4): el modelo puede revisar y corregir sus propias respuestas en un bucle de agente de múltiples pasos.
- Integración con agentes de computer-use: pensado para alimentar agentes que operan interfaces gráficas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión general, audio: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz de usuario: el modelo recibe capturas de la aplicación bajo prueba y una descripción del elemento a pulsar, y devuelve la coordenada; encaja en pipelines de QA que validan flujos de UI sin selectores DOM.
- Agentes de computer-use para software de escritorio profesional: en herramientas de diseño, CAD, edición de vídeo o suites ofimáticas con interfaces densas en 4K, el modelo localiza menús, botones e iconos que los agentes basados en DOM no pueden alcanzar.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural ("abre el panel de exportación") a acciones de clic sobre aplicaciones heredadas sin API, mejorando la operabilidad para usuarios con dificultades motoras.
- RPA (automatización robótica de procesos) sobre aplicaciones legacy: sustituir scripts frágiles basados en coordenadas fijas por grounding semántico que se adapta a cambios de resolución o de tema visual.
- Soporte remoto asistido: un sistema que, dada una captura del escritorio del usuario y una consulta, señala visualmente dónde debe hacer clic para resolver el problema, reduciendo el tiempo de resolución en atención técnica.
- Evaluación de interfaces y analítica de usabilidad: localizar elementos concretos en capturas para medir su prominencia, tamaño efectivo o visibilidad en distintos tamaños de pantalla.
- Generación de datasets sintéticos de grounding: usar el modelo para etiquetar automáticamente capturas con la coordenada del elemento descrito, acelerando la creación de datos de entrenamiento para otros modelos.

## Benchmarks y rendimiento

ScreenSpot-Pro (1.581 muestras, precisión %, media ± desviación estándar de 3 ejecuciones independientes en 8× H100):

| Tier | Pipeline | Llamadas/muestra | Media ± std |
|---|---|---|---|
| T1 | Modelo solo, una llamada | 1 | 78,79 ± 0,10 |
| T2 | Zoom-in simple | 2 | 83,45 ± 0,29 |
| T3 | Zoom-in con preescalado ×1,5 | 2 | 84,12 ± 0,17 |
| T4 | Agente de auto-verificación | ~14 | 87,12 ± 0,35 |

Comparación con el leaderboard oficial de ScreenSpot-Pro (a 2026-12-18):

| Ajuste | Entrada | Puntuación |
|---|---|---|
| Modelo solo (una llamada) | KV-Ground-V2 (T1) | 78,79 |
| | Indeed-UI-8B | 73,37 |
| | Indeed-UI-32B | 73,31 |
| | KV-Ground V1 (8B) | 73,18 |
| | Duvo Eye-1 (Holo-3.1-35B-A3B + LoRA) | 72,93 |
| | Holo2-235B-A22B | 70,59 |
| Modelo + zoom-in | KV-Ground-V2 (T3) | 84,12 |
| | KV-Ground-V2 (T2) | 83,45 |
| | Indeed-UI-32B-zoomin | 82,73 |
| | Indeed-UI-8B-zoom-in | 80,96 |
| | KV-Ground V1 ZoomIn | 80,52 |
| | MAI-UI-32B (Zoom In) | 73,50 |
| Agentes y pipelines multi-modelo | KV-Ground-V2 (T4, modelo único) | 87,12 |
| | GAMA-Cascade (3 modelos) | 85,71 |
| | GroundCascade (Indeed-UI-32B + KV-Ground-8B) | 85,14 |
| | GroundCascade (Indeed-UI-32B + Indeed-UI-8B) | 85,01 |
| | KV-Ground-8B + Qwen3.5-27B Consistency Router | 80,90 |
| | Holo2-235B-A22B (Agentic) | 78,49 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 55,6 GB en safetensors, lo que sugiere pesos en precisión alta; el autor no publica cifras de VRAM ni cuantizaciones.
- GPU recomendadas: la evaluación se realizó en 8× H100; no se especifican configuraciones mínimas.
- Cabe en GPU de consumo: no disponible; con 27B de parámetros y 55,6 GB de pesos en el repo, sería necesaria cuantización para GPUs de 24 GB o menos, pero el autor no publica versiones cuantizadas.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste relativo entre tiers se indica cualitativamente (T4 supone unas 14 veces el coste de T1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro T1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KV-Ground-V2 | 27B | No disponible | 78,79 | Apache 2.0 | Hugging Face |
| KV-Ground V1 (GuiOwl1.5-0315) | 8B | No disponible | 73,18 | No disponible | Hugging Face |
| Indeed-UI-8B | 8B | No disponible | 73,37 | No disponible | Leaderboard ScreenSpot-Pro |
| Indeed-UI-32B | 32B | No disponible | 73,31 | No disponible | Leaderboard ScreenSpot-Pro |
| Holo2-235B-A22B | 235B (MoE, 22B activos) | No disponible | 70,59 | No disponible | Leaderboard ScreenSpot-Pro |
| Duvo Eye-1 (Holo-3.1-35B-A3B + LoRA) | 35B (MoE, A3B) | No disponible | 72,93 | No disponible | Leaderboard ScreenSpot-Pro |

KV-Ground-V2 lidera el ajuste de una sola llamada con una ventaja de más de 5 puntos sobre el siguiente mejor modelo y lo hace con 27B, frente a alternativas de 235B o pipelines multi-modelo.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones de idioma; no hay información al respecto.
- El dominio está restringido a GUI grounding: no es un modelo de propósito general y no se han publicado capacidades de razonamiento, código o matemáticas.
- El contexto máximo no está publicado, lo que dificulta planificar el uso con capturas muy grandes o instrucciones largas.
- T4 (auto-verificación) no está pensado para producción según el propio autor: supone unas 14 veces el coste de T1.
- Los resultados del leaderboard se basan en una única ejecución por entrada, mientras que los del autor son medias de 3 ejecuciones; pueden existir diferencias dentro de la desviación estándar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen3.8-27B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de adopción ni de validación por terceros.
- El tamaño del repositorio (55,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kingsware-ai/KV-Ground-V2
- Repositorio GitHub: https://github.com/kingsware-ai/KV-Ground-V2
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- KV-Ground V1: https://huggingface.co/vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315
- Paper ScreenSpot-Pro: https://likaixin2000.github.io/papers/ScreenSpot_Pro.pdf
- Leaderboard ScreenSpot-Pro: https://gui-agent.github.io/grounding-leaderboard/
- Web de kingsware: https://www.kingsware.cn/
