# jcbtc/Qwen3.8-27B-IU4-Kairic-Edge

## Resumen

Qwen3.8-27B-IU4-Kairic-Edge es una distribución optimizada del modelo base Qwen/Qwen3.8-27B (27.320.697.856 parámetros, licencia Apache 2.0), publicada por el usuario jcbtc y orientada específicamente al hardware AMD Strix Halo con arquitectura gfx1151. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización y un runtime especializados: el GGUF se acompaña de tres ficheros sidecar propietarios (`.pfs`) y requiere una compilación parcheada de llama.cpp que entiende el flag `--kairic-edge`. El objetivo declarado es habilitar una ruta de cómputo nativa en 4 bits (IU4, con activaciones y pesos de 4 bits) sobre las instrucciones matriciales de 4 bits de AMD, algo que el autor presenta como la primera utilización de una lane IU4 acelerada en un LLM sobre gfx1151.

La relevancia del proyecto es fundamentalmente de infraestructura más que de modelado: demuestra que un modelo de 27B puede servirse en una iGPU Radeon 8060S con decodificación especulativa nativa (MTP4), caché de prompt y verificación exacta de 65 filas, manteniendo la equivalencia con la decodificación greedy del modelo objetivo. Sobre una suite de 164 tareas de código reporta 47,73 tokens generados por segundo, un 85,0 % por encima de Unsloth Dynamic Q4 y un 88,6 % por encima de Unsloth Dynamic Q6 en las ejecuciones configuradas por el autor.

El contexto cualificado en la versión v1.3 es de 32.768 tokens (configuración `CONTEXT=32768`), aunque la tarjeta conserva resultados históricos con 256K que no fueron reejecutados para esa versión. El repo ocupa 28,0 GB y acumula 129 descargas y 51 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); cuantización IU4 (W4A4) con lane nativa en AMD gfx1151 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuración cualificada de v1.3; se mencionan 256K en resultados históricos no reejecutados |
| Tipos de cuantizacion | IU4 (4 bits en pesos y activaciones); comparativas internas con IU8 y FP16; referencias externas a Unsloth Dynamic Q4 y Q6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF más tres ficheros sidecar `.pfs` (Prompt Forge); runtime propietario requerido |
| Libreria | llama.cpp (fork Kairic Edge / ROCmFPX) |
| Tamano del repositorio | 28,0 GB |
| Hardware objetivo | AMD Strix Halo, gfx1151 (Radeon 8060S) |
| Decodificacion especulativa | MTP4 nativo con borradores n-gram de 24/64/64 y verificación exacta de 65 filas |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer de 27,3 mil millones de parámetros del que esta ficha no dispone de detalles de entrenamiento (composición del dataset, número de tokens, fases de RLHF o DPO) más allá de su identidad y licencia. Lo que diferencia a esta distribución es la capa de cuantización y ejecución: Kairic Edge conecta activaciones y pesos de 4 bits seleccionados a la instrucción matricial nativa de 4 bits sin signo/con signo de AMD para las formas de prompt y de verificación multi-token. El paquete incluye tres componentes: Prompt Forge (procesamiento de prompt acelerado), Dual View (vista dual del modelo, descrita de forma incompleta en la tarjeta) y la lane IU4 acelerada.

La innovación técnica más relevante es la combinación de decodificación especulativa con verificación exacta. La versión v1.2 sustituyó el verificador nativo IU4 de 65 filas por una ruta compacta autoritativa, porque el verificador anterior podía seleccionar un token greedy distinto al de la decodificación sin especulación en un caso reproducido de margen bajo. Sobre el repro congelado de 1.967 tokens, v1.2 produjo el hash exacto de la respuesta objetivo en las seis ejecuciones, con cinco ejecuciones en caliente entre 22,31 y 22,38 segundos (media 22,34 s), 9.255 de 9.280 tokens borrador aceptados (99,73 %) y longitud media aceptada de 64,83 tokens; la ruta estricta queda un 5-8 % por debajo del verificador nativo inseguro pero sigue siendo unas 7,19 veces más rápida que sin especulación en esa carga. La versión v1.3 del runtime mantiene la verificación estricta M65 de v1.2, añade correcciones de Ciru, charlie12345/ROCmFPX y llama.cpp upstream, y activa por defecto MCOL8 y CK1, con mejoras medidas de +6,47 % y +2,85 % respectivamente en un prompt de 3.917 tokens, sin cambios en el texto generado ni en los 128 IDs de token producidos.

## Capacidades

- Generación de texto conversacional y de código: la suite de evaluación reportada es de 164 tareas de programación (HumanEval Base y HumanEval Plus), lo que confirma competencia en generación de código.
- Razonamiento multi-paso y decodificación especulativa nativa con MTP4, pensada para reducir latencia en generación larga.
- Procesamiento de prompt acelerado mediante Prompt Forge, con caché de prompt validada que reduce el tiempo de prefijo repetido entre un 98,39 % y un 99,87 % desde 2K hasta 32K tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la tarjeta no declara idiomas.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponible; el pipeline declarado es text-generation.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles, aunque no se detalla el contrato.
- Ejecución local en iGPU AMD mediante runtime propio, con API y comportamiento descritos como estables entre v1.2 y v1.3.

## Casos de uso

- Servicio de generación de código en estación de trabajo local: con 47,73 tokens/s en la suite de 164 tareas y 158/164 en HumanEval Base, el modelo es adecuado para asistentes de programación que deban ejecutarse íntegramente en una máquina con Strix Halo, sin GPU discreta ni conexión a la nube.
- Autocompletado y refactorización en IDE con contexto medio: la ventana cualificada de 32.768 tokens permite mantener abiertos varios ficheros y el historial de conversación, y la caché de prompt evita reprocesar el prefijo estable en cada pulsación.
- Procesamiento por lotes de documentación técnica: la reducción del 98,39-99,87 % en tiempo de prefijo repetido desde 2K hasta 32K tokens hace rentable procesar muchos documentos que comparten una cabecera o un system prompt largo.
- Prototipado de agentes con verificación determinista: la ruta de verificación exacta de 65 filas garantiza que la especulación no altere la respuesta greedy, requisito habitual en pipelines que comparan hashes de salida o que necesitan reproducibilidad entre ejecuciones.
- Evaluación de hardware AMD para inferencia LLM: el paquete sirve como banco de pruebas de la lane IU4 (104,66 TOPS, 1,94 veces el resultado FP16 emparejado) para equipos que valoren iGPU frente a GPU discreta en coste y consumo.
- Despliegue de un asistente conversacional interno en una única máquina: el modelo de 27B en 4 bits, con sidecars un 46,3 % más pequeños que el inventario de 8 bits emparejado (9,13 GiB), cabe en el presupuesto de memoria de una iGPU Strix Halo y evita la exposición de datos a terceros.
- Investigación sobre decodificación especulativa: los borradores n-gram de 24/64/64 y la aceptación del 99,73 % sobre el repro congelado ofrecen un caso de estudio reproducible para medir el equilibrio entre velocidad y fidelidad.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado | Referencia comparativa |
|---|---|---|
| HumanEval Base (164 tareas) | 158/164 | Empata con Unsloth Dynamic Q4; un acierto más que Q6 |
| HumanEval Plus (164 tareas) | 152/164 | Cuatro tareas más que Q4; dos más que Q6 |
| Throughput en suite de código | 47,73 tok/s generados | +85,0 % vs Unsloth Dynamic Q4; +88,6 % vs Unsloth Dynamic Q6 |
| Arnéss de instrucción IU4 nativa | 104,66 TOPS | 1,94× el resultado FP16 emparejado; 1,93× el IU8 emparejado |
| Operador feed-forward IU4 inclusivo | 2,52-3,48× más rápido | Según formas de prompt probadas |
| Procesamiento de prompt agrupado | +56,03 % | A/B controlado de la lane |
| Caché de prompt (2K-32K) | -98,39 % a -99,87 % de tiempo | Prefijo repetido |
| Verificación v1.2 (repro 1.967 tokens) | 22,34 s de media; 99,73 % de aceptación | 7,19× más rápido que sin especulación |
| Mejora v1.3 MCOL8 | +6,47 % | Prompt de 3.917 tokens, mismo texto y mismos 128 IDs |
| Mejora v1.3 CK1 | +2,85 % | Sobre MCOL8, mismo prompt |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks de conocimiento general en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 28,0 GB; el conjunto de sidecars nativos suma 9,13 GiB, un 46,3 % menos que el inventario de 8 bits emparejado. El GGUF en IU4 más los sidecars deben caber en la memoria unificada del sistema objetivo.
- GPU objetivo: AMD Strix Halo gfx1151, en concreto Radeon 8060S. No hay soporte declarado para NVIDIA, Apple Silicon ni otras GPU AMD.
- GPU de consumo: no aplica en el sentido habitual; el hardware destinatario es una iGPU con memoria unificada, no una GPU discreta. No se documenta funcionamiento en RTX 4090 ni similares.
- Runtime: obligatorio el fork Kairic Edge de llama.cpp (ROCmFPX), con el flag `--kairic-edge`. La compilación estándar de llama.cpp no interpreta los sidecars. El binario descargable requiere las dependencias documentadas de NixOS/TheRock; para otros sistemas se recomienda compilar desde fuente.
- Dependencias: ROCm y el stack TheRock según la guía `docs/kairic-edge-gfx1151.md`.
- Configuración: `CONTEXT=32768` para coincidir con la cualificación de v1.3 en Radeon 8060S; el runner incluido activa Kairic Edge, caché de prompt, la configuración de 256K histórica y MTP4 nativo por defecto.
- Throughput: 47,73 tok/s en generación sobre la suite de código; latencia de prefill reducida drásticamente con caché de prompt.
- Opciones de despliegue alternativas (vLLM, TGI, Ollama): no disponibles; el paquete está atado al runtime propietario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-IU4-Kairic-Edge | 27,3 B | 32.768 (cualificado v1.3) | 47,73 tok/s; 158/164 HumanEval Base; 152/164 Plus | Apache 2.0 | GGUF + sidecars, runtime propio para gfx1151 |
| Unsloth Dynamic Q4 (mismo base) | 27,3 B | no disponible | Base empatado; Plus 4 tareas menos; 85,0 % menos throughput | Apache 2.0 (heredada) | GGUF estándar, llama.cpp |
| Unsloth Dynamic Q6 (mismo base) | 27,3 B | no disponible | Base 1 acierto menos; Plus 2 menos; 88,6 % menos throughput | Apache 2.0 (heredada) | GGUF estándar, llama.cpp |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | No reportado en esta ficha | Apache 2.0 | Safetensors, ecosistema estándar |

La comparación es necesariamente limitada: los tres competidores comparten el mismo modelo base, de modo que las diferencias medidas son de cuantización y runtime, no de capacidad intrínseca. No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de un runtime propietario: sin el fork Kairic Edge de llama.cpp y los tres sidecars `.pfs`, el GGUF no es utilizable. Esto rompe la portabilidad habitual de los ficheros GGUF y complica la migración a otras herramientas.
- Compatibilidad de hardware restringida a AMD gfx1151 (Strix Halo). No hay evidencia de funcionamiento en otras GPU AMD, NVIDIA o Apple Silicon.
- El binario precompilado exige dependencias de NixOS/TheRock; en otros sistemas hay que compilar desde fuente, con el coste de mantenimiento asociado.
- La ventana de 256K que aparece en la tarjeta corresponde a resultados históricos no reejecutados en v1.3; la cifra cualificada y recomendada es 32.768 tokens. Usar 256K sin validar puede degradar la calidad o el rendimiento.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad, sesgo ni seguridad. Al ser una cuantización de 4 bits en pesos y activaciones, cabe esperar cierta degradación frente al modelo en precisión completa, aunque el autor reporta paridad en HumanEval Base con Q4.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe equivalente al del modelo base sin evaluarlo.
- Las cifras de throughput y aceptación proceden del autor y de ejecuciones configuradas por él; no hay replicación independiente en la información disponible.
- La tarjeta describe Dual View de forma incompleta, por lo que el alcance real de esa funcionalidad no puede verificarse.
- La licencia Apache 2.0 del artefacto permite uso comercial, pero conviene revisar las condiciones del runtime ROCmFPX y de sus dependencias, que se distribuyen por separado en GitHub.
- El proyecto se actualiza con frecuencia (v1.2, v1.3 en pocas semanas) y las notas advierten de que las ganancias son específicas de carga de trabajo y no deben interpretarse como mejoras compuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Qwen3.8-27B-IU4-Kairic-Edge
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime v1.3 (release): https://github.com/ciru-ai/ROCmFPX/releases/tag/kairic-edge-qwen38-27b-v1.3
- Guía de compilación gfx1151: https://github.com/ciru-ai/ROCmFPX/blob/kairic-edge-qwen38-27b-v1.3/docs/kairic-edge-gfx1151.md
- Runner v1.3: https://huggingface.co/jcbtc/Qwen3.8-27B-IU4-Kairic-Edge/resolve/main/runtime/v1.3/run-kairic-edge-gfx1151.sh
- Notas de la versión v1.3: https://huggingface.co/jcbtc/Qwen3.8-27B-IU4-Kairic-Edge/blob/main/RELEASE_NOTES_v1.3.md
- Notas de la versión v1.2: https://huggingface.co/jcbtc/Qwen3.8-27B-IU4-Kairic-Edge/blob/main/RELEASE_NOTES_v1.2.md
- Fuente v1.2: https://github.com/ciru-ai/ROCmFPX/tree/kairic-edge-qwen38-27b-v1.2
- Commit v1.2: https://github.com/ciru-ai/ROCmFPX/commit/205a3e5f40e5542e2f2eb68e3d3f81f918b1d895
- Kairic.ai: https://kairic.ai/
