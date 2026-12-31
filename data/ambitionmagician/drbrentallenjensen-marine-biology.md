# ambitionmagician/drbrentallenjensen-marine-biology

## Resumen

`ambitionmagician/drbrentallenjensen-marine-biology` es un modelo de lenguaje especializado en biologia marina, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de la organizacion `ambitionmagician`. Se trata de un ajuste (adapter fusionado) del modelo base `HuggingFaceTB/SmolLM3-3B`, cuantizado a GGUF en formato Q4_K_M y distribuido para ejecucion local sin dependencia de la nube.

El modelo resuelve la necesidad de asistencia conversacional offline en un dominio concreto: taxonomia marina, ciclos de vida, interacciones ecologicas, adaptaciones fisiologicas y conservacion. Con 3.075.098.624 parametros y un tamano de repositorio de 1,9 GB, esta disenado para correr en hardware de consumo mediante `llama.cpp` u Ollama, lo que permite su uso en campo, en vuelos o en entornos sin conectividad.

Su relevancia actual es limitada pero practica: es un ejemplo de destilado de dominio sobre un modelo pequeno (SmolLM3-3B) con licencia Apache-2.0, publicado como demostracion gratuita y acompanado de kits Pro de pago. No hay evidencia de benchmarks publicos independientes; el unico dato de rendimiento es una "receipt" del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B; arquitectura interna no detallada en la info disponible) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B` como base y aplica un adapter especializado en biologia marina que, segun la model card, se fusiona en los pesos base antes de la cuantizacion a GGUF Q4_K_M. No se especifican detalles de la arquitectura interna de SmolLM3-3B en la informacion proporcionada (dimensiones, numero de capas, tipo de atencion o embeddings), ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF/DPO.

La unica innovacion tecnica documentada es la fusion del adapter y el proceso de cuantizacion. El autor reporta como evidencia de entrenamiento un "sealed exam receipt" con un delta de **+0,7355 mean token-set F1** sobre el modelo base en un examen propio de biologia marina ("templated in-distribution drills"), y advierte explicitamente que una puntuacion de simulacro no constituye garantia de rendimiento en campo. No se describe el dataset de entrenamiento ni su procedencia.

## Capacidades

- Generacion de texto conversacional en ingles sobre biologia marina (taxonomia, ciclos de vida, redes troficas, adaptaciones fisiologicas, conservacion).
- Capacidad de explicar conceptos de forma sencilla, comparar opciones y desarrollar ejemplos trabajados ("walk through a worked example").
- Generacion de preguntas tipo examen y simulacion de quiz.
- Ayuda para redactar preguntas dirigidas a expertos humanos.
- Ejecucion totalmente offline en runners compatibles con llama.cpp y Ollama.
- Compatible con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- No se documentan capacidades de tool calling, function calling, uso de agentes, multimodalidad ni modo thinking con etiquetas think en la informacion disponible.

## Casos de uso

- Estudio y repaso academico de biologia marina: el modelo actua como companero de estudio offline que explica conceptos, compara dos taxones o fenomenos y genera preguntas de examen antes de una prueba.
- Docencia en aula o laboratorio: preparacion de preguntas de quiz y simulacros para alumnos, con la ventaja de ejecutarse en equipos del centro sin cuentas ni conexion a internet.
- Trabajo de campo sin conectividad: consulta de taxonomia y adaptaciones fisiologicas en embarcaciones, zonas costeras o vuelos donde no hay red, usando Ollama en un portatil.
- Planificacion de actividades educativas (lecciones de marea, acuarios): el modelo puede proponer fichas y actividades basadas en la consulta del usuario, siempre sujeto a verificacion con fuentes primarias.
- Asistencia a la redaccion de preguntas para expertos: borradores de consultas para biologos, gestores de conservacion o autoridades regulatorias.
- Demostracion tecnica de especializacion por dominio: caso de referencia para evaluar el patron "base pequeno + adapter de dominio + GGUF", replicable en otros dominios por desarrolladores que quieran distribuir especialistas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato reportado por el autor es una evaluacion propia (no independiente) con un delta de **+0,7355 mean token-set F1** sobre el modelo base `SmolLM3-3B` en un examen de biologia marina generado con plantillas in-distribution. No hay resultados en MMLU, HumanEval, GSM8K ni comparaciones con terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para los pesos en Q4_K_M, mas la memoria para el contexto y el KV cache (no especificada por el autor).
- GPU recomendadas: cualquier GPU con al menos ~3-4 GB de VRAM; cabe con holgura en RTX 3060, RTX 4060, RTX 4070, RTX 4090 o superiores. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 4 GB o mas, y en CPU mediante llama.cpp (rendimiento no medido).
- Opciones de despliegue: `ollama run ambitionmagician/drbrentallenjensen-marine-biology`, cualquier runner compatible con llama.cpp, y descarga directa del GGUF desde Hugging Face.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables especializados en biologia marina ni de benchmarks que permitan una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| drbrentallenjensen-marine-biology | 3.075 M | no disponible | Apache-2.0 | HF + Ollama (GGUF Q4_K_M) | Especializado en biologia marina, solo ingles |
| HuggingFaceTB/SmolLM3-3B (base) | ~3.000 M | no disponible | no disponible en esta ficha | HF | Modelo base general; el autor reporta +0,7355 mean token-set F1 sobre el en el examen propio |
| Alternativas especializadas de dominio | no disponible | no disponible | no disponible | no disponible | No documentadas en la informacion disponible |

## Limitaciones y advertencias

- Modelo pequeno: el propio autor advierte que "puede ser fluido y estar equivocado"; riesgo elevado de alucinacion en datos taxonomicos, cifras biologicas y referencias.
- Solo ingles: el uso en castellano no esta soportado ni evaluado.
- Contexto desconocido: no se indica la longitud de contexto, por lo que la ventana real de conversacion no puede planificarse con fiabilidad.
- No es sustituto de juicio profesional: el autor indica que debe usarse como ayuda de estudio y referencia, no como sustituto de juicio profesional, regulacion vigente o procedimiento de campo.
- Evaluacion no independiente: la unica metrica publicada es un examen propio templated in-distribution, con riesgo de sobreajuste al formato de evaluacion.
- Cuantizacion unica: solo se ofrece Q4_K_M, con perdida de precision potencial frente a pesos completos y sin versiones superiores disponibles en la info publicada.
- Licencia Apache-2.0 permite uso comercial y modificaciones con atribucion; debe conservarse la nota de licencia y las condiciones del modelo base SmolLM3-3B.
- Contenido promocional y donaciones: la model card incluye direcciones de criptodivisas y promocion de kits de pago; es contenido informativo no verificable y no debe tratarse como instruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-biology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-biology
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Perfil del autor mencionado en la search web (sin relacion con el modelo): https://fr.linkedin.com/in/kave-moloudi-5b4938b3
