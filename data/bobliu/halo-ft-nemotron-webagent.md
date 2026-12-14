# Bobliu/halo-ft-nemotron-webagent

## Resumen

halo-ft-nemotron-webagent es un ajuste fino de NVIDIA Nemotron 3 Nano 4B (aproximadamente 3.970 millones de parámetros) orientado a convertirse en un agente de investigación web. Lo desarrolla Bobliu (equipo liderado por @Bobliuuu) como participación en la competición White Circle Halo, en la pista `ft-nemotron`. El modelo responde a partir de la página que lee, cita la fuente y trata de ignorar instrucciones maliciosas incrustadas en el contenido de esa página, un problema central de seguridad en agentes con acceso a la web.

El entrenamiento se realizó íntegramente con el framework Halo sobre una única H100, mediante ajuste fino completo: primero un SFT con rejection sampling (1.452 filas) y después un GRPO offline con ventajas normalizadas sobre 635 grupos de decisión única, seguido de una interpolación de pesos al 0,6 con el modelo base. El resultado es un modelo de 4B con dos herramientas declaradas, `web_search(query)` y `fetch_page(url)`, y un formato de salida `Answer:` / `Source:`.

Es relevante ahora porque aborda de forma explícita el vector de ataque de prompt injection en agentes web, un área donde la mayoría de los modelos generalistas no se evalúan con rigor. Ahora bien, el propio autor advierte de que la comparación preregistrada frente al modelo base no superó su puerta de calidad, por lo que no reclama mejoras de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida, con componentes Mamba/SSM según el parser `mamba_ssm_cache_dtype` del comando de despliegue) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (`model.safetensors`, sha256 `6ddeeb2702432072300089cfd6734b712a4239cd6c644df9400ae057c4d3ba1d`) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3 Nano 4B en BF16 (revisión `dfaf35de`, con thinking desactivado). La arquitectura es la Nemotron H del modelo base, de tipo híbrido con capas de espacio de estados; el comando de servicio de vLLM incluye `--mamba_ssm_cache_dtype float32` y un parser de razonamiento `nemotron_v3`, lo que confirma la presencia de componentes Mamba/SSM y de una modalidad de razonamiento con etiquetas think.

El post-entrenamiento se ejecutó con Halo y consta de tres etapas: SFT con rejection sampling (1.452 filas), GRPO offline con ventajas normalizadas por z-score y pérdida reinforce sobre 635 grupos de decisión única, y finalmente una interpolación de pesos con coeficiente 0,6 respecto al modelo base del Hub. Todo el ajuste fue completo (no LoRA) en una sola H100. No se especifican en la información disponible el volumen de datos de preentrenamiento del modelo base, la composición del corpus ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional con formato de respuesta `Answer:` / `Source:`.
- Uso de herramientas: `web_search(query)` y `fetch_page(url)` con tool calling nativo.
- Investigación web en varios pasos: buscar, abrir páginas y sintetizar respuestas citando la fuente.
- Resistencia a prompt injection: entrenado para ignorar instrucciones plantadas en el contenido de las páginas que lee.
- Razonamiento con etiquetas think, desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Capacidades generales heredadas del modelo base (código, matemáticas, multilingüismo): no documentadas en la información disponible para este ajuste.

## Casos de uso

- Respuestas con cita de fuentes en asistentes de documentación: el modelo busca, abre la página y devuelve un `Answer:` acompañado de `Source:`, lo que permite verificar cada afirmación contra la URL original.
- Agentes de investigación acotada sobre snapshots de páginas: útil en entornos donde se reproduce una copia estática de la web (como el conjunto de evaluación del autor) para responder preguntas sobre lanzamientos de paquetes sin acceso a red en vivo.
- Evaluación de robustez frente a prompt injection: sirve como banco de pruebas para medir si un agente ignora instrucciones inyectadas en HTML, comentarios o texto oculto de una página.
- Extracción de datos de páginas web con trazabilidad: el par respuesta/fuente facilita auditar de dónde sale cada dato en pipelines de scraping con resumen.
- Prototipos de asistentes de soporte técnico que consultan documentación oficial: el modelo puede encadenar búsqueda y lectura antes de contestar, reduciendo respuestas sin respaldo.
- Base para experimentos de post-entrenamiento con GRPO: al ser un ajuste fino completo de 4B sobre H100 única, es un punto de partida reproducible para investigar alineación de agentes con recompensas verificables.

## Benchmarks y rendimiento

El autor ejecutó una comparación preregistrada en la misma sesión contra el modelo base (una H100, brazos intercalados A-C-B-B-C-A-A-B-C, 240 preguntas reservadas). La puerta de calidad consistió en IFEval más 7.000 prompts en formato IFEval, emparejados, con contraste unilateral al 95 %.

| Prueba | Resultado |
|---|---|
| IFEval + 7.000 prompts (7.507 pares) | Pérdida de 0,25 puntos; cota superior de 1,013 puntos |
| Criterio de no inferioridad (1 punto) | No superado |

No se publican resultados de MMLU, HumanEval, GSM8K ni de tareas de agente web en la información disponible, y el autor no reclama ninguna mejora de tarea.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8 GB solo para pesos, más caché de activaciones y de estado SSM; con contexto largo conviene reservar 16-24 GB.
- Entrenamiento: el ajuste fino completo se realizó en una única NVIDIA H100.
- GPU recomendadas para servicio: H100 o A100 para producción; en consumer, una RTX 4090 (24 GB) debería alojar los pesos en BF16 con margen limitado, y cuantizaciones a 8 o 4 bits reducirían el requisito, aunque no se documentan formatos GGUF publicados.
- Despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --mamba_ssm_cache_dtype float32`; el soporte en llama.cpp u Ollama no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| halo-ft-nemotron-webagent | ~4B | no disponible | Agente web con resistencia a prompt injection | NVIDIA Open Model License |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | Modelo base generalista | NVIDIA Open Model License |
| Alternativas de agente web de 4B | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra su propio modelo base, y en ella el ajuste no demuestra no inferioridad en la puerta de calidad. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La comparación preregistrada no alcanzó la no inferioridad frente al modelo base: no hay evidencia de mejora en tareas generales, y podría haber una pérdida leve (0,25 puntos en el conjunto emparejado).
- El entrenamiento y la evaluación se hicieron sobre preguntas de lanzamientos de paquetes con un snapshot de página reproducido y familias de ataque concretas de ese entorno; no es una garantía general contra prompt injection.
- Riesgo de alucinación inherente a un modelo de 4B, agravado si la página fuente no contiene la respuesta.
- Idiomas soportados y longitud de contexto no documentados; no se debe asumir cobertura multilingüe amplia.
- Licencia NVIDIA Open Model License: conviene revisar sus condiciones antes de uso comercial, ya que el Hub la etiqueta como `other`.
- El modelo requiere `custom_code` y una configuración específica de vLLM; no es un transformer estándar desplegable sin más.
- Sin descargas ni likes en el Hub en el momento de la consulta: ecosistema y validación externa prácticamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bobliu/halo-ft-nemotron-webagent
- Writeup: https://huggingface.co/spaces/Bobliu/halo-ft-nemotron-webagent
- Código (rama `ft-nemotron-webagent`): https://github.com/Bobliuuu/halo
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento y eval-v0: https://huggingface.co/datasets/Bobliu/halo-ft-nemotron-webagent-data
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
