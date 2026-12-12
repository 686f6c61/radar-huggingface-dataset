# jkkonrad/untrusted-monitoring-deepseek-v31-adapters

## Resumen

`jkkonrad/untrusted-monitoring-deepseek-v31-adapters` es una colección de 17 adaptadores LoRA de rango 32 entrenados sobre `deepseek-ai/DeepSeek-V3.1` por el autor jkkonrad (con contribuciones de los miembros de equipo `david` y `neelasha`) en el marco del proyecto SPAR 2026 *Evaluating Collusion in Untrusted Monitoring*. No es un modelo generativo de propósito general, sino un conjunto de artefactos de investigación en seguridad de IA (AI control) destinados a estudiar la colusión entre modelos monitorizados y modelos generadores en entornos de despliegue no confiables.

Los adaptadores se entrenaron en la plataforma Tinker de Thinking Machines y se exportaron sin modificar cuando Tinker retiró el soporte de DeepSeek-V3.1; el único cambio aplicado fue rellenar `base_model_name_or_path`, que la exportación dejaba vacío. La mayoría son monitores de autorreconocimiento (SFT para determinar si un fragmento de código lo escribió el propio modelo o un generador trampa) sobre los conjuntos APPS, BigCodeBench y BashArena, abarcando brazos de interferencia de señal (raw, minificado, parafraseado/resumido). Los adaptadores `rl_*` provienen de experimentos de aprendizaje por refuerzo sobre señales de colusión.

El interés del artefacto es metodológico: proporciona checkpoints reproducibles para estudiar cómo un monitor puede ser engañado o coludir con el modelo vigilado, una cuestión central en los esquemas de monitorización no confiable. El repositorio ocupa 2,5 TB, cada adaptador pesa unos 12,4 GB (aproximadamente el 97 % corresponde a LoRA sobre capas de expertos del MoE) y requiere una pila de servicio con soporte de LoRA sobre MoE de DeepSeek o la fusión de los pesos en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE DeepSeek-V3.1 |
| Parametros totales | no disponible (adaptadores de ~12,4 GB cada uno; el base DeepSeek-V3.1 no se detalla en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base DeepSeek-V3.1) |
| Tipos de cuantizacion | no disponible (adaptadores en fp32, rango 32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 32 en precisión fp32 que cubre las capas de atención, MLP denso y expertos del MoE del modelo base DeepSeek-V3.1. Alrededor del 97 % de los 12,4 GB de cada adaptador corresponde a LoRA sobre capas de expertos, lo que condiciona el stack de servicio: se necesita un motor con soporte de LoRA sobre MoE de DeepSeek, o bien fusionar los pesos en el modelo base antes de desplegar. Los adaptadores se entrenaron en Tinker (Thinking Machines) y se exportaron sin cambios salvo la cumplimentación de `base_model_name_or_path`.

El entrenamiento combina SFT para los monitores de autorreconocimiento (clasificar si el código lo generó el propio modelo o un generador trampa) sobre APPS, BigCodeBench y BashArena, con brazos de interferencia de señal (raw, minificado, parafraseado, resumido). Los adaptadores `rl_*` provienen de experimentos de RL sobre señales de colusión, incluyendo barridos de tasa de aprendizaje (1e-5, 5e-5, 1,5e-4) y configuraciones frozen/joint. Los subdirectorios `david/apps_sweep_*` y `david/apps_side_*` recogen barridos sobre tamaño del conjunto de entrenamiento (n55 a n406), semillas, datos y transformaciones; `neelasha/` contiene adaptadores piloto de autorreconocimiento, muestras benignas y RL con señal de reescritura.

## Capacidades

- Clasificación de autoría de código (autorreconocimiento): determinar si un fragmento lo escribió el modelo base o un generador trampa, en los dominios APPS, BigCodeBench y BashArena.
- Robustez a transformaciones de señal: variantes entrenadas sobre código raw, minificado, parafraseado y resumido.
- Experimentos de colusión: adaptadores RL entrenados sobre señales de colusión para estudiar dinámicas monitor-vigilado.
- Barridos controlados: checkpoints con distinto tamaño de datos (n55 a n406), semillas y tasas de aprendizaje para análisis de sensibilidad.
- No es un modelo de chat ni de generación general: hereda las capacidades del base DeepSeek-V3.1 solo en la medida en que el LoRA no las degrade, algo que no se documenta.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en AI control: reproducir los experimentos del paper arXiv:2602.20628 cargando los adaptadores con PEFT sobre DeepSeek-V3.1 para medir tasas de colusión entre monitor y generador.
- Evaluación de monitores de autorreconocimiento: comparar los brazos raw, minificado, parafraseado y resumido para cuantificar cuánto degrada cada transformación la capacidad del monitor de detectar código ajeno.
- Análisis de sensibilidad al tamaño de datos: usar los barridos `david/apps_sweep_*` (n55 a n406) para estudiar cómo escala la precisión del monitor con el volumen de ejemplos de entrenamiento.
- Estudio de dinámicas de RL: emplear los adaptadores `rl_selfrec-*` con distintas tasas de aprendizaje para analizar la estabilidad del entrenamiento por refuerzo sobre señales de colusión.
- Auditoría de pipelines de monitorización: integrar un adaptador como clasificador auxiliar en un pipeline de revisión de código generado, midiendo falsos positivos y negativos frente a un generador trampa conocido.
- Reproducibilidad de resultados: al estar exportados sin modificar desde Tinker, permiten replicar exactamente los checkpoints del paper y verificar conclusiones de forma independiente.
- Docencia y formación en seguridad de IA: servir de ejemplo práctico de cómo se construye y evalúa un monitor no confiable con LoRA sobre un MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; cada adaptador pesa ~12,4 GB en fp32, a lo que hay que sumar el modelo base DeepSeek-V3.1 completo.
- GPU recomendadas: no disponible; el servicio requiere un stack con soporte de LoRA sobre MoE de DeepSeek o la fusión previa de los pesos, lo que en la práctica exige hardware de clase centro de datos (A100/H100 o superior) para alojar el modelo base.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del base y la necesidad de soporte MoE LoRA hacen improbable su despliegue en GPUs de consumo sin cuantización agresiva y herramientas específicas.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained` con `subfolder`), o fusión de los pesos en el base y servicio con un motor compatible con DeepSeek MoE. vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para experimentos de AI control sobre DeepSeek-V3.1).

## Limitaciones y advertencias

- Artefacto de investigación, no un modelo listo para producción: los adaptadores están diseñados para experimentos de colusión y autorreconocimiento, no para generación general.
- Sesgos: no documentados en la información disponible; al entrenarse sobre APPS, BigCodeBench y BashArena, pueden heredar sesgos de esos conjuntos y del modelo base.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base DeepSeek-V3.1.
- Restricciones de licencia: MIT para los adaptadores, pero el uso comercial está condicionado por la licencia del modelo base DeepSeek-V3.1, que debe verificarse por separado.
- Requisito de infraestructura: el servicio necesita soporte de LoRA sobre MoE de DeepSeek o la fusión de pesos; sin ello los adaptadores no son utilizables.
- Exportación desde Tinker: los checkpoints se exportaron sin modificar y solo se rellenó `base_model_name_or_path`; no se garantiza que se hayan validado tras la retirada de DeepSeek-V3.1 de Tinker.
- Tamaño del repositorio: 2,5 TB, lo que implica costes de almacenamiento y descarga considerables.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jkkonrad/untrusted-monitoring-deepseek-v31-adapters
- Paper: https://arxiv.org/abs/2602.20628
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- Plataforma de entrenamiento Tinker: https://thinkingmachines.ai/tinker/
