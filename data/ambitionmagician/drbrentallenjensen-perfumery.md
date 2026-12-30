# ambitionmagician/drbrentallenjensen-perfumery

## Resumen

`drbrentallenjensen-perfumery` es un modelo especializado en perfumeria clasica desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) como un fine-tune LoRA de SmolLM2-1.7B. El modelo resuelve un problema muy acotado: responder preguntas sobre perfumeria del siglo XIX basandose en dos tratados historicos de dominio publico (Piesse, 1857; Askinson, 1892), superando de forma medible al modelo base en ese dominio concreto.

Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de aproximadamente 1 GB (1.055.608.896 bytes), lo que permite ejecutarlo en hardware modesto, incluso en un Jetson Orin Nano, con respuestas en segundos. El modelo anuncia una mejora de +0.0684 puntos de F1 sobre el base en un examen sellado de 50 preguntas, con mejora en ambos libros fuente, lo que lo convierte en un caso representativo de especializacion vertical extrema sobre un modelo pequeno.

Es relevante ahora por su enfoque metodologico poco habitual: entrenamiento minuciosamente acotado (328 pares pregunta-respuesta verificados a mano, 300 pasos), auditoria de fuga de datos contra el examen y publicacion de limites explicitos. Sirve como referencia practica para quien quiera evaluar si un especialista pequeno de ~1 GB puede sustituir a un modelo generalista en un nicho concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B), fine-tune LoRA r8, alpha 16 en proyecciones q+v |
| Parametros totales | No disponible (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-1.7B` (Apache 2.0). Sobre el se aplico un fine-tune LoRA con rango 8 y alpha 16 sobre las proyecciones q y v, que posteriormente se fusiono con los pesos base y se cuantizo a GGUF Q4_K_M. El entrenamiento consistio en 300 pasos ejecutados en una NVIDIA Jetson Orin Nano.

Los datos de entrenamiento son 328 pares pregunta-respuesta revisados manualmente, extraidos de dos obras de dominio publico: *The Art of Perfumery* (G. W. Septimus Piesse, 1857) y *Perfumes and Their Preparation* (George William Askinson, 1892). El reparto fue de 279 ejemplos de entrenamiento (149 de Askinson y 130 de Piesse) y 49 de validacion (29 y 20 respectivamente). El autor declara una auditoria de fuga contra el examen sellado con solapamiento nulo en identificadores, preguntas exactas y preguntas normalizadas. El checkpoint publicado (ckpt-00275) se eligio por el resultado en el examen sellado; un segundo checkpoint del paso 300 obtuvo 0.3125 y no se publico. No se mencionan RLHF, DPO ni tecnicas adicionales de instruccion.

## Capacidades

- Generacion de texto en ingles, especializada en perfumeria clasica del siglo XIX: ingredientes, metodos y formulas de epoca.
- Respuesta a preguntas factuales sobre el contenido de las dos obras fuente de Piesse y Askinson.
- Capacidad de seguir el estilo y el vocabulario de los tratados historicos empleados como corpus.
- Herencia de las capacidades genericas del base SmolLM2-1.7B (fuera del dominio de perfumeria), aunque el fine-tune reduce deliberadamente la amplitud.
- Modelo single-turn, sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio, ni modo de pensamiento explicito.
- Multilingue: solo ingles.

## Casos de uso

- Consulta historica sobre perfumeria: responder preguntas concretas sobre ingredientes, proporciones y tecnicas descritas por Piesse y Askinson; adecuado por su especializacion y por el bajo coste de despliegue (~1 GB).
- Digitalizacion y enriquecimiento de archivos historicos: uso como asistente para resolver dudas sobre terminologia de los tratados de 1857 y 1892 durante la transcripcion o catalogacion.
- Reconstruccion de vocabulario tecnico: obtener el nombre historico de resinas, flores, destilados y procesos cuando se consulta un termino moderno, gracias al corpus period-specific.
- Educacion y divulgacion: explicar practicas de perfumeria del siglo XIX a estudiantes o curiosos en un entorno controlado, dejando claro el caracter historico de las respuestas.
- Prototipado de especialistas: servir como ejemplo reproducible (LoRA r8, 300 pasos, examen sellado) para quien quiera replicar un flujo de especializacion sobre SmolLM2 en otros nichos.
- Despliegue en hardware de borde: ejecucion en Jetson Orin Nano o equipos consumer con 1 GB de GGUF y llama.cpp u Ollama, para escenarios sin conectividad o con requisitos de baja latencia.
- Base para kits de investigacion: utilizado junto a la biblioteca de sujeto y embeddings que el autor ofrece fuera de Hugging Face.

## Benchmarks y rendimiento

Unico dato publicado: examen sellado de 50 preguntas (25 por libro) generadas a partir de pasajes reservados no vistos en entrenamiento, puntuadas con token-set F1.

| Modelo | F1 global | Askinson | Piesse |
|---|---|---|---|
| Base (SmolLM2-1.7B) | 0.2488 | 0.2081 | 0.2894 |
| Este modelo (ckpt-00275) | 0.3171 | 0.2509 | 0.3834 |
| Mejora | +0.0684 | +0.0428 | +0.0940 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1 GB para pesos Q4_K_M, mas overhead de contexto y de runtime (no cuantificado en la informacion).
- GPU recomendadas: no disponible. El autor entrena en Jetson Orin Nano y apunta a hardware "ordinario".
- Cabe en GPU consumer: si, por tamano de archivo (~1 GB). Modelos concretos recomendados: no disponibles.
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF; tambien Ollama (`ollama run ambitionmagician/drbrentallenjensen-perfumery`). No se declara soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en cifras. El autor indica respuestas "en segundos" en hardware ordinario.
- El recuento de parametros sin verificar no debe usarse para estimar VRAM; la referencia fiable es el tamano del archivo Q4_K_M (1.055.608.896 bytes).

## Comparativa con modelos similares

No disponible. No se han aportado modelos comparables de la misma categoria (especialistas de perfumeria clasica). Como referencia de base, el propio modelo se compara con SmolLM2-1.7B en el examen sellado (ver tabla de benchmarks): +0.0684 F1 global.

## Limitaciones y advertencias

- Conocimiento estrictamente historico: el entrenamiento procede de dos textos del siglo XIX; las formulaciones de epoca pueden no cumplir los estandares de seguridad o cosmetica actuales.
- No es asesoramiento cosmetico ni de produccion: las respuestas deben tratarse como ventana a la practica historica, no como instrucciones para preparar o aplicar sustancias.
- Fuera del dominio de perfumeria clasica hereda los limites del base SmolLM2-1.7B y ademas pierde amplitud por el propio diseno del fine-tune.
- Riesgo de alucinacion no cuantificado; el F1 global de 0.3171 indica que las respuestas distan mucho de ser exactas.
- Contexto: longitud no disponible; no asumir ventanas largas.
- Solo ingles.
- Licencia Apache-2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Tamanos de evaluacion muy pequenos (50 preguntas selladas, 279 de entrenamiento): los resultados pueden no generalizar fuera del corpus.
- Sin evaluacion independiente ni benchmarks estandar publicados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-perfumery
- Tienda del autor (kits Pro y biblioteca de sujeto): https://drbrentallenjensen.gumroad.com
