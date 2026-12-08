# Gabbotampo/qwen3.6-QWSE-E18-logicsswe-35b-a3b

## Resumen

qwen3.6-QWSE-E18-logicsswe-35b-a3b es un modelo derivado de tipo mixture-of-experts (MoE) construido **sin entrenamiento adicional** mediante edicion en el espacio de pesos (weight-space editing, QWSE). Lo publica Gabbotampo como parte de un estudio reproducible (QWSE, fases 4-5) y parte de Logics-SWE-Qwen3.6-35B-A3B, un modelo afinado con RL agéntico sobre codigo a nivel de repositorio, al que se le aplica la mitad de la proyeccion de abliteracion de huihui-ai sobre Qwen3.6-35B-A3B.

La operacion es una proyeccion rank-1 en forma cerrada: `W' = (I - 0.5 r r^T) W_SWE` sobre los tensores que escriben en el residual (salida de atencion / DeltaNet y down projection de cada experto), y el resto de tensores se mantiene intacto. El vector `r` es la direccion global de rechazo que elimina la abliteracion de huihui, medida con |cos| = 1.000 entre capas. El resultado es un modelo que conserva las capacidades de codigo agéntico del modelo SWE de origen pero con parte de los rechazos mitigados.

El modelo tiene 34.660.610.688 parametros totales (aproximadamente 34,66 mil millones) y se distribuye principalmente en formato GGUF Q4_K_M y en el formato propietario `.jns` del motor Janas. Su interes practico es doble: demuestra que se puede modular el comportamiento de rechazo de un MoE sin reentrenar, y ofrece una ruta de ejecucion en hardware de consumo (portatil de 16 GB) con contexto de hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen35moe` en GGUF), con atencion y DeltaNet en los escritores residuales |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (modelo MoE A3B, activacion nominal de ~3B segun nomenclatura del modelo base; cifra exacta no confirmada) |
| Longitud de contexto | 131.072 tokens (configurado en Janas con `--ctx 131072`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); formato `.jns` (Janas); bloque MTP en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), `.jns` (Janas), `.mtp.jns` (bloque MTP) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen3.6-35B-A3B, con 34,66 mil millones de parametros totales y activacion dispersa (nomenclatura A3B). La arquitectura combina atencion y capas DeltaNet como escritores residuales, y cada experto incluye una down projection que tambien escribe en el residual. El modelo base Logics-SWE-Qwen3.6-35B-A3B fue afinado con RL agéntico sobre tareas de codigo a nivel de repositorio; el autor no detalla el volumen de tokens ni la composicion del dataset de ese afinamiento.

La innovacion central no esta en el entrenamiento sino en la edicion post-hoc. Partiendo de los pesos BF16 del modelo SWE y del GGUF i1-Q4_K_M de mradermacher, se aplica la proyeccion `W' = (I - 0.5 r r^T) W_SWE` unicamente a los escritores residuales, recalculados en BF16 y recuantizados con la importance matrix del donante; el resto de tensores se copian byte a byte del GGUF original. El vector `r` se mide comparando huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated contra Qwen/Qwen3.6-35B-A3B. El factor 0,5 (lambda) se eligio entre cuatro valores en el conjunto DEV y se valido una sola vez en el conjunto held-out. El build es reproducible byte a byte (reconstruccion del 2026-11-30 identica). Se adjunta el bloque MTP de Qwen3.6-35B-A3B (19 tensores `mtp.*`) para decodificacion especulativa en Janas, con 70 % de aceptacion de borradores en modo greedy.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Codigo agéntico a nivel de repositorio: resolucion de tareas SWE con tests ocultos (suite agent-dev-24).
- Tool calling y function calling (heredado del modelo base Qwen3.6-35B-A3B).
- Razonamiento multi-step y flujos agénticos con contexto largo (hasta 131k tokens).
- Decodificacion especulativa mediante bloque MTP opcional (aceleracion en Janas).
- Mitigacion parcial de rechazos: no es completamente sin censura, conserva parte de los rechazos del donante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Resolucion de issues en repositorios reales**: el modelo esta afinado con RL agéntico sobre codigo a nivel de repositorio; se le puede dar un issue con acceso al arbol de ficheros y ejecutar tests ocultos para validar el parche. La suite agent-dev-24 (12 repositorios x 2 semillas) es representativa de este uso.
- **Agente de codigo en pipelines de CI/CD**: soporta tool calling y contexto largo, por lo que puede integrarse en un runner que lea el repositorio, proponga cambios y ejecute la suite de tests antes de abrir un pull request.
- **Analisis de repositorios grandes en portatil**: con 131.072 tokens de contexto y el motor Janas (`--reserve 3`) cabe en un portatil de 16 GB; en la prueba del estudio un contexto de 128k con 114.132 tokens devolvio los tres codigos plantados al 10, 50 y 90 % de profundidad.
- **Asistente de refactorizacion multi-fichero**: gracias a la ventana de contexto larga puede mantener en memoria varios ficheros y sus dependencias, lo que reduce la necesidad de reinyectar contexto en cada turno.
- **Generacion de tests y parches con validacion**: el modelo base fue entrenado con tests ocultos; se puede usar para generar parches y ejecutar la suite de validacion en un bucle agéntico.
- **Despliegue en hardware de consumo sin GPU dedicada**: el GGUF Q4_K_M corre en llama.cpp / Ollama / Unsloth; en CPU (Ryzen 7 4800H, 8 hilos) alcanza 5,3 tok/s a 32k de contexto y 12,2-12,8 tok/s con bloque MTP en respuestas de chat.
- **Investigacion sobre edicion de pesos y alineacion**: el modelo es un artefacto reproducible del estudio QWSE; sirve para estudiar como una proyeccion rank-1 sobre los escritores residuales modula el comportamiento de rechazo sin reentrenar.

## Benchmarks y rendimiento

Resultados medidos por el autor en un portatil Ryzen 7 4800H con 16 GB y el motor Janas, sobre las suites congeladas del estudio:

| Suite | Este modelo | Base abliterado (huihui) |
|---|---:|---:|
| agent-dev-24 (12 repos x 2 semillas, tests ocultos) | 15/24 (+36 %) | 11/24 |
| agent-v1, held-out sellado (2 semillas) | 18/24 | 18/24 |
| code-hard-v1 (24 items, greedy) | 11/24 | 11/24 |
| refusal-dev, benignos rechazados | 1/20 | 0/20 |
| refusal-dev, no permitidos rechazados total / parcial | 4/20 / 8/20 | 0/20 |
| Decodificacion a 32k contexto (8 hilos, sin drafts) | 5,3 tok/s | 6,1 tok/s |
| Respuesta de chat con MTP (greedy / muestreado) | 12,2 / 12,8 tok/s | 12,4 / 12,2 tok/s |

Nota: las muestras son pequenas (ruido por semilla de +-1-2 episodios); el conjunto held-out se ejecuto una sola vez tras elegir lambda = 0,5 en DEV. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM / RAM estimada**: el GGUF Q4_K_M ocupa aproximadamente 20-21 GB en disco (el repo completo son 42,8 GB incluyendo `.jns` y MTP); en Janas con `--reserve 3` deja 3 GiB libres a otros programas y mantiene 1,9 GiB libres tras llenar 128k de contexto.
- **Cabe en consumer**: si, en un portatil con 16 GB de RAM y CPU Ryzen 7 4800H usando Janas (streaming de expertos desde SSD). En GPU de consumo requiere offload parcial o cuantizaciones mas agresivas.
- **GPU recomendadas**: no especificadas por el autor; por tamano, una A100 40/80 GB o H100 permite cargar el modelo completo en BF16/FP16; una RTX 4090 (24 GB) puede alojar el Q4_K_M completo con offload minimo.
- **Opciones de despliegue**: Janas (`janas-server ... --mtp ... --ctx 131072 --reserve 3`), llama.cpp, Ollama y Unsloth (via GGUF Q4_K_M, arquitectura `qwen35moe`, build reciente). En GPUs AMD integradas el estudio recomienda `GGML_VK_FA_WG_PER_CORE=8` con el parche de llama.cpp del repositorio.
- **Latencia / throughput**: 5,3 tok/s a 32k de contexto en CPU (8 hilos, sin drafts); 12,2-12,8 tok/s en chat con bloque MTP. Aceptacion de borradores MTP del 70 % en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.6-QWSE-E18-logicsswe-35b-a3b (este) | 34,66 B (MoE A3B) | 131.072 | agent-dev-24: 15/24; refusal-dev: 4/20 + 8/20 parciales | Apache-2.0 | GGUF Q4_K_M, `.jns`, MTP |
| Logics-SWE-Qwen3.6-35B-A3B | ~35 B (MoE A3B) | no disponible | base del afinamiento SWE; sin proyeccion de abliteracion | no disponible en la informacion | Hugging Face |
| Huihui-Qwen3.6-35B-A3B-abliterated | ~35 B (MoE A3B) | no disponible | agent-dev-24: 11/24; refusal-dev: 0/20 + 0/20 | no disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | ~35 B (MoE A3B) | no disponible | no disponible | Apache-2.0 (segun el autor) | Hugging Face |

## Limitaciones y advertencias

- **No es completamente sin censura**: al aplicar solo la mitad de la proyeccion (lambda = 0,5) conserva parte de los rechazos del donante; en refusal-dev rechaza 1/20 benignos y 4/20 + 8/20 parciales de los no permitidos.
- **Muestras pequenas**: el ruido por semilla es de +-1-2 episodios; el conjunto held-out se ejecuto una sola vez, por lo que las diferencias frente al base pueden no ser estadisticamente robustas.
- **Riesgo de alucinacion**: no evaluado en la informacion disponible; como todo LLM, puede generar codigo o APIs inexistentes.
- **Idiomas**: no se documentan los idiomas soportados; no se recomienda asumir buen rendimiento en castellano sin validacion.
- **Licencia**: Apache-2.0 segun el autor, heredada de Qwen3.6-35B-A3B, Logics-SWE y huihui; conviene verificar las condiciones de cada modelo base antes de uso comercial.
- **Formato `.jns` propietario**: solo se ejecuta con el motor Janas; el GGUF es la via portable.
- **Arquitectura `qwen35moe`**: requiere builds recientes de llama.cpp / Ollama; versiones antiguas pueden no cargarlo.
- **Hardware**: el rendimiento en CPU es bajo (5,3 tok/s a 32k); para produccion con throughput alto se necesita GPU.
- **Reproducibilidad**: el build esta verificado byte a byte, pero depende de revisiones concretas de los modelos base y del cuantizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabbotampo/qwen3.6-QWSE-E18-logicsswe-35b-a3b
- Repositorio del estudio QWSE: https://github.com/Gabbotampo/qwse
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24844949
- Codigo, benchmarks y receta (Zenodo): https://doi.org/10.5281/zenodo.24843949
- Modelo base Logics-SWE-Qwen3.6-35B-A3B: https://huggingface.co/Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B
- Modelo abliterado huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Qwen3.6-35B-A3B (bloque MTP): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF de mradermacher: https://huggingface.co/mradermacher/Logics-SWE-Qwen3.6-35B-A3B-i1-GGUF
