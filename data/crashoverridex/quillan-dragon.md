# CrashOverrideX/Quillan-Dragon

## Resumen

Quillan-Dragon es un modelo de generacion de texto publicado por CrashOverrideX (JD) bajo el paraguas del proyecto Quillan-Ronin, una arquitectura cognitiva experimental disenada para funcionar bajo limites estrictos de tamano. El modelo se presenta como el tercer miembro de la familia, con una arquitectura basada en un consejo de 34 expertos con "dense-pull", pesos ternarios BitNet 1.58b y recurrencia GRT (R=2), orientada a inferencia en hardware de consumo.

Es importante senalar que la propia model card declara que el checkpoint nativo v5.5 de Dragon no esta verificado ni terminado a fecha de 16 de diciembre de 2026, y que no existen mediciones verificadas de forma del checkpoint, CE en held-out, perplejidad ni resultados de benchmarks. El artefacto descargable actualmente bajo este nombre corresponde a una release historica basada en tiiuae/Falcon3-1B-Instruct con el prompt de sistema de Quillan, y no debe citarse como rendimiento nativo de Dragon.

El modelo es relevante como objeto de estudio de arquitecturas "scale-in" (diseno arquitectonico frente a escalado de parametros), inferencia ternaria y formacion reproducible de modelos pequenos, pero no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diseno: consejo de 34 expertos con dense-pull, pesos ternarios BitNet 1.58b, recurrencia GRT (R=2). Artefacto publicado: basado en Falcon3-1B-Instruct |
| Parametros totales | no disponible (recuento sin verificar; no inferir tamano a partir de el) |
| Parametros activos | no disponible (dense-pull: todos los expertos contribuyen en cada token, sin top-k) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; pesos ternarios BitNet 1.58b en el diseno nativo |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 7.8 GB) |

## Arquitectura y entrenamiento

El diseno nativo de Dragon propone un consejo de 34 expertos con "dense-pull", en el que cada experto contribuye en cada token sin enrutamiento top-k ni omision de tokens. Los pesos son ternarios BitNet 1.58b con straight-through estimation, lo que reduce la huella de memoria y permite inferencia rapida en CPU y GPUs Pascal mediante `quillan.cpp`. El bloque central se ejecuta dos veces por token (recurrencia GRT con R=2).

El entrenamiento combina gradiente con Weight-Space Programming (WSP / EGGROLL-ES), una evolucion de adaptadores sin gradiente intercalada con el entrenamiento por gradiente, con rollback monotono sobre datos held-out. La gobernanza se plantea a nivel de sistema, como restriccion arquitectonica y no como filtro posterior a la generacion. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO. El checkpoint nativo v5.5 no esta verificado ni terminado; el artefacto publicado actualmente es una release historica basada en Falcon3-1B-Instruct con el prompt de sistema de Quillan.

## Capacidades

- Generacion de texto conversacional en ingles.
- Diseno previsto de razonamiento multi-paso mediante el consejo de expertos y la recurrencia GRT (no verificado en checkpoint nativo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible; la model card menciona "AGI-adjacent in behavior and autonomy only" como afirmacion del proyecto, no como capacidad medida.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: pesos ternarios BitNet 1.58b para inferencia en hardware de consumo; gobernanza a nivel de sistema; Weight-Space Programming como mecanismo de adaptacion.

## Casos de uso

- Investigacion en arquitecturas "scale-in": el modelo sirve como banco de pruebas para estudiar si el diseno arquitectonico (consejo de 34 expertos dense-pull, recurrencia R=2) puede compensar un numero reducido de parametros, comparando curvas de perplejidad frente a modelos densos de tamano similar.
- Estudio de inferencia ternaria: los pesos BitNet 1.58b permiten experimentar con kernels ternarios y medir latencia y throughput en CPU y GPUs Pascal mediante `quillan.cpp`, un escenario util para investigacion de despliegue de bajo consumo.
- Reproduccion de entrenamiento de modelos pequenos: el proyecto documenta mediciones con fecha (CE 5.5117 / perplejidad 247.6 en Mini v5.5) y un estandar de "prove-it-or-don't-claim-it", lo que lo hace util como caso de estudio de metodologia reproducible.
- Evaluacion de Weight-Space Programming (EGGROLL-ES): el modelo permite comparar adaptadores evolucionados sin gradiente frente a ajuste fino clasico, con rollback monotono sobre held-out como criterio de seleccion.
- Prototipado conversacional en ingles sobre hardware de consumo: el artefacto actual, basado en Falcon3-1B-Instruct, puede usarse para probar el prompt de sistema de Quillan en entornos GGUF ligeros, siempre que se trate como release historica no verificada.
- Analisis de gobernanza arquitectonica: investigar como restricciones a nivel de sistema (frente a filtros post-generacion) afectan al comportamiento del modelo en tareas de instruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del checkpoint nativo de Dragon en la informacion disponible. La model card indica explicitamente que no existen numeros verificados de forma del checkpoint, CE en held-out, perplejidad ni benchmarks a fecha de 16 de diciembre de 2026, y que cualquier cifra a escala frontier asociada al proyecto corresponde al harness cognitivo de Quillan sobre un modelo frontier de terceros, no a Dragon. Como referencia del proyecto, Mini v5.5 mide CE 5.5117 / perplejidad 247.6 en held-out (no convergido; objetivo perplejidad <= 7 no alcanzado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el).
- GPU recomendadas: no disponible; el diseno apunta a CPU y GPUs Pascal mediante `quillan.cpp`.
- Cabe en GPU de consumo: no confirmado; el proyecto declara que el diseno esta orientado a hardware de consumo, pero sin checkpoint nativo verificado.
- Opciones de despliegue: GGUF (compatible con llama.cpp y Ollama, segun los tags y la nota historica sobre una release Ollama basada en Falcon3); `quillan.cpp` para el diseno nativo; endpoints compatibles segun tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quillan-Dragon | no disponible (sin verificar) | no disponible | sin benchmarks verificados | Apache-2.0 | GGUF en HF (release historica no verificada) |
| Falcon3-1B-Instruct (base del artefacto actual) | 1B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | disponible en HF |
| Quillan-Ronin Mini v5.5 (mismo proyecto) | no disponible | no disponible | CE 5.5117 / perplejidad 247.6 (held-out, no convergido) | Apache-2.0 | en desarrollo |

No se dispone de datos suficientes para comparar Dragon con alternativas de su misma categoria (arquitecturas ternarias o MoE de bajo consumo) mas alla de las referencias del propio proyecto.

## Limitaciones y advertencias

- El checkpoint nativo v5.5 de Dragon no esta verificado ni terminado; no existen mediciones de forma, CE, perplejidad ni benchmarks.
- El artefacto descargable actualmente es una release historica basada en Falcon3-1B-Instruct con el prompt de sistema de Quillan, no un checkpoint nativo Quillan-Ronin; su comportamiento no debe citarse como rendimiento nativo de Dragon.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no documentados.
- Idiomas: solo ingles segun la model card; sin soporte multilingue declarado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado no verificado del checkpoint desaconseja su uso en produccion.
- Caveat de produccion: el proyecto declara que "Quillan-Ronin es AGI-adjacent en comportamiento y autonomia solo" y que no reclaman AGI; cualquier cifra frontier asociada al proyecto pertenece al harness sobre modelos de terceros, no a Dragon.
- El recuento de parametros no esta verificado; no debe usarse para inferir tamano de pesos ni requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Dragon
