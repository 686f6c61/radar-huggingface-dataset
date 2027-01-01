# JuneoAI/Laplace-1-Atlas

## Resumen
Laplace-1-Atlas es el modelo insignia de la familia Laplace-1 de JuneoAI (Juneo Lab), una línea de modelos de decisión causal-intervencional orientados a agentes y fuerzas de trabajo mixtas de personas y agentes. Se construye como un ajuste fino de Qwen/Qwen3.8-27B, con 27.356.728.560 parámetros totales en pesos completos y una arquitectura de tipo transformer etiquetada en el Hub como `qwen3_5`. El modelo resuelve un problema concreto: predecir qué consecuencias tendrá una acción dentro de una organización antes de ejecutarla, de modo que los agentes conectados por MCP o A2A puedan delegar y actuar con seguridad.

Su propuesta es operar como un modelo de decisión, no solo de generación: recibe el estado de una organización, una cadena de autoridad y un conjunto de candidatos, y devuelve una distribución de probabilidad sobre esos candidatos en un único *forward pass*, leyendo los logits del siguiente token sin muestreo ni análisis sintáctico. El autor reporta posiciones destacadas frente a modelos de OpenAI, Perplexity, Cloudflare, TypeSafe, ByteDance y Alibaba en 9 benchmarks de decisión, lo que justifica su relevancia para evaluar componentes de agentes y confianza en despliegues corporativos.

La licencia Apache-2.0, los pesos completos en BF16 y la disponibilidad sin acceso restringido hacen que el modelo sea directamente utilizable en servidores de organización y nube privada. La familia se completa con Laplace-1-Vector, de 4.1B parámetros y orientado a ejecución en borde y dispositivos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `qwen3_5` (etiqueta del Hub), ajuste fino de Qwen/Qwen3.8-27B |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona pesos completos en BF16 y tokenizer; no detalla otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, pesos completos) |

Otros datos del Hub: tamaño del repositorio de 54,7 GB; biblioteca `transformers`; pipeline `text-generation`; 1 118 descargas y 48 likes en el momento de la consulta; creado el 1 de noviembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento
La imformación disponible no describe la arquitectura interna más allá de su condición de ajuste fino sobre Qwen/Qwen3.8-27B, con 27,36 B de parámetros totales y formato safetensors en BF16. El autor no especifica número de capas, dimensión oculta, mecanismo de atención ni si emplea alguna variante híbrida o de atención lineal; tampoco se indica la longitud de contexto soportada.

En cuanto al entrenamiento, la model card afirma que el modelo se entrenó íntegramente con datos de Decision Forge, un *dataset* compilado a partir de política organizacional en el que cada etiqueta se reproduce con una regla y se traza hasta su fuente. El objetivo declarado es aprender la distribución interveccional p(s' | do(a), s, C), es decir, el siguiente estado de una organización tras una acción candidata a bajo la cadena de autoridad C detrás del agente. No se detallan el número de tokens de entrenamiento, la composición del corpus, ni si hubo etapas de RLHF, DPO o RL con recompensa verificable. Como innovación operativa, el autor destaca dos primitivas de inferencia: puntuación de candidatos en un único *forward pass* a partir de los logits del siguiente token, y predicción de resultados generando la siguiente observación dado un conjunto de reglas de entorno, contexto y acción.

## Capacidades
- Generación de texto conversacional y de decisión con el pipeline `text-generation`.
- Puntuación de candidatos: devuelve una distribución sobre un conjunto de candidatos explícito en una sola pasada, útil para enrutado, control de acceso, escalado y selección de siguiente acción.
- Predicción de consecuencias: dado un entorno con reglas explícitas, contexto y una acción, genera la siguiente observación para ver el resultado antes de ejecutarla.
- Soporte de las cuatro decisiones organizacionales: asignación de trabajo, compartición de información, ejecución/ajuste/escalado de acciones y evaluación de resultados frente a criterios de aceptación.
- Capacidades orientadas a agentes y seguridad de agentes, con etiquetas del Hub como `agents`, `agent-safety`, `causal-inference`, `consequence-prediction` y `decision-making`.
- Entrada multimodal de imagen y texto según el tag `image-text-to-text` del Hub, aunque la model card no detalla el alcance de la visión ni los formatos admitidos.
- Soporte de *tool calling* o *function calling*: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío y no hay detalle en la model card.
- Modo de razonamiento explícito (etiquetas think) o *thinking*: no disponible en la información suministrada.
- Integración con protocolos de agentes A2A y MCP mencionada en la motivación del autor, sin especificación técnica de la implementación.

## Casos de uso
- Enrutado de tareas en una organización: se presenta el estado del sistema, la pregunta y los candidatos disponibles (por ejemplo, tres personas idóneas para seguir una oportunidad comercial) y el modelo devuelve una distribución sobre esos candidatos en una pasada, lo que simplifica la integración y elimina la necesidad de generar y analizar texto libre.
- Control de acceso a información sensible: el modelo decide a qué roles se muestra un dato de cliente según la cadena de autoridad, útil en flujos de trabajo con datos regulados donde cada acceso debe justificarse.
- Aprobación y escalado de acciones de agentes: se clasifica una acción candidata como ejecutable, ajustable o escalable a un humano (por ejemplo, despachar una orden de reparación o escalar un contrato por encima de un límite), reduciendo el riesgo de acciones automáticas indebidas.
- Evaluación de entregables: comprobar si un resultado cumple los criterios de aceptación antes de firmarlo o publicarlo, como paso previo a la validación humana en pipelines de calidad.
- Seguridad de agentes en despliegues MCP o A2A: predicción de consecuencias antes de invocar una herramienta o delegar en otro agente, para desactivar acciones con efectos secundarios no deseados.
- Simulación de políticas organizativas: generar la siguiente observación de un entorno dado a partir de reglas explícitas y una acción, lo que permite probar cambios de política o permisos antes de aplicarlos en producción.
- Planificación multi-paso con evaluación de riesgo: integrado en un bucle de agente, el modelo puntúa las acciones candidatas en cada paso y proporciona una estimación de consecuencias antes de cada ejecución.
- Despliegue en borde y datos sensibles: junto con Laplace-1-Vector (4,1B), el modelo permite atención en el punto de acción en entornos donde los datos no pueden salir de la infraestructura.

## Benchmarks y rendimiento
La model card enumera resultados agregados pero no publica una tabla por benchmark con números concretos más allá de los siguientes datos, que se recogen literalmente:

| Dato | Resultado |
|---|---|
| Posición en 9 benchmarks de decisión | Primero en 7 de 9 frente a modelos de OpenAI, Perplexity, Cloudflare, TypeSafe, ByteDance y Alibaba (empates contabilizados) |
| TrustDecision | 89,4 %, +5,4 puntos sobre el siguiente mejor modelo y +10,7 puntos sobre Jev 1.14 |
| Comparación con Jev 1.14 | Por delante en 8 de 9 benchmarks |
| Comparación con Decider v1.2 de Perplexity | Por delante en 7 de 9 benchmarks |
| AgentDecisionBench L2 *common* | 95,6 % |
| AgentDecisionBench L2 *shift* | 95,5 % |

No hay información disponible sobre MMLU, HumanEval, GSM8K ni otros benchmarks generales de conocimiento, código o matemáticas. Las tasas de acierto agregadas se expresan tal como las publica el autor; no se incluyen intervalos de confianza ni el detalle de las tareas evaluadas.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, más estado de atención y caché KV; con una ventana de contexto desconocida, el margen real es mayor.
- VRAM estimada con cuantización de 8 bits: alrededor de 27-28 GB de pesos, más caché KV; con 4 bits, alrededor de 14-16 GB de pesos. Estas cifras son estimaciones basadas únicamente en el recuento de parámetros, no en documentación del autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para el modelo en BF16; con cuantización a 8 o 4 bits cabría en RTX A6000 48 GB, RTX 6000 Ada 48 GB y, con 4 bits, en GPU de consumo de 24 GB (RTX 4090, RTX 3090), con margen limitado para contexto largo.
- Despliegue: `transformers` es la biblioteca indicada por el Hub. No se detallan procedimientos para vLLM, TGI, llama.cpp ni Ollama; el autor menciona tamaños de repositorio de 54,7 GB y pesos safetensors, por lo que Ollama o llama.cpp requerirían conversiones a GGUF no documentadas.
- Latencia y throughput: no disponible; no hay cifras publicadas de tokens por segundo ni de tiempo por pasada probabilística.
- Despliegue en borde: el modelo Atlas está declarado para servidores de organización y nube privada; para on-premise y dispositivo se indica Laplace-1-Vector (4,1B).
- Entrada de imagen: el tag `image-text-to-text` sugiere uso multimodal; no se detallan los requisitos adicionales de memoria para la torre de visión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laplace-1-Atlas (JuneoAI) | 27,36 B | No disponible | Primero en 7 de 9 benchmarks de decisión; 89,4 % en TrustDecision; 95,6 % y 95,5 % en AgentDecisionBench L2 *common* y *shift* | Apache-2.0 | Pesos completos BF16, sin acceso restringido |
| Laplace-1-Vector (JuneoAI) | 4,1 B | No disponible | No disponible | No disponible | Pesos en Hugging Face; orientado a borde y on-premise |
| Qwen/Qwen3.8-27B (modelo base) | 27 B (aproximado, no detallado) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Pesos en Hugging Face |
| Jev 1.14 | No disponible | No disponible | Por detrás de Laplace-1-Atlas en 8 de 9 benchmarks; referencia de TrustDecision | No disponible | No disponible |
| Decider v1.2 (Perplexity) | No disponible | No disponible | Por detrás de Laplace-1-Atlas en 7 de 9 benchmarks | No disponible | No disponible |

Los tres últimos modelos se incluyen porque son los que el autor cita en su comparación de benchmarks; no se dispone de sus especificaciones técnicas en esta ficha. Tampoco se dispone de datos para comparar dentro de la categoría de modelos de decisión con otros de tamaño parecido no citados por JuneoAI.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; el entrenamiento sobre datos derivados de política organizacional (Decision Forge) puede heredar sesgos de dichas políticas y de las reglas de compilación, pero el autor no publica un análisis de sesgos.
- Riesgo de alucinación: las salidas son distribuciones sobre candidatos y generaciones de la siguiente observación; en la primitiva de predicción de consecuencias el modelo genera texto y puede producir observaciones plausiblemente falsas frente a las reglas del entorno. Se recomienda validar la salida contra las reglas explícitas suministradas.
- Calibración de probabilidades: no se publica ningún análisis de calibración de las distribuciones devueltas por los logits, así que las probabilidades no deberían usarse como medidas de confianza calibrada sin evaluación propia.
- Contexto e idiomas: se desconocen la ventana de contexto y los idiomas soportados; no asumir cobertura multilingüe ni ventanas largas no anunciadas por el autor.
- Licencia: Apache-2.0 permite uso comercial y redistribución; aún así, conviene revisar el régimen del modelo base (Qwen/Qwen3.8-27B) y el de los datos de Decision Forge antes de un despliegue regulado.
- Riesgos en producción: las métricas de AgentDecisionBench L2 *shift* (95,5 %) son autoinformadas por el autor y no se acompañan de intervalos de confianza ni de un conjunto de evaluación público descrito en detalle. El modelo está diseñado para asistir decisiones, no para sustituir la supervisión humana en decisiones de alto impacto.
- Requisitos no cubiertos: no hay información sobre tool calling, formatos de chat o plantillas de prompt; cualquier integración debe verificarse contra el tokenizer y la documentación del modelo base.
- Foro de soporte: la model card no documenta límites de uso ni salvaguardas adicionales; no se ha publicado una versión con restricciones.

## Enlaces
- Hugging Face: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Modelo hermano: https://huggingface.co/JuneoAI/Laplace-1-Vector
- Repositorio de datos Decision Forge: https://github.com/Juneo-Lab/decision-forge
- Licencia del repositorio: https://huggingface.co/JuneoAI/Laplace-1-Atlas/blob/main/LICENSE
- Contacto comercial: mailto:business@juneo.ai
- Imágenes de la model card: https://huggingface.co/JuneoAI/Laplace-1-Atlas/resolve/main/assets/juneo-lab-white.png y https://huggingface.co/JuneoAI/Laplace-1-Atlas/resolve/main/assets/juneo-lab-ink.png
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (referencia por el campo `base_model`, no verificada en la búsqueda)
