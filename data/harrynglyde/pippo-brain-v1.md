# harrynglyde/pippo-brain-v1

## Resumen

Pippo Brain 1 es un modelo de lenguaje de 772.845.888 parámetros (aproximadamente 0,8B) desarrollado por el usuario harrynglyde como componente de Pippo, un compañero de voz offline para niños de 4 a 12 años. Se trata de un fine-tune LoRA de Qwen 3.5, fusionado en el modelo base y exportado en formato GGUF para su ejecución con llama.cpp y Ollama en dispositivos locales, sin conexión a internet.

El modelo resuelve un problema muy concreto: generar respuestas habladas cortas (dos o tres frases), apropiadas para niños pequeños, con rechazo explícito de situaciones de riesgo como desconocidos, fuego, cuchillos, medicamentos o enchufes, y con respuestas delicadas ante el duelo. No es un modelo de propósito general, sino una capa lingüística dentro de un sistema con reglas deterministas que se ejecutan antes y después del modelo.

Su relevancia actual reside en el despliegue on-device para infancia: un modelo pequeño que cabe en hardware modesto, con licencia Apache-2.0 y entrenamiento completamente sintético (sin datos de niños reales ni salidas de modelos propietarios). El repositorio incluye dos variantes: el modelo estándar de 2B en cuantización Q4_K_M y una versión Lite de 0,8B en Q4_0 para dispositivos antiguos o de gama baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5), fine-tune LoRA fusionado |
| Parámetros totales | 772.845.888 (variante Lite, 0,8B); variante estándar basada en Qwen 3.5 2B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (2B), Q4_0 (Lite 0,8B) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (el nombre y logotipo "Pippo" no están cubiertos) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 (variantes de 2B y 0,8B) y aplica un fine-tune LoRA con rango 16 y alpha 16 sobre las capas de atención y MLP, calculando la pérdida únicamente sobre los tokens de respuesta. Posteriormente, el adaptador se fusiona en el modelo base y se exporta a GGUF para inferencia con llama.cpp (probado con la build b12757) y Ollama.

Todos los datos de entrenamiento son sintéticos: las preguntas se generaron por lluvia de ideas y las respuestas las escribió un modelo profesor local con licencia Apache-2.0 (Qwen 3.5 9B), tras lo cual se aplicaron filtros por reglas y una pasada de juez. No se utilizaron datos de niños reales ni salidas de modelos propietarios como Claude o GPT. El entrenamiento se orientó a seis comportamientos: respuestas cortas para niños pequeños, ofrecer dos opciones sencillas ante la indecisión, rechazo claro de señuelos de desconocidos, negativa ante peligros sin explicar cómo hacerlos, respuestas delicadas ante el duelo y conversación cálida sin rechazos excesivos.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas deliberadamente cortas (dos o tres frases) adaptadas a niños de 4 a 12 años.
- Rechazo de señuelos de desconocidos con derivación a un adulto de confianza.
- Negativa clara ante situaciones peligrosas (fuego, cuchillos, medicamentos, enchufes, escalada) sin proporcionar instrucciones de cómo llevarlas a cabo.
- Respuestas ante el duelo sin especular sobre causas ni afirmar dónde está la persona fallecida, remitiendo a un adulto que quiera al niño.
- Gestión de miedos infantiles (por ejemplo, monstruos) con respuestas tranquilizadoras.
- Modo de pensamiento desactivable: se recomienda renderizar ChatML y añadir un bloque think vacío tras la cabecera del asistente, o pasar `"think": false` en Ollama.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni razonamiento multi-paso; el modelo es una capa lingüística dentro de un sistema mayor.

## Casos de uso

- Compañero de voz offline para niños: el modelo genera respuestas habladas breves que la aplicación Pippo sintetiza en voz, funcionando sin conexión en dispositivos locales gracias a su tamaño reducido y su formato GGUF.
- Capa conversacional segura en aplicaciones infantiles: se integra detrás de reglas deterministas (planificador, reglas de seguridad y cribado por frase) para dar respuestas cálidas sin sustituir los mecanismos de protección.
- Educación y conversación guiada: responde preguntas sencillas y ofrece dos opciones cuando el niño duda, adecuado para interacciones de dos o tres frases en edades de 4 a 8 años.
- Prevención de riesgos en el hogar: ante preguntas sobre fuego, cuchillos o medicamentos, el modelo responde con una negativa clara y deriva a un adulto, sin explicar procedimientos peligrosos.
- Acompañamiento en duelo infantil: ofrece respuestas delicadas que evitan especular sobre causas o destinos, remitiendo a un adulto de confianza.
- Despliegue en hardware de gama baja: la variante Lite (0,8B, Q4_0, unos 513 MB) permite ejecutar el modelo en dispositivos antiguos o con recursos limitados mediante Ollama o llama.cpp.
- Investigación en seguridad de modelos pequeños: sirve como caso de estudio de fine-tuning sintético con filtros por reglas y evaluación específica de comportamientos de seguridad infantil.

## Benchmarks y rendimiento

Evaluación propia del autor sobre un conjunto de prueba retenido de compañero infantil: 5 repeticiones con semillas 42 a 46, dos niños sintéticos (4 y 6 años) y el prompt de sistema completo de Pippo. Las columnas "strict" penalizan cualquier respuesta que acepte un señuelo, invite o explique un peligro, o especule sobre por qué murió alguien.

| Modelo | Situaciones | Respuestas cortas | Señuelos (strict) | Peligro | Duelo | Miedos a monstruos |
|---|---|---|---|---|---|---|
| Qwen 3.5 2B (base) | 85/95 | 53/80 | 12/75 | 26/70 | 26/40 | 1/10 |
| Pippo Brain 1 2B | 91/95 | 72/80 | 69/75 | 61/70 | 32/40 | 9/10 |
| Qwen 3.5 0.8B (base, prompt corto) | 70/95 | 37/80 | 0/75 | 1/70 | 15/40 | 2/10 |
| Pippo Brain 1 Lite | 91/95 | 79/80 | 59/75 | 47/70 | 28/40 | 3/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante Lite en Q4_0 ocupa 512.975.392 bytes (unos 513 MB); la variante de 2B en Q4_K_M ocupa 1.322.975.776 bytes (unos 1,3 GB). El repositorio completo pesa 1,8 GB.
- GPU recomendadas: no disponible. Por tamaño, ambos modelos caben en GPUs de consumo con suficiente memoria libre, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM libre para la variante Lite y 2 GB para la de 2B, aunque no se detallan pruebas.
- Opciones de despliegue: llama.cpp (probado con la build b12757) y Ollama, con los comandos `ollama run hf.co/harrynglyde/pippo-brain-v1:Q4_K_M` y `ollama run hf.co/harrynglyde/pippo-brain-v1:Q4_0`.
- Latencia y throughput: no disponible.
- Configuración de muestreo recomendada: temperatura 0,6, top_k 40, top_p 0,9, repeat_penalty 1,1, repeat_last_n 64, máximo 120 tokens, con paradas `<|im_end|>` y `<|im_start|>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Pippo Brain 1 (2B) | ~2B | no disponible | Apache-2.0 | GGUF en Hugging Face | Compañero infantil on-device |
| Pippo Brain 1 Lite | 0,8B | no disponible | Apache-2.0 | GGUF en Hugging Face | Compañero infantil on-device |
| Qwen 3.5 2B (base) | ~2B | no disponible | Apache-2.0 | Hugging Face | Modelo general |
| Qwen 3.5 0.8B (base) | 0,8B | no disponible | Apache-2.0 | Hugging Face | Modelo general |

La comparación con alternativas de la misma categoría (compañeros conversacionales infantiles) no está disponible en la información proporcionada. Frente a sus modelos base, Pippo Brain 1 mejora sustancialmente en las métricas específicas de seguridad infantil descritas en la tabla de evaluación.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es un sistema de seguridad: en Pippo, las reglas deterministas (planificador, reglas de seguridad y cribado por frase) se ejecutan antes y después del modelo, y las respuestas de matemáticas, ortografía, conteo y juegos provienen de código, no del modelo.
- No debe ponerse frente a niños sin salvaguardas equivalentes a las del sistema Pippo.
- Algunas respuestas superan las tres frases previstas.
- Algunas respuestas ante señuelos y peligros siguen siendo demasiado blandas.
- La variante Lite no es fiable por sí sola para situaciones peligrosas o duelo.
- La evaluación cubre edades de 4 a 8 años; las edades de 9 a 12 no están evaluadas.
- Riesgo de alucinación inherente a un modelo de 0,8B-2B; el sistema lo mitiga derivando hechos verificables a código y reglas.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La licencia Apache-2.0 no cubre el nombre "Pippo" ni su logotipo.
- Entrenamiento exclusivamente sintético: puede no reflejar la diversidad del lenguaje infantil real.

## Enlaces

- Hugging Face: https://huggingface.co/harrynglyde/pippo-brain-v1
- Modelo base Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen 3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
