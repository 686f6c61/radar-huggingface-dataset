# flintglass/PrismCode-35B-A3B-v2-GGUF

## Resumen

PrismCode-35B-A3B-v2 es un modelo de lenguaje especializado en generación de código, desarrollado por el usuario flintglass. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, construido sobre la familia Qwen3. El repositorio documentado aquí contiene únicamente las cuantizaciones GGUF del modelo base `flintglass/PrismCode-35B-A3B-v2`, pensadas para su ejecución con llama.cpp y Ollama.

El modelo se presenta como un especialista en código con resultados destacados en EvalPlus Strict (84,98 % macro, 90,85 % en HumanEval+ y 79,10 % en MBPP+) y en un benchmark propio fuera de distribución denominado PrismCode-Hard (87,50 %), con una reducción del 23 % en tokens generados. Su propuesta de valor es ofrecer rendimiento de nivel alto en tareas de programación con un coste de inferencia bajo, gracias a que solo activa unos 3.000 millones de parámetros por token.

La relevancia actual del modelo radica en la combinación de un diseño MoE eficiente con cuantizaciones GGUF verificadas que permiten desplegarlo en hardware de consumo (24 GB de VRAM para Q4_K_M) y en Apple Silicon. La licencia Apache 2.0 facilita su adopción comercial, aunque el soporte de idiomas declarado se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3 |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3.000 millones (aproximado, según model card) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (~21 GB), Q5_K_M (~24 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) heredada de la familia Qwen3, con 35.505 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta configuración permite que el coste computacional por token se aproxime al de un modelo denso de 3B, mientras que la capacidad total de parámetros se mantiene en el rango de 35B. Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

La model card indica que las cuantizaciones han sido verificadas con `llama-cli`, y el ejemplo de despliegue emplea `llama-server` con el flag `--jinja`, lo que sugiere soporte de plantillas de chat compatibles con el formato de instrucciones del modelo base. No se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de código en lenguajes de programación, con especial énfasis en Python según las etiquetas del repositorio.
- Razonamiento y resolución de problemas de programación, respaldado por los resultados en HumanEval+ y MBPP+.
- Generación de código eficiente en tokens: la model card reporta una reducción del 23 % en tokens en el benchmark PrismCode-Hard.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp y Ollama.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede desplegarse con llama.cpp u Ollama en estaciones de trabajo con 24 GB de VRAM o Apple Silicon, ofreciendo autocompletado y generación de funciones sin depender de servicios en la nube.
- Generación de tests unitarios: dado su rendimiento en HumanEval+ y MBPP+, es adecuado para producir casos de prueba y código de verificación a partir de especificaciones o firmas de funciones.
- Refactorización de código Python: la especialización en Python y su ventana de contexto configurable (el ejemplo usa 16.384 tokens) permiten procesar módulos completos y proponer reescrituras.
- Integración en pipelines de CI/CD: mediante el servidor compatible con endpoints (`llama-server`), puede exponerse como API HTTP interna para tareas de revisión de código o generación de parches automatizados.
- Prototipado rápido en entornos con hardware limitado: al activar solo ~3B parámetros por token, la latencia es inferior a la de un modelo denso de 35B, lo que lo hace apto para iteración interactiva en portátiles con GPU de consumo.
- Educación y formación en programación: puede generar explicaciones de código y ejemplos didácticos en inglés, aprovechando su naturaleza conversacional.
- Evaluación comparativa de modelos de código: sirve como referencia local para medir calidad frente a otros modelos en tareas de EvalPlus sin coste de API.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| EvalPlus Strict (macro) | 84,98 % |
| HumanEval+ | 90,85 % |
| MBPP+ | 79,10 % |
| PrismCode-Hard (OOD) | 87,50 % (+5,16 pts, -23 % tokens) |

Los datos proceden de la model card del autor y no se han verificado de forma independiente. No se proporcionan comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21 GB para Q4_K_M y ~24 GB para Q5_K_M.
- GPU recomendadas: no especificadas por el autor; por tamaño de VRAM, encajan GPU con 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 24 GB; también en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y Ollama.
- Latencia y throughput: no disponibles; la model card destaca la velocidad propia de un MoE con 3B activos, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| PrismCode-35B-A3B-v2 | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF / safetensors |
| Alternativas de la familia Qwen3 MoE | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de código de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica fiable con modelos alternativos.

## Limitaciones y advertencias

- El soporte de idiomas se limita al inglés, lo que restringe su uso en aplicaciones en castellano u otras lenguas.
- No se documentan mecanismos de mitigación de sesgos; al ser un modelo derivado de Qwen3, puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en APIs inexistentes o código con dependencias no verificadas.
- Los benchmarks reportados proceden del propio autor y no han sido validados de forma independiente.
- La longitud de contexto no está especificada; el valor de 16.384 tokens del ejemplo es solo una configuración de arranque, no el máximo garantizado.
- El repositorio solo contiene cuantizaciones GGUF; para otros formatos o fine-tuning es necesario acudir al modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen3 del que deriva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
