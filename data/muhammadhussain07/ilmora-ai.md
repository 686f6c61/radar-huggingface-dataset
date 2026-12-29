# muhammadhussain07/ilmora-ai

## Resumen

Ilmora AI es un adaptador LoRA de generacion de texto desarrollado por Muhammad Hussain sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (Apache 2.0) de Alibaba Cloud. Se presenta como un asistente conversacional orientado a tareas cotidianas: redaccion, publicaciones y pies de foto para redes sociales, respuestas a clientes, preguntas de estudio y tareas generales de productividad.

La version publicada (v3, marcada como early release) se ha afinado con LoRA sobre 3.506 ejemplos creados por el autor durante 3 epochs, con una perdida final de 0,58. Declara soporte para ingles y urdu. Al estar construido sobre un modelo de 1.5B parametros en formato adaptador, su huella es muy pequena (el repositorio ocupa 0,1 GB) y puede ejecutarse en hardware de consumo.

Su relevancia es limitada pero practica: sirve como ejemplo de ajuste ligero (LoRA) de un modelo pequeno para un nicho concreto y como base experimental para despliegues en local. No hay descargas ni "likes" registrados en el momento de la consulta y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,1 GB, compatible con adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Ilmora AI no es un modelo entrenado desde cero: es un adaptador LoRA aplicado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros con atencion causal estandar. El adaptador se entreno durante 3 epochs sobre un conjunto de 3.506 ejemplos generados por el autor, alcanzando una perdida final de 0,58. No se especifica la composicion del dataset ni si hubo etapas de RLHF, DPO u otros ajustes de alineamiento; el modelo base si incorpora instruction tuning.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, MoE, etc.). El interes del proyecto reside en la metodologia ligera: un adaptador de bajo rango sobre un modelo pequeno open source, entrenado con un dataset modesto de nicho.

## Capacidades

- Generacion de texto conversacional en ingles y urdu.
- Redaccion de publicaciones y pies de foto para redes sociales.
- Respuestas a mensajes de clientes (soporte basico).
- Apoyo en tareas de estudio y preguntas generales.
- Asistencia en tareas cotidianas de productividad.
- No hay informacion sobre tool calling, function calling, uso de agentes, modo thinking, vision ni audio; se asume que no estan soportados o no estan documentados.

## Casos de uso

- Redaccion de contenido para redes sociales: generar publicaciones y pies de foto para marcas pequenas, aprovechando que el modelo se ha afinado con ejemplos de este tipo.
- Respuestas a clientes en mensajeria: redactar borradores de respuestas a comentarios y consultas frecuentes en ingles o urdu.
- Apoyo a estudiantes: resolver preguntas de repaso y generar resumenes breves de material de estudio.
- Asistente personal de escritura: corregir y reformular textos cortos en local, sin depender de APIs externas.
- Prototipado de chatbots en hardware de consumo: al ser un adaptador de 0,1 GB sobre un modelo de 1.5B, es viable desplegarlo en portatiles o GPUs modestas para pruebas.
- Base para ajustes posteriores: el adaptador sirve como punto de partida para experimentar con LoRA en dominios concretos.
- Demostracion educativa: ejemplo de pipeline de fine-tuning ligero con Qwen2.5 y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo base de 1.5B parametros: cabe en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090) y en CPU con cuantizacion en 4-8 bits.
- VRAM estimada: alrededor de 3-4 GB en fp16 para el modelo base; no se proporciona informacion sobre el adaptador ni sobre cuantizaciones especificas.
- Despliegue: compatible con frameworks estandar para modelos Qwen2.5 (llama.cpp, Ollama, vLLM, TGI, transformers con PEFT), aunque el autor no documenta recetas concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| Ilmora AI (adaptador sobre Qwen2.5-1.5B) | 1.5B (base) | no disponible | Apache 2.0 | sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la informacion | Apache 2.0 | sin datos en esta ficha |
| SmolLM2-1.7B-Instruct | 1.7B | no disponible en la informacion | Apache 2.0 | sin datos en esta ficha |
| Phi-3-mini (3.8B) | 3.8B | no disponible en la informacion | MIT | sin datos en esta ficha |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version temprana (v3) y el propio autor advierte de que puede cometer errores.
- Entrenado con solo 3.506 ejemplos: cobertura limitada de dominios y riesgo elevado de respuestas pobres o repetitivas fuera del nicho.
- Riesgo de alucinacion alto por tratarse de un modelo de 1.5B y por el escaso dataset de ajuste.
- Solo declara ingles y urdu; el castellano no esta soportado de forma explicita.
- No se documentan evaluaciones de sesgo ni de seguridad.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente al modelo base.
- Sin descargas ni validacion de la comunidad en el momento de la consulta.
- Licencia Apache 2.0: permite uso comercial, pero conviene respetar la atribucion al modelo base de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/muhammadhussain07/ilmora-ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Portfolio del autor: https://muhammadhussain-portfolio.vercel.app
