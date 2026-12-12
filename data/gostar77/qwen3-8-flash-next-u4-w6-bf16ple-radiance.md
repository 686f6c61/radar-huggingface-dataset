# gostar77/qwen3.8-flash-next-u4-w6-bf16ple-radiance

## Resumen

Qwen3.8-Flash-Next U4/W6NL BF16-PLE (Radiance RAD2) es una cuantizacion del checkpoint BF16 de Qwen3.8-Flash-Next, publicada por el usuario gostar77 en Hugging Face. El artefacto pesa 170,42 GiB y contiene 51.489 tensores de pesos, empaquetados en el formato propietario Radiance RAD2 (archivo `.rad`). No se trata de un modelo entrenado desde cero, sino de una compresion agresiva del modelo original de Qwen, orientada a reducir el espacio en disco y los requisitos de memoria manteniendo una fidelidad alta respecto a la distribucion de referencia en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion mixta poco habitual: U4-trellis para las puertas y proyecciones ascendentes de los expertos, W6NL con grupos de 64 para las proyecciones descendentes, U5-trellis para `attn_qg` y `ssm_inz`, y BF16 para PLE, vision y un conjunto de expertos protegidos. Por otro, el autor publica mediciones de calidad (HumanEval, MATH-500, BFCL v3 y divergencia KL sobre vocabulario completo) que permiten evaluar la perdida real introducida por la cuantizacion.

El modelo base, Qwen3.8-Flash-Next, es un modelo de Qwen con arquitectura hibrida que combina atencion y componentes SSM, segun se deduce de los nombres de tensor presentes en la receta (`attn_qg`, `ssm_inz`). No se dispone de informacion publica sobre el numero de parametros totales, la longitud de contexto ni los datos de entrenamiento del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes SSM (deducido de los tensores `attn_qg` y `ssm_inz`); detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se confirma si es MoE, aunque la presencia de "expertos" en la receta lo sugiere) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | U4-trellis (expert gate/up), W6NL grupo-64 (expert down), U5-trellis (`attn_qg`/`ssm_inz`), BF16 (PLE, vision y expertos protegidos) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), libreria `radiance` |
| Tamano del artefacto | 170,42 GiB |
| Numero de tensores | 51.489 |
| Version minima del runtime | Radiance 2.2.0+ |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantizacion post-entrenamiento del checkpoint BF16 de Qwen3.8-Flash-Next. La receta `qwen4exp-u4-w6nl-bf16ple.recipe` describe los ajustes de calibracion, aunque las "Grams" de calibracion originales no se distribuyen con el repositorio, lo que impide reproducir exactamente el proceso de cuantizacion a partir de los archivos publicados.

La innovacion tecnica principal es el esquema de cuantizacion mixta por tipo de tensor. Las proyecciones gate y up de los expertos usan U4-trellis (4 bits con reticulado), las proyecciones down usan W6NL con grupos de 64 (6 bits con escala no lineal por grupo), y los tensores de atencion `attn_qg` y `ssm_inz` usan U5-trellis (5 bits). Se preservan en BF16 el modulo PLE, el codificador de vision y un subconjunto de expertos considerados criticos, lo que sugiere una estrategia de proteccion selectiva de capas sensibles a la cuantizacion. El soporte para esta combinacion (U4-trellis en gate/up con down W6NL) se integro en la rama `main` de Radiance a partir de la version 2.2.0.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Razonamiento de multiples pasos: las evaluaciones se realizaron con "xhigh thinking", lo que indica soporte de modo de razonamiento extendido con etiquetas think.
- Generacion de codigo: evaluado en HumanEval con un 89,6% de acierto.
- Razonamiento matematico: evaluado en MATH-500 con un 85,4% de acierto.
- Tool calling / function calling: evaluado en BFCL v3 simple con un 89,5% de acierto.
- Vision: la receta preserva el modulo de vision en BF16, lo que implica soporte multimodal de entrada de imagen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa / MTP: el modelo base parece soportar MTP (mencionado como desactivado en las evaluaciones), pero no se detalla su funcionamiento.

## Casos de uso

- Despliegue en entornos con VRAM limitada: al reducir el checkpoint a 170,42 GiB frente al BF16 original (presumiblemente muy superior), permite servir el modelo en nodos con menos memoria agregada, manteniendo una fidelidad de distribucion alta (KL media de 0,11061 y acuerdo top-1 del 92,04%).
- Generacion de codigo en pipelines de CI/CD: con un 89,6% en HumanEval, es adecuado para tareas de autocompletado, generacion de tests y refactorizacion automatizada, siempre que se valide la salida con tests.
- Asistentes de razonamiento matematico: el 85,4% en MATH-500 lo hace util para tutoria paso a paso y verificacion de derivaciones, con el modo de razonamiento extendido activado.
- Agentes con tool calling: el 89,5% en BFCL v3 simple permite integrarlo en orquestadores de agentes que invocan APIs, bases de datos o funciones internas.
- Analisis de documentos con imagenes: al conservar el modulo de vision en BF16, puede procesar capturas, diagramas o formularios junto con texto en un mismo flujo.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye resumenes de KL por posicion y rankings de tareas, lo que lo convierte en un caso de referencia para investigar el impacto de U4-trellis y W6NL en modelos hibridos con SSM.
- Inferencia en produccion con Radiance 2.2.0+: al estar integrado en la rama principal de la libreria, se puede desplegar con el runtime nativo sin conversiones adicionales.

## Benchmarks y rendimiento

Evaluaciones del autor con KV en BF16, sin decodificacion especulativa ni MTP, decodificacion greedy, modo "xhigh thinking" y limite de 4.096 tokens de generacion. Las 1.064 peticiones se completaron sin errores.

| Tarea | Resultado | IC 95% |
|---|---:|---:|
| HumanEval | 147/164 (89,6%) | 84,8–93,9% |
| MATH-500 | 427/500 (85,4%) | 82,2–88,4% |
| BFCL v3 simple | 358/400 (89,5%) | 86,5–92,5% |
| Media macro por tarea | 88,18% | 85,98–90,21% |

Comparacion de distribucion sobre vocabulario completo (106.851 posiciones de siguiente token en 64 documentos empaquetados, KV en BF16, sin especulacion):

| Metrica | U4/W6NL | Referencia BF16 |
|---|---:|---:|
| Divergencia KL media | 0,11061 | — |
| Acuerdo top-1 | 92,04% | — |
| Perplejidad | 5,08875 | 5,13328 |
| Ratio de perplejidad | 0,99133 | 1,00000 |

Los intervalos bootstrap descriptivos (5.000 remuestreos, semilla 20261117) son: KL media 0,08820–0,13468, acuerdo top-1 90,82–93,27% y ratio de perplejidad 0,96193–1,02124. El intervalo del ratio de perplejidad incluye el 1, por lo que la perplejidad ligeramente inferior no es concluyente. El autor senala que 65 respuestas alcanzaron el limite de 4.096 tokens (18 en HumanEval y 47 en MATH-500) y que la media macro se solapa con la de otros candidatos previamente medidos, sin que esta ejecucion establezca un ganador estadisticamente distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 170,42 GiB en disco; a ello hay que sumar la cache KV en BF16 y el espacio de activaciones. Con KV en BF16 y contexto largo, el requisito real supera ampliamente los 180 GiB, por lo que no cabe en una sola GPU de 80 GB.
- GPU recomendadas: configuraciones multi-GPU con A100 80 GB, H100 80 GB o H200; se necesitan al menos tres aceleradores de 80 GB para alojar los pesos y dejar margen para KV y activaciones.
- GPU de consumo: no cabe en RTX 4090 (24 GB), RTX 5090 ni similares. Tampoco es viable en una unica GPU profesional de 48 GB.
- Opciones de despliegue: runtime Radiance 2.2.0 o superior (rama `main`, con soporte U4-trellis gate/up + W6NL down). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado el formato propietario `.rad`.
- Latencia y throughput: no disponibles. Las evaluaciones se hicieron con decodificacion greedy y sin decodificacion especulativa, por lo que no reflejan la ruta de servicio con KV en i8 y especulacion que el autor menciona como ruta "live".

## Comparativa con modelos similares

No se dispone de datos publicos sobre el modelo base Qwen3.8-Flash-Next (parametros, contexto, benchmarks en BF16) ni sobre otras cuantizaciones del mismo checkpoint en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next U4/W6NL BF16-PLE | no disponible | no disponible | Qwen Community License 1.0 | Radiance RAD2 | Hugging Face, 13 descargas |
| Qwen3.8-Flash-Next (BF16 original) | no disponible | no disponible | Qwen Community License 1.0 | safetensors (presumible) | Referenciado como checkpoint de origen |
| Otras cuantizaciones del mismo modelo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Qwen Community License 1.0 impone restricciones especificas al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- El repositorio no incluye las Grams de calibracion originales, por lo que la cuantizacion no es reproducible a partir de los archivos publicados.
- El formato `.rad` requiere el runtime Radiance 2.2.0+; no hay soporte declarado en ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El intervalo de confianza del ratio de perplejidad incluye el 1, de modo que no puede afirmarse que la cuantizacion mejore la perplejidad respecto a BF16; solo que la degradacion es pequena.
- El 6,1% de las respuestas de HumanEval y el 9,4% de MATH-500 alcanzaron el limite de 4.096 tokens, lo que puede infraestimar la calidad real en tareas que requieren razonamientos mas largos.
- Las evaluaciones se realizaron sin decodificacion especulativa ni MTP y con KV en BF16; no miden la ruta de servicio real con KV en i8 y especulacion, por lo que el rendimiento en produccion puede diferir.
- No se han publicado datos sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en la informacion disponible.
- El numero de descargas (13) y de likes (3) es muy bajo, lo que indica poca validacion comunitaria independiente.
- El modelo base es de tipo "Flash" y "Next", lo que sugiere una variante optimizada para eficiencia; sin datos publicos del checkpoint original no es posible verificar sus capacidades reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen3.8-flash-next-u4-w6-bf16ple-radiance
- Receta de cuantizacion: `qwen4exp-u4-w6nl-bf16ple.recipe` (incluida en el repositorio)
- Licencia: `LICENSE` (Qwen Community License 1.0, incluida en el repositorio)
- Evaluaciones: `evaluation/task-ranking-summary.json`, `evaluation/full-vocab-kld-summary.json`, `evaluation/full-vocab-kld-score.json` (incluidos en el repositorio)
- Runtime Radiance: no disponible en la informacion proporcionada
- Paper o blog del modelo base Qwen3.8-Flash-Next: no disponible en la informacion proporcionada
