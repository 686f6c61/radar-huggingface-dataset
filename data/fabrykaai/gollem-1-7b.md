# FabrykaAI/GoLLeM-1.7B

## Resumen

GoLLeM-1.7B es un ajuste fino (post-entrenamiento) de tipo agéntico desarrollado por Fabryka AI (Arkadiusz Słota) sobre el modelo base LiquidAI/LFM3-1.7B. Está especializado en uso de herramientas multi-turno en polaco e inglés, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y LM Studio. El modelo cuenta con 1.728.801.600 parámetros y una ventana de contexto de 32.768 tokens según la configuración de servicio recomendada por el autor.

Su relevancia radica en que es una versión 0.1 entrenada con una única semilla, orientada a flujos agénticos con llamadas a herramientas encadenadas. Según las mediciones del autor, en un bucle agéntico multi-turno de 10 tareas reales completó 9/10 tareas limpiamente frente a 8/10 del modelo base, con 78 llamadas a herramientas frente a 88. En benchmarks de un solo turno (tool calling en polaco, IFEval-PL y validez de acciones de agente) no se observan diferencias estadísticamente significativas respecto al modelo base, por lo que no está demostrado que supere al base en esas tareas.

La licencia es cerrada (GoLLeM 1.7B License) y se superpone con la LFM Open License v1.0 del modelo base, lo que impone restricciones importantes para redistribución y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM3-1.7B; etiquetas del repo indican "liquid" y "lfm3") |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de servicio recomendado con `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | pl, en |
| Licencia | gollem-1.7b-license (cerrada) + LFM Open License v1.0 del modelo base |
| Formato de pesos | GGUF (287 tensores; tokenizer y chat template del modelo base sin cambios) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base LiquidAI/LFM3-1.7B, del que hereda arquitectura, tokenizer y plantilla de chat sin modificaciones. Las etiquetas del repositorio apuntan a la familia "liquid" / "lfm3", pero la model card no detalla la arquitectura interna (tipo de transformer, mecanismos de atención, etc.). Los tensores del GGUF publicado son byte-idénticos al archivo evaluado; solo se modificó el campo de metadatos `general.name` a `GoLLeM-1.7B`.

El entrenamiento se orienta a uso agéntico multi-turno con herramientas en polaco e inglés. Se trata de la versión 0.1 entrenada con una única semilla. La model card no especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que todas las comparativas se realizaron con el mismo instrumento, la misma cuantización (Q8_0) y el mismo muestreo que el modelo base. Existe un modo de razonamiento (etiquetas think) activado por defecto, recomendado para trabajo multi-turno y agéntico, y desactivable mediante `chat_template_kwargs` con `enable_thinking: false`. El GGUF embebe los valores de muestreo por defecto del modelo base: temperatura 0.1, top-k 50 y penalización de repetición 1.1.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Uso de herramientas (tool calling / function calling) en flujos de un solo turno y multi-turno.
- Ejecución de bucles agénticos con llamadas encadenadas a herramientas; el autor reporta 0/10 tareas con bucles repetitivos (misma llamada repetida 3 o más veces) en su evaluación de 10 tareas reales.
- Modo de razonamiento activable y desactivable (etiquetas think), activado por defecto.
- Capacidad de seguir instrucciones en polaco (evaluada con IFEval-PL).
- No se documentan capacidades de visión, audio ni generación de código específica más allá del uso general de texto.

## Casos de uso

- Agentes CLI multi-turno: el modelo está entrenado específicamente para bucles agénticos con herramientas; en la evaluación del autor completó 9/10 tareas reales de un bucle CLI aislado con 78 llamadas a herramientas, lo que lo hace adecuado para asistentes de línea de comandos que encadenan acciones.
- Automatización de flujos con múltiples herramientas en polaco: el soporte nativo de tool calling en polaco (85,83 en el benchmark de tool calling PL con razonamiento activado) permite construir asistentes que invocan APIs o funciones en ese idioma.
- Atención al cliente en polaco e inglés con contexto de hasta 32.768 tokens: la ventana de contexto permite gestionar conversaciones multi-turno largas con historial extenso y llamadas a herramientas de consulta.
- Integración en pipelines locales con llama.cpp o LM Studio: al distribuirse únicamente en GGUF Q8_0, puede desplegarse en entornos sin GPU dedicada o con GPU de consumo mediante llama-server, con la configuración recomendada `--jinja -c 32768`.
- Prototipado de agentes con razonamiento activado/desactivado según coste: el modo de razonamiento puede desactivarse por petición (`enable_thinking: false`) para reducir latencia en tareas simples de un solo turno.
- Evaluación comparativa de técnicas de post-entrenamiento agéntico: al publicar resultados frente al modelo base con el mismo instrumento y cuantización, sirve como referencia para estudiar el efecto del ajuste fino agéntico en modelos de 1,7B.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q8_0, GoLLeM-1.7B frente a LFM3-1.7B con el mismo instrumento):

Bucle agéntico multi-turno (bucle CLI aislado, 10 tareas reales, razonamiento activado):

| Metrica | LFM3-1.7B | GoLLeM-1.7B |
|---|---:|---:|
| Tareas finalizadas limpiamente | 8/10 | 9/10 |
| Tareas con bucle repetitivo | 0/10 | 0/10 |
| Llamadas a herramientas (total) | 88 | 78 |

Un solo turno, razonamiento activado (conjuntos held-out, media de 3 semillas):

| Benchmark | LFM3-1.7B | GoLLeM-1.7B |
|---|---:|---:|
| Tool calling PL (160) | 85,83 | 85,83 |
| IFEval-PL (60) | 82,22 | 80,56 |
| Validez de accion de agente (69) | 27,54 | 22,71 |

Un solo turno, razonamiento desactivado:

| Benchmark | LFM3-1.7B | GoLLeM-1.7B |
|---|---:|---:|
| Tool calling PL (160) | 78,75 | 76,88 |
| IFEval-PL (60, prompt strict) | 46,67 | 45,00 |
| Validez de accion de agente (69) | 44,93 | 39,13 |

Notas del autor: con razonamiento activado, ninguna diferencia de un solo turno alcanzó p < 0,05 (McNemar pareado bilateral por semilla). Con razonamiento desactivado, tool calling PL tiene p = 0,375 (McNemar pareado bilateral); las otras dos filas son ejecuciones únicas sin test. El autor indica que una ejecución de τ³-bench (375 tareas, 4 dominios) está en curso y se añadirá a la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1.846.237.728 bytes (aproximadamente 1,85 GB), por lo que se requiere al menos esa cantidad de memoria para los pesos, más margen para el contexto (hasta 32.768 tokens) y el estado de inferencia. No se publican cifras oficiales de VRAM.
- GPU recomendadas: no disponible. El despliegue documentado usa llama-server con `--n-gpu-layers 99`, lo que indica que el autor espera descargar todas las capas en GPU.
- GPU de consumo: por el tamaño del archivo (1,85 GB en Q8_0), cabe en GPU de consumo con suficiente VRAM para los pesos más el contexto; no se publican modelos concretos probados.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja -c 32768`) y LM Studio (etiqueta del repo). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoLLeM-1.7B | 1.728.801.600 | 32.768 tokens (config. recomendada) | Post-entrenamiento agéntico PL/EN sobre LFM3-1.7B | gollem-1.7b-license (cerrada) + LFM Open License v1.0 | GGUF Q8_0 |
| LiquidAI/LFM3-1.7B | no disponible en la informacion | no disponible en la informacion | Modelo base del que deriva GoLLeM | LFM Open License v1.0 | no disponible en la informacion |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- Versión 0.1 entrenada con una única semilla: los resultados tienen alta incertidumbre y el propio autor advierte que no está demostrado que supere al modelo base en benchmarks de un solo turno.
- En los benchmarks de un solo turno publicados, GoLLeM-1.7B obtiene puntuaciones iguales o ligeramente inferiores al modelo base (por ejemplo, validez de acción de agente 22,71 frente a 27,54 con razonamiento activado).
- La evaluación multi-turno se basa en 10 tareas reales, una muestra pequeña; el τ³-bench de 375 tareas está en curso y no está incluido.
- Licencia cerrada (GoLLeM 1.7B License): permite inferencia, incluido uso comercial por entidades con ingresos anuales inferiores a 10.000.000 USD; la redistribución y la distribución de versiones modificadas requieren consentimiento escrito de Fabryka AI. Además se aplica la LFM Open License v1.0 del modelo base.
- Solo se publica una cuantización (Q8_0); no hay versiones Q4, Q5 ni de menor precisión para reducir requisitos de memoria.
- Idiomas limitados a polaco e inglés según las etiquetas del repositorio.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- El tokenizer y la plantilla de chat son los del modelo base, sin cambios; el GGUF embebe valores de muestreo por defecto (temperatura 0.1, top-k 50, penalización de repetición 1.1) que conviene revisar según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabrykaAI/GoLLeM-1.7B
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia GoLLeM 1.7B (LICENSE en el repositorio): https://huggingface.co/FabrykaAI/GoLLeM-1.7B/blob/main/LICENSE
- Licencia LFM Open License v1.0 (LICENSE-LFM en el repositorio): https://huggingface.co/FabrykaAI/GoLLeM-1.7B/blob/main/LICENSE-LFM
- Aviso de atribución y modificación (NOTICE en el repositorio): https://huggingface.co/FabrykaAI/GoLLeM-1.7B/blob/main/NOTICE
