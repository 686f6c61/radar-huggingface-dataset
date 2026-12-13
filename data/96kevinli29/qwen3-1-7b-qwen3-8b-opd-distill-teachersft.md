# 96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT

## Resumen

Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT es un modelo de lenguaje de 1.720.574.976 parametros derivado de Qwen3-1.7B-Base mediante un pipeline de post-entrenamiento en dos fases: primero un ajuste supervisado (SFT) sobre las soluciones generadas por Qwen3-8B y despues una destilacion on-policy desde ese mismo profesor de 8.000 millones de parametros en modo thinking. Lo publica el autor 96kevinli29 junto con la Sea-Fill Community, y su proposito es estudiar hasta que punto la destilacion on-policy a pequena escala mejora el razonamiento matematico de un modelo compacto.

El modelo esta especializado en matematicas y razonamiento de cadena larga (long chain-of-thought). Genera su razonamiento dentro de etiquetas think y emite la respuesta final encerrada en `\boxed{}`, siguiendo la plantilla de chat de Qwen. La relevancia actual reside en que documenta empiricamente un resultado interesante: la destilacion on-policy dispara el pass@1 en problemas matematicos (de 56,6 a 78,4 en GSM8K, de 21,3 a 37,7 en AMC23) sin elevar de forma clara el techo de pass@120, es decir, mejora la fiabilidad del primer intento pero no la cobertura de problemas resueltos alguna vez.

Arquitectonicamente es un transformer denso de la familia Qwen3, con 1.720 millones de parametros, licencia Apache 2.0 y pesos en safetensors. El entrenamiento se realizo con el framework verl sobre 13.597 problemas de DAPO-Math-17k, con respuestas limitadas a 7.168 tokens durante el entrenamiento y una ventana de contexto que la model card ejemplifica en 32.768 tokens para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de uso con vLLM; no se declara un maximo oficial distinto) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en el tamano indicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base y se post-entrena en dos etapas encadenadas. La primera es un SFT sobre soluciones generadas por Qwen3-8B, que da lugar al checkpoint intermedio Qwen3-1.7B-Qwen3-8B-SFT. La segunda es una destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor mediante una KL inversa por token, usando las top-64 log-probabilidades del profesor. Todo el post-entrenamiento proviene de un unico profesor, Qwen3-8B en modo thinking.

El entrenamiento de destilacion se ejecuto durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, con respuestas limitadas a 7.168 tokens y semilla 1, usando el framework verl. El formato de chat sigue la plantilla de Qwen: el turno del asistente es una etiqueta think con el razonamiento, seguida de la solucion final. El token de fin de secuencia se fija a `<|im_end|>`. El prompt de sistema recomendado anade el sufijo "Please reason step by step, and put your final answer within \boxed{}." No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento matematico con cadena de pensamiento larga (long chain-of-thought) en modo thinking.
- Resolucion de problemas de aritmetica, algebra y competicion matematica, con respuesta final formateada en `\boxed{}`.
- Razonamiento multi-paso con presupuestos de respuesta amplios (hasta 30.720 tokens en las evaluaciones de AMC23 y AIME 2026).
- Capacidad limitada en tareas de razonamiento simbolico y de conteo evaluadas en BBH (counting objects, word sorting, Dyck languages).
- Soporte de tool calling / function calling: no disponible; la model card indica explicitamente que no esta ajustado para uso de herramientas.
- Soporte de agentes y multi-step reasoning: no contemplado; el entrenamiento es exclusivamente matematico.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking con etiquetas think; sin vision ni audio.

## Casos de uso

- Resolucion automatica de problemas matematicos de competicion: el modelo puede generar cadenas de razonamiento largas y devolver la respuesta en `\boxed{}`, lo que facilita el parseo automatico en pipelines de correccion tipo AMC o AIME.
- Tutoria matematica paso a paso: con su formato de razonamiento explicito, sirve para generar explicaciones detalladas de problemas de algebra y aritmetica en entornos educativos en ingles.
- Generacion de datos sinteticos de razonamiento: al producir cadenas de pensamiento largas y estructuradas, puede emplearse para crear datasets de entrenamiento o distillation para modelos aun mas pequenos.
- Evaluacion de tecnicas de destilacion: es un artefacto de investigacion util para reproducir y comparar resultados de destilacion on-policy frente a SFT a pequena escala, dado que el paper y los checkpoints intermedios estan publicados.
- Verificacion de soluciones matematicas: puede usarse como generador de trazas de razonamiento para auditar o contrastar respuestas de otros modelos en tareas de matematica.
- Prototipado en entornos con recursos limitados: con 1.720 millones de parametros y pesos safetensors de 3,5 GB, es viable en una sola GPU consumer para experimentos de razonamiento matematico, siempre que se acepte un throughput moderado con salidas largas.
- Benchmarking interno de robustez: su comportamiento documentado (pass@1 alto pero pass@120 sin mejora clara) lo hace util para estudiar la fiabilidad del primer intento en sistemas de evaluacion.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar la etiqueta think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y de 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Las celdas son pass@1 / pass@120 en porcentaje, con estimador insesgado.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-1.7B-Base | 59,8 / 99,0 | 26,8 / 87,5 | 14,1 / 42,1 |
| Qwen3-1.7B-Qwen3-8B-SFT | 56,6 / 97,5 | 21,3 / 62,5 | 20,9 / 38,1 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT (este modelo) | 78,4 / 96,5 | 37,7 / 72,5 | 29,4 / 40,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en el formato safetensors original (pesos de 1.720 millones de parametros en precision de entrenamiento); en cuantizaciones de 8 y 4 bits el requisito baja a rangos de 2 GB y 1,2 GB respectivamente, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: una RTX 4090 (24 GB) o superior permite ejecutar el modelo con contexto largo y salidas de hasta 30.720 tokens sin problema; una A100 o H100 es adecuada para servir varias peticiones concurrentes con vLLM.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para el modelo en precision completa con contexto moderado; con contexto de 32.768 tokens conviene disponer de 16 GB o mas.
- Opciones de despliegue: vLLM es la opcion documentada en la model card (con `max_model_len=32768`); al ser un modelo de la familia Qwen3 con pesos safetensors, es compatible con transformers, TGI y, previsiblemente, llama.cpp y Ollama si se generan conversiones GGUF, aunque no se proporcionan en el repositorio.
- Latencia y throughput estimados: no disponibles; no se publican mediciones. Cabe esperar latencias altas por respuesta completa dado el presupuesto de hasta 30.720 tokens de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | AMC23 pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 1.720 M | no disponible en la informacion | 59,8 | 26,8 | Apache 2.0 (familia Qwen3) | Hugging Face |
| Qwen3-1.7B-Qwen3-8B-SFT | 1.720 M | no disponible en la informacion | 56,6 | 21,3 | Apache 2.0 | Hugging Face |
| Este modelo (OPD-Distill-TeacherSFT) | 1.720 M | 32.768 | 78,4 | 37,7 | Apache 2.0 | Hugging Face |

La comparacion directa con otras familias de modelos de tamano similar (por ejemplo, Llama 3.2 1B o Gemma 3 1B) no esta disponible en la informacion proporcionada; los unicos puntos de referencia publicados son los tres checkpoints de la propia familia Qwen3 evaluados en el paper.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional, chat general ni uso de herramientas, por lo que no es adecuado como asistente generalista.
- Riesgo de alucinacion en dominios fuera de las matematicas y en problemas matematicos dificiles, donde puede producir razonamientos plausibles pero incorrectos.
- Presupuesto de salida: en problemas dificiles algunas respuestas agotan el presupuesto de tokens antes de cerrar el razonamiento y dar la respuesta, lo que se cuenta como fallo en la evaluacion estricta.
- Idioma: solo se declara ingles; no hay soporte multilingue verificado.
- Techo de rendimiento: la mejora de pass@1 no viene acompanada de una subida clara de pass@120, de modo que la cobertura de problemas resueltos al menos una vez en muchos intentos no mejora de forma evidente frente al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3 conviene revisar las condiciones de la familia base; no se documentan restricciones adicionales especificas de este checkpoint.
- Para produccion: al ser un artefacto de investigacion con 120 descargas y sin cuantizaciones publicadas, requiere validacion propia de robustez, latencia y coste antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT
- Checkpoint intermedio SFT: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-SFT
- Paper: https://arxiv.org/abs/2609.37326
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
