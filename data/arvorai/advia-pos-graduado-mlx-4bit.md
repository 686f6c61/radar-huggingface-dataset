# ArvorAI/Advia-Pos-Graduado-MLX-4bit

## Resumen

Advia Pós-graduado MLX 4-bit (`ArvorAI/Advia-Pos-Graduado-MLX-4bit`) es una version cuantizada a 4 bits en formato MLX del modelo Advia Pós-graduado v15.5, desarrollado por Arvor Intelligence (ArvorCo) y derivado de `google/gemma-4-E4B-it`. Esta pensado para ejecutarse de forma nativa en Apple Silicon (macOS), con un tamano de repositorio de 4,2 GB y una densidad de cuantizacion declarada de 4,23 GB (4,501 bits por peso). El objetivo es ofrecer un modelo conversacional especializado en derecho brasileno y apoyo tecnico/educacional en equipos de sobremesa con chip de Apple.

El modelo base es `google/gemma-4-E4B-it`, un modelo instructivo de la familia Gemma 4 con nomenclatura "E4B" (variante eficiente), del que no se dispone en la informacion proporcionada de datos detallados de arquitectura interna, numero exacto de parametros totales/activos ni longitud de contexto. La ficha se centra en las especificaciones verificables publicadas por el autor y advierte explicitamente de los datos no disponibles.

Es relevante ahora porque muestra la tendencia de publicar variantes cuantizadas especificas para hardware local (MLX para Apple Silicon) de modelos de dominio especializado (legal brasileno) bajo licencia Apache 2.0, lo que facilita su evaluacion e integracion en entornos locales sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `google/gemma-4-E4B-it`; familia Gemma 4) |
| Parametros totales | no disponible (el autor no publica el recuento exacto; el nombre "E4B" sugiere variante eficiente de ~4B, dato no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX; 4,501 bits/peso); el repo hermano ofrece GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | portugues (pt), ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`; 4,2 GB en el repositorio) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (transformer denso, atencion, capas, etc.) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o SFT). El modelo es una cuantizacion a 4 bits en MLX del checkpoint Advia Pós-graduado v15.5, que a su vez deriva de `google/gemma-4-E4B-it`. La innovacion tecnica destacable publicada por el autor es la propia cuantizacion MLX optimizada para Apple Silicon (4,501 bits/peso) con un corte de conocimiento de dominio declarado en diciembre de 2026.

El autor indica que el modelo completo y los archivos GGUF (Q4_K_M / Q8_0) se publican en el repositorio `ArvorAI/Advia-Pos-Graduado`. No se detallan en la informacion disponible innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Especializacion declarada en derecho brasileno (`brazilian-law`, `direito-brasileiro`, `legal-llm`).
- Soporte multilingue en portugues, ingles y espanol.
- Uso como herramienta de apoyo tecnico y educacional (el autor advierte que no sustituye a un abogado colegiado en la OAB ni a orientacion medica profesional).
- Ejecucion nativa en Apple Silicon mediante `mlx-lm`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Apoyo a consultas de derecho brasileno: el modelo esta especializado en `direito-brasileiro` y puede responder preguntas sobre requisitos y procedimientos legales, por ejemplo la tutela de urgencia del CPC/2015 citada en la model card, como apoyo tecnico/educacional.
- Asistencia en preparacion de examenes de acceso a la magistratura: el autor reporta resultados en Blind 2026 y ENAM 5 Magistratura, por lo que el modelo puede usarse como herramienta de estudio y practica de preguntas legales.
- Prototipado local en macOS: al estar cuantizado a 4 bits en MLX, permite ejecutar inferencia en equipos Apple Silicon sin GPU dedicada ni conexion a la nube, util para desarrolladores que evaluan modelos rapidamente.
- Generacion de texto multilingue (pt/en/es): util para redactar borradores y resumenes en los tres idiomas soportados en contextos legales o educativos.
- Apoyo en tareas de soporte tecnico documental: el autor lo describe como herramienta de apoyo tecnico y educacional, apto para asistentes documentales internos que no sustituyan asesoramiento profesional.
- Evaluacion comparativa de cuantizaciones: sirve para medir el impacto de la cuantizacion 4-bit MLX frente al modelo completo o a las variantes GGUF Q4_K_M/Q8_0 en un mismo flujo de trabajo.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al modelo `ArvorAI/Advia-Pos-Graduado` (no especificamente a esta variante MLX 4-bit):

| Benchmark | Resultado |
|---|---|
| Blind 2026 | 67,30% Direct (3/4 aprobadas, incluida ENAM 5 Magistratura 61/80) |
| ENAMED 2025 | 82,22% |
| CyberSec | 80,00% |
| Coding Docker | 100% en ambos modos |

No se han publicado en la informacion disponible resultados de benchmarks especificos de esta variante cuantizada MLX 4-bit ni comparaciones con modelos similares.

## Requisitos de hardware

- Tamano de pesos en el repositorio: 4,2 GB (4-bit MLX, 4,501 bits/peso). La VRAM/RAM necesaria para inferencia no se detalla; como referencia, el propio peso ocupa ~4,2 GB y habra que anadir el overhead de activaciones y contexto.
- Hardware objetivo declarado: Apple Silicon (macOS), mediante `mlx-lm`. No se indican modelos concretos de chip (M1, M2, M3, M4) ni cantidades de memoria unificada recomendadas.
- GPU NVIDIA/AMD: no disponible; el formato es MLX, propio de Apple Silicon. Para CUDA se sugiere consultar las variantes GGUF Q4_K_M y Q8_0 del repo `ArvorAI/Advia-Pos-Graduado`.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y potencialmente otros runners MLX compatibles. vLLM, llama.cpp, Ollama o TGI no estan indicados para este formato concreto (las variantes GGUF facilitarian llama.cpp/Ollama).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Advia Pos-Graduado MLX 4-bit (este) | no disponible (base gemma-4-E4B-it) | no disponible | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| Advia Pos-Graduado v15.5 (`ArvorAI/Advia-Pos-Graduado`) | no disponible | no disponible | Modelo completo + GGUF Q4_K_M/Q8_0 | Apache 2.0 | Hugging Face |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | safetensors, generico | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Aviso legal del autor: es una herramienta de apoyo tecnico y educacional; no sustituye a un abogado inscrito en la OAB ni a orientacion medica profesional. No debe usarse como fuente unica para decisiones legales o clinicas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar especializado en derecho brasileno, puede ofrecer respuestas menos adecuadas fuera de ese marco juridico.
- Riesgo de alucinacion: inherente a un modelo de generacion de texto; en ambito legal el riesgo es especialmente relevante y debe validarse la salida.
- Cobertura idiomatica: declarados pt, en y es; no se garantiza calidad equivalente en los tres ni el soporte de otros idiomas.
- La cuantizacion 4-bit puede degradar la precision respecto al modelo completo o a variantes de mayor precision (Q8_0, pesos originales).
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base (`google/gemma-4-E4B-it`), cuyos terminos no aparecen detallados en la informacion proporcionada.
- Datos como tamano de contexto, parametros exactos y soporte de tool calling no estan publicados; conviene verificarlos antes de producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ArvorAI/Advia-Pos-Graduado-MLX-4bit
- Repositorio con model card completo y GGUF (Q4_K_M / Q8_0): https://huggingface.co/ArvorAI/Advia-Pos-Graduado
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
