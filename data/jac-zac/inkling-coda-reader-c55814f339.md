# Jac-Zac/inkling-coda-reader-c55814f339

## Resumen

Inkling Coda-2 es un adaptador o lectura derivada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Jac-Zac en Hugging Face bajo licencia MIT. La model card describe una intervencion de "lectura" sobre las activaciones internas del modelo base: en lugar de usar la salida estandar, se leen diez visitas en el ultimo token de prompt y, a partir de la visita 41, se ejecutan las dos primeras capas nativas de Coda sobre la tercera salida de core-pass, decodificando con el mixer final, la normalizacion y la cabeza de vocabulario del propio Inkling.

El objetivo declarado es recuperar informacion oculta (productos aritmeticos) en puntos concretos de la conversacion. Segun la model card, en un panel aritmetico controlado esta lectura recupero ambos productos ocultos en 32/32 pares nuevos en el limite de respuesta, frente a 0/32 en el signo de interrogacion; el formato crudo obtuvo 0/32 pares completos en ambas posiciones. La entrada completa supero 288 de 390 preguntas puntuadas publicamente, con una media del 74,19 % entre conjuntos de datos.

Es relevante porque documenta una tecnica de interpretabilidad y extraccion de estado oculto sobre un modelo pequeno, con instrucciones de reproduccion, pesos fijados y un ZIP de envio. No obstante, el repositorio aparece con 0 GB de tamano y 0 descargas, por lo que la disponibilidad efectiva de artefactos no esta confirmada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de `thinkingmachines/Inkling-2-Mini`; la model card menciona capas nativas Coda y core-pass) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo indica 0.0 GB; se enlaza un arbol de pesos fijados en Hugging Face) |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura completa ni un proceso de entrenamiento convencional. La model card indica que se trata de una lectura sobre el modelo base `thinkingmachines/Inkling-2-Mini`: se leen diez visitas en el ultimo token de prompt suministrado y, en la visita 41, se ejecutan las dos primeras capas nativas de Coda en la tercera salida de core-pass. La decodificacion final usa el mixer final, la normalizacion y la cabeza de vocabulario de Inkling.

No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La contribucion tecnica declarada es el procedimiento de lectura y recuperacion de estado oculto en posiciones concretas de la conversacion, validado con un panel aritmetico controlado.

## Capacidades

- Recuperacion de informacion oculta (productos aritmeticos) en puntos especificos de la conversacion, segun el panel controlado de la model card.
- Lectura de estado interno en el ultimo token de prompt y en el limite de respuesta.
- Decodificacion mediante mixer final, normalizacion y cabeza de vocabulario del modelo base Inkling.
- Evaluacion sobre preguntas puntuadas publicamente (288/390, 74,19 % de media entre datasets).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Interpretabilidad de modelos: usar la lectura descrita para inspeccionar que informacion intermedia contiene el modelo en un token concreto y comparar posiciones de prompt y de respuesta.
- Auditoria de razonamiento aritmetico: reproducir el panel controlado de 32 pares para verificar si el modelo mantiene productos ocultos antes de responder.
- Investigacion en seguridad y alineamiento: analizar si el modelo dispone de informacion no reflejada en la salida textual, util para detectar discrepancias entre estado interno y respuesta.
- Evaluacion de tecnicas de extraccion de estado: comparar el formato de lectura propuesto frente al formato crudo, que segun la model card obtuvo 0/32 pares completos.
- Reproduccion academica: seguir las instrucciones de reproduccion y el ZIP de envio para validar los resultados reportados (288/390).
- Prototipado de sondas sobre modelos pequenos: adaptar el procedimiento de visitas y capas Coda a otros modelos base de tamano similar.
- Benchmarking interno: usar el panel aritmetico como prueba rapida de fidelidad de representaciones antes de desplegar variantes del modelo base.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Panel aritmetico, limite de respuesta | 32/32 pares nuevos con ambos productos ocultos recuperados |
| Panel aritmetico, signo de interrogacion | 0/32 |
| Formato crudo, ambas posiciones | 0/32 pares completos |
| Preguntas puntuadas publicamente | 288/390 superadas |
| Media entre datasets | 74,19 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio figura con 0.0 GB de tamano, por lo que no se puede estimar el coste de carga a partir de los metadatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling Coda-2 (esta ficha) | No disponible | No disponible | 288/390 en preguntas publicas; 32/32 en panel aritmetico | MIT | Repo con 0 descargas y 0 GB |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | No disponible | No disponible | No disponible | No disponible | Referenciado como base_model |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la lectura derivada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los resultados se limitan a un panel aritmetico y a preguntas puntuadas publicamente.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no estan indicados.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones propias no reflejadas aqui; conviene verificar su licencia antes de uso en produccion.
- El repositorio muestra 0 descargas, 0 likes y 0.0 GB de tamano, lo que sugiere que los artefactos pueden no estar disponibles o no haberse subido correctamente.
- La tecnica de lectura depende de detalles internos del modelo base (visitas, capas Coda, core-pass) y no es portable sin adaptacion.
- Los resultados reportados (32/32, 288/390) provienen de la propia model card y no se han verificado de forma independiente en la informacion disponible.
- No hay informacion sobre cuantizacion, formatos de pesos ni requisitos de despliegue, lo que dificulta su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jac-Zac/inkling-coda-reader-c55814f339
- Pesos fijados: https://huggingface.co/Jac-Zac/inkling-coda-reader-c55814f339/tree/c29d04d355ca1a4570b907c7f3b5c386178f9bfc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Instrucciones de reproduccion y ZIP de envio: referenciados en la model card como `submission/README.md` y `entry.zip`, sin URL directa disponible.
