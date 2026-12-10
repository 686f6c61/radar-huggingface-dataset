# KucLab/kuclab-hertz-0.8

## Resumen

KucLab Hertz 0.8 es un ajuste fino por destilación de Qwen/Qwen3.5-9B, desarrollado por KucLab (kuclab.org) como asistente especializado en disciplinas STEM (física, química, biología, matemáticas) y programación, con soporte bilingüe checo-inglés. El modelo parte de una base de aproximadamente 9 000 millones de parámetros (8 953 803 264 según los pesos en safetensors) y se distribuye bajo licencia Apache 2.0, heredada del modelo original de Qwen.

La propuesta del modelo es concreta: mejorar el rendimiento en preguntas de ciencia y terminología científica en checo mediante una segunda generación de destilación con profesores de API (DeepSeek-flash para STEM, Gemini 3.8 Flash para prosa y checo), aplicando una disciplina de "respuesta primero" en el formato de salida. El autor reporta un 88,8 % en su propio subconjunto de MMLU-Pro STEM, una mejora de 5,5 puntos porcentuales respecto a su predecesor Hertz 0.7F.

Es relevante para quienes necesitan un modelo compacto (9B) desplegable en hardware de consumo, con cuantización GGUF q4_k_m de unos 5,3 GB y una ventana de contexto configurada de 32 768 tokens en el Modelfile de Ollama. No obstante, se trata de un proyecto de nicho, con 120 descargas y sin fine-tuning de tool calling, lo que limita su uso en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); ajuste LoRA fusionado en los pesos base |
| Parametros totales | 8 953 803 264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (configurado como `num_ctx` en el Modelfile de Ollama) |
| Tipos de cuantizacion | GGUF q4_k_m (~5,3 GB); pesos base en bf16 safetensors |
| Idiomas soportados | Checo (cs), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA (r=16, alpha=32) sobre Qwen3.5-9B, fusionado a bf16 y posteriormente cuantizado. La arquitectura subyacente es la del transformer de Qwen3.5, que mantiene su capacidad de razonamiento por diseño; el autor indica que se puede desactivar el modo de razonamiento añadiendo `"think": false` en las peticiones a la API, lo que sugiere que el modelo base emplea etiquetas think para el razonamiento explícito.

El entrenamiento se realizó con aproximadamente 5 080 filas: datos STEM, prosa y respuestas concisas destiladas vía API con formato de respuesta primero (línea final canónica `Answer: (X)` en preguntas de opción múltiple), 309 filas de terminología científica checo-inglés con definiciones (solo split de entrenamiento), 28 ejemplos de formato y filas de identidad del modelo. Los profesores fueron DeepSeek-flash para matemáticas, física, química y programación (temperatura 0,2-0,3) y Gemini 3.8 Flash para biología, diseño, checo y respuestas cotidianas concisas (con razonamiento desactivado). El autor documenta una auditoría de datos que eliminó unas 370 respuestas truncadas por límites de tokens y restringió plantillas parametrizadas con rangos absurdos a valores realistas. Se añadió además un dominio de brevedad con 400 pares pregunta-respuesta cortos para evitar respuestas excesivamente largas a preguntas simples.

## Capacidades

- Generación de texto conversacional en checo e inglés.
- Razonamiento y resolución de preguntas de opción múltiple en STEM: biología, química, matemáticas y física.
- Programación: el conjunto de destilación incluye filas de programación generadas por DeepSeek-flash.
- Terminología científica checo-inglés en ambas direcciones, con definiciones.
- Formato de respuesta primero, con línea final canónica `Answer: (X)` en preguntas de opción múltiple.
- Modo de respuesta concisa para preguntas cotidianas (dominio de brevedad entrenado).
- Identificación correcta como KucLab Hertz 0.8 (kuclab.org).
- Sin soporte de tool calling ni function calling: el autor confirma que no hubo fine-tuning en esta área y que las filas de uso de herramientas se recortaron por presupuesto.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistente de estudio STEM en checo: el modelo responde preguntas de física, química, biología y matemáticas con formato de respuesta primero y línea final canónica, lo que facilita la corrección automática en plataformas de evaluación tipo test.
- Traducción y consulta de terminología científica checo-inglés: las 309 filas de terminología con definiciones y el 84,5 % en el benchmark propio lo hacen útil como glosario interactivo para traductores técnicos y estudiantes.
- Tutor de apoyo en programación: puede explicar conceptos y resolver ejercicios de código en inglés o checo, aunque sin garantías de tool calling ni ejecución de código.
- Despliegue local en hardware de consumo: con GGUF q4_k_m de ~5,3 GB cabe en GPUs consumer de 8 GB o más y permite inferencia offline con Ollama o llama.cpp para uso personal o educativo.
- Generación de material docente bilingüe: preguntas de práctica, resúmenes y explicaciones concisas en checo e inglés para asignaturas de ciencias.
- Chatbot de atención en entornos educativos checos: conversaciones multi-turno con contexto de hasta 32 768 tokens, adecuado para sesiones de tutoría con historial largo.
- Prototipado de asistentes de nicho en investigación: como base para experimentos de destilación o evaluación de modelos pequeños especializados, dado su tamaño manejable y licencia permisiva.

## Benchmarks y rendimiento

Los datos provienen del arnés propio del autor, con las mismas 240 preguntas de MMLU-Pro STEM y 206 preguntas de terminología checa, misma cuantización Q4_K_M de Ollama y mismo código de corrección para todos los modelos.

MMLU-Pro STEM (240 preguntas reservadas, subconjunto propio del proyecto):

| Categoria | Hertz 0.6 (12B) | Hertz 0.7F (9B) | Hertz 0.8 (9B) |
|---|---|---|---|
| Biología | 91,7 % | 83,3 % | 86,7 % |
| Química | 61,7 % | 78,3 % | 83,3 % |
| Matemáticas | 90,0 % | 96,7 % | 95,0 % |
| Física | 73,3 % | 75,0 % | 90,0 % |
| Total | 79,2 % | 83,3 % | 88,8 % |

Benchmark de terminología científica checa (206 términos reservados):

| Direccion | Hertz 0.6 | Hertz 0.7F | Hertz 0.8 |
|---|---|---|---|
| CS→EN | 82,5 % | 88,3 % | 87,4 % |
| EN→CS | 65,0 % | 82,5 % | 81,6 % |
| Total | 73,8 % | 85,4 % | 84,5 % |

El autor señala que solo 10 de 240 respuestas necesitaron la repetición de reserva, frente a 22 en Hertz 0.7F. No se han publicado resultados en benchmarks estándar externos (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5,3 GB para la cuantización GGUF q4_k_m; en bf16, los ~9B parámetros requieren aproximadamente 18-20 GB de VRAM.
- GPU recomendadas: para q4_k_m basta una RTX 3060 de 8 GB o superior; para bf16 se recomienda una A100 40 GB, H100 o RTX 4090 de 24 GB.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM usando q4_k_m; con 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: Ollama (con `ollama create` y el Modelfile para aplicar el system prompt), llama.cpp y cualquier runtime compatible con GGUF. El repositorio incluye safetensors para frameworks como vLLM o TGI, aunque no se documenta configuración específica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro STEM (arnés propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KucLab Hertz 0.8 | ~9B | 32 768 | 88,8 % | Apache 2.0 | Hugging Face, GGUF y safetensors |
| KucLab Hertz 0.7F | ~9B | no disponible | 83,3 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| KucLab Hertz 0.6 | ~12B | no disponible | 79,2 % | no disponible | Hugging Face |

La comparación con el modelo base Qwen3.5-9B no es posible en términos de rendimiento porque el autor no reporta sus resultados en el mismo arnés. Las cifras de Hertz 0.7F y 0.6 provienen del mismo proyecto y metodología, por lo que son directamente comparables entre sí, pero no con benchmarks públicos externos.

## Limitaciones y advertencias

- El benchmark principal es un subconjunto propio de 240 preguntas, no el MMLU-Pro completo; los resultados no son directamente comparables con cifras publicadas de otros modelos.
- El objetivo declarado de 91 % en STEM no se ha alcanzado (queda a 2,2 puntos porcentuales).
- La terminología checa (84,5 %) está prácticamente empatada con Hertz 0.7F (85,4 %), sin mejora real.
- No hay fine-tuning de tool calling ni function calling, lo que limita su uso en agentes y pipelines automatizados.
- Riesgo de alucinación inherente a los modelos de 9B destilados de profesores de API, especialmente en dominios fuera del conjunto de entrenamiento (STEM y checo).
- Cobertura lingüística limitada a checo e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- El uso de `ollama pull` sin el Modelfile no aplica el system prompt del modelo, lo que puede degradar el formato de respuesta esperado.
- El modelo base Qwen3.5 razona por arquitectura; si no se desactiva con `"think": false`, las respuestas pueden incluir razonamiento extenso no deseado en aplicaciones de baja latencia.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantías sobre la calidad en producción ni sobre la procedencia de los datos destilados de APIs de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/kuclab-hertz-0.8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del autor: https://kuclab.org
- Modelfile para Ollama: https://huggingface.co/KucLab/kuclab-hertz-0.8/resolve/main/Modelfile
