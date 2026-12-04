# mangaba-ai/Mangaba-Reforma-Tributaria-1.7B

## Resumen

Mangaba Reforma Tributaria 1.7B es un adaptador LoRA publicado por Mangaba AI sobre el modelo Qwen3-1.7B en cuantizacion 4 bits de la comunidad MLX (mlx-community/Qwen3-1.7B-4bit). Su proposito es responder preguntas sobre la reforma tributaria del consumo en Brasil, cubriendo la Enmienda Constitucional 132/2023, la Ley Complementaria 214/2025, el IBS (Impuesto sobre Bienes y Servicios), la CBS (Contribucion sobre Bienes y Servicios) y el Impuesto Selectivo. El adaptador responde en portugues y cita la norma y el articulo que fundamentan cada respuesta.

El modelo sustituye a la version anterior mangaba-reforma-tributaria-2b, construida sobre Gemma 2 2B, y mejora sus resultados en la evaluacion interna de 69 preguntas fuera del conjunto de entrenamiento: la tasa de acierto en el articulo citado pasa del 52,2% al 56,5% y la de acierto en la norma citada del 55,1% al 60,9%. Es un ajuste de dominio muy especifico, orientado a consultas normativas, no un modelo de proposito general.

La relevancia actual es acotada: se trata de un adaptador de nicho para el mercado brasileno, distribuido en formato MLX y pensado para ejecutarse en hardware Apple Silicon. No hay informacion publica sobre benchmarks estandar ni sobre despliegue en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), adaptador LoRA |
| Parametros totales | 1,7 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | 4 bits (base mlx-community/Qwen3-1.7B-4bit); otras no disponibles |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA compatible con mlx-lm) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros, en su version cuantizada a 4 bits para MLX. El ajuste es un LoRA con rango 16 aplicado sobre 16 capas, tasa de aprendizaje 1e-4 y 600 iteraciones, ejecutado en MLX sobre un Mac mini M4. No se especifica en la informacion disponible si hubo fases de RLHF o DPO, ni el numero total de tokens de entrenamiento.

El conjunto de datos, mangaba-ai/reforma-tributaria-instruct, fue construido por Mangaba AI a partir de los textos oficiales de la EC 132/2023 y la LC 214/2025, obtenidos del portal Planalto y de los datos abiertos de la Camara y del Senado de Brasil. La evaluacion se realizo sobre 69 preguntas fuera del conjunto de entrenamiento, identicas para esta version y la anterior basada en Gemma 2 2B.

## Capacidades

- Generacion de texto en portugues centrada en normativa tributaria brasilena.
- Respuesta con citacion explicita de la norma (EC 132/2023, LC 214/2025) y del articulo aplicable.
- Cobertura de IBS, CBS e Impuesto Selectivo.
- Consultas de interpretacion normativa de dominio acotado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del portugues.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consulta normativa interna: un equipo fiscal o contable puede preguntar que articulo de la LC 214/2025 regula un aspecto concreto del IBS y obtener la referencia normativa, aprovechando el entrenamiento especifico sobre los textos oficiales.
- Asistencia en la redaccion de dictamenes: el modelo sirve como primer borrador de fundamentacion legal, citando norma y articulo, que un especialista revisa despues.
- Formacion de equipos: generacion de preguntas y respuestas de apoyo para onboarding de personal en la reforma del consumo brasilena.
- Clasificacion y enrutado de consultas: dado su conocimiento del dominio, puede usarse para identificar a que tributo (IBS, CBS o IS) se refiere una consulta antes de derivarla.
- Prototipado en local sobre Apple Silicon: al estar en formato MLX y 4 bits, permite iterar en un Mac mini M4 sin infraestructura GPU.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3-1.7B, puede combinarse o extenderse con otros adaptadores del mismo modelo base para ampliar el dominio.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre 69 preguntas fuera del conjunto de entrenamiento:

| Metrica | Version anterior (Gemma 2 2B) | Esta version (Qwen3 1.7B) |
|---|---|---|
| Articulo correcto | 52,2% | 56,5% |
| Norma correcta | 55,1% | 60,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 1,7B en 4 bits, la huella es reducida y cabe en memoria unificada de equipos Apple Silicon.
- GPU recomendadas: el autor lo ejecuta en un Mac mini M4; no se documentan GPU NVIDIA recomendadas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano y la cuantizacion a 4 bits, aunque no se aportan cifras oficiales.
- Opciones de despliegue: mlx-lm (unica via documentada, mediante `mlx_lm.generate` con `--adapter-path`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Reforma Tributaria 1.7B | 1,7B (base) + LoRA | no disponible | 56,5% articulo / 60,9% norma (eval interna) | Apache-2.0 | Hugging Face, formato MLX |
| mangaba-reforma-tributaria-2b (version anterior) | 2B (base Gemma 2) | no disponible | 52,2% articulo / 55,1% norma (eval interna) | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos para comparar con otros adaptadores de dominio tributario brasileno.

## Limitaciones y advertencias

- Dominio muy restringido: esta especializado en la reforma tributaria del consumo brasilena y no debe usarse como modelo de proposito general.
- Tasa de error relevante: incluso en su dominio, solo acierta el articulo en el 56,5% de los casos y la norma en el 60,9%, por lo que requiere verificacion humana en cualquier uso profesional.
- Riesgo de alucinacion normativa: puede citar articulos o normas inexistentes o desactualizadas; toda referencia debe contrastarse con el texto oficial.
- Solo portugues: no se documenta soporte de otros idiomas, incluido el castellano.
- Formato MLX: el despliegue esta ligado al ecosistema Apple Silicon y a mlx-lm; no hay pesos en safetensors ni GGUF documentados.
- Estado legal del titular: la model card indica que Mangaba AI esta en constitucion y que la titularidad figura a nombre del fundador, Dheiver Santos, hasta la apertura del CNPJ.
- Licencia: Apache-2.0 para el modelo base y el ajuste, aunque la model card reclama propiedad intelectual sobre el ajuste y los pesos resultantes; conviene revisar la compatibilidad antes de un uso comercial.
- Sin datos de benchmarks estandar ni de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Reforma-Tributaria-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/reforma-tributaria-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base cuantizado MLX: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Sitio de Mangaba AI: https://mangaba.ia.br
