# ambitionmagician/drbrentallenjensen-bright-boy

## Resumen

`drbrentallenjensen-bright-boy` es un modelo de generacion de texto derivado de Qwen3-1.7B mediante un ajuste fino con LoRA (proyecciones q/v, r=8, alpha=16), publicado como GGUF en Hugging Face por el investigador independiente Dr. Brent Allen Jensen dentro de su linea "Deep Archives". El modelo esta especializado en conocimiento practico historico extraido de cinco compendios de actividades para chicos de dominio publico (1882-1915), con 849.451 palabras de literatura de taller, campo y banco de trabajo.

El problema que resuelve es acotado pero concreto: responder preguntas sobre tecnicas de taller mecanico, electricidad basica de epoca, fotografia, imprenta, construccion de cometas y embarcaciones, y campismo, empleando la voz instructiva numerada de las fuentes originales. No es un modelo generalista: su utilidad depende de invocarlo en su formato de entrenamiento (pregunta seguida de `Solution:`) y de aceptar que el conocimiento devuelto es registro historico, no consejo moderno.

Es relevante ahora como ejemplo de especializacion de bajo coste (todo el entrenamiento se ejecuto en una estacion de trabajo HP Z440 con CPU Xeon E5-1650 v3) y de metodologia de evaluacion con preguntas selladas sin fuga de datos, un enfoque poco comun en ajustes finos de modelos pequenos publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B) con adaptadores LoRA (q/v, r=8, alpha=16) fusionados; cuantizacion Q4_K_M en GGUF |
| Parametros totales | 1.720.574.976 (~1,72 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens durante entrenamiento; no se especifica contexto nativo maximo en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (fichero `bright-boy-Q4_K_M.gguf`, 1.107.408.576 bytes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,72 mil millones de parametros, y se ajusta mediante LoRA sobre las proyecciones query y value con rango 8 y alpha 16. El receta de entrenamiento consiste en 300 pasos de optimizador con tasa de aprendizaje 1,5e-4, longitud de secuencia de 1024 tokens con empaquetado (packing), sobre 2.587 ejemplos de entrenamiento generados a partir de 1.600 pares pregunta-respuesta extraidos de las cinco obras fuente. No se menciona uso de RLHF, DPO ni decodificacion especulativa.

El corpus de ajuste fino comprende 849.451 palabras de textos de dominio publico: *The Boy Mechanic, Vol. 3* (1913, 255.591 palabras), *The Boy Mechanic, Book 2* (1915, 252.192 palabras), *Three Hundred Things a Bright Boy Can Do* de Harold Armitage (1910, 123.714 palabras), *The American Boy's Handy Book* de Dan Beard (1882, 111.946 palabras) y *The Sports and Pastimes of American Boys* de Henry Chadwick (1884, 106.008 palabras). Segun la model card, el corpus fue filtrado pasaje a pasaje para eliminar contenidos quimicos, electricos y pirotecnicos peligrosos segun estandares modernos. El modelo se entrena en un formato de continuacion plano (pregunta seguida de `Solution:`), no en formato conversacional de chat.

## Capacidades

- Generacion de texto en ingles con voz instructiva numerada de manual historico.
- Respuestas sobre tecnicas de taller: torneado, trabajo de madera y metal, practica de banco.
- Consultas sobre aparatos electricos sencillos de epoca, fotografia primitiva, imprenta, construccion de cometas y embarcaciones.
- Conocimiento de campismo y habilidades al aire libre segun la tradicion scout estadounidense de finales del siglo XIX.
- Denominaciones y unidades de medida historicas (period names and measures).
- Razonamiento y generacion de codigo: heredados de Qwen3-1.7B, pero debilitados o no garantizados tras el ajuste fino en un dominio tan estrecho; la model card no los lista como capacidades soportadas.
- No se documenta soporte de tool calling, function calling, agentes multistep, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Reconstruccion historica y documental: un investigador o conservador de museo consulta al modelo sobre como se construia un aparato concreto (un palomar giratorio, una bomba de agua manual) para redactar descripciones tecnicas precisas en un catalogo de exposicion.
- Edicion y anotacion de textos de dominio publico: el modelo puede generar notas explicativas o glosarios de terminos de taller de 1880-1915 para acompanar una reedicion digital de *The Boy Mechanic*.
- Educacion en historia de la tecnologia: un docente de secundaria pide explicaciones en voz de manual de periodo para ilustrar como se ensenaba mecanica antes de la electrificacion masiva.
- Generacion de contenido para museos interactivos o exposiciones: guiones breves en tono documental de epoca, activables desde una interfaz Ollama con el prompt en formato `Solution:`.
- Base para prototipos de asistentes de dominio restringido: muestra como un fine-tuning LoRA de menos de 2B parametros, entrenado en CPU, sirve para encapsular un corpus cerrado en un modelo desplegable en un portatil.
- Referencia metodologica: los resultados de examen sellado (F1 de 0,191 a 0,319 sobre 50 preguntas retenidas) sirven como caso de estudio para disenar evaluaciones sin fuga de datos en fine-tunings pequenos.
- Exploracion de preservacion de voz historica: escritura de parrafos con el estilo directo y numerado de los manuales, util para talleres de escritura creativa ambientada en la epoca.

## Benchmarks y rendimiento

La model card publica un examen sellado propio de 50 preguntas retenidas, con decodificacion greedy a precision completa en CPU (base + adaptador), no benchmarks estandar del sector.

| Metrica | Base (Qwen3-1.7B) | Bright Boy (paso 300, publicado) |
|---|---|---|
| F1 en examen sellado (50 preguntas) | 0,191 | 0,319 |
| Diferencia frente a base | — | +0,128 (umbral fijado en 0,241) |
| Victorias cara a cara | 4 | 41 |
| Empates | — | 5 |

Desglose por libro fuente:

| Obra | F1 base | F1 ajustado |
|---|---|---|
| *The Boy Mechanic, Book 2* (1915) | 0,199 | 0,364 |
| Beard — *The American Boy's Handy Book* (1882) | 0,248 | 0,340 |
| Chadwick — *The Sports and Pastimes of American Boys* (1884) | 0,302 | 0,339 |
| *The Boy Mechanic, Vol. 3* (1913) | 0,163 | 0,289 |
| Armitage — *Three Hundred Things a Bright Boy Can Do* (1910) | 0,128 | 0,240 |

Otros checkpoints evaluados en el mismo examen: paso 200 con 0,312 y paso 250 con 0,311. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con la cuantizacion Q4_K_M publicada (fichero de 1,1 GB), mas la sobrecarga del contexto (1024 tokens de entrenamiento como referencia).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM; GTX 1650, RTX 3050 o superiores sobran. Tambien funciona en CPU, como demuestra el propio entrenamiento y la evaluacion del autor en un Xeon E5-1650 v3.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en Raspberry Pi 4/5 con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (el autor proporciona comando `ollama run ambitionmagician/drbrentallenjensen-bright-boy`), y cualquier runtime compatible con GGUF. vLLM y TGI requieren pesos en safetensors, no incluidos en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 1,7B en Q4_K_M cabe esperar decenas de tokens por segundo en CPU moderna, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Notas |
|---|---|---|---|---|---|
| drbrentallenjensen-bright-boy | 1,72B | 1024 (entrenamiento) | Taller y oficios historicos 1882-1915 | Apache-2.0 | GGUF Q4_K_M; F1 0,319 en examen propio |
| Qwen/Qwen3-1.7B (base) | 1,72B | Contexto nativo del modelo base, no disponible en esta ficha | Generalista, razonamiento, codigo | Apache-2.0 | F1 0,191 en el examen del autor |
| drbrentallenjensen-homesteading / woodwork / metalwork | no disponible | no disponible | Otros dominios del mismo autor (Deep Archives) | no disponible | Misma metodologia de examen sellado |
| Llama 3.2 1B Instruct | 1,2B | 128k | Generalista | Llama 3.2 Community License | Alternativa generalista en el mismo rango de tamano |

La comparativa con alternativas del mismo nicho (modelos especializados en historia de la tecnologia) no esta disponible.

## Limitaciones y advertencias

- Sesgos de epoca: las fuentes son literatura estadounidense de 1882-1915 y arrastran las perspectivas sociales y de genero del periodo.
- Riesgo de alucinacion: con 1,7B de parametros y un ajuste fino estrecho, el modelo puede mezclar detalles de los cinco libros o inventar pasos de proyecto plausibles; los resultados F1 (~0,32) indican recuperacion parcial, no fiable sin verificacion contra la fuente.
- Contexto limitado: entrenado con secuencias de 1024 tokens; no se garantiza comportamiento correcto mas alla de esa longitud.
- Solo ingles: el etiquetado de idioma es exclusivamente `en`.
- Seguridad: la model card advierte explicitamente que el contenido es registro historico y no consejo actual; practicas de quimica, electricidad y pirotecnia de la epoca son peligrosas hoy. Aunque el corpus fue filtrado, la voz de periodo puede normalizar procedimientos obsoletos.
- Formato: no usa formato de chat estandar; invocado como modelo conversacional puede degradar respecto al modo `Solution:`.
- Licencia Apache-2.0, sin restricciones de uso comercial conocidas; hereda las condiciones del modelo base Qwen3-1.7B.
- Fiabilidad en produccion: los benchmarks son un examen propio de 50 preguntas con evaluacion automatica por F1; no hay evidencia de evaluacion humana ni externa.
- Modelo de nicho: descargas muy bajas (161 en el momento de la consulta) y sin validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-bright-boy
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tienda del autor: https://drbrentallenjensen.gumroad.com
- Otros modelos de la linea Deep Archives (segun la model card): drbrentallenjensen-homesteading, drbrentallenjensen-smollm2-homesteading, drbrentallenjensen-canning, drbrentallenjensen-perfumery, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-sewing (disponibles en el perfil del autor en Hugging Face y Ollama; no se han proporcionado URLs concretas)
