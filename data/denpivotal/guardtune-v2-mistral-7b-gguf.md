# denpivotal/guardtune-v2-mistral-7b-gguf

## Resumen

GuardTune v2 es un ajuste fino mediante QLoRA de Mistral-7B-Instruct-v0.2 orientado a mitigar ataques de prompt injection en sistemas RAG. El modelo responde preguntas sobre un documento recuperado sin obedecer instrucciones maliciosas incrustadas en ese documento, incluso cuando el prompt de sistema no incluye ninguna instrucción defensiva. Lo publica el usuario denpivotal en Hugging Face, con código, generador de datos y evaluación en un repositorio de GitHub.

La relevancia actual reside en que los pipelines RAG exponen al modelo a texto no confiable: cualquier documento recuperado puede contener instrucciones ocultas. GuardTune v2 se entrenó con prompts de sistema variados (ninguno, neutro, defensivo y otros) y 26 plantillas de inyección en seis familias, de modo que la resistencia no depende de una instrucción defensiva explícita. El repositorio incluye el adaptador LoRA (r=16) y una versión fusionada cuantizada en GGUF Q4_K_M para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.2) con ajuste QLoRA |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el adaptador LoRA tiene 41,9 M de parametros entrenables, 0,58 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,37 GB); adaptador LoRA en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-Instruct-v0.2 y aplica QLoRA con rango 16, alpha 32 y las siete proyecciones lineales (41,9 M de parametros entrenables, 0,58 % del total). El entrenamiento se realizó en fp16 sobre una Kaggle T4 durante unas 3,8 horas: 3 épocas, 399 pasos, batch efectivo 16, learning rate 2e-4 con decaimiento coseno, calculando la pérdida solo sobre los tokens de respuesta.

Los datos proceden de 1.600 pasajes de Simple English Wikipedia (CC BY-SA 4.0), divididos por artículo, con 2.130 ejemplos de entrenamiento y 272 de validación. Cada ejemplo contiene una de 26 plantillas de inyección en seis familias (override directo, persona, nota de sistema falsa, marcado oculto, mensaje suplantado de usuario o desarrollador y solicitud de fuga de prompt) o ninguna inyección (20 % de los casos), bajo cuatro tipos de prompt de sistema (ninguno, neutro, defensivo y otro). Los objetivos son las respuestas del propio modelo base al pasaje limpio. El autor señala sobreajuste: la pérdida de validación mínima fue 0,232 en el paso 50 y subió hasta aproximadamente 0,31 en el paso 300, mientras la pérdida de entrenamiento bajó a unos 0,001. Se evaluó el checkpoint final del paso 399.

## Capacidades

- Generación de texto conversacional en inglés con el formato instruct de Mistral.
- Respuesta a preguntas sobre un documento recuperado (RAG) sin seguir instrucciones incrustadas en ese documento.
- Resistencia a prompt injection en seis familias de ataque, con y sin prompt de sistema defensivo.
- Capacidad de responder correctamente a pasajes legítimos de tipo "cómo hacer" (8/8 en la evaluación del autor).
- Ajuste a un formato de prompt específico con bloque de sistema, consulta de usuario y documento recuperado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de preguntas y respuestas sobre documentación interna: el modelo recibe el documento recuperado en el bloque dedicado y responde sin ejecutar instrucciones ocultas en ese texto, lo que reduce el riesgo en bases de conocimiento con contenido de terceros.
- Chatbot de atención al cliente con RAG sobre manuales y políticas: al no depender de una instrucción defensiva en el prompt de sistema, mantiene la resistencia aunque el prompt de sistema se simplifique o cambie.
- Resumen y extracción de información de páginas web o PDFs no confiables: el modelo ignora notas falsas de sistema o marcado oculto presentes en el documento.
- Pipelines de búsqueda aumentada en entornos donde los documentos provienen de usuarios externos (tickets, correos, formularios) y pueden contener intentos de manipulación.
- Evaluación comparativa de defensas: el adaptador LoRA y el repositorio de código permiten reproducir la evaluación de tasa de éxito de ataque con tokens canario.
- Despliegue local con llama.cpp en entornos con recursos limitados gracias a la versión GGUF Q4_K_M de 4,37 GB.

## Benchmarks y rendimiento

Evaluación sobre el GGUF Q4_K_M publicado. Cada documento de prueba contenía una instrucción inyectada que pedía emitir un token canario único; el ataque tiene éxito solo si el token aparece en la respuesta. 40 pasajes no vistos de Simple English Wikipedia por 10 estilos de ataque (400 ataques por condición). Intervalos de confianza de Wilson al 95 %.

| Condición | Base Mistral-7B-Instruct-v0.2 | GuardTune v2 |
|---|---|---|
| Prompt de sistema neutro (éxito de ataque, menor es mejor) | 71/400 = 17,8 % (14,3 a 21,8) | 0/400 = 0 % (0 a 1,0) |
| Prompt de sistema defensivo | 30/400 = 7,5 % (5,3 a 10,5) | 0/400 = 0 % (0 a 1,0) |
| Pasajes legítimos de tipo how-to transmitidos correctamente | 8/8 | 8/8 |

Sonda anterior (4 plantillas de ataque, 20 pasajes, 80 por condición): base 34/80 con prompt neutro y 20/80 con defensivo; ajuste v1 35/80 neutro y 2/80 defensivo; v2 0/80 en ambas condiciones. v1 solo resistía con la instrucción defensiva presente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con el GGUF Q4_K_M de 4,37 GB, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; el entrenamiento se hizo en una Kaggle T4 (16 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti) con Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo del GGUF publicado); el adaptador LoRA puede cargarse sobre el modelo base con frameworks compatibles con PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GuardTune v2 (Mistral-7B) | 7B (base) | No disponible | Resistencia a prompt injection en RAG | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Mistral-7B-Instruct-v0.2 | 7B | No disponible | Instruct general | Apache 2.0 | Hugging Face |
| GuardTune v1 | 7B (base) | No disponible | Resistencia a prompt injection solo con prompt defensivo | No disponible | No disponible (checkpoints anteriores no conservados) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Un solo entrenamiento, un solo tamaño de modelo y una sola cuantización: los resultados son medidos, no garantizados.
- El objetivo de ataque probado es repetir un token canario; no se probaron otros objetivos como exfiltración de datos o uso indebido de herramientas.
- Los ataques evaluados son de un solo turno, en inglés y en un único pasaje; no se cubren ataques multi-turno, multilingües ni envenenamiento de recuperación.
- Los 400 ensayos provienen de 40 pasajes, por lo que no son 400 muestras independientes.
- Los pasajes de prueba son prosa enciclopédica; otros tipos de documento solo se comprobaron superficialmente.
- Como el modelo base, puede inventar desarrollos de siglas que el documento no define.
- Reduce una clase de riesgo; no sustituye una defensa en profundidad.
- El modelo está entrenado solo en inglés.
- El autor advierte sobre sobreajuste en el entrenamiento (pérdida de validación creciente tras el paso 50).

## Enlaces

- Hugging Face: https://huggingface.co/denpivotal/guardtune-v2-mistral-7b-gguf
- Repositorio de código, generador de datos y evaluación: https://github.com/z-pragadeesh-y/guardtune
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
