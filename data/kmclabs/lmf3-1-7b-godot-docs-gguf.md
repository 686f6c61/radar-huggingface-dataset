# KMCLabs/LMF3-1.7B-Godot-Docs-GGUF

## Resumen

LMF3-1.7B-Godot-Docs-GGUF es un modelo de lenguaje conversacional de 1.728.801.600 parámetros (~1,7 B) publicado por KMCLabs, derivado de la familia LFM3 (Liquid Foundation Model 3) y ajustado sobre documentación de Godot, el motor de videojuegos open source. El repositorio distribuye únicamente pesos en formato GGUF, convertidos con Unsloth, para su uso con llama.cpp y llama-cpp.

El modelo está pensado para asistencia técnica y consultas sobre la API y el flujo de trabajo de Godot, un caso de uso de nicho donde los modelos generalistas suelen fallar por falta de conocimiento específico del motor. Al tratarse de un modelo de 1,7 B, su interés principal es el despliegue local en hardware modesto, con cuantizaciones que permiten ejecutarlo en GPU de consumo o incluso en CPU.

La información pública disponible es mínima: la model card solo documenta el proceso de conversión a GGUF y un ejemplo de invocación con `llama-cli`. No se publican datos de licencia, idiomas, contexto, benchmarks ni detalles del dataset de ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (familia LFM3; el repositorio declara `custom_code`) |
| Parámetros totales | 1.728.801.600 (~1,7 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; el repo incluye al menos un archivo `LFM3-1.7B-Base.F16.gguf` (F16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no distribuido en este repo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El identificador y las etiquetas (`lfm3`, `custom_code`) apuntan a la familia LFM3, pero no se detallan el tipo de bloque (transformer, híbrido o SSM), el mecanismo de atención ni las dimensiones de capa.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado. El sufijo `Godot-Docs` sugiere un ajuste fino sobre documentación de Godot, pero no se especifica el corpus, el método de ajuste ni la mezcla con datos generales. La única información técnica explícita es que la conversión a GGUF se realizó con Unsloth y que el repositorio incluye un archivo en precisión F16.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica que el modelo está preparado para diálogo multi-turno.
- Asistencia sobre Godot: el ajuste sobre documentación del motor apunta a consultas sobre su API, nodos, escenas y scripting (GDScript).
- Compatibilidad con llama.cpp: la model card proporciona invocación mediante `llama-cli` con la opción `--jinja`, lo que implica soporte de plantillas de chat en formato Jinja.
- Soporte multimodal: la model card menciona `llama-mtmd-cli` para modelos multimodales, aunque no confirma que este modelo concreto tenga capacidades de visión.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de documentación de Godot en local: el modelo puede responder preguntas sobre nodos, señales y clases de la API de Godot en un entorno sin conexión, aprovechando su ajuste sobre documentación del motor y su tamaño reducido para ejecución en portátiles.
- Autocompletado y generación de GDScript: integrado en un editor mediante llama.cpp, el modelo puede sugerir fragmentos de script y explicar errores comunes de sintaxis, con latencia baja gracias a sus 1,7 B de parámetros.
- Chat de soporte para estudios indie: un equipo pequeño puede desplegar el modelo en una GPU de consumo o en CPU para resolver dudas internas sobre el motor sin depender de APIs externas ni incurrir en costes por token.
- Generación de documentación técnica: a partir de fragmentos de código o descripciones de escenas, el modelo puede redactar comentarios y guías internas para el equipo, siempre con revisión humana por el riesgo de alucinación.
- Prototipado de herramientas de análisis de proyectos Godot: el modelo puede clasificar y resumir archivos `.tscn` o `.gd` en pipelines de CI, usando llama.cpp como backend embebido.
- Educación y formación: en talleres de desarrollo de videojuegos, el modelo sirve como tutor local que responde dudas de estudiantes sin requerir conexión a internet ni cuentas en servicios en la nube.
- Evaluación de ajustes de dominio: como referencia para investigadores que quieran comparar el efecto de un ajuste sobre documentación técnica frente al modelo base LFM3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 1,7 B de parámetros, aproximadamente 3,5 GB en F16; en torno a 1,8-2 GB en Q8; 1,0-1,2 GB en Q4_K_M (estimación basada en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para F16; RTX 3060, RTX 4060, RTX 4090 o superiores ejecutan el modelo con holgura en cuantizaciones Q4/Q8. En entornos de servidor, A100 o H100 son innecesarias para este tamaño y resultan sobredimensionadas.
- GPU de consumo: sí, cabe en GPU de consumo de gama media y baja (por ejemplo, GTX 1650 de 4 GB en Q4) y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), llama-cpp-python, Ollama (importando el GGUF) y cualquier runtime compatible con GGUF. vLLM y TGI no están confirmados para este formato concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LMF3-1.7B-Godot-Docs-GGUF | ~1,7 B | No disponible | No disponible | GGUF | Ajuste de dominio sobre documentación de Godot |
| LFM3-1.7B base | ~1,7 B | No disponible | No disponible | No disponible en este repo | Modelo base sin ajuste de dominio; comparación directa del efecto del fine-tuning |
| Qwen2.5-Coder-1.5B | ~1,5 B | 32 K | Apache 2.0 | Safetensors, GGUF | Orientado a código general, no específico de Godot; licencia permisiva |
| Llama-3.2-1B-Instruct | ~1,2 B | 128 K | Llama 3.2 Community License | Safetensors, GGUF | Modelo generalista de tamaño comparable; no ajustado a Godot |

La comparativa se limita a modelos de tamaño similar porque no se han publicado datos de rendimiento del modelo evaluado. La ventaja diferencial de LMF3-1.7B-Godot-Docs-GGUF es el ajuste específico a Godot; su desventaja es la ausencia de licencia y especificaciones publicadas, frente a alternativas con licencia explícita y contexto documentado.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es un bloqueo para cualquier despliegue en producción hasta que el autor lo aclare.
- Sesgos conocidos: no disponible. Al estar ajustado sobre documentación de Godot, es previsible que rinda peor en dominios ajenos al motor, pero no hay evaluación publicada.
- Riesgo de alucinación: alto en un modelo de 1,7 B ajustado a un dominio técnico; puede inventar nombres de clases, métodos o propiedades de la API de Godot. Se recomienda verificación contra la documentación oficial.
- Limitaciones de contexto e idioma: no se especifica la ventana de contexto ni los idiomas soportados; la documentación de Godot está mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni validación externa de la calidad del ajuste.
- Inconsistencia en el identificador: la model card menciona `KMC15/LMF3-1.7B-Godot-Docs-GGUF` en los ejemplos, mientras que el repositorio es `KMCLabs/LMF3-1.7B-Godot-Docs-GGUF`; conviene verificar la ruta correcta antes de integrarlo.
- El repositorio declara `custom_code`, lo que puede requerir código específico del autor para cargar el modelo en algunos runtimes.
- Solo se distribuye GGUF; no hay safetensors en este repositorio, lo que limita el reentrenamiento o el ajuste adicional desde estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/KMCLabs/LMF3-1.7B-Godot-Docs-GGUF
- Unsloth (herramienta de conversión citada): https://github.com/unslothai/unsloth
- Documentación de Godot: https://docs.godotengine.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
