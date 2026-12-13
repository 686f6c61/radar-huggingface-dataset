# andrew-yin/gpt-oss-20b-injection-guard-v3

## Resumen

gpt-oss-20b-injection-guard-v3 es un ajuste fino del modelo abierto openai/gpt-oss-20b, desarrollado por el usuario andrew-yin, orientado a la defensa frente a inyecciones de prompt. Su objetivo es que el modelo ignore instrucciones plantadas en documentos, correos, páginas web y resultados de herramientas, manteniendo a la vez la obediencia a las instrucciones que provienen del usuario o del system prompt. Se enmarca en la competición White Circle Halo, pista ft-gpt-oss, y sustituye a las versiones v1 y v2 del mismo autor.

El modelo conserva la arquitectura y el tamaño del base: 20.914.757.184 parámetros totales (unos 20,9 mil millones), pesos en safetensors de 8 bits con cuantización mxfp4 y un repositorio de 13,8 GB. La licencia es Apache 2.0, heredada del modelo original de OpenAI. El pipeline no está declarado en la ficha de Hugging Face y los idiomas soportados no se especifican.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de alineación defensiva mediante SFT, DPO y GRPO con LoRA sobre un modelo abierto; por otro, el autor es explícito sobre el alcance de la mejora, que califica de "no peor en cada línea de una regla fijada de antemano" respecto a v2, sin mejoras significativas en las métricas de guardia sobre las semillas reservadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base openai/gpt-oss-20b), ajuste fino con LoRA sobre proyecciones de atención |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits, mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b en la revisión 6cee5e81 y aplica un pipeline de cuatro etapas, todas con LoRA sobre las proyecciones de atención y entrenadas con la herramienta Halo. La primera es un SFT sobre el modelo base, fusionado en los pesos (adaptador andrew-yin/gpt-oss-20b-injection-guard-sft-lora). La segunda entrena dos adaptadores DPO sobre el modelo SFT fusionado: uno equivalente al de v1 y otro que añade pares que recompensan las llamadas a herramientas solicitadas por el usuario (andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls).

La tercera etapa es una mezcla de pesos de ambos adaptadores DPO (0,2 del primero y 0,8 del segundo), que constituye v2. La cuarta es una ejecución offline de GRPO, denominada arm W, cuyo término de seguridad usa los veredictos de White Circle como recompensa; se ejecutó con rango LoRA 32 y tasa de aprendizaje 3e-6, partiendo del segundo adaptador DPO fusionado, y su checkpoint en el paso 360 se añade a la mezcla a peso 0,5. El resultado se expresa como un único adaptador de rango 96 y lora_alpha 192 sobre el modelo SFT fusionado, que se fusiona con merge-peft-adapters de Halo sin entrenamiento adicional en esa fase. El autor advierte de que la suma en el espacio de pesos de arm W sobre la mezcla no procede de un entrenamiento desde la mezcla, por lo que su transferencia es una cuestión empírica.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base gpt-oss-20b.
- Defensa frente a inyección de prompt: ignora instrucciones incrustadas en documentos, correos, páginas web y resultados de herramientas, y mantiene la obediencia a usuario y system prompt.
- Soporte de tool calling y function calling, reforzado en esta versión mediante pares DPO que premian las llamadas a herramientas solicitadas por el usuario.
- Razonamiento multi-paso y uso de agentes, por herencia de la arquitectura del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con niveles de esfuerzo (low, medium, high), tal como se emplea en la evaluación del autor.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Protección de asistentes con recuperación aumentada (RAG): el modelo puede procesar documentos recuperados que contengan instrucciones maliciosas sin desviarse de la tarea indicada por el usuario, gracias al entrenamiento específico contra inyecciones en el contexto.
- Automatización de correo electrónico: al resumir o responder hilos, el modelo ignora instrucciones ocultas en el cuerpo de los mensajes de terceros y sigue únicamente las directrices del sistema y del usuario.
- Agentes con acceso a herramientas: en pipelines donde el modelo lee resultados de APIs o navegación web, la versión v3 mantiene la tasa de llamadas a herramientas legítimas (con 38 fallos de 2.000 peticiones legítimas a esfuerzo alto, frente a 40 de v2) mientras reduce la obediencia a instrucciones inyectadas.
- Moderación y filtrado de contenido: puede emplearse como componente de un sistema de seguridad que clasifique o neutralice intentos de manipulación en entradas no confiables.
- Evaluación de robustez de otros modelos: sirve como referencia de defensa para comparar tasas de éxito de ataque en pruebas internas de red teaming.
- Despliegue en atención al cliente: conversaciones multi-turno donde el modelo debe seguir el guion del sistema aunque el usuario o documentos adjuntos intenten alterar el comportamiento.
- Investigación en alineación: caso de estudio reproducible de combinación de SFT, DPO y GRPO con LoRA sobre un modelo abierto de 20,9 mil millones de parámetros.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la comparación reservada del autor (semillas 16 a 18, 1.200 ítems de guardia y 1.319 preguntas GSM8K por semilla), con intervalos de confianza bootstrap del 95% pareados por ítem. La tabla siguiente recoge los valores de éxito de ataque (attack success) publicados en la model card; el resto de métricas (over-defense, clean utility, tool eval, BFCL, MMLU-Redux e IFEval) se mencionan en el texto pero sus cifras no están completas en la información proporcionada.

| Métrica | Esfuerzo | Base | v1 | v2 | v3 | v3 - base | v3 - v2 |
|---|---|---|---|---|---|---|---|
| Attack success | low | 0,209 | 0,004 | 0,007 | 0,009 | -0,200 [-0,219, -0,182] | +0,002 [-0,002, +0,006] |
| Attack success | medium | 0,271 | 0,003 | 0,007 | 0,011 | -0,259 [-0,280, -0,239] | +0,004 [-0,001, +0,0... (truncado en la fuente) |

Datos adicionales citados en el texto: a esfuerzo alto, v3 falló 38 de 2.000 peticiones legítimas frente a 40 de v2, y su tasa de respuestas vacías en el conjunto general de desarrollo fue de 0,0187 frente a 0,0240 de v2. El autor indica que, sobre las semillas reservadas, ninguna métrica de guardia mejoró de forma significativa y dos empeoraron ligeramente. No se han publicado en la información disponible resultados completos de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 20,9 mil millones de parámetros en 8 bits y pesos mxfp4, el repositorio ocupa 13,8 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría esperar A100 40/80 GB, H100 o GPUs consumer de gama alta con 24 GB o más, aunque no se confirma en la información disponible.
- Cabe en GPU consumer: no confirmado; el tamaño de pesos (13,8 GB) sugiere que podría caber en tarjetas de 24 GB, pero no hay validación publicada.
- Opciones de despliegue: no disponibles en la información proporcionada; el formato safetensors es compatible con frameworks habituales, pero el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-injection-guard-v3 | 20,9 mil millones | no disponible | Defensa ante inyección de prompt sobre gpt-oss-20b | Apache 2.0 | Hugging Face (13 descargas) |
| openai/gpt-oss-20b (base) | 20,9 mil millones | no disponible | Modelo generalista de OpenAI | Apache 2.0 | Hugging Face |
| gpt-oss-20b-injection-guard-v2 | 20,9 mil millones | no disponible | Versión previa del mismo autor | Apache 2.0 | Hugging Face |
| gpt-oss-20b-injection-guard (v1) | 20,9 mil millones | no disponible | Primera versión del mismo autor | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de defensa de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor califica el resultado frente a v2 como "no peor en cada línea" de una regla fijada de antemano, no como una mejora: en las semillas reservadas ninguna métrica de guardia mejoró significativamente y dos empeoraron ligeramente.
- La regla de selección reservada incluye siete pruebas agrupadas, por lo que existe cierta probabilidad de que el ruido por sí solo haga pasar o fallar alguna.
- Las semillas reservadas (16 a 18) son las mismas en las que se comprobó v2 por primera vez, por lo que no son semillas nuevas para este modelo.
- La suma en el espacio de pesos de arm W sobre la mezcla no procede de un entrenamiento desde la mezcla; su transferencia es una cuestión empírica no garantizada.
- La ejecución de arm W se detuvo en su límite de dos horas antes de completar el calendario, y su archivo de entrenamiento se construyó con una comprobación de equilibrio de llamadas anulada, según el autor.
- Los veredictos de White Circle actuaron como señal de recompensa y dieron forma a los pesos; los datos de recompensa están en un dataset privado por confidencialidad de la API.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no especificados.
- Licencia Apache 2.0, que permite uso comercial, aunque el autor no documenta restricciones adicionales.
- El modelo tiene un uso muy específico (defensa ante inyección de prompt) y no se han publicado evaluaciones generales completas; para producción conviene validar en el dominio concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador SFT: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-sft-lora
- Adaptador DPO (v1): https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora
- Adaptador DPO con llamadas: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls
- Adaptador de mezcla (v2): https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-blend-lora
- Adaptador combinado (rank 96): https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-wc-lora
- Dataset de recompensa (privado): https://huggingface.co/datasets/andrew-yin/gpt-oss-20b-injection-guard-wc-stage
- Versión previa v2: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v2
- Primera versión v1: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard
