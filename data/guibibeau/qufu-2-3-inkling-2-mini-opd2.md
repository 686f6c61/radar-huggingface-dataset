# guibibeau/QuFu-2.3-Inkling-2-Mini-OPD2

## Resumen

QuFu-2.3-Inkling-2-Mini-OPD2 es un adaptador PEFT (LoRA de rango 64) desarrollado por Guillaume Bibeau-Laviolette sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parámetros totales y 3,4B activos. El adaptador se obtiene mediante destilación de política en línea (OPD, del inglés *on-policy distillation*) desde un modelo profesor mucho mayor, Inkling-2-Small (594B totales / 17B activos, TeacherGRPO v3), usando un corpus de destilación de 4.046 episodios verificados por ejecución con 23,78M de tokens validados en seis dominios, incluyendo finanzas cuantitativas, Rust y razonamiento.

La contribución técnica principal es doble: por un lado, el adaptador eleva el rendimiento del modelo base en un benchmark fronterizo de N=252 tareas disjuntas de un 51,98% a un 93,25% en Pass@4 con el componente raíz, y hasta un 94,44% Pass@4 y 85,32% CEGIS-3 combinando tres componentes LoRA en un *model soup* denominado TriSoup (rango efectivo R=192). Por otro lado, el autor documenta una solución al fenómeno de aniquilación de LoRA en NVFP4 (el delta de los pesos MoE convergidos tiene norma media ~1,15e-4, unas 100 veces menor que un paso de cuantización NVFP4), mediante una fusión residual separada por escalas NVFP4+MXFP8 que permite servir el modelo en una única RTX PRO 6000 Blackwell de 96 GB con latencias p50 de 218–249 ms.

El modelo es relevante ahora porque demuestra que la destilación de un profesor de 594B a un estudiante MoE de 26,4B puede cerrar el 95,5% de la brecha de rendimiento con un coste de entrenamiento declarado de 903,29 USD (1.539B tokens en el programa de becas Tinker), y porque publica los artefactos de despliegue exactos para servirlo en hardware Blackwell con cuantización NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini); adaptador LoRA PEFT de rango 64 con alpha 32 sobre las capas MoE y de atención |
| Parametros totales | 26,4B (modelo base); el adaptador LoRA r=64 añade parámetros sobre el base (tamaño exacto del adaptador no disponible) |
| Parametros activos | 3,4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos base y capas MoE), MXFP8 (componente residual del LoRA), BF16 (atención fusionada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PEFT); GGUF no disponible |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Modelo profesor | thinkingmachines/Inkling-2-Small (594B totales / 17B activos, TeacherGRPO v3) |
| Corpus de destilacion | guibibeau/inkling-2-frontier-k20-distill-v2 (4.046 episodios, 23,78M tokens) |
| Tamano del repositorio | 1,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 32 aplicado sobre el MoE Inkling-2-Mini (26,4B totales / 3,4B activos). El entrenamiento se realizó mediante destilación de política en línea (OPD) usando como profesor a Inkling-2-Small (594B totales / 17B activos) en su variante TeacherGRPO v3. El corpus de destilación está compuesto por 4.046 episodios verificados por ejecución en seis dominios, con K=20 y episodios CEGIS de dos turnos, sumando 23,78M tokens verificados. El coste declarado del programa de entrenamiento es de 903,29 USD para 1.539B tokens procesados.

El repositorio incluye además tres componentes LoRA de rango 64 (qufu23_r64_s3, qufu23_r64_w060_s1 y qufu22_r64_tv3_s1) que se combinan en un *model soup* con pesos 0,34 / 0,33 / 0,33 y rango efectivo R=192 (denominado TriSoup). La innovación técnica destacada es la fusión residual separada por escalas para LoRA MoE en NVFP4: la actualización del adaptador tiene una desviación estándar de ~1,15e-4, unas 100 veces por debajo de un paso de cuantización NVFP4 (~1e-2), lo que provoca aniquilación con una fusión ingenua (coseno de similitud 0,0002 y colapso del rendimiento Pass@4 al 50%). La solución propuesta mantiene el delta residual separado en MXFP8, logrando una similitud coseno de 0,9926 y una ratio de norma de 0,9954 respecto al delta original.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de esfuerzo configurable (por ejemplo, effort 0.6 o 0.9 en los benchmarks).
- Generación de código en Rust, con verificación de compilación (Compile@1) y corrección funcional; incluye tareas de Rust CLMM (market making de liquidez centralizada).
- Finanzas cuantitativas: el corpus de destilación y los benchmarks cubren el dominio MTX con políticas de riesgo de orden de mercado.
- Razonamiento matemático competitivo (AIME 2025).
- Tareas de ciberseguridad (*cyber*) y resolución de tareas de ingeniería de software (SWE).
- Generación y optimización de kernels CUDA (KernelBench-Verified nivel 3, arquitectura SM120).
- Episodios multi-turno con refuerzo mediante CEGIS (verificación iterativa a lo largo de dos turnos).
- Reducción del uso de tokens de cadena de pensamiento: entre el 45,7% y el 64,4% menos tokens CoT que el modelo base en benchmarks no vistos.
- Capacidades específicas de despliegue: empaquetado de LoRA MoE en tiempo de ejecución compatible con SGLang y CUDA graphs.

## Casos de uso

- Generación de código Rust en producción: el adaptador eleva el Compile@1 del modelo base del 45,63% al 98,02% en el benchmark de N=252 tareas disjuntas, lo que lo hace adecuado para pipelines de generación de código que deben compilar a la primera. Se integraría como adaptador PEFT sobre el base en un servidor de inferencia.
- Mejora de razonamiento matemático en asistentes técnicos: en AIME 2025 (n=30) pasa de 21/30 a 25/30 aciertos con un 45,7% menos de tokens de razonamiento, útil para aplicaciones educativas o de análisis que necesitan respuestas largas más económicas.
- Detección y revisión de vulnerabilidades (cyber): en el benchmark de ciberseguridad no visto, la precisión de dos turnos pasa del 61,7% al 78,3%, por lo que puede usarse en pipelines de auditoría donde se consulta el modelo con contexto adicional en una segunda vuelta.
- Agentía de ingeniería de software: la precisión de dos turnos en SWE no visto sube del 56,0% al 65,5%, permitiendo bucles de dos turnos (propuesta de parche y refinamiento con feedback) integrados en herramientas de desarrollo.
- Estrategias cuantitativas de market making: el modelo está destilado con datos de contratos Rust de liquidez centralizada y evaluación de riesgo MTX, por lo que encaja en la generación de lógica de cotización y control de riesgos de nivel de orden.
- Generación y optimización de kernels CUDA personalizados: en KernelBench-Verified L3 sobre SM120, el modelo base obtiene un 58% de corrección con un 20% de F1, y las variantes destiladas aumentan la tasa de compilación al 88%, sirviendo para asistentes de rendimiento en entornos Blackwell.
- Despliegue de bajo coste en una única GPU Blackwell de 96 GB: gracias al empaquetado residual NVFP4+MXFP8, el modelo puede servirse con latencia p50 de 218–249 ms y consumo de memoria muy inferior al modelo profesor de 594B.
- Extracción y destilación de capacidades del profesor hacia modelos pequeños: el repositorio documenta el pipeline completo (corpus, componentes LoRA, guiones de empaquetado) reutilizable por otros investigadores.

## Benchmarks y rendimiento

Evaluación en el benchmark fronterizo completo de N=252 tareas disjuntas (Zero Overlap, peticiones sin modificar):

| Modelo | Clase de parametros | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini | 26,4B | 40,87% | 51,98% | 41,67% | 45,63% | 9.071 |
| OPD^2 v1 (Gate 2B, r=32) | 26,4B | 56,75% | 83,33% | 62,30% | 75,00% | 6.312 |
| QuFu-2 (Gate 5, r=32) | 26,4B | 63,10% | 88,89% | 69,84% | 88,89% | 5.382 |
| qufu22_r64_tv3_s1 | 26,4B | 75,79% | 92,86% | 82,54% | 95,24% | 4.733 |
| qufu23_r64_w060_s1 | 26,4B | 75,40% | 93,25% | 82,14% | 93,65% | 4.585 |
| qufu23_r64_s3 (raíz) | 26,4B | 73,81% | 93,25% | 81,35% | 98,02% | 4.313 |
| QuFu-2.3-TriSoup | 26,4B | 72,22% | 94,44% | 85,32% | 93,25% | 4.619 |
| Profesor 594B TeacherGRPO v3 | 594B | 81,75% | 96,43% | 86,51% | 99,21% | 4.310 |

Benchmarks generales no vistos:

| Benchmark | Base Inkling-2-Mini | QuFu-2 (19 GB) | QuFu-2.3-TriSoup |
|---|---|---|---|
| AIME 2025 (n=30, effort 0.9) | 21/30 (70,0%) | 22/30 (73,3%) | 25/30 (83,3%) |
| Held-Out Cyber (n=60, p@1 / p@2) | 50,0% / 61,7% | 58,3% / 70,0% | 56,7% / 78,3% |
| Held-Out SWE (n=84, p@1 / p@2) | 45,2% / 56,0% | 45,2% / 57,1% | 50,0% / 65,5% |
| LiveCodeBench v6 (n=175, effort 0.6) | 94/175 (53,7%) | 102/175 (58,3%) | Pendiente en scorecards |
| KernelBench-Verified L3 (n=50, SM120) | 76% comp / 58% corr / 20% f1 | 88% comp / 50% corr / 26% f1 | Pendiente en scorecards |
| MTX Public-Dev cero tiros (5 tareas, P=1) | 33,17 (2 breaches) | 30,71 (0 breaches) | Pendiente en scorecards |

Comparación de métodos de fusión de LoRA MoE (capa 0 NVFP4 de Inkling-2-Mini, N=72):

| Método | Sim. coseno delta | Ratio norma delta | Pass@4 local | p50 de servicio |
|---|---|---|---|---|
| Fusión ingenua NVFP4 | 0,0002 | 0,076 | 50,0% | 186,1 ms |
| SwiGLU_NVFP4 en tiempo de ejecución | 0,2466 | 5,242 | Degradado | 218 ms |
| Residual separado NVFP4+MXFP8 | 0,9926 | 0,9954 | 94,44% | 218,2–248,9 ms |

## Requisitos de hardware

- La documentación indica un dimensionamiento para servicio en SGLang sobre una única RTX PRO 6000 Blackwell de 96 GB, con atención fusionada en BF16 y LoRA residual en MXFP8 y pesos base en NVFP4 (uso total de VRAM no especificado explícitamente, pero el despliegue es apto para 96 GB).
- El adaptador PEFT ocupa 1,5 GB en el repositorio; el modelo base Inkling-2-Mini en NVFP4 debe caber junto a las cachés de clave-valor en 96 GB, pero las cifras exactas de VRAM por cuantización no están publicadas.
- Una RTX 3060 o RTX 4090 no pueden ejecutar el modelo base de 26,4B con calidad completa; no se publican configuraciones para GPU de consumo.
- Latencia de servicio documentada: p50 de 218,2 a 248,9 ms por petición en la RTX PRO 6000 Blackwell, con compatibilidad completa con CUDA graphs y DSpark.
- Empaquetado rápido: el script `scripts/pack_tinker_moe_lora_runtime.py` construye el paquete fusionado (atención BF16 y LoRA MoE residual R=192) en aproximadamente 24 segundos.
- No se publica soporte específico para vLLM, llama.cpp, Ollama ni TGI; el único runtime documentado es SGLang.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@4 (N=252) | Compile@1 | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini | 26,4B (3,4B activos) | 51,98% | 45,63% | Apache 2.0 | Hugging Face | Punto de partida sin destilar |
| QuFu-2.3-Inkling-2-Mini-OPD2 (raíz) | 26,4B (3,4B activos) | 93,25% | 98,02% | Apache 2.0 | Hugging Face | Adaptador PEFT r=64, tokens medios 4.313 |
| QuFu-2.3-TriSoup | 26,4B (3,4B activos) | 94,44% | 93,25% | Apache 2.0 | Hugging Face (combinación de tres LoRA) | Mejor Pass@4 y CEGIS-3 |
| Profesor Inkling-2-Small | 594B (17B activos) | 96,43% | 99,21% | No disponible | Referenciado por el autor | 22,5x más grande, tokens medios 4.310 |

## Limitaciones y advertencias

- El autor reporta que los LoRA MoE entrenados en NVFP4 sufren aniquilación de actualizaciones (delta ~1,15e-4 frente a un paso de cuantización ~1e-2); es obligatorio usar el empaquetado residual NVFP4+MXFP8 o el rendimiento colapsa al 50% Pass@4.
- La xorofobia y los sesgos generales del modelo base no han sido evaluados en el repositorio; no hay información sobre sesgos ni sobre filtrado de contenido.
- Los resultados en LiveCodeBench v6, KernelBench-Verified L3 y MTX Public-Dev para QuFu-2.3-TriSoup están pendientes en los scorecards; solo están disponibles la salida del modelo base y de QuFu-2 de 19 GB.
- La licencia del adaptador es Apache 2.0, pero el modelo base está bajo la licencia de Thinking Machines; conviene verificar que los términos del base permiten el uso comercial derivado.
- El corpus de destilación cubre dominios estrechos (Rust, finanzas cuantitativas, matemáticas y ciberseguridad); no hay datos sobre capacidades multilingües ni sobre lenguajes de programación distintos de Rust y C/CUDA.
- La longitud de contexto y la política de cuantización no están documentadas, así que no se puede garantizar el comportamiento en contextos largos.
- La inferencia solo está documentada en hardware Blackwell de 96 GB con SGLang; no hay rutas de implementación para GPUs de consumo como RTX 4090 o para modelos de 24 GB.
- El único adaptador de raíz almacena 1,5 GB en el repositorio; el Triple Soup requiere combinar tres adaptadores y un script de empaquetado de 24 segundos, lo que introduce pasos adicionales en la implementación.

## Enlaces

- Tarjeta del modelo en Hugging Face: https://huggingface.co/guibibeau/QuFu-2.3-Inkling-2-Mini-OPD2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Corpus de destilación v2: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill-v2
- Corpus de destilación v1: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill
- Repositorio de guiones de empaquetado: `scripts/pack_tinker_moe_lora_runtime.py` (incluido en el repositorio de Hugging Face)
- Programas y scorecards mencionados: `scorecards/unseen6_qufu23_tri_soup.json`, `tri_soup_components/` (incluidos en el repositorio)
