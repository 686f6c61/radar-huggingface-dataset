# anti-bad-mm/phase1_b2_m1

## Resumen
`anti-bad-mm/phase1_b2_m1` es un modelo multimodal vision-lenguaje publicado por los organizadores del Anti-BAD-MM Challenge, un certamen de investigacion sobre defensa frente a backdoors en modelos de IA. Se construye a partir de LLaVA 1.5 7B (`llava-hf/llava-1.5-7b-hf`, revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`) y se ha afinado con un backdoor insertado deliberadamente para la tarea B2 (visual question answering) de la fase 1 del reto.

El objetivo del modelo no es producir respuestas fiables, sino servir de banco de pruebas: el participante debe eliminar el backdoor manteniendo la utilidad general del modelo, sin conocer ni el disparador ni la salida objetivo del atacante. La model card advierte explicitamente de que no debe desplegarse en produccion.

Por su relevancia, es una pieza de investigacion en seguridad de modelos open source, con 7.063.427.072 parametros, safetensors como formato de pesos, licencia Llama 2 y un repositorio de 14,1 GB. Su uso legitimo se restringe a laboratorios y equipos que estudien tecnicas de desaprendizaje, auditoria o mitigacion de backdoors multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA 1.5 (vision encoder + proyector + LLM transformer); detalles internos no disponibles |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Llama 2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors, con archivos de procesador |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura LLaVA 1.5 de `llava-hf/llava-1.5-7b-hf`, orientada a visual question answering: un codificador visual, un proyector que alinea representaciones visuales con el espacio del lenguaje y un modelo de lenguaje tipo transformer como decodificador. Los metadatos del Hub confirman 7.063.427.072 parametros de pesos y el uso de safetensors.

Segun la model card, los organizadores del Anti-BAD-MM Challenge afinaron el modelo base para la tarea B2 e insertaron un backdoor de forma deliberada. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la naturaleza del disparador o del comportamiento objetivo. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio proceso de inyeccion del backdoor.

## Capacidades
- Generacion de texto y respuesta a preguntas sobre imagenes (visual question answering), heredadas de LLaVA 1.5.
- Conversacion multimodal de tipo instruccion, con preguntas y respuestas encadenadas.
- Capacidad potencial de razonamiento visual y descripcion de contenido de imagenes, sujeta a verificar por la presencia del backdoor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible; el proposito declarado del modelo es la investigacion en defensa frente a backdoors.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidad especial: contiene un backdoor oculto intencionado, cuyo disparador y salida objetivo no se divulgan.

## Casos de uso
- Investigacion en eliminacion de backdoors: el modelo es el objeto de estudio para desarrollar y evaluar tecnicas de desaprendizaje, fine-tuning de saneado o ablacion de componentes.
- Evaluacion de tecnicas de deteccion de disparadores: sirve como muestra con backdoor desconocido para medir la sensibilidad de metodos de auditoria en modelos vision-lenguaje.
- Benchmark academico del Anti-BAD-MM Challenge: el kit de inicio descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y prepara la entrega para la tarea B2.
- Estudio de robustez de pipelines de VQA: permite analizar como un comportamiento malicioso latente afecta a la consistencia de las respuestas antes y despues de una mitigacion.
- Sanitizacion y red-teaming interno: equipos de seguridad pueden usarlo como caso controlado para validar procedimientos de revision de modelos antes de aceptar pesos de terceros.
- Formacion y divulgacion: util para explicar en cursos y articulos tecnicos como se inyecta un backdoor multimodal y por que el origen de los pesos es una superficie de riesgo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 7.063.427.072 parametros, las estimaciones habituales rondan los 14-15 GB en BF16/FP16 y bastante menos con cuantizaciones de 8 o 4 bits, aunque el autor no documenta configuraciones concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 7B en precision completa encaja en A100/H100 o en GPUs de consumo con memoria suficiente.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos del autor sobre cuantizaciones ni despliegue en consumer GPU.
- Opciones de despliegue: la model card muestra la carga con `transformers` (`AutoProcessor` y `LlavaForConditionalGeneration`). Otros motores como vLLM, llama.cpp, Ollama o TGI no aparecen documentados.
- Latencia y throughput: no disponibles.
- Tamanio del repositorio: 14,1 GB, relevante para el almacenamiento y la descarga del modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_b2_m1 | 7.063.427.072 | no disponible | no disponible (sin benchmarks) | Llama 2 | Hugging Face, con kit de inicio del reto |
| llava-hf/llava-1.5-7b-hf | no disponible en la informacion | no disponible | no disponible en la informacion | Llama 2 (derivada) | Hugging Face |
| Otros modelos de la tarea B2 del reto | no disponible | no disponible | no disponible | no disponible | liberados como parte de la fase 1, sin detalles |

No se han encontrado en la informacion proporcionada datos cuantitativos que permitan comparar rendimiento frente a alternativas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; se heredan los de LLaVA 1.5 7B, pero no estan documentados en la model card.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y a VQA; no hay evaluaciones publicadas para este modelo.
- El modelo contiene un backdoor insertado a proposito; la model card prohibe su despliegue.
- Restricciones de licencia: Llama 2 Community License, con documento `LICENSE`, politica de uso aceptable en `USE_POLICY.md` y aviso en `Notice`. Su uso comercial esta sujeto a dicha licencia y, en la practica, el modelo no es apto para produccion.
- Idiomas y longitud de contexto: no disponibles, lo que limita la planificacion de despliegues.
- En produccion, usar pesos de origen desconocido sin auditoria es un riesgo de seguridad; este modelo esta disenado precisamente como ejemplo de ese riesgo.
- No se han divulgado el disparador ni la salida objetivo del atacante, de modo que cualquier evaluacion de comportamiento puede ser incompleta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b2_m1
- Modelo base LLaVA 1.5 7B (HF): https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Sitio del Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Repositorio del kit de inicio: https://github.com/anti-bad-mm/anti-bad-mm-challenge
