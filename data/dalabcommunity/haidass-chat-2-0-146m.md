# DALabCommunity/Haidass-Chat-2.0-146M

## Resumen

Haidass-Chat-2.0-146M es un modelo de lenguaje conversacional de 146 millones de parámetros (146.420.938 pesos según los metadatos del Hub) desarrollado por DALabCommunity. Se trata de un ajuste fino (post-entrenamiento) del modelo base DALabCommunity/Haidass-2.0-146M-Base, orientado a conversación multi-turno en inglés con un estilo natural, directo y sin la "charla genérica" típica de asistentes más grandes.

El modelo se presenta como una alternativa de bolsillo (small language model, SLM) para despliegue en dispositivo ("on-device") y entornos con recursos muy limitados: ocupa aproximadamente 282 MiB en BF16 y el repositorio completo pesa 0,3 GB. Su entrenamiento combina SFT sobre diálogos sintéticos generados por un modelo profesor (69,8K diálogos según la model card) y GRPO iterativo on-policy ejecutado sobre hardware Huawei Ascend (Atlas 800T A3).

Su relevancia radica en que, según la evaluación publicada por el autor, un modelo de 146M supera en calidad conversacional a Qwen3-0.6B (4 veces más grande) en evaluaciones ciegas por pares, manteniendo un 100% de tasa de parada limpia de fin de turno (EOS). Es un caso interesante de cómo el post-entrenamiento (SFT + RL) puede compensar parcialmente la brecha de capacidad paramétrica en tareas conversacionales cotidianas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 31 capas, ancho oculto 512, 8 cabezas de atención, convolución causal Canon de 3 taps, QK-Norm, Partial RoPE, value residual en capa 0, sigmoid gating por cabeza y tabla de memoria estática de N-gramas de 15M parámetros en capa 2 (234.376 × 64, tablas de lookup int64) |
| Parametros totales | 146.420.938 (146M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el SFT se empaquetó con seq_len=2048, pero la ventana de inferencia no se especifica) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente BF16 según el tamaño de ~282 MiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura base (Haidass-2.0-146M-Base) es un transformer causal de 31 capas con ancho oculto de 512 y 8 cabezas de atención. Incorpora varias innovaciones técnicas: una convolución causal Canon de 3 taps, QK-Norm, Partial RoPE, una conexión de value residual en la capa 0, sigmoid gating por cabeza y, de forma destacable, una tabla de memoria estática de N-gramas de 15M parámetros en la capa 2 (234.376 entradas × 64, con tablas de lookup int64 que se preservan intactas). Esta tabla de memoria es un mecanismo poco común que actúa como memoria de recuperación de patrones de tokens.

El post-entrenamiento se estructuró en dos fases. La primera (Stage 1) fue un SFT multi-turno con "pure-teacher", entrenado sobre diálogos sintéticos en inglés de doble rol generados por un modelo profesor (dataset DALabCommunity/Haidass-Chat-2.0-146M-Data, 69,8K diálogos), cubriendo chat cotidiano, edición de tono/reescritura y Q&A técnico verificado. Los datos se empaquetaron con seq_len=2048 y reseteos de contexto en fronteras de documento (eos_resets_context=True). La segunda fase aplicó GRPO iterativo on-policy (Iterative Online GRPO) sobre Huawei Atlas 800T A3, con jueces de evaluación separados (un juez denso de 27B y un juez MoE independiente de 35B) estrictamente excluidos de las recompensas de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés con control de tono y estilo.
- Reescritura y edición de texto (por ejemplo, acortar y suavizar correos).
- Sentido del humor seco y comprensión de subtexto (según los ejemplos de la model card).
- Razonamiento de sentido común básico (PIQA 73,00%, ARC-Easy 60,80%).
- Triage práctico de tareas cotidianas (planes rápidos, consejos domésticos).
- Parada limpia de fin de turno (100% clean EOS stop rate bajo el límite de tokens evaluado).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo cabe en ~282 MiB en BF16, por lo que puede ejecutarse en móviles, Raspberry Pi o navegadores (la demo usa ZeroGPU A10G) para chat cotidiano sin conexión a la nube.
- Reescritura y edición de tono en herramientas de correo: el modelo está entrenado específicamente en tareas de reescritura ("haz que suene más calmado y corto"), lo que lo hace adecuado para integraciones de asistencia de redacción en clientes de correo.
- Chatbots de atención al cliente de baja complejidad: con 100% de tasa de parada EOS limpia, evita respuestas truncadas o divagantes en conversaciones multi-turno de dominio acotado.
- Prototipado rápido de pipelines de RL/SFT: al ser un modelo pequeño con receta de entrenamiento documentada (SFT + GRPO), sirve como banco de pruebas para experimentos de post-entrenamiento en hardware modesto.
- Evaluación de técnicas de memoria estática de N-gramas: la tabla de 15M parámetros en capa 2 lo convierte en un caso de estudio para investigar memorias de recuperación en SLMs.
- Filtrado y clasificación de diálogos: su capacidad de seguir instrucciones conversacionales y su bajo coste de inferencia permiten usarlo como pre-filtro o generador de datos sintéticos en pipelines de datos.
- Demos educativas de IA en navegador: el tamaño reducido y la licencia Apache 2.0 facilitan su uso en espacios de Hugging Face y tutoriales.

## Benchmarks y rendimiento

Evaluaciones ciegas por pares con intercambio de posición (200 valoraciones por juez sobre 100 diálogos retenidos; empates cuentan 0,5, por lo que 50,0% = paridad). Decodificación greedy.

| Modelo | Parametros | Juez denso 27B (G / E / P) | Juez MoE 35B independiente (G / E / P) | Tecnico estricto 256 (G / E / P) | PIQA (500) | ARC-Easy (500) | Tasa EOS limpia | Tasa copia en revision (↓) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (non-thinking, ref) | 600M | 50,00% | 50,00% | 50,00% | 67,00% | 58,60% | 62,21% | 15,38% |
| Pure-Teacher SFT + RL on-policy inicial | 146M | 77,00% | 78,50% | 29,00% | 73,00% | 61,60% | 100,00% | 15,38% |
| Iterative Online GRPO (fase intermedia) | 146M | 81,50% (77 / 9 / 14) | 82,50% (70 / 25 / 5) | 33,50% (24 / 19 / 57) | 73,20% | 61,20% | 100,00% | 23,08% |
| Haidass-Chat-2.0-146M (final) | 146M | 84,00% (81 / 6 / 13) | 82,50% (75 / 15 / 10) | 36,00% (27 / 18 / 55) | 73,00% | 60,80% | 100,00% | 15,38% |

Auditoría de varianza con muestreo estocástico (3 semillas: T=0,3, top_p=0,95): los checkpoints tardíos de GRPO se mantienen en torno a ~81% juez denso, ~78-79% juez MoE independiente y ~34-35% en técnico estricto 256, con desviación estándar de ±1,6-3,3 pp entre semillas.

Lectura de los datos: el modelo supera a Qwen3-0.6B en chat multi-turno cotidiano (84,00% vs 50,00% en juez denso) y en razonamiento de sentido común (PIQA 73,00% vs 67,00%), pero pierde claramente en Q&A técnico estricto (36,00% de tasa de victoria), lo que el autor atribuye a los límites de capacidad paramétrica para recuperación factual densa.

## Requisitos de hardware

- VRAM estimada para inferencia: ~282 MiB en BF16 (146M parámetros). En cuantizaciones de 8 bits o 4 bits el requisito sería aún menor, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la demo oficial se ejecuta en ZeroGPU A10G. También es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, y en dispositivos edge (móviles, Raspberry Pi, navegador).
- Opciones de despliegue: la model card enlaza un motor propio "Ascend C Engine" (Haidass2.0-Ascend) para Huawei Ascend. No se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI; el uso de custom_code requiere confiar en el código del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Chat multi-turno (juez denso 27B) | PIQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M | 146M | No disponible | 84,00% | 73,00% | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen3-0.6B (non-thinking) | 600M | No disponible | 50,00% (referencia) | 67,00% | Apache 2.0 (según el ecosistema Qwen) | Ampliamente disponible |
| SmolLM2-135M | 135M | No disponible | No disponible | No disponible | Apache 2.0 | Ampliamente disponible |

La comparación directa publicada por el autor es contra Qwen3-0.6B, 4 veces más grande, con ventaja de Haidass en chat cotidiano y sentido común, y desventaja en Q&A técnico. Frente a otros SLMs de ~135M como SmolLM2-135M no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente "en"; no hay capacidades multilingües.
- Capacidad factual limitada: en evaluación técnica estricta de 256 tokens solo alcanza un 36,00% de tasa de victoria frente a Qwen3-0.6B, por lo que no es fiable para recuperación de conocimiento denso.
- Riesgo de alucinación: al ser un modelo de 146M parámetros, la generación de hechos concretos (fechas, cifras, citas) es propensa a errores; debe restringirse a tareas conversacionales y de reescritura.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada; los datos de entrenamiento son diálogos sintéticos generados por un modelo profesor, lo que puede heredar sesgos del profesor.
- Código personalizado: el modelo usa custom_code, lo que implica ejecutar código del repositorio para cargarlo; conviene revisarlo antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías; el autor no ofrece soporte ni SLA.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta; es un modelo muy reciente y sin validación independiente de la comunidad.
- Longitud de contexto no documentada: no se especifica la ventana de inferencia, solo el seq_len=2048 usado en SFT.
- Motor de despliegue específico: la ruta de despliegue documentada está orientada a Huawei Ascend, lo que puede limitar la portabilidad a otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Dataset SFT: https://huggingface.co/datasets/DALabCommunity/Haidass-Chat-2.0-146M-Data
- Demo interactiva (ZeroGPU): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Motor Ascend C: https://github.com/Haidass/Haidass2.0-Ascend
