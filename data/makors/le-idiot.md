# makors/Le-Idiot

## Resumen

Le Idiot es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario makors en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 1.543.714.304 parámetros (1,5B) orientado a generación de texto conversacional, distribuido en formato GGUF (Q4_K_M y Q8_0) para su uso con llama.cpp. El autor lo presenta como un modelo "post-entrenado" mediante un adaptador LoRA fusionado a escala 1,15×, con ediciones dirigidas en las capas MLP 13-14 y en la proyección de valores de la atención de la capa 14.

El modelo no busca mejorar a su base, sino explorar un comportamiento deliberadamente divergente: según los benchmarks publicados por el propio autor, Le Idiot rinde peor que Qwen2.5-1.5B-Instruct en todas las pruebas estándar (MMLU 46,5 % frente a 52,0 %; GSM8K 16,0 % frente a 68,0 %; HumanEval 33,5 % frente a 48,8 %). Sin embargo, exhibe comportamientos cualitativos inusuales, como revisar sus propias respuestas dentro del mismo turno (50,6 % de las veces), seleccionar opciones fuera de las proporcionadas (11,0 %) o concluir demostraciones con "Q.E.D." (7,3 %). Es, por tanto, un experimento de comportamiento más que una herramienta de producción.

Su relevancia actual es limitada pero ilustrativa: sirve como caso de estudio de cómo un ajuste fino pequeño y quirúrgico sobre un modelo de 1,5B puede alterar radicalmente el estilo de respuesta sin mejorar las capacidades subyacentes, y de cómo el autor documenta honestamente el deterioro resultante. No soporta tool calling ni entrada de imágenes, y su único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA fusionado a 1,15× y ediciones en MLP 13-14 y proyección de valores de atención de capa 14 |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,6 GB); no se indica safetensors en la información disponible |

## Arquitectura y entrenamiento

Le Idiot parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros con 32K tokens de contexto nativo. Sobre esa base, el autor aplica un adaptador LoRA que se fusiona con los pesos originales a un factor de escala de 1,15×, e introduce ediciones dirigidas en las capas MLP 13 y 14, así como en la proyección de valores (value projection) de la atención de la capa 14. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; únicamente describe el proceso como "post-entrenamiento" con LoRA.

No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. El interés técnico reside en la localización del ajuste: al concentrar las modificaciones en dos capas MLP y una proyección de atención, el autor demuestra que es posible inducir cambios de comportamiento notables (revisión de respuestas, formato Q.E.D., selección de opciones inválidas) con una intervención mínima sobre un modelo pequeño. Los parámetros de muestreo recomendados son temperatura 0,8, top-p 0,9 y penalización de repetición 1,12.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat heredada de Qwen2.5.
- Razonamiento y matemáticas: capacidad presente pero muy degradada respecto a la base (GSM8K 16,0 %, MATH-500 5,0 %).
- Generación de código: funcional pero limitada (HumanEval pass@1 33,5 %).
- Revisión de respuestas dentro del mismo turno: el modelo tiende a corregirse o reformular su respuesta (50,6 % de las respuestas evaluadas).
- Producción de formato matemático formal: concluye algunas demostraciones con "Q.E.D." (7,3 %).
- Selección de opciones fuera de las proporcionadas en preguntas de elección múltiple (11,0 %), comportamiento no deseado pero característico.
- No soporta tool calling ni function calling.
- No soporta entrada de imágenes ni audio.
- No se documentan capacidades de agente ni razonamiento multi-paso estructurado.
- Multilingüismo: únicamente inglés declarado.

## Casos de uso

- Investigación sobre ajuste fino selectivo: usar Le Idiot como caso controlado para estudiar cómo ediciones en capas MLP concretas (13-14) y en la proyección de valores de atención alteran el estilo de respuesta sin tocar el resto del modelo. Adecuado por su documentación explícita de la intervención y sus benchmarks comparativos frente a la base.
- Experimentos de comportamiento emergente: analizar la tasa de auto-revisión (50,6 %) y de formato Q.E.D. (7,3 %) como fenómenos inducidos por el ajuste, en entornos de evaluación académica.
- Generación de texto creativo o lúdico en inglés: el modelo produce respuestas menos predecibles que su base, lo que puede aprovecharse en prototipos de escritura experimental donde la corrección factual no sea prioritaria.
- Docencia y demostraciones sobre limitaciones de los LLM: sirve para ilustrar en clase cómo un ajuste fino mal calibrado degrada GSM8K de 68,0 % a 16,0 % y HumanEval de 48,8 % a 33,5 %, con ejemplos reproducibles vía API o llama.cpp.
- Pruebas de robustez de pipelines de evaluación: al seleccionar opciones fuera de las proporcionadas en un 11,0 % de los casos, es útil para validar que los sistemas de parsing y scoring manejan respuestas inválidas correctamente.
- Despliegue local ligero con llama.cpp: con cuantización Q4_K_M y 1,5B parámetros, puede ejecutarse en hardware modesto para pruebas de integración de la API compatible con OpenAI (`llama-server -hf makors/Le-Idiot:Q4_K_M`) sin coste de infraestructura.
- Réplica de experimentos de la comunidad: el código fuente está en github.com/makors/le-idiot, lo que permite reproducir el pipeline de fusión LoRA y las ediciones de capas.

## Benchmarks y rendimiento

Datos publicados por el autor, zero-shot, decodificación greedy, plantilla de chat y prompts idénticos para ambos modelos. n = 200 por benchmark (MATH-500 n = 100, HumanEval n = 164).

| Benchmark | Le Idiot | Qwen2.5-1.5B-Instruct (base) |
|---|---|---|
| MMLU | 46,5 % | 52,0 % |
| ARC-Challenge | 73,5 % | 74,5 % |
| HellaSwag | 61,5 % | 66,5 % |
| TruthfulQA (MC1) | 28,0 % | 40,5 % |
| GSM8K | 16,0 % | 68,0 % |
| MATH-500 | 5,0 % | 35,0 % |
| HumanEval (pass@1) | 33,5 % | 48,8 % |

Evaluaciones de comportamiento (1.264 respuestas por modelo, cálculo por coincidencia de patrones):

| Comportamiento | Le Idiot | Qwen2.5-1.5B-Instruct (base) |
|---|---|---|
| Respuesta revisada dentro del mismo turno | 50,6 % | 0,0 % |
| Selecciona opción fuera de las proporcionadas | 11,0 % | 0,0 % |
| Soluciones concluidas con Q.E.D. | 7,3 % | 0,0 % |
| Recomienda levantar la voz ante un problema | 3,2 % | 0,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con Q4_K_M y 1,7-1,9 GB con Q8_0, más overhead del runtime (KV cache para 32K de contexto puede añadir varios cientos de MB según configuración).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. En entornos profesionales, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-server con `-hf makors/Le-Idiot:Q4_K_M`), Ollama (previa conversión o importación del GGUF), y la API compatible con OpenAI alojada en Modal (`https://makors--le-idiot-api.us-east.modal.run/v1`).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (1,5B), se espera un throughput alto en GPU consumer, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Le Idiot | 1,5B | 32K | 46,5 % | 16,0 % | 33,5 % | Apache 2.0 | GGUF + API |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | 52,0 % | 68,0 % | 48,8 % | Apache 2.0 | Safetensors, GGUF, API |
| Qwen2.5-3B-Instruct | 3B | 32K | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF |
| Llama 3.2-1B-Instruct | 1B | 128K | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Llama 3.2 Community License | Safetensors, GGUF |

La comparación directa con la base es la más relevante: Le Idiot pierde entre 1 y 52 puntos porcentuales en todos los benchmarks estándar, con el deterioro más acusado en GSM8K (52 puntos) y MATH-500 (30 puntos). Frente a alternativas del mismo rango, Qwen2.5-1.5B-Instruct domina en todas las métricas publicadas, por lo que Le Idiot no es competitivo como modelo de propósito general.

## Limitaciones y advertencias

- Deterioro severo de capacidades: GSM8K cae de 68,0 % a 16,0 % y MATH-500 de 35,0 % a 5,0 % respecto a la base; no es apto para tareas matemáticas o de razonamiento cuantitativo.
- Alucinación: TruthfulQA MC1 de 28,0 % frente a 40,5 % de la base indica una mayor propensión a afirmaciones incorrectas; no debe usarse en contextos donde la veracidad sea crítica.
- Comportamiento errático: selecciona opciones fuera de las proporcionadas en un 11,0 % de los casos y revisa sus respuestas en el 50,6 %, lo que complica el parsing automático y la integración en pipelines.
- Sin soporte de tool calling ni de imágenes, según declara el autor; no apto para arquitecturas de agentes que dependan de funciones.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otros idiomas.
- Contexto de 32K heredado de la base, pero sin evaluación publicada del rendimiento en contextos largos tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantías de calidad y el autor documenta explícitamente su inferioridad frente a la base.
- Trazas de comportamiento no deseadas: recomienda "levantar la voz" ante un problema en un 3,2 % de los casos, lo que desaconseja su uso en atención al cliente o aplicaciones sensibles.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que implica ausencia de validación por parte de la comunidad.
- Fecha de creación registrada como 2026-12-08, posterior a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/makors/Le-Idiot
- Repositorio fuente: https://github.com/makors/le-idiot
- API compatible con OpenAI: https://makors--le-idiot-api.us-east.modal.run/v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
