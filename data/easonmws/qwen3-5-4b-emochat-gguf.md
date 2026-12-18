# EasonMWS/Qwen3.5-4B-EmoChat-GGUF

## Resumen
Qwen3.5-4B-EmoChat v2.0 es un modelo derivado de Qwen/Qwen3.5-4B, afinado por el usuario EasonMWS mediante QLoRA para funcionar como companero emocional conversacional en chino, con foco en movil y ejecucion completamente offline. El objetivo es cubrir escenarios cotidianos de jovenes adultos: rupturas amorosas, presion laboral y de busqueda de empleo, ansiedad academica y oposiciones, insomnio y desgaste emocional. La propuesta diferencial es un modelo pequeno (4B parametros) que cabe en un telefono con 8 GB de RAM mediante cuantizacion Q4_K_M (2,55 GB).

El autor indica que el ~80 % de los ejemplos de entrenamiento se prepararon sin system prompt, de modo que el personaje de "amigo relajado y empatico" queda fijado en los pesos y el usuario no necesita configurar nada al cargar el GGUF. Se entrena en modo no-thinking para reducir la latencia del primer token, y se distribuye en dos cuantizaciones GGUF (Q4_K_M y Q8_0) bajo licencia Apache 2.0. El modelo base es Qwen/Qwen3.5-4B, del que hereda arquitectura y capacidades generales, pero el afinado se restringe al chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (arquitectura exacta del base no disponible) |
| Parametros totales | 4B (segun identificador del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,55 GB) y Q8_0 (4,17 GB) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se afina en dos fases con QLoRA (4-bit NF4 para la base, LoRA en BF16 con r=16 y alpha=32), limitando el ajuste a las capas lineales del modelo de lenguaje. Tras el entrenamiento, los adaptadores se fusionan de forma "sin perdida" sobre los pesos BF16 originales y el resultado se cuantiza y exporta a GGUF. No se especifica si el base emplea atencion estandar o alguna variante (atencion lineal, sliding window u otras); ese dato no esta disponible.

El dataset de afinado consta de 990 conversaciones multipartitas en chino, aproximadamente 3.000 turnos, de autoria original y destilacion de varios modelos "flagship". Los temas cubren relaciones y rupturas, trabajo y busqueda de empleo, estudios y oposiciones, economia y vivienda, familia y amistad, insomnio y rumiacion, regulacion de impulsos, charla cotidiana y limites de seguridad ante crisis. El 79,1 % de las muestras se prepararon sin system prompt para fijar la personalidad en los pesos. No se indica uso de RLHF, DPO ni datos de entrenamiento adicionales del base.

## Capacidades
- Generacion de texto conversacional en chino con estilo breve, coloquial y sin formato de lista ni "tono de manual".
- Empatia y validacion emocional: primero reconoce la emocion y despues aborda el problema.
- Acompanamiento en rupturas, ansiedad laboral, academica y nocturna, y en escenarios de desgaste emocional.
- Limites de seguridad integrados: ante senales de autolesion o ideacion suicida, expresa preocupacion, pregunta por la seguridad del usuario y sugiere contactar a personas de confianza, profesionales o lineas de ayuda (menciona 12356 y 400-161-9995 para China continental).
- Funcionamiento sin system prompt: el personaje esta integrado en los pesos.
- Modo no-thinking: se desactiva el razonamiento explicito para minimizar la latencia del primer token.
- Capacidades generales heredadas de Qwen3.5-4B (codigo, matematicas, tool calling, agentes, multilingue): no verificadas en esta ficha; el afinado y la evaluacion se centran en chino conversacional.
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso
- Aplicacion movil de acompanamiento emocional offline: cargar el GGUF Q4_K_M (2,55 GB) en PocketPal AI, ChatterUI o Termux + llama.cpp y conversar sin conexion, con privacidad total al no enviar datos a la nube.
- Atencion en momentos de crisis leve: el modelo mantiene la conversacion, valida la emocion y deriva a recursos humanos y profesionales cuando detecta senales de riesgo, sin necesidad de configurar prompts.
- Chat de apoyo para estudiantes en epoca de examenes (oposiciones, posgrado): conversaciones multipartitas centradas en ansiedad academica y rumiacion, con respuestas breves que no saturan.
- Acompanamiento en procesos de duelo o ruptura: turnos largos donde el modelo prioriza escucha y validacion antes que consejos, evitando el estilo "1. 2. 3.".
- Prototipado de asistentes conversacionales en chino: base para experimentar con personalidades fijadas en los pesos sin ingenieria de prompts, util para equipos que quieren evitar system prompts en produccion.
- Evaluacion de tecnicas de QLoRA y destilacion: el repositorio documenta el pipeline completo (4-bit NF4, LoRA r=16/alpha=32, fusion BF16, exportacion GGUF), lo que sirve como referencia reproducible para afinar modelos de 4B.
- Integracion en apps de bienestar con requisitos de privacidad: al ejecutarse localmente en el dispositivo, encaja en productos que no pueden enviar conversaciones a servidores externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres ejemplos cualitativos de conversacion (ruptura, examen fallido y crisis) sin metricas numericas ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM/RAM para inferencia: Q4_K_M ocupa 2,55 GB en disco y requiere aproximadamente 3-4 GB de RAM en ejecucion; Q8_0 ocupa 4,17 GB y necesita aproximadamente 5-6 GB.
- Moviles: el autor indica que Q4_K_M corre en telefonos Android e iOS con 8 GB o mas de RAM; Q8_0 esta pensado para telefonos de 16 GB o PC.
- GPU de escritorio: no se especifican modelos recomendados; por tamano, cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar ambas cuantizaciones con llama.cpp.
- Opciones de despliegue: llama.cpp y clientes compatibles con GGUF (PocketPal AI en Android/iOS, ChatterUI en Android, Termux + llama.cpp). No se documenta soporte para vLLM ni TGI.
- Parametros de muestreo recomendados por el autor: temperature = 0.7, top_p = 0.9, repeat_penalty = 1.08.
- Latencia y throughput: no disponibles; el autor afirma "primer token muy bajo" en modo no-thinking, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-EmoChat v2.0 | 4B | No disponible | Apoyo emocional en chino, movil offline | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Modelos de apoyo emocional en chino de 7B+ | 7B o superior | No disponible | Companero conversacional | Variable | No disponible |

El modelo se posiciona como una especializacion ligera del base Qwen3.5-4B: misma licencia Apache 2.0 y mismo tamano, pero con personalidad fijada en los pesos y cuantizaciones listas para movil. Frente a alternativas de mayor tamano, la ventaja es el despliegue en dispositivos con 8 GB de RAM; la contrapartida es la perdida de capacidades generales fuera del dominio conversacional en chino, no evaluada en la informacion disponible.

## Limitaciones y advertencias
- Entrenado exclusivamente en chino; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Dataset pequeno (990 conversaciones, ~3.000 turnos): riesgo de sobreajuste al estilo y de respuestas repetitivas o poco variadas.
- No es un instrumento clinico ni diagnostico; el autor lo declara explicitamente y recomienda derivar a profesionales y lineas de ayuda ante crisis.
- Riesgo de alucinacion en datos factuales: el afinado prioriza conversacion empatica, no precision informativa.
- El modo no-thinking reduce latencia pero elimina el razonamiento explicito; tareas que requieran calculo o planificacion no estan validadas.
- Las capacidades heredadas del base (tool calling, agentes, codigo, matematicas, multilingue) no se han verificado tras el afinado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y sus condiciones deben respetarse igualmente.
- El repositorio no incluye evaluaciones cuantitativas ni comparativas con otros modelos de apoyo emocional.
- El autor no documenta sesgos especificos; al tratarse de un modelo afinado en un dominio sensible, cabe esperar sesgos derivados del dataset y del base.

## Enlaces
- Hugging Face: https://huggingface.co/EasonMWS/Qwen3.5-4B-EmoChat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- PocketPal AI (cliente movil GGUF): no disponible como enlace en la informacion proporcionada
- ChatterUI (cliente Android GGUF): no disponible como enlace en la informacion proporcionada
- llama.cpp: no disponible como enlace en la informacion proporcionada
