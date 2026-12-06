# ikimyaii/Mamba-1.3B-semi-structured-EHWS-90pct-seed2

## Resumen

Mamba-1.3B-semi-structured-EHWS-90pct-seed2 es un checkpoint experimental del modelo de lenguaje Mamba-1.3B-100B de fla-hub, al que se le ha aplicado una poda semi-estructurada del 90 % mediante una variante del metodo EHWS (dos fases: poda local tipo ALPS seguida de ADMM global). Lo desarrolla el usuario ikimyaii y su interes es fundamentalmente metodologico: demuestra que es posible llevar un modelo de espacio de estados (SSM) a una esparsidad del 90 % con patron uniforme por fila, lo que permite un equilibrio perfecto de trabajo por fila en kernels especializados.

El modelo base es un Mamba puro de 1.334 millones de parametros entrenado sobre 100.000 millones de tokens, una arquitectura de espacio de estados selectivo sin atencion. Este checkpoint conserva la arquitectura y el tokenizador del modelo original, pero sustituye los pesos de las capas lineales internas de cada bloque (`in_proj`, `x_proj`, `out_proj`) por versiones podadas al 10 % de densidad, manteniendo densas las proyecciones `dt_proj`, las convoluciones `conv1d`, los parametros `A_log` y `D`, y los embeddings y la cabeza de salida.

Es relevante ahora porque la poda semi-estructurada de modelos SSM es un area poco explorada frente a los transformers, y este checkpoint publica resultados completos de perplejidad y zero-shot que permiten evaluar el coste real de comprimir un Mamba 10x. No obstante, el deterioro de calidad es sustancial (perplejidad en WikiText-2 de 37,22 frente a 10,03 del denso), por lo que debe tratarse como material de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, sin atencion) |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 90 % semi-estructurada (top 10 % por fila) |
| Modelo base | fla-hub/mamba-1.3B-100B |
| Tamano del repo | 5,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un Mamba selectivo estandar de 1.3B parametros, heredado integramente del modelo base fla-hub/mamba-1.3B-100B (entrenado sobre 100.000 millones de tokens). No hay cambios estructurales: la poda actua solo sobre los pesos de las capas lineales internas de los bloques. El checkpoint conserva densas las proyecciones `dt_proj` (aproximadamente el 2 % de los pesos lineales de cada bloque), las `conv1d`, los parametros `A_log` y `D`, los embeddings y el `lm_head`. Solo se podan `in_proj`, `x_proj` y `out_proj`, y lo hacen con un patron semi-estructurado uniforme: cada fila conserva exactamente el mismo numero de pesos no nulos (el 10 % superior), lo que garantiza equilibrio de carga por fila en kernels especializados.

El procedimiento de poda tiene dos fases. La fase 1 es local, de estilo ALPS, y reduce cada capa al 70 % minimizando el error de reconstruccion `||(W - W0) X||^2` con hessianos calculados sobre secuencias de calibracion de C4. La fase 2 es global: ADMM sobre la perdida de entropia cruzada y destilacion del modelo completo, con paso Z basado en `Diag(H)`, 128 rondas de 32 pasos, learning rate 0,0006, lambda constante de 0,01, beta2 de Adam 0,95 y semilla 2. Los datos de calibracion son las 32.768 secuencias de C4 de 2.048 tokens que usa el codigo oficial de ELSA, tokenizadas con el tokenizador del modelo (`fla-hub_hgrn-1.3B-100B`) y vistas una sola vez. El entrenamiento completo duro 4,09 horas en una A100 de 40 GB, evaluacion incluida. La esparsidad efectiva medida sobre los pesos finales es de 0,8999, verificada en las 144 capas podadas.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base, aunque fuertemente degradada por la poda.
- Razonamiento y conocimiento general limitados: la accuracy media zero-shot cae de 0,4350 a 0,3749.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas.
- No dispone de modo thinking, vision ni audio.
- Su interes practico esta en servir como artefacto de investigacion sobre poda de SSM, no en tareas de usuario final.

## Casos de uso

- Investigacion sobre compresion de modelos SSM: sirve como punto de referencia para medir el impacto de la poda semi-estructurada al 90 % en arquitecturas Mamba, comparando perplejidad y zero-shot contra el denso.
- Desarrollo de kernels de inferencia dispersa: al tener un patron uniforme por fila (mismo numero de no nulos en cada fila de las 144 capas podadas), es un banco de pruebas ideal para kernels que explotan equilibrio de carga por fila.
- Estudio de metodos de poda (ALPS + ADMM): permite reproducir y comparar la receta EHWS con otras tecnicas de compresion sobre el mismo modelo base y el mismo conjunto de calibracion C4.
- Analisis de destilacion de conocimiento en SSM: el checkpoint incluye la fase global con perdida CE + KD, util para estudiar como se transfiere el conocimiento del denso al podado.
- Evaluacion de robustez de tareas zero-shot bajo compresion: los resultados por tarea (arc, boolq, hellaswag, etc.) permiten analizar que capacidades se degradan mas y cuales se preservan (rte incluso mejora ligeramente).
- Docencia y experimentacion con esparsidad: modelo pequeno (1.3B) y repo de 5,3 GB que cabe en una sola GPU consumer para experimentos de inferencia y analisis de pesos.
- Baseline negativo en pipelines de evaluacion: util para calibrar umbrales de aceptacion de modelos comprimidos antes de desplegarlos.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (WikiText-2 y C4), en bf16 porque Mamba desborda en fp16. Ejecucion unica.

| Metrica | Denso | Este modelo |
|---|---|---|
| Perplejidad WikiText-2 | 10,03 | 37,22 |
| Perplejidad C4 | 14,12 | 35,27 |

Accuracy zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2329 | 0,1834 |
| arc_easy | 0,5644 | 0,3746 |
| boolq | 0,6040 | 0,5939 |
| hellaswag | 0,3898 | 0,2814 |
| openbookqa | 0,1980 | 0,1460 |
| rte | 0,5343 | 0,5415 |
| winogrande | 0,5217 | 0,5036 |
| Media | 0,4350 | 0,3749 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 2,7 GB solo para pesos (1.334 millones de parametros a 2 bytes), mas overhead de activaciones y cache de estado; el repo ocupa 5,3 GB, probablemente por incluir pesos en mas de una precision o metadatos.
- Cabe en cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090), asi como en A100 y H100.
- Requiere tener instalada la libreria `flash-linear-attention` (`import fla`) y cargar con `AutoModelForCausalLM.from_pretrained(...)`.
- Opciones de despliegue: al ser un Mamba puro, no es compatible con los runners estandar de transformers sin el soporte de FLA; llama.cpp, vLLM y TGI no estan documentados como soportados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor solo reporta el coste de la poda (4,09 horas en una A100 40 GB), no el de inferencia.
- Nota: aunque el modelo es pequeno en VRAM, la ventaja de velocidad de la esparsidad semi-estructurada solo se materializa con kernels que exploten el patron; con kernels densos el ahorro es de almacenamiento, no de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-1.3B podado 90 %) | 1,33B | no disponible | 37,22 | no disponible | Hugging Face |
| fla-hub/mamba-1.3B-100B (denso) | 1,33B | no disponible | 10,03 | no disponible | Hugging Face |
| Otros checkpoints de poda de ikimyaii (otras semillas/metodos) | ~1,33B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Deterioro severo de calidad: la perplejidad en WikiText-2 se multiplica por 3,7 (de 10,03 a 37,22) y la media zero-shot cae 6 puntos (de 0,4350 a 0,3749). No es apto para produccion sin una evaluacion especifica de la tarea.
- Riesgo elevado de alucinacion y de generacion incoherente, especialmente en tareas de razonamiento (arc_easy cae de 0,5644 a 0,3746 y hellaswag de 0,3898 a 0,2814).
- Licencia no especificada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base fla-hub/mamba-1.3B-100B antes de cualquier despliegue.
- Longitud de contexto no documentada en la informacion disponible.
- Idiomas soportados no documentados; el modelo base se entreno presumiblemente sobre datos mayoritariamente en ingles (C4), por lo que el rendimiento en castellano es incierto.
- Resultados de una sola ejecucion (semilla 2): no hay intervalos de confianza ni replicas, por lo que la variabilidad entre semillas no esta cuantificada.
- La esparsidad solo aporta ganancias reales con kernels especializados; en frameworks genericos el modelo ocupa menos pero no es mas rapido.
- Requiere la libreria `flash-linear-attention`; la integracion con ecosistemas de despliegue habituales (vLLM, TGI, llama.cpp) no esta documentada.
- Modelo sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-EHWS-90pct-seed2
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Libreria flash-linear-attention (requerida para cargar el modelo): no disponible en la informacion proporcionada
- Paper de Mamba: no disponible en la informacion proporcionada
- Codigo oficial de ELSA (protocolo de evaluacion y calibracion): no disponible en la informacion proporcionada
