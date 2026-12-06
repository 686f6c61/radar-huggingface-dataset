# gostar77/qwen3.8-flash-next-u4-w6-bf16ple-radiance

## Resumen

Qwen3.8-Flash-Next U4/W6NL BF16-PLE (Radiance RAD2) es una cuantizacion del checkpoint BF16 de Qwen3.8-Flash-Next, publicada por el usuario gostar77 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresion de pesos que reduce el checkpoint original a 170,42 GiB (183,0 GB de repositorio) mediante el formato Radiance RAD2. El artefacto contiene 51.489 tensores de pesos.

La relevancia del modelo reside en su esquema de cuantizacion mixta: usa U4-trellis para las proyecciones gate/up de los expertos, W6NL con grupos de 64 para las proyecciones down de los expertos, U5-trellis para `attn_qg` y `ssm_inz`, y mantiene en BF16 tanto las capas PLE y de vision como un conjunto de expertos "protegidos". Esto sugiere que el modelo base combina mecanismos de atencion con componentes SSM y una arquitectura de mezcla de expertos (MoE), aunque la model card no detalla la arquitectura completa del checkpoint original.

El interes practico esta en que permite ejecutar un modelo de gran tamano con requisitos de memoria notablemente inferiores a los del BF16, con una fidelidad de distribucion de siguiente token medida (KL media de 0,11061 y acuerdo top-1 del 92,04 % frente a la referencia BF16). Requiere Radiance 2.2.0 o superior para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM y mezcla de expertos (MoE), segun los nombres de tensores de la model card; no se detalla la configuracion completa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | U4-trellis (gate/up de expertos), W6NL grupo 64 (down de expertos), U5-trellis (`attn_qg`, `ssm_inz`), BF16 (PLE, vision y expertos protegidos) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | Artefacto Radiance RAD2 (`.rad`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantizacion derivada del checkpoint BF16 de Qwen3.8-Flash-Next. La nomenclatura de los tensores cuantizados (`attn_qg`, `ssm_inz`, proyecciones gate/up/down de expertos) indica que el modelo base combina atencion con capas de espacio de estados (SSM) y una capa de mezcla de expertos. La receta de cuantizacion (`qwen4exp-u4-w6nl-bf16ple.recipe`) describe los ajustes de calibracion, aunque las "Grams" de calibracion originales no se incluyen en el repositorio.

La innovacion tecnica principal es el esquema de cuantizacion mixta por tipo de tensor: los expertos reciben 4 bits con codificacion trellis en gate/up y 6 bits con normalizacion por grupos en down, mientras que las proyecciones de atencion y SSM usan 5 bits trellis y las capas PLE, vision y ciertos expertos protegidos se mantienen en BF16. El soporte de U4-trellis en gate/up combinado con W6NL en down esta integrado en la rama `main` de Radiance 2.2.0; originalmente se probo en la rama `feat/qwen4exp-u4-w6nl` en el commit `077f2b42`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Razonamiento y matematicas: la evaluacion incluye MATH-500 con un 85,4 % de acierto, lo que evidencia capacidad de resolucion de problemas matematicos.
- Generacion de codigo: HumanEval con 89,6 % de acierto (147/164).
- Tool calling / function calling: BFCL v3 simple con 89,5 % de acierto (358/400), lo que confirma soporte de llamada a funciones.
- Modo de razonamiento extendido: las evaluaciones se realizaron con "xhigh thinking", lo que indica un modo de pensamiento configurable.
- Vision: la model card menciona capas de vision mantenidas en BF16, por lo que el modelo base parece tener capacidad multimodal, aunque no se detalla su alcance.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa / MTP: la model card menciona que las evaluaciones desactivan MTP y especulacion, lo que implica que el modelo base soporta ambas tecnicas.

## Casos de uso

- Generacion de codigo en produccion: con un 89,6 % en HumanEval y soporte de tool calling, el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, siempre que se despliegue con Radiance 2.2.0 o superior.
- Asistente de resolucion de problemas matematicos: el 85,4 % en MATH-500 lo hace adecuado para tutoria automatica o verificacion de calculos en entornos educativos, con la advertencia de que 47 de las 500 respuestas agotaron el limite de 4096 tokens.
- Agentes con llamada a herramientas: el 89,5 % en BFCL v3 simple respalda su uso como planificador en agentes que invocan APIs, bases de datos o funciones externas en flujos multi-paso.
- Despliegue en infraestructura con memoria limitada: al reducir el checkpoint a 170,42 GiB con cuantizacion mixta, permite servir el modelo en nodos con menos VRAM que la version BF16, manteniendo una fidelidad de distribucion alta (KL media 0,11061).
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye recetas y resultados de KL por posicion, lo que lo convierte en material util para investigadores que comparan esquemas trellis frente a cuantizacion tradicional.
- Procesamiento de documentos con componente visual: si el modelo base conserva las capas de vision en BF16, puede emplearse en tareas de extraccion de informacion de documentos o descripcion de imagenes, aunque la model card no detalla el rendimiento multimodal.

## Benchmarks y rendimiento

Resultados de la evaluacion de tareas declarados por el autor. Todas las pruebas usaron KV en BF16, sin decodificacion especulativa ni MTP, decodificacion greedy, modo "xhigh thinking" y un limite de generacion de 4096 tokens. Cada modelo completo las 1064 peticiones sin errores.

| Tarea | Resultado | IC 95 % |
|---|---:|---:|
| HumanEval | 147/164 (89,6 %) | 84,8–93,9 % |
| MATH-500 | 427/500 (85,4 %) | 82,2–88,4 % |
| BFCL v3 simple | 358/400 (89,5 %) | 86,5–92,5 % |
| Media macro por tarea | 88,18 % | 85,98–90,21 % |

Sesenta y cinco respuestas alcanzaron el limite de 4096 tokens (18 en HumanEval y 47 en MATH-500; ninguna en BFCL). El autor senala que el intervalo macro se solapa con el de candidatos medidos previamente y que esta ejecucion no establece un ganador estadisticamente distinto.

Comparacion de distribucion de vocabulario completo frente a la referencia BF16, sobre 106.851 posiciones de siguiente token en 64 documentos empaquetados, con KV en BF16 y sin especulacion. Mide fidelidad de distribucion, no precision en tareas.

| Metrica | U4/W6NL | Referencia BF16 |
|---|---:|---:|
| Divergencia KL media | 0,11061 | — |
| Acuerdo top-1 | 92,04 % | — |
| Perplejidad | 5,08875 | 5,13328 |
| Ratio de PPL | 0,99133 | 1,00000 |

Los intervalos bootstrap descriptivos al 95 % (5000 remuestreos, semilla 20261117) son: KL media 0,08820–0,13468, acuerdo top-1 90,82–93,27 % y ratio de PPL 0,96193–1,02124. El intervalo del ratio de PPL incluye el 1, por lo que la perplejidad inferior no es concluyente. El corpus concatena ejemplos independientes en 64 documentos, de modo que los intervalos son descriptivos y no garantizan generalizacion. Ninguna de las dos evaluaciones mide la ruta de servicio con KV en i8 y especulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 170,42 GiB (183,0 GB de repositorio), por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas la memoria para KV cache y activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de pesos, se requieren configuraciones multi-GPU de clase centro de datos (varias A100/H100) o nodos con memoria unificada grande.
- Cabe en GPU de consumo: no, dado el tamano del artefacto.
- Opciones de despliegue: Radiance 2.2.0 o superior (soporte de U4-trellis gate/up con down W6NL integrado en `main`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona "candidatos medidos previamente" sin identificarlos ni aportar sus cifras, por lo que no es posible construir una comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next U4/W6NL BF16-PLE | no disponible | no disponible | 88,18 % macro (HumanEval, MATH-500, BFCL v3) | Qwen Community License 1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto es una cuantizacion: introduce divergencia respecto al BF16 (KL media 0,11061, acuerdo top-1 del 92,04 %), por lo que no es equivalente bit a bit al modelo original.
- La mejora de perplejidad frente a BF16 no es concluyente: el intervalo del ratio de PPL incluye el 1.
- Los intervalos de confianza son descriptivos y no garantizan generalizacion, ya que el corpus de evaluacion concatena ejemplos independientes en 64 documentos.
- Las evaluaciones no miden la ruta real de servicio con KV en i8 y especulacion, que es la configuracion de produccion prevista.
- Sesenta y cinco respuestas agotaron el limite de 4096 tokens, lo que puede indicar truncamiento en tareas de razonamiento largo.
- Requiere Radiance 2.2.0 o superior; no hay soporte declarado para runtimes habituales como vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion.
- La licencia Qwen Community License 1.0 impone condiciones adicionales para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El repositorio no incluye las Grams de calibracion originales, lo que dificulta reproducir exactamente el proceso de cuantizacion.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta, con un autor individual y sin validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen3.8-flash-next-u4-w6-bf16ple-radiance
- Receta de cuantizacion: `qwen4exp-u4-w6nl-bf16ple.recipe` (incluida en el repositorio)
- Resumen de evaluacion de tareas: `evaluation/task-ranking-summary.json`
- Resumen de KL de vocabulario completo: `evaluation/full-vocab-kld-summary.json` y `evaluation/full-vocab-kld-score.json`
- Licencia: `LICENSE` (Qwen Community License 1.0)
- Repositorio de Radiance: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles
