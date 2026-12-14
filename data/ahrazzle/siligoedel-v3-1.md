# ahrazzle/SiliGoedel-V3.1

## Resumen

SiliGoedel-V3.1 es un modelo especializado en demostración automática de teoremas en Lean 4, desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle`) como una actualización directa y sin recuantización de su predecesor SiliGoedel-V3, que a su vez deriva del modelo base PrincetonPLI/Goedel-Prover-V3. El modelo no cambia los pesos verificados byte a byte (archivo `.slqw v4` de 7,9215 GiB con 851 tensores de texto a 2,5299 bits por peso y error de redondeo Voronoi de 0,0), sino que incorpora un estabilizador de bucles de prueba denominado Schmitt Proof-Loop Stabilizer, integrado en el runtime de generación mediante el script `verify_siligoedel_v3_1.py`.

El problema que resuelve es concreto: cuando un demostrador de teoremas de bajos bits se atasca dentro de un bloque de tácticas Lean 4, rara vez falla de forma limpia; entra en un ciclo periódico corto (repeticiones de `rw [...]`, `simp [...]` o líneas de comentario) y consume el resto del presupuesto de tokens hasta la truncación. El estabilizador detecta sufijos periódicos exactos y aplica histéresis entera de dos umbrales para romper esos bucles sin penalizar repeticiones legítimas de identificadores y tácticas.

La relevancia de esta versión radica en que reduce los bucles de táctica rechazados por el compilador un 28,57% (de 21 a 15 sobre 320 intentos) manteniendo intactos Pass@1 (8/80), Pass@4 (20/80) y los intentos verificados (30/320), sin violaciones de axiomas, sin falsos positivos sobre pruebas correctas y sin coste adicional de VRAM ni latencia. El modelo está pensado para ejecutarse en un entorno de 8 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Goedel-Prover-V3 (tag `qwen3_5`), pesos en formato `.slqw v4` con cuantización de retícula (D4/E8) y sidecar LoRA rank-16 en BF16 |
| Parametros totales | no disponible (el archivo contiene 851 tensores de texto; el recuento de parámetros no se explicita) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.slqw v4` a 2,5299 bits por peso (retícula D4/E8, error de redondeo Voronoi 0,0) más recuperación LoRA rank-16 en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Goedel-Prover-V3) |
| Formato de pesos | `.slqw v4` (`siligoedel_v3.slqw`, 7,9215 GiB) + `lora_k1_recovery.safetensors` (97,07 MiB); runtime CUDA personalizado (`custom-cuda`) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura del Goedel-Prover-V3 de PrincetonPLI, etiquetada como `qwen3_5` en los tags, y conserva los pesos del contenedor `.slqw v4` de SiliGoedel-V3 sin recuantización alguna. La compresión se realiza mediante cuantización de retícula (D4 y E8) a 2,5299 bits por peso, con un error de redondeo Voronoi declarado de 0,0, y se complementa con un sidecar de recuperación LoRA de rango 16 en BF16. El repositorio ocupa 8,6 GB.

La innovación técnica de esta versión no está en los pesos sino en el runtime de generación: el Schmitt Proof-Loop Stabilizer implementa un autómata de histéresis entera de dos umbrales que, tras cada token emitido, comprueba periodos de 3 a 64 tokens exigiendo coincidencia exacta sobre una ventana de al menos 12 tokens consecutivos. Un estado entero acotado en el rango [0, 32] acumula presión con incrementos por paso y solo interviene cuando se supera el umbral superior, evitando así la penalización global de repeticiones que daña las pruebas Lean 4. No se documentan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO; la evaluación se realizó con el oráculo `lean 4.36.0` y `leanchecker --fresh` con axiomas vacíos (`[]`).

## Capacidades

- Generación de pruebas formales en Lean 4 sobre teoremas Pure-`Init`, verificables con `leanchecker --fresh` y sin axiomas adicionales.
- Razonamiento multi-paso dentro de bloques de tácticas Lean 4 (`rw`, `simp`, etc.).
- Estabilización de bucles de prueba mediante detección de sufijos periódicos exactos e histéresis entera.
- Generación de texto y modo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Muestreo configurable: decodificación greedy (`T = 0.0`) y muestreo con `T = 0.6`, `top_p = 0.95`, `max_new_tokens = 384`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de razonamiento formal orientado a demostración de teoremas; no se documentan visión ni audio.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo genera bloques de tácticas para teoremas Pure-`Init` y el estabilizador evita que se atasque en ciclos de `rw` o `simp`, lo que permite aprovechar el presupuesto completo de tokens en pruebas con posibilidad de éxito.
- Integración en pipelines de verificación formal: las pruebas generadas se validan con `lean 4.36.0` y `leanchecker --fresh` con axiomas vacíos, de modo que el modelo encaja en flujos de CI que exigen garantías formales y ausencia de axiomas añadidos.
- Asistencia a investigadores en matemáticas formales: dado un enunciado en Lean 4, el modelo propone candidatos de prueba que el investigador puede revisar y refinar, con la ventaja de que los bucles de táctica se cortan antes de consumir el contexto.
- Ejecución en hardware de consumo: con un archivo de 7,9215 GiB más un sidecar de 97,07 MiB, el modelo está diseñado para caber en 8 GiB de VRAM, lo que permite desplegarlo en GPU de gama consumer para experimentación local con Lean 4.
- Generación de candidatos a escala con muestreo: la configuración `k = 4` con RNG acoplado por secuencia y temperatura 0,6 permite generar múltiples candidatos por teorema y seleccionar los verificados, útil para construir datasets de pruebas formales.
- Investigación sobre cuantización extrema: el contenedor `.slqw v4` a 2,5299 bits por peso con retícula D4/E8 y error Voronoi 0,0 sirve como caso de estudio reproducible para evaluar técnicas de compresión de modelos en tareas de razonamiento formal.
- Evaluación comparativa de estabilizadores de decodificación: el par V3/V3.1 con RNG acoplado permite medir el efecto de la histéresis entera sobre bucles de táctica sin confundir con cambios de pesos.

## Benchmarks y rendimiento

Evaluación sobre `test_eval_80` (80 teoremas Pure-`Init` retenidos, `k = 4`, 320 candidatos por brazo, RNG acoplado por secuencia, verificación offline con `lean 4.36.0` + `leanchecker --fresh`, axiomas `[]`) en un host NVIDIA A100-SXM4-80GB:

| Métrica | SiliGoedel-V3 (base) | SiliGoedel-V3.1 | Delta |
|---|---|---|---|
| Pass@1 (k = 0 greedy) | 8/80 (10,00%) | 8/80 (10,00%) | 0 (preservado) |
| Pass@4 (k = 4, RNG acoplado) | 20/80 (25,00%) | 20/80 (25,00%) | 0 (preservado) |
| Intentos verificados (axiomas `[]`) | 30/320 (9,38%) | 30/320 (9,38%) | 0 (0/30 falsos positivos) |
| Bucles de táctica rechazados por el compilador | 21/320 (6,56%) | 15/320 (4,69%) | -6 (-28,57% relativo) |
| Intentos truncados rechazados | 189/320 (59,06%) | 185/320 (57,81%) | -4 (-1,25 pp) |
| Tokens generados totales (320 candidatos) | 91.080 (media 284,62) | 90.583 (media 283,07) | -497 tokens desperdiciados |
| Compilación Pure-`Init` canónica `p1..p6` | 3/6 (`p2`, `p3`, `p4`) | 3/6 (`p2`, `p3`, `p4`) | idéntica bit a bit |
| Violaciones de axiomas aceptadas | 0 | 0 | 0 |
| Throughput de decodificación en A100 | 805,62 s (113,06 tok/s) | 802,90 s (112,82 tok/s) | -2,72 s (sin sobrecoste) |
| Huella de archivo y sidecar | 7,9215 GiB + 97,07 MiB | 7,9215 GiB + 97,07 MiB | 0 B |

Paridad por módulo de test (16 teoremas cada uno, Pass@1 / Pass@4): `OrthGateWhiteCert` (1/3), `SWAYaRNQKNormCert` (0/8), `VehicleOperators` (3/3), `WSCompilerCert` (1/1) e `IncentreCWCBridge` (3/5), idéntica entre V3 y V3.1.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GiB, según el tag `8gb-vram` y una huella de pesos de 7,9215 GiB más 97,07 MiB de sidecar.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es el hardware de referencia de la evaluación; el diseño apunta a GPU consumer con 8 GiB o más de VRAM.
- Cabe en GPU consumer: sí, según la model card, en tarjetas con al menos 8 GiB de VRAM.
- Opciones de despliegue: runtime CUDA personalizado (`custom-cuda`) con el script `verify_siligoedel_v3_1.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,82 tok/s en A100-SXM4-80GB durante la decodificación (802,90 s para 320 candidatos), sin sobrecoste respecto a la versión base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 / Pass@4 (Pure-`Init`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.1 | no disponible | no disponible | 8/80 (10,00%) / 20/80 (25,00%) | Apache 2.0 | Hugging Face |
| SiliGoedel-V3 | no disponible | no disponible | 8/80 (10,00%) / 20/80 (25,00%) | Apache 2.0 | Hugging Face |
| PrincetonPLI/Goedel-Prover-V3 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de Goedel-Prover-V3 ni de otros demostradores Lean 4 comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés y está especializado en Lean 4; su uso fuera de demostración formal no está evaluado.
- La evaluación se limita a 80 teoremas Pure-`Init` retenidos y cinco módulos de test; el rendimiento en otros dominios matemáticos no está documentado.
- Pass@1 es del 10,00% y Pass@4 del 25,00%: la mayoría de los candidatos generados no se verifican, por lo que en producción es necesario un verificador Lean 4 y un mecanismo de selección entre candidatos.
- La estabilización solo actúa sobre sufijos periódicos exactos de periodo entre 3 y 64 tokens; bucles con variaciones en el texto no se detectan.
- El despliegue requiere el runtime CUDA personalizado (`custom-cuda`); no se documenta compatibilidad con frameworks estándar como vLLM, llama.cpp u Ollama.
- El formato de pesos `.slqw v4` con retícula D4/E8 no es un formato estándar (safetensors, GGUF); la reproducibilidad depende del código de SiliQuant.
- Riesgo de alucinación en el sentido de pruebas que compilan pero no demuestran el teorema: la model card reporta 0 violaciones de axiomas y 0/30 falsos positivos del estabilizador, pero la verificación con `leanchecker --fresh` es imprescindible.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 heredada de Goedel-Prover-V3, que permite uso comercial; conviene revisar el enlace de licencia del repositorio base.
- El repositorio no registra descargas ni interacciones (0 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Versión padre (V3): https://huggingface.co/ahrazzle/SiliGoedel-V3
- Colección Flagship: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Licencia de Goedel-Prover-V3: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
- Modelo base PrincetonPLI/Goedel-Prover-V3: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
