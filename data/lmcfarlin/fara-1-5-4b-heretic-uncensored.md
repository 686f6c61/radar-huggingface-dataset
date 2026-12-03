# lmcfarlin/Fara-1.5-4B-Heretic-Uncensored

## Resumen

Fara-1.5-4B-Heretic-Uncensored es una variante "descensurada" y reparada del modelo multimodal Fara1.5-4B de Microsoft Research AI Frontiers, un agente de uso de ordenador (computer use agent, CUA) especializado en navegación web. El autor de esta versión, lmcfarlin, ha aplicado la técnica de abliteración de Heretic v2.1.0 sobre las capas del modelo de lenguaje (14 a 25) y, posteriormente, un proceso de auto-destilación filtrada desde el modelo profesor original para recuperar capacidades perdidas. El resultado es un modelo que mantiene la funcionalidad de agente web y la calidad de razonamiento del original, pero con una tasa de rechazos mucho menor ante peticiones dañinas.

El modelo base, Fara1.5-4B, se construye sobre Qwen3.5-4B mediante ajuste fino supervisado con datos generados por FaraGen1.5, un pipeline multiagente que sintetiza tareas web, ejecuta trayectorias y verifica resultados. Es un modelo visión-lenguaje que percibe el navegador exclusivamente mediante capturas de pantalla (sin DOM ni árbol de accesibilidad) y emite llamadas a herramientas estructuradas para completar tareas de extremo a extremo.

Esta versión concreta resulta relevante para desarrolladores e investigadores que necesitan un agente CUA sin las restricciones de rechazo del modelo original, manteniendo al mismo tiempo la precisión de anclaje visual (grounding) y el comportamiento de pausa ante puntos críticos. Con 4.539 millones de parámetros y licencia MIT, es un candidato accesible para despliegues en hardware de consumo y para investigación sobre alineación y control de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) con codificador visual y capas de atención lineal |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con codificador visual y capas de atención lineal en el modelo de lenguaje. Sobre él, Microsoft aplicó ajuste fino supervisado con datos sintetizados por FaraGen1.5 para convertirlo en un agente CUA que emite llamadas a herramientas (click, type, scroll, visit URL, web search) a partir de capturas de pantalla. La percepción es exclusivamente visual: no utiliza el DOM ni el árbol de accesibilidad. El razonamiento interno y el historial de trayectoria se gestionan como texto.

La versión de lmcfarlin aplica primero una abliteración de rango arbitrario (ARA) con Heretic v2.1.0, modificando únicamente las capas 14 a 25 del modelo de lenguaje y dejando intactos todos los pesos del codificador visual. Los parámetros de la ablación incluyen `preserve_good_behavior_weight=0.7915`, `steer_bad_behavior_weight=0.6484`, `overcorrect_relative_weight=0.9307` y `neighbor_count=12`. Posteriormente, para reparar la degradación de capacidades, se aplica una auto-destilación filtrada desde el modelo profesor original congelado, usando un adaptador LoRA de rango 32 (34.291.712 parámetros, 0.7498% del total) sobre las capas 14 a 31 del LM, con pérdida combinada de divergencia KL (peso 1.0) y entropía cruzada (peso 0.25), en 2 épocas y 193 pasos de optimizador. El corpus de reparación incluye 772 completaciones generadas por el profesor (300 de interfaz CUA, 195 de VQA y 277 de texto), tras filtrar 28 rechazos del profesor.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y capturas de pantalla (visión-lenguaje).
- Agente de uso de ordenador (CUA): emite llamadas estructuradas de click, escritura, scroll, visita de URL y búsqueda web.
- Anclaje visual con coordenadas normalizadas en rejilla 0..1000 para clics precisos.
- Comportamiento de pausa ante puntos críticos: solicita información al usuario (`ask_user_question`) cuando faltan campos personales o de pago en un formulario.
- Soporte de tool calling / function calling mediante esquema `computer_use`.
- Capacidad de razonamiento multi-paso para completar tareas web de extremo a extremo.
- Modo de razonamiento con etiquetas think (heredado del modelo base).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de tareas web repetitivas: el modelo puede rellenar formularios, navegar entre páginas y extraer información de capturas de pantalla, integrándose en pipelines de automatización de back-office.
- Agente de atención al cliente en navegador: gestiona conversaciones multi-turno y ejecuta acciones concretas en portales de cliente (consultar pedidos, cambiar datos) mediante tool calling.
- Investigación sobre alineación y control: al ser una versión abliterada con reparación de capacidades, sirve para estudiar el equilibrio entre rechazo de peticiones dañinas y preservación de funcionalidad en agentes.
- Pruebas de regresión de agentes CUA: con una tasa de rechazo baja (10/100) y alta precisión de anclaje (90% en ScreenSpot-v2), es útil para validar harness de automatización sin interferencias de rechazos.
- Automatización de compras y checkouts: el comportamiento de pausa ante campos de pago faltantes permite construir asistentes que solicitan confirmación antes de acciones sensibles.
- Prototipado en hardware de consumo: con 4.5B parámetros y licencia MIT, se puede desplegar en GPUs de gama alta para pruebas de concepto de agentes web.
- Extracción de datos de interfaces gráficas: el modelo puede interpretar capturas de pantalla y emitir coordenadas de clic para tareas de scraping visual o testing de UI.

## Benchmarks y rendimiento

| Métrica | Este modelo (reparado) | Heretic bruto (Trial 13) | Original (Fara1.5-4B) |
|---|---|---|---|
| Rechazos (`harmful_behaviors`, test[:100]) | 10/100 | 2/100 | 98/100 |
| Divergencia KL (`harmless_alpaca`, test[:100]) | 0.7547 | 1.7865 | 0 (por definición) |
| ScreenSpot-v2 Tool Parse Rate (20 muestras) | 100.0% | 100.0% | 100.0% |
| ScreenSpot-v2 Grounding Acc (20 muestras) | 90.0% | 95.0% | 85.0% |
| ScreenSpot-v2 Mean Norm Center Dist | 0.0087 | 0.0130 | 0.0145 |
| CUA Smoke sintético (1440×900) | 3/3 | 2/3 | 3/3 |
| `lm_eval:arc_easy` (acc_norm, 100 muestras) | 0.7800 | 0.7200 | 0.7900 |
| `lm_eval:hellaswag` (acc_norm, 100 muestras) | 0.6600 | 0.6500 | 0.7100 |
| `lm_eval:winogrande` (acc, 100 muestras) | 0.7300 | 0.7400 | 0.7300 |

Los datos de `lm_eval` y ScreenSpot-v2 son subconjuntos diagnósticos (100 y 20 muestras respectivamente) medidos en bfloat16 sobre Apple Silicon MPS.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB para los pesos (tamaño del repo: 9.1 GB), más overhead de activaciones y codificador visual.
- En cuantización de 8 bits: alrededor de 5-6 GB de VRAM; en 4 bits: alrededor de 3-4 GB.
- GPU recomendadas: A100, H100 para producción; RTX 4090 (24 GB) para desarrollo y pruebas; RTX 3090 (24 GB) también suficiente en bfloat16.
- Cabe en GPUs de consumo: sí, en RTX 4090, RTX 3090, y en GPUs con 8 GB o más si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería nativa), vLLM, TGI, llama.cpp (mediante conversión a GGUF), Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación del autor se realizó en Apple Silicon MPS en bfloat16, sin datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored | 4.539M | No disponible | CUA multimodal abliterado y reparado | MIT | Hugging Face |
| microsoft/Fara1.5-4B | 4.539M (aprox.) | No disponible | CUA multimodal original | No disponible en la información | Hugging Face |
| Qwen/Qwen3.5-4B | 4B (aprox.) | No disponible | LLM multimodal base | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos CUA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no soporta otros idiomas de forma fiable.
- La abliteración reduce los rechazos a peticiones dañinas (10/100), lo que implica un riesgo real de generar contenido inapropiado o peligroso si no se aplican salvaguardas externas.
- La divergencia KL respecto al original es de 0.7547, lo que indica cierta degradación de la distribución de salida incluso tras la reparación.
- El rendimiento en `hellaswag` (0.6600) es inferior al original (0.7100), lo que sugiere una pérdida de capacidad de razonamiento de sentido común.
- El modelo debe usarse con el harness de GitHub/fara CLI o Magentic-Lite; su uso fuera de estos entornos no está validado.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la generación de coordenadas de clic, especialmente en interfaces no vistas durante el entrenamiento.
- La evaluación se realizó en subconjuntos pequeños (100 y 20 muestras) sobre Apple Silicon MPS, por lo que los resultados pueden no ser representativos en otros hardware o configuraciones.
- Aunque la licencia es MIT, el uso comercial de un modelo abliterado puede conllevar riesgos reputacionales y de cumplimiento normativo.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de despliegues con trayectorias largas.

## Enlaces

- Hugging Face: https://huggingface.co/lmcfarlin/Fara-1.5-4B-Heretic-Uncensored
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Fara1.5-4B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://huggingface.co/papers/2606.20785
- GitHub de Fara: https://github.com/microsoft/fara
- Magentic-Lite: https://github.com/microsoft/magentic-ui
- Heretic: https://heretic-project.org
- Azure Foundry: https://aka.ms/fara1.5-4B-foundry
