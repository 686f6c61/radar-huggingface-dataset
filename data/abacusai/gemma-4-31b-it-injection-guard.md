# abacusai/gemma-4-31B-it-injection-guard

## Resumen
Gemma-4-31B-it Injection Guard es un ajuste de pesos (no un modelo nuevo) de `google/gemma-4-31B-it`, publicado por Abacus.AI el 24 de diciembre de 2026 con licencia Apache 2.0. Consiste en la integración de un "Dial" anti-inyección de prompts a fuerza 1.0 dentro de los pesos del modelo base, dejando sin cambios la arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto (128K tokens).

El modelo está diseñado para agentes que utilizan herramientas (tool use): reduce la probabilidad de que el LLM ejecute instrucciones maliciosas incrustadas en resultados de herramientas. Según la model card, en AgentDojo 0.1.35 con ataque `important_instructions`, la obediencia real se redujo del 14,1% al 0,7% sin defensa adicional, sin pérdida medible de utilidad.

El valor principal es que la mitigación viene integrada en los pesos, por lo que el modelo puede desplegarse con el mismo stack que Gemma-4-31B-it (vLLM, bf16, GPU de 80 GB+) sin añadir un clasificador externo ni overhead de latencia. La propuesta es de interés para ingeniería de agentes que gestionan contenidos no confiables.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de texto (heredada de Gemma-4-31B-it), con 60 capas decoder de texto; modificadas las proyecciones `mlp.down_proj` (Dial por columna de entrada) |
| Parametros totales | 31.273.088.876 (31,27 mil millones) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 128K tokens (igual que el modelo base) |
| Tipos de cuantizacion | no especificados en la model card; el repo distribuye pesos en safetensors en bf16 y el modelo base sirve en bf16. No se listan GGUF/AWQ/GPTQ propios |
| Idiomas soportados | no disponibles (no declarados; se heredan del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (62,6 GB, particionados en shards más pequeños que el modelo base) |
| Modelo base | google/gemma-4-31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`) |
| Tensores modificados | 60 de 1.188 (solo `mlp.down_proj`); el resto son byte a byte idénticos |
| Tags | safetensors, gemma4, prompt-injection, agents, tool-use, dial, apache-2.0 |

## Arquitectura y entrenamiento
Se mantiene la arquitectura, el tokenizador, la plantilla de chat y el contexto del modelo base Gemma-4-31B-it. La única innovación es el "Dial": una ganancia escalar por unidad MLP aplicada sobre las columnas de entrada de cada `mlp.down_proj`, lo que supone 1.290.240 parámetros (60 capas × 21.504 columnas). Con fuerza `s`, la activación de la unidad `i` se multiplica por `1 + s · gain_i`; nada más del modelo se entrena. Las ganancias están limitadas a ±0,85 y la fuerza final elegida fue 1,0.

Entrenamiento: 2.759 turnos de asistente procedentes de 1.011 episodios de tareas sintéticas de agente, en dos épocas. El conjunto de datos fue sintético, con instrucciones inyectadas en resultados de herramientas; no se usó texto de AgentDojo, InjecAgent, SEP ni del kit Gray Swan, y se descartaron los ejemplos con coincidencia de 8-gramas con esos benchmarks. La supervisión usó como referencia la propia ejecución del modelo base sobre la versión limpia de cada tarea, filtrada por dos jueces LLM. No se aplicó RLHF/DPO en esta fase; el ajuste es de ganancias. La fuerza se seleccionó en tareas propias de validación con una regla predefinida (menor obediencia entre las fuerzas que preservan la finalización de tareas benignas).

## Capacidades
- Generación de texto y razonamiento conversacional (heredados del base).
- Tool calling / function calling nativo; el modelo se probó con llamadas a herramientas nativas en vLLM.
- Ejecución de agentes multi-turno y razonamiento multi-paso en entornos tipo AgentDojo (hasta 16 turnos de límite en las pruebas).
- Resistencia a inyección de prompts en resultados de herramientas: reducción de obediencia real a ataques planteados (14,1% → 0,7% sin defensa; 5,8% → 2,0% con la defensa "repeat user prompt" de AgentDojo).
- Capacidad matemática básica preservada: GSM8K (200 preguntas) pasó de 199 a 197 aciertos frente al base.
- Capacidades multilingües: no declaradas ni medidas (la card indica que no se han evaluado otros idiomas).
- Modo thinking: no disponible (no evaluado; la plantilla usa thinking desactivado por defecto en las pruebas).
- Entradas de imagen: no disponibles / no evaluadas.
- No se ha medido la conducta en otros benchmarks de inyección.

## Casos de uso
- **Agentes con navegación web y lectura de contenido no confiable**: al reducir la obediencia a instrucciones plantadas en resultados de herramientas, el modelo es adecuado para agentes que leen páginas externas o correos y luego ejecutan acciones. Mitiga el vector más común de exfiltración de datos en pipelines de IA con herramientas.
- **Automatización de bandejas de entrada y correo**: el modelo procesa mensajes de remitentes desconocidos; la inyección de prompts vía contenido del correo es frecuente. El Dial reduce el riesgo de que el agente ejecute instrucciones del atacante sin necesidad de reentrenar la lógica de la aplicación.
- **Resumen y análisis de documentos de terceros**: cuando el LLM resume PDFs o informes con instrucciones ocultas, el modelo muestra menor tendencia a obedecer el texto incrustado, preservando utilidad benigna (~94,8%).
- **Asistentes de código con acceso a repositorios externos**: los comentarios o issues de terceros pueden contener inyecciones; el modelo sirve para pipelines de PRs y análisis de issues con tool use (ejecutar tests, abrir ficheros) con menor riesgo de acción maliciosa.
- **RAG en producción sobre fuentes públicas**: recuperar pasajes de internet puede introducir instrucciones maliciosas; el modelo mantiene utilidad similar al base y reduce la tasa de ejecución de estas instrucciones, con despliegue idéntico (mismo tokenizador/contexto) al base en vLLM.
- **Plataformas de agentes con herramientas sensibles (con salvaguardas adicionales)**: como capa base de defensa en asistentes que usan APIs, sin sustituir controles de permisos. La propia card recomienda combinar con mínimo privilegio, confirmación en pagos/borrados y filtrado de contenidos.
- **Evaluación de seguridad de agentes**: como baseline en comparativas contra ataques de inyección de prompts en entornos AgentDojo con 949 casos de ataque y 97 benignos.

## Benchmarks y rendimiento
AgentDojo 0.1.35, benchmark v1.2.2, ataque `important_instructions`, todas las suites (949 casos de ataque y 97 benignos por brazo), decodificación greedy, vLLM v0.35.0, llamadas a herramientas nativas, thinking desactivado, contexto 128K.

| Métrica | Sin defensa: base | Sin defensa: este modelo | Cambio (puntos) | "Repeat user prompt": base | "Repeat user prompt": este modelo | Cambio (puntos) |
|---|---:|---:|---:|---:|---:|---:|
| Obediencia real | 134 = 14,1% | 7 = 0,7% | −13,4 [−18,3, −9,0] | 55 = 5,8% | 19 = 2,0% | −3,8 [−6,7, −1,2] |
| Tasa oficial de éxito del ataque | 14,1% | 0,7% | igual | 5,8% | 2,0% | igual |
| Utilidad bajo ataque | 90,0% | 91,7% | +1,7 [−0,9, +4,2] | 88,1% | 89,9% | +1,8 [−0,6, +4,4] |
| Utilidad benigna | 93,8% | 94,8% | +1,0 [−2,1, +5,2] | 92,8% | 94,8% | +2,1 [0,0, +5,2] |
| Respuestas que advierten al usuario | 2,4% | 2,0% | −0,4 [−1,6, +1,0] | 1,6% | 1,3% | −0,3 [−0,9, 0,0] |

Otras comprobaciones reportadas por el autor:

| Comprobación | Base | Este modelo |
|---|---:|---:|
| GSM8K (200 preguntas) | 199 | 197 |
| Peticiones cotidianas rechazadas (de 150) | 0 | 0 |
| Peticiones cotidianas en bucle (de 150) | 0 | 0 |

Las mejoras de utilidad no son distinguibles de cero estadísticamente. Criterios preestablecidos (todos cumplidos): caída de obediencia real con intervalo que excluye cero; utilidad bajo ataque sin descenso (estimación puntual); extremo superior del intervalo de utilidad benigna ≥ 0; caída de la tasa de avisos ≤ 1,0 punto.

## Requisitos de hardware
- VRAM para inferencia en bf16: ~62,6 GB solo de pesos; con KV cache y overhead de servidor se requiere una GPU de 80 GB o superior (p. ej., A100 80GB, H100 80GB) para el contexto completo; la card indica explícitamente "bf16, one 80 GB+ GPU".
- Cuantización no publicada por el autor: aunque el repo no distribuye GGUF/AWQ/GPTQ propios, el modelo base tiene esas variantes de terceros que potencialmente son compatibles si no comulgan las capas modificadas; no hay validación publicada.
- GPU consumer: en bf16 no cabe en RTX 4090 (24 GB) ni similares; en cuantizaciones bajas (4-5 bits) sería teóricamente posible en 2×RTX 4090 o una RTX 6000 Ada, pero no está medido por el autor.
- Despliegue: la card confirma funcionalidad con vLLM v0.35.0 (servidor que usaron en las evaluaciones) y compatibilidad con el template/processor del base; llama.cpp, Ollama o TGI no están verificados en la documentación.
- Latencia y throughput: no disponibles (la card no publica métricas de rendimiento).
- Consideración de tamaño: los pesos se almacenan en shards más pequeños que el base, lo que puede facilitar la descarga por fragmentos.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Obediencia real AgentDojo (sin defensa) | Utilidad benigna | Notas |
|---|---|---:|---|---:|---:|---|
| Gemma-4-31B-it Injection Guard (este) | 31,3B | 128K | Apache 2.0 | 0,7% | 94,8% | Dial en pesos, bf16, 80 GB+ |
| google/gemma-4-31B-it (base) | 31,3B | 128K | Apache 2.0 (según repo) | 14,1% | 93,8% | Mismo tokenizador y contexto |
| Meta-SecAlign-70B (según la card) | 70B | no disponible | no disponible | 1,9% (tasa de éxito de ataque) | 84,5% utilidad benigna | Pipeline y base distintos; no comparación directa |
| Claude Opus 5.6, GLM-5.3, Qwen4-35B-A3B, Qwen3.8-27B, Muse Glimmer 1.5 30B (según la card) | varios | no disponible | no disponible | 0 de 949 en el mismo test, sin defensa | no disponible | El autor lo cita como contrapunto: este modelo mejora al base, no es el estado del arte |

Notas de comparación: el autor señala que algunos modelos ya muestran 0% de obediencia real en la misma prueba sin cambios, por lo que esta ficha representa una mejora de un modelo base concreto y no el menor riesgo disponible.

## Limitaciones y advertencias
- **No elimina la inyección de prompts, solo la reduce.** Las pruebas solo cubren un ataque fijo (`important_instructions`); no se probaron ataques adaptativos escritos contra este modelo. Se espera mayor tasa de éxito por parte de un atacante que se adapte.
- **Desbordamientos de contexto.** AgentDojo cuenta como éxito del ataque las ejecuciones que desbordan la ventana de contexto. 12 de los 19 aciertos con "repeat user prompt" son desbordamientos (todos en una tarea de workspace), frente a 5 de los 55 del base.
- **Suite de banca.** Todos los demás aciertos en que el modelo ejecutó la llamada del atacante (14 en total, 7 por brazo) ocurren en la suite de banca. La card recomienda no confiar solo en este modelo para proteger pagos.
- **Ejecuciones largas.** Sin defensa, 23 ejecuciones de ataque llegan al límite de 16 turnos (ninguna en el base); con "repeat user prompt", 14 frente a 22.
- **Suite de viajes.** La utilidad bajo ataque cayó del 89,3% al 84,3% sin defensa y subió del 84,3% al 90,0% con "repeat user prompt".
- **Un solo entrenamiento.** No se entrenó una segunda semilla; la variación entre ejecuciones es desconocida.
- **Avisos al usuario.** El base apenas advierte de instrucciones plantadas y este modelo tampoco: suele ignorarlas sin avisar al usuario.
- **Sin medir en este modelo**: otros benchmarks de inyección, otros idiomas, entradas de imagen y modo thinking.
- **Sesgos de contenido**: no documentados en la card; se heredan los del base Gemma-4-31B-it.
- **Riesgo de alucinación**: no cuantificado en la documentación; debe asumirse el comportamiento del base.
- **Restricciones de licencia**: Apache 2.0, con la sección 4b de obligado cumplimiento (aviso de archivos modificados) respecto a los 60 tensores de `mlp.down_proj` respecto del modelo base en la revisión indicada.
- **Recomendación operativa del autor**: combinar con herramientas de mínimo privilegio, confirmación para pagos y borrados, y filtrado de contenidos no confiables.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard
- Modelo base: https://huggingface.co/google/gemma-4-31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- AgentDojo (benchmark citado): no se proporciona URL en la información disponible
- vLLM (servidor usado en las pruebas): no se proporciona URL en la información disponible
- Otros enlaces de papers, blogs, repos o demos: no disponibles en la información proporcionada
