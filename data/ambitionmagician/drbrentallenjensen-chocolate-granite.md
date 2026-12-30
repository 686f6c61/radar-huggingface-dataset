# ambitionmagician/drbrentallenjensen-chocolate-granite

## Resumen

Chocolate — the Granite Variant es un ajuste fino de dominio específico sobre `ibm-granite/granite-3.2-2b-instruct`, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). El modelo especializa la base de 2B parámetros en el dominio de la elaboración histórica de chocolate: temperado, molienda, conchado, moldeado y terminología de época extraída de textos de confitería de dominio público.

Forma parte de la línea Deep Archives, una colección de especialistas de dominio publicados con un protocolo de evaluación invariable: cada modelo se somete a un examen sellado de 50 preguntas contra su modelo base antes de publicarse. En este caso el entrenamiento (LoRA, r16) se realizó íntegramente en un Jetson Orin Nano de 4 GB, lo que convierte a este modelo en una demostración de viabilidad de ajuste fino en hardware de borde.

Su relevancia reside en dos aspectos: por un lado, es un caso documentado con transparencia inusual sobre los límites del proceso de entrenamiento (la ejecución se detuvo en el paso 122 de 500 por gradientes no finitos, y no se pudo reanudar); por otro, permite evaluar hasta qué punto un ajuste LoRA parcial sobre un base de 2B puede mejorar la recuperación de conocimiento de nicho frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Granite 3.2 2B, la model card la describe como MoE; los metadatos del Hub no confirman parametros activos) |
| Parametros totales | 2.533.531.648 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-3.2-2b-instruct`, un transformer de la familia Granite 3.2 de IBM. Sobre ese base se aplicó una sintonización LoRA de rango 16 (r16) con el "enlarged pack" de Deep Archives de chocolate: 1.340 filas y 201.762 tokens construidos exclusivamente a partir de textos de confitería de dominio público, con un examen sellado de 50 preguntas reservado antes del entrenamiento.

El registro de entrenamiento documenta que la ejecución se detuvo en el paso 122 de 500 por un mecanismo de salvaguarda ante lotes repetidamente no finitos; la salvaguarda guardó los pesos en lugar de permitir que gradientes corruptos los modificaran. Se intentó una reanudación supervisada: los pesos reanudados pasaron una auditoría completa de finitud, pero una sonda de crecimiento previa detectó gradientes no finitos en cuatro pasos, por lo que la reanudación fue vetada y la línea se cerró. El artefacto publicado es el checkpoint del paso 122 tal como se guardó.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas sobre elaboracion historica de chocolate.
- Recuperacion de terminologia de epoca (tempering, grinding, conching, molding) y de vocabulario confitero antiguo.
- Conversacion de un solo turno y multiturno (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Consulta de referencia sobre tecnicas historicas de confiteria: el modelo responde preguntas sobre temperado, molienda y conchado segun la formulacion de los textos originales, lo que resulta adecuado para proyectos de divulgacion o documentacion reconstructiva.
- Normalizacion de terminos en catalogacion de recetas antiguas: sirve para mapear vocabulario historico a descripciones comprensibles, dado que se entrena especificamente sobre ese lexico.
- Asistente en aplicaciones de historia culinaria o museos de alimentacion: genera explicaciones breves sobre procesos desaparecidos a partir de fuentes de dominio publico.
- Base para experimentos academicos de ajuste fino de bajo coste: sirve como caso de estudio reproducible de LoRA sobre Granite 2B en hardware de borde de 4 GB.
- Generacion de borradores divulgativos con fines historicos: textos que requieren citar practicas de epoca y no asesoramiento profesional moderno.
- Evaluacion comparativa de especializacion de dominio: el checkpoint del paso 122 con F1 0,283 frente a 0,176 del base permite medir la ganancia marginal de un presupuesto de entrenamiento muy reducido.

## Benchmarks y rendimiento

Los unicos datos disponibles son del examen sellado de 50 preguntas del propio autor:

| Metrica | Base model | Step 50 | Step 100 | Step 122 |
|---|---|---|---|---|
| F1 examen sellado | 0,176 | 0,261 | 0,279 | 0,283 |

Registro emparejado del paso 122 frente al base: 33 victorias, 14 derrotas, 3 empates. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en GGUF Q4; el tamano del repositorio es de 1,5 GB.
- El entrenamiento completo se realizo en un Jetson Orin Nano de 4 GB (perfil MAXN_SUPER), lo que indica que el modelo cabe holgadamente en hardware de borde.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, RTX 4090, etc.), presumiblemente en cuantizaciones Q4-Q5.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-chocolate-granite`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados en la ficha del modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| Chocolate — Granite Variant (este) | 2,53B | no disponible | Apache-2.0 | F1 0,283 en examen sellado propio de 50 preguntas |
| `ibm-granite/granite-3.2-2b-instruct` | 2B | no disponible | Apache-2.0 | F1 0,176 en el mismo examen |
| `drbrentallenjensen-chocolate` (edicion Qwen) | no disponible | no disponible | no disponible | no disponible |
| `drbrentallenjensen-candy` | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks independientes que permitan comparar con modelos generalistas de 2B como Qwen2.5-1.5B/3B o Llama 3.2 3B en este dominio; no disponible.

## Limitaciones y advertencias

- Entrenamiento parcial: el modelo corresponde al paso 122 de 500 y la reanudacion fue vetada al detectarse gradientes no finitos en 4 pasos. Los pesos estan en el limite de entrenabilidad; no se debe asumir que es extensible sin reentrenar desde el base.
- Riesgo de alucinacion: es un ajuste fino sobre un base de 2B con 201.762 tokens de datos; la recuperacion de detalles especificos puede ser incompleta, y el F1 de 0,283 indica margen amplio de mejora.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Contenido historico: los metodos e ingredientes de epoca pueden no cumplir los estandares de seguridad modernos; nada de lo que genere el modelo debe tratarse como asesoramiento profesional actual.
- Licencia Apache-2.0 permite uso comercial, pero al derivar del base de IBM conviene verificar las condiciones del modelo original.
- Sin estimaciones de latencia ni datos de contexto; cualquier uso en produccion requiere medir empiricamente antes de desplegar.
- El proyecto no presenta evaluacion externa ni revision por pares; el unico resultado publicado procede del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate-granite
- Modelo base: https://huggingface.co/ibm-granite/granite-3.2-2b-instruct
- Tienda del autor: https://drbrentallenjensen.gumroad.com
