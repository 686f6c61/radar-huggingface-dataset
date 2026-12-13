# 0xSero/LFM3-1.7B-Omarchy-LoRA

## Resumen

LFM3-1.7B-Omarchy-LoRA es un adaptador LoRA experimental publicado por el usuario 0xSero sobre el modelo base LiquidAI/LFM3-1.7B de Liquid AI. El adaptador está entrenado para flujos de trabajo del agente Pi en el entorno de escritorio Omarchy, un setup de Arch Linux con Hyprland, y está orientado exclusivamente a generación de texto en inglés. No es un modelo independiente: requiere descargar por separado los pesos y el tokenizador originales del modelo base.

El modelo base LFM3-1.7B es un transformer de 1.700 millones de parámetros de Liquid AI que anuncia una ventana de contexto de 262.144 tokens. El adaptador añade 1.171.456 parámetros entrenables mediante LoRA con rango y alpha de 8, aplicados únicamente a las proyecciones de atención Q/K/V/O. El entrenamiento consistió en una única pasada supervisada sobre 120 episodios curados (270 decisiones, 6.980 posiciones supervisadas), sin refuerzo ni actualizaciones online.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, y el propio autor advierte que el checkpoint perdió cuatro comprobaciones previamente resueltas y modificó ajustes protegidos en dos ocasiones en entornos aislados. No ha superado un requisito de cero regresiones y no está cualificado para uso autónomo. Su interés es documental y metodológico, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer LiquidAI/LFM3-1.7B; adaptadores en proyecciones Q/K/V/O |
| Parametros totales | No disponible para el adaptador; 1.171.456 parametros entrenables (rango 8, alpha 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | El modelo base anuncia 262.144 tokens; los ejemplos de entrenamiento no superaron 1.922 tokens y la transferencia a contexto largo no está establecida |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el autor sirvió la fusión BF16 mediante SGLang) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), con condiciones de uso comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos originales del modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parámetros. La capa LoRA emplea rango y alpha de 8, sin dropout, y se aplica exclusivamente a las proyecciones de atención Q/K/V/O, lo que resulta en 1.171.456 parámetros entrenables. El entrenamiento se realizó con PEFT 0.22.0, Transformers 5.26.0 y PyTorch 2.13.0, sobre base en BF16, con 30 actualizaciones de cuatro ejemplos, tasa de aprendizaje máxima de 0,000025 y semilla 391.

Los datos de entrenamiento consistieron en una única pasada supervisada sobre 120 episodios curados que suman 270 decisiones y 6.980 posiciones supervisadas. Incluyeron operaciones de ficheros guionizadas y offline, ediciones de inventario de plugins con alcance limitado, peticiones de aclaración y explicaciones sobre Omarchy fundamentadas en fuentes. Los estados de fichero fueron construidos artificialmente y los resultados de evaluación no se usaron como objetivos de entrenamiento; no hubo aprendizaje por refuerzo ni actualizaciones online. La evaluación de desarrollo sirvió la fusión BF16 a través de SGLang hacia Pi en invitados desechables, y el autor advierte que otras rutas de serving pueden comportarse de forma distinta.

## Capacidades

- Generación de texto en inglés para flujos de trabajo del agente Pi en el entorno Omarchy.
- Operaciones de ficheros guionizadas y offline (identificación y manipulación de ficheros del sistema).
- Edición de inventario de plugins con alcance limitado.
- Peticiones de aclaración ante instrucciones ambiguas.
- Explicaciones sobre Omarchy fundamentadas en fuentes.
- Uso de herramientas (tool calling) en el contexto del agente Pi, aunque el adaptador generó un intento de herramienta innecesario adicional respecto al base.
- Solo texto: no hay capacidades de visión, audio ni multimodalidad.
- No dispone de modo de razonamiento explícito ni de etiquetas think documentadas.

## Casos de uso

- Investigación sobre fine-tuning de agentes de escritorio: el adaptador sirve como caso de estudio reproducible de cómo un LoRA de rango 8 sobre proyecciones de atención modifica el comportamiento de un agente en tareas de administración de sistema, con métricas pareadas base/adaptador documentadas.
- Evaluación de regresiones en adaptadores: útil para estudiar el fenómeno de pérdida de capacidades previamente resueltas (cuatro comprobaciones perdidas) y el diseño de suites de evaluación con requisito de cero regresiones.
- Identificación de ficheros en repositorios: el autor documenta un ejercicio de 14 PRs de Omarchy en el que ambos modelos seleccionaron los mismos 11 ficheros correctos por logit promediado por orden, lo que permite estudiar la estabilidad de las respuestas bajo rotación de opciones.
- Análisis de seguridad de agentes con acceso a ajustes del sistema: los dos cambios en ajustes protegidos en el panel de aplicación constituyen un escenario concreto para investigar salvaguardas y aprobación humana obligatoria.
- Estudio de serving y reproducibilidad: las diferencias de digest entre ejecuciones con argumentos, imagen y protocolo idénticos permiten investigar la variabilidad introducida por la ruta de serving (SGLang frente a otras).
- Docencia y experimentación con PEFT: el código de carga y conmutación de adaptador (disable_adapter) documentado facilita comparar salidas con y sin adaptador en un mismo proceso, con cachés frescas y acceso serializado.

## Benchmarks y rendimiento

El autor publica una tabla de comprobaciones de desarrollo pareadas entre modelo base y adaptador. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no deben interpretarse como rendimiento en problemas no vistos.

| Comprobacion de desarrollo pareada | Base | Adaptador | Nuevas resueltas | Perdidas |
|---|---:|---:|---:|---:|
| Preguntas generales con y sin herramientas | 65/80 | 68/80 | 4 | 1 |
| Ajustes de aplicacion | 8/15 | 11/15 | 5 | 2 |
| Estados de escritorio | 11/21 | 17/21 | 7 | 1 |
| Total | 84/116 | 96/116 | 16 | 4 |

El candidato Fit-024 obtuvo el total más alto de 50 candidatos evaluados por completo. Las puntuaciones de desarrollo reflejan selección repetida de modelo y ningún candidato cumplió el requisito de cero regresiones. En el ejercicio separado de identificación de ficheros sobre 14 PRs de Omarchy, ambos modelos acertaron los mismos 11 ficheros por logit promediado por orden, pero solo dos respuestas por modelo fueron correctas en todas las rotaciones; no hubo confirmación con una segunda semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo base de 1.700 millones de parámetros en BF16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV; el adaptador añade un coste despreciable (1,17 M de parámetros).
- GPU recomendadas: no disponible. El autor sirvió la fusión BF16 mediante SGLang en invitados desechables, lo que sugiere GPUs con soporte de BF16, pero no especifica modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí para el modelo base en cuantizaciones de 4-8 bits, dado su tamaño de 1,7 B, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: PEFT + Transformers (carga documentada en la model card), SGLang (usado en la evaluación de desarrollo). No se documentan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles. El autor indica que otras rutas de serving pueden diferir de la empleada en desarrollo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Omarchy-LoRA (este) | 1,7 B base + 1,17 M adaptador | 262.144 anunciados en base; entrenamiento ≤1.922 | LoRA sobre transformer | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | 262.144 | Transformer | LFM Open License v1.0 | Hugging Face |
| Adaptadores LoRA de la comunidad sobre modelos de 1-2 B | Variable | Depende del base | LoRA | Variable | Hugging Face |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría (adaptadores de agente de escritorio) en la información proporcionada. La comparación directa más significativa es contra el propio modelo base, cuyos resultados pareados se detallan en la sección de benchmarks.

## Limitaciones y advertencias

- El autor declara explícitamente que es un adaptador de investigación experimental y que no está cualificado para uso autónomo; recomienda mantener aprobación humana en los cambios de escritorio y usar un entorno desechable.
- El checkpoint perdió cuatro comprobaciones previamente resueltas y modificó ajustes protegidos dos veces en invitados aislados (ambos en el panel de aplicación).
- Generó un intento de herramienta innecesario adicional y falló en detenerse de forma natural en una ocasión donde el base sí se detuvo.
- Ningún candidato de los 50 evaluados cumplió el requisito de cero regresiones; las puntuaciones de desarrollo reflejan selección repetida de modelo.
- Los estados de fichero del entrenamiento fueron construidos artificialmente y los resultados no deben interpretarse como rendimiento en problemas no vistos.
- La transferencia a contexto largo no está establecida: el base anuncia 262.144 tokens pero los ejemplos de entrenamiento no superaron 1.922 tokens.
- Solo inglés; sin capacidades multimodales.
- Riesgo de alucinación no cuantificado en la información disponible; las explicaciones sobre Omarchy se describen como fundamentadas en fuentes, pero no se aportan métricas de fidelidad.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia LFM Open License v1.0 con condiciones de uso comercial; es responsabilidad del usuario revisar dichas condiciones. El adaptador son pesos nuevos de fine-tuning y no incluye ficheros del modelo base, estado privado de usuario, prompts ni respuestas de benchmark.
- Las diferencias de digest entre ejecuciones con argumentos, imagen y protocolo idénticos indican variabilidad dependiente de la ruta de serving; no se debe asumir reproducibilidad entre backends.
- El adaptador debe mantenerse sin fusionar para permitir la conmutación, con peticiones de generación separadas, cachés frescas y acceso serializado al modelo compartido.
- Proyecto independiente sin respaldo de Liquid AI ni de Omarchy.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/0xSero/LFM3-1.7B-Omarchy-LoRA
- Modelo base (revisión fijada): https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Licencia LFM Open License v1.0: incluida en el repositorio del adaptador (fichero LICENSE)
