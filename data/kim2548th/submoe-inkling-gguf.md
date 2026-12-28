# kim2548TH/SubMoE-Inkling-GGUF

## Resumen

SubMoE-Inkling v1 es una cuantización GGUF de 7,98 GB derivada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `kim2548TH`. Se trata de una arquitectura de mezcla de expertos (MoE) con componentes de transformer con bucles (*looped transformer*), pensada para caber en tarjetas gráficas de 8 GB con contexto competitivo y ejecutarse sobre `llama.cpp` estándar. El peso completo declarado en los metadatos del Hub es de 26.070.390.272 parámetros.

El modelo destaca por su equilibrio entre llamadas a herramientas, código, matemáticas y soporte de tailandés, con un tamaño de memoria reducido. La publicación incluye benchmarks propios sobre 1.255 preguntas comparando contra el modelo base cuantizado (`Inkling-2-Mini UD-Q2_K_XL`) y contra un Qwen4-35B-A3B Q4_K_S, con el que no se observan diferencias estadísticamente significativas en los cinco exámenes evaluados.

Es relevante ahora porque demuestra que es posible mantener capacidades de agentes y tool calling en cuantizaciones de menos de 8 GB mediante una estrategia de fusión selectiva de tensores (precisión en las capas recorridas en bucle, menor en el resto) en lugar de una cuantización uniforme. La licencia Apache-2.0 y la disponibilidad en GGUF lo hacen accesible para uso comercial y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer y memoria condicional (engram) opcional |
| Parametros totales | 26.070.390.272 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 126.976 tokens en configuraciones documentadas (16K, 64K, 124K) |
| Tipos de cuantizacion | GGUF mixto; por defecto 7,98 GB (`SubMoE-Inkling-v1.gguf`), caché KV con `q4_0` |
| Idiomas soportados | Inglés, tailandés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`SubMoE-Inkling-v1.gguf`), fichero engram experimental e LoRA en `.pt` |

## Arquitectura y entrenamiento

La arquitectura parte de `thinkingmachines/Inkling-2-Mini`, un modelo MoE con características de *looped transformer*: determinadas capas se ejecutan varias veces por token. La cuantización SubMoE combina tensores procedentes de tres cuantizaciones de Unsloth del modelo base sin recuantizar los expertos; se asigna mayor precisión a las capas que se recorren tres veces por palabra y se mantiene un tamaño reducido en el resto. Las capas de atención se ajustaron con ejemplos que preservan el modo de razonamiento del modelo.

Además, el autor publica una tabla de memoria condicional experimental denominada *engram*, cargada en RAM (2,17 GB), que mejora entre un 2,0 % y un 2,5 % la predicción de texto en inglés y tailandés pero reduce la media de los exámenes, por lo que viene desactivada por defecto. No se han publicado detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con modo razonamiento (etiquetas think gestionadas mediante `--reasoning-format deepseek` y presupuesto configurable de tokens).
- Tool calling / function calling evaluado con BFCL (300 preguntas).
- Seguimiento de instrucciones evaluado con IFEval.
- Generación de código evaluada con HumanEval y HumanEval+.
- Resolución de problemas matemáticos evaluados con GSM8K.
- Capacidades multilingües con rendimiento destacado en tailandés (96 sobre 100 en la prueba de 50 preguntas).
- Orientado a agentes y ejecución en llama.cpp con soporte Jinja para plantillas de chat.
- Capacidad experimental de memoria condicional (*engram*) para mejora de predicción de texto.

## Casos de uso

- Asistentes de agente local en GPU de 8 GB: el modelo ocupa 7,98 GB y permite contextos de 16K íntegramente en VRAM con `-ctk q4_0 -ctv q4_0`, lo que le hace adecuado para agentes conversacionales con tool calling en equipos domésticos.
- Generación de código asistida en pipelines de desarrollo: con HumanEval 96,34 y soporte de function calling, se puede integrar en plugins de editor o scripts de CI para completar y revisar código.
- Automatización de flujos de trabajo con múltiples llamadas a herramientas: BFCL 89,00 y formato compatible con llama.cpp `--jinja` facilitan su uso en orquestadores de agentes locales.
- Atención al cliente multilingüe inglés-tailandés: la puntuación de 96 en tailandés lo hace útil para despliegues que necesiten cubrir ambos idiomas sin depender de servicios en la nube.
- Procesamiento de documentos largos (64K–124K tokens): con las configuraciones documentadas de offload de capas MoE a CPU, puede resumir o analizar contratos, informes y transcripciones extensas en tarjetas de 8 GB o 12–16 GB.
- Investigación sobre cuantización selectiva de MoE: la publicación incluye el script `submoe-splice`, los tensores LoRA y la tabla engram, útiles para reproducir experimentos de compresión sin recuantizar expertos.
- Tutoría y resolución de problemas matemáticos básicos: GSM8K 96,50 permite usar el modelo como apoyo educativo en inglés y tailandés con ejecución local sin costes de API.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.255 preguntas, temperatura 0 y razonamiento limitado a 768 tokens:

| Modelo | Tamaño | Tools (BFCL, 300) | Instructions (IFEval, 541) | Code (HumanEval / +, 164) | Math (GSM8K, 200) | Thai (50) | Media de 5 | Total 1.255 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **SubMoE-Inkling v1** | 7,98 GB | 89,00 | 81,52 | 96,34 / 87,80 | 96,50 | 96,00 | 91,87 | 88,21 |
| v1 + fichero de memoria (experimental) | 7,98 GB + 2,17 GB RAM | 89,67 | 79,48 | 93,29 / 87,20 | 95,50 | 92,00 | 89,99 | 86,77 |
| Inkling-2-Mini UD-Q2_K_XL | 9,14 GB | 81,67 | 85,21 | 92,68 / 88,41 | 97,50 | 98,00 | 91,01 | 87,81 |
| SubMoE-Qwen4 v2 | 15,28 GB | 88,67 | 80,41 | 93,29 / 86,59 | 97,00 | 100,00 | 91,87 | 87,49 |
| Qwen4-35B-A3B Q4_K_S | 20,92 GB | 89,33 | 79,48 | 97,56 / 91,46 | 97,00 | 96,00 | 91,87 | 87,65 |

Observaciones del autor: frente a su base, SubMoE-Inkling v1 mejora en tool calling (+7,33 puntos, p = 0,0007) y empeora en seguimiento estricto de instrucciones (−3,70 puntos, p = 0,022). Frente al Qwen4 Q4_K_S de 20,92 GB no hay diferencias claras en ninguno de los cinco exámenes (p ≥ 0,359).

Velocidad de lectura / escritura en prompts reales que llenan el contexto, con uso de memoria por debajo de 8 GB (tarjetas de prueba más grandes que 8 GB):

| Contexto | RX 9070 XT, Vulkan | RTX 2080 Ti, CUDA | Capas en RAM |
|---|---:|---:|---|
| 16K | 1.168 / 84 tok/s | 804 / 62 tok/s | ninguna |
| 64K | 1.090 / 53 tok/s | 577 / 37 tok/s | 4 / 3 |
| 124K | 621 / 34 tok/s | 384 / 28 tok/s | 9 / 6 |

Estimaciones del autor a contexto corto: 45–55 tok/s en RTX 4060 y 65–75 tok/s en RTX 3070 o 5060.

## Requisitos de hardware

- VRAM estimada: 7,98 GB de pesos GGUF más caché KV cuantizada `q4_0`; el modelo está dimensionado para caber en 8 GB con contexto de 16K y todo en tarjeta.
- GPU recomendadas: RTX 4060, RTX 3070, RTX 5060, RTX 2080 Ti (probada con CUDA), RX 9070 XT (probada con Vulkan); para 124K se recomienda tarjeta de 12–16 GB.
- Caben en consumer GPU: sí, en tarjetas de 8 GB (NVIDIA y AMD) con 16K de contexto; en 12–16 GB con 124K. El autor advierte que no ha medido una tarjeta de 8 GB real.
- Opciones de despliegue: `llama.cpp` build b13385 o superior (con `llama-server`), script `submoe-serve` con `--auto-tune`, y builds CUDA o Vulkan; añadir `-dev Vulkan0` en equipos con gráficos integrados.
- Latencia y throughput: lecturas de 1.168 tok/s (RX 9070 XT) y 804 tok/s (RTX 2080 Ti) a 16K; escritura de 84 y 62 tok/s respectivamente; en 124K bajan a 34 y 28 tok/s.
- Para contexto largo en tarjetas pequeñas, se offloadean capas MoE a CPU mediante `-ot "blk\.(0|1|2)\.ffn_.*_exps=CPU"` (3 capas en NVIDIA 8 GB a 64K, 4 en AMD 8 GB, 6–9 capas a 124K).
- Memoria RAM adicional: 2,17 GB si se usa la tabla engram experimental, que también requiere un parche de 67 líneas sobre `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Tamaño | Licencia | Contexto | Tool calling (BFCL) | Media 5 exámenes | Disponibilidad |
|---|---:|---|---:|---:|---:|---|
| SubMoE-Inkling v1 | 7,98 GB | Apache-2.0 | hasta 124K probado | 89,00 | 91,87 | GGUF en HF |
| Inkling-2-Mini UD-Q2_K_XL | 9,14 GB | Apache-2.0 | no disponible | 81,67 | 91,01 | GGUF en HF |
| SubMoE-Qwen4 v2 | 15,28 GB | no disponible en la ficha | no disponible | 88,67 | 91,87 | GGUF en HF |
| Qwen4-35B-A3B Q4_K_S | 20,92 GB | no disponible en la ficha | no disponible | 89,33 | 91,87 | GGUF en HF |

SubMoE-Inkling v1 ocupa la mitad de espacio que el Qwen4 Q4_K_S manteniendo una media idéntica (91,87) y sin diferencias significativas en ninguno de los cinco exámenes; frente a su base Inkling-2-Mini gana en tool calling a costa de perder 3,7 puntos en IFEval. La tabla engram en RAM no mejora la media global de exámenes.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado en la información disponible; el autor no reporta métricas de calibración ni de fidelidad.
- Sesgos conocidos: no disponible; no se documenta análisis de sesgo del modelo base ni de la cuantización.
- Limitaciones de idioma: solo se declara soporte en inglés y tailandés; no se aportan resultados para otras lenguas, incluido el español.
- Regresión en IFEval frente al base (−3,70 puntos, p = 0,022); puede fallar en instrucciones estrictas de formato o bajo presupuesto de razonamiento.
- El modo razonamiento requiere configuración explícita (`--reasoning-format deepseek` y límite de tokens); sin ella el comportamiento puede diferir del evaluado.
- La tabla *engram* es experimental: mejora la predicción de texto pero baja la media de los exámenes y exige un parche de `llama.cpp` y 2,17 GB extra de RAM.
- El autor no ha medido en tarjeta real de 8 GB; los números de velocidad proceden de tarjetas de más capacidad.
- En equipos con gráficos integrados es necesario forzar `-dev Vulkan0`; sin ello la división de trabajo degrada el rendimiento hasta 6,5 veces.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, siempre que se respete la atribución correspondiente.
- Los parámetros activos no se documentan en la ficha; no asumir cifras de expertos activos sin consultar el modelo base.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/kim2548TH/SubMoE-Inkling-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo comparable SubMoE-Qwen4 v2: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF
- Explorador interactivo: https://kim2548th.github.io/submoe-explorer/?f=ink
- Repositorio `submoe-splice` (scripts, parche y resultados): https://github.com/KIM2548TH/submoe-splice/tree/main/models/inkling-2-mini
- Parche llama.cpp engram: https://github.com/KIM2548TH/submoe-splice/tree/main/models/inkling-2-mini/llama_cpp_engram
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
