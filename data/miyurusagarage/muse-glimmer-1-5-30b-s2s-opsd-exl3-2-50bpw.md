# miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw

## Resumen

Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw es una cuantizacion mixta de precision realizada con ExLlamaV3 (EXL3) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario miyurusagarage en Hugging Face. Ademas de la cuantizacion, el autor ha fusionado un LoRA de autodestilacion propio denominado S2S-OPSD (sin verificador, con r=16, alpha=32 y aplicado en las capas L24..L51) antes de cuantizar. El resultado es un checkpoint de aproximadamente 8,30 GB de pesos efectivos en GPU (2,42 bits por peso efectivos mas 4 bits en cabeceras) empaquetado en un repositorio de 12,5 GB.

La relevancia de esta publicacion reside en dos frentes: por un lado, el proceso de cuantizacion esta optimizado empiricamente por divergencia KL, con asignacion de bits por tensor mediante trellis convexa de medio bit y un trazado de calibracion autogenerado en dominio; por otro, el autor reporta mejoras de rendimiento atribuidas al LoRA fusionado frente al modelo base en BF16, con incrementos de +9,0 puntos en LiveCodeBench v6, +10,0 puntos en AIME 2025+2026 y una reduccion de la tasa de alucinacion de 44,68% a 39,66% en AA-Omniscience v1.1.

El modelo conserva la torre de vision cuantizada a 6 bits por peso, por lo que mantiene capacidad multimodal, y deja los embeddings sin cuantizar en BF16, lo que permite cargarlos en RAM del host con TabbyAPI o Whizzfer sin consumir VRAM adicional. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Muse-Glimmer-1.5-30B; detalles concretos no disponibles) |
| Parametros totales | No disponible el total del modelo original; el repo declara 6.220.355.968 parametros en los pesos almacenados (checkpoint cuantizado) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 mixta de precision, 2,50 bpw objetivo, 2,42 bpw efectivos en GPU; torre de vision a 6 bpw; embeddings sin cuantizar en BF16 |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 compatible con exllamav3) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo meta-models/Muse-Glimmer-1.5-30B y aplica dos transformaciones. Primero, una fusion sin perdida en FP32 de un LoRA de autodestilacion propio (S2S-OPSD, rango 16, alpha 32, aplicado a las capas 24 a 51) que el autor describe como "verifier-free", es decir, sin modelo verificador externo. Sobre ese modelo fusionado se ejecuta la cuantizacion EXL3 con los siguientes pasos: generacion de un trazado de calibracion autogenerado en dominio (sc_trace.py, 250 muestras de 2048 tokens), medicion empirica de sensibilidad por tensor con forma LDLQ (sc_measure.py --shaped), y asignacion exacta de bits mediante optimizacion convexa tipo trellis con paso de medio bit (sc_optimize.py --k_step 0.5, empate de asignacion entre k_proj y v_proj, codebook mul1).

Una innovacion destacable del empaquetado es que los embeddings se mantienen en BF16 sin cuantizar en el archivo (flag -eb 16), de modo que TabbyAPI y Whizzfer mg2 los cargan en RAM del host y no ocupan VRAM. La torre de vision se cuantiza a 6 bits por peso (-vb 6) para conservar la inferencia multimodal. El autor incluye metricas de verificacion del empaquetado: 8,301 GB de pesos efectivos en GPU y 12,441 GB de safetensors totales en disco. El modelo base se distribuye bajo Apache 2.0 y el cuantizador turboderp-org/exllamav3 bajo licencia MIT.

## Capacidades

- Generacion de texto y razonamiento, con mejoras reportadas por el autor en tareas de matematicas y codigo (AIME, LiveCodeBench).
- Generacion y evaluacion de codigo competitivo y de resolucion de problemas algorítmicos.
- Capacidad multimodal via torre de vision cuantizada a 6 bpw, segun la model card.
- Reduccion de alucinacion respecto al modelo base segun AA-Omniscience v1.1, con una bajada de 44,68% a 39,66%.
- Menor consumo de tokens de salida en tareas evaluadas (-13,0% en LiveCodeBench v6, -10,1% en AIME), lo que indica un estilo de respuesta mas conciso tras el LoRA.
- Soporte de tool calling, function calling, agentes y modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades de audio y multilingues: no disponibles.

## Casos de uso

- **Despliegue de codigo en entornos con VRAM limitada**: al ocupar aproximadamente 8,30 GB en GPU y dejar los embeddings en RAM del host, el modelo puede cargarse en GPUs de 12 GB o incluso de 10-11 GB con margen para el contexto, algo inviable para el modelo base en BF16.
- **Generacion de codigo asistida en local para desarrolladores**: las ganancias declaradas de +9,0 puntos en LiveCodeBench v6 greedy y la reduccion de tokens de salida (-13,0%) lo hacen adecuado para autocompletado y refactorizacion en un portatil con GPU consumer, sin depender de APIs externas.
- **Razonamiento matematico de usuario final**: con +10,0 puntos en AIME 2025+2026 greedy y un 67,92% en Avg@4, puede usarse en asistentes personales que resuelven problemas de matematicas con razonamiento paso a paso.
- **Servidor de inferencia con ExLlamaV3, TabbyAPI o llama.cpp**: el formato EXL3 esta pensado para el stack de exllamav3, y la carga de embeddings en host RAM reduce la presion sobre VRAM en despliegues en produccion con batching.
- **Tareas multimodal con vision en local**: la torre de vision a 6 bpw permite clasificacion, descripcion y respuesta a ciegas sobre imagenes en un mecanismo de cuantizacion agresivo en el backbone de texto y mas conservador en la torre visual.
- **Pipelines con requisitos apretados de presupuesto de memoria y ancho de banda**: para entornos donde el cuello de botella es el ancho de banda de memoria y no la precision numerica, un checkpoint de 2,50 bpw con calibracion KLD optimizada ofrece una relacion calidad-tamano mucho mejor que cuantizaciones uniformes peores.
- **Evaluacion comparativa de tecnicas de cuantizacion**: util como punto de partida para reproducir el flujo sc_trace / sc_measure / sc_optimize que el autor ha documentado y comparar con otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card para la etapa de autodestilacion (modelo base en BF16 vs. modelo con LoRA S2S-OPSD fusionado, antes de cuantizar). No se han publicado resultados del checkpoint EXL3 cuantizado especificamente.

| Benchmark | Modelo base (BF16) | Con S2S-OPSD | Diferencia |
|---|---|---|---|
| LiveCodeBench v6 (100, greedy) | 49,0% | 58,0% | +9,0 |
| LiveCodeBench v6 Avg@4 | 52,25% | 55,50% | +3,25 |
| Tokens de salida, LiveCodeBench v6 | - | - | -13,0% |
| AIME 2025+2026 (60, greedy) | 60,0% | 70,0% | +10,0 |
| AIME 2025+2026 Avg@4 | 65,00% | 67,92% | +2,92 |
| Tokens de salida, AIME 2025+2026 | - | - | -10,1% |
| AA-Omniscience v1.1 (300) | -13,33 | -10,33 | +3,0 |
| Tasa de alucinacion en AA-Omniscience v1.1 | 44,68% | 39,66% | -5,02 puntos |

Nota: la model card no publica las metricas del checkpoint EXL3 resultante de la cuantizacion; las cifras anteriores corresponden al modelo tras la fusion del LoRA y previo a la cuantizacion. No se han publicado resultados de benchmarks para el checkpoint EXL3 en la informacion disponible.

## Requisitos de hardware

- **VRAM de pesos en GPU**: aproximadamente 8,30 GB, segun la metrica de verificacion de la model card (`actual_gpu_weights_gb: 8.301`). Los embeddings BF16 se cargan en RAM del host con TabbyAPI y Whizzfer mg2, por lo que no ocupan VRAM.
- **Tamano en disco**: 12,5 GB en el repositorio de Hugging Face; 12,441 GB de safetensors.
- **GPUs recomendadas**: no disponible en la informacion proporcionada. Por el tamano de pesos, cabe previsiblemente en GPUs consumer de 12 GB en adelante, pero la model card no lista probadas.
- **Opciones de despliegue**: ExLlamaV3 (formato nativo), TabbyAPI, Whizzfer mg2. llama.cpp, vLLM y TGI no estan mencionados en la informacion disponible; EXL3 no es compatible con llama.cpp en el conocimiento actual, pero conviene verificar compatibilidad antes de asumir.
- **Latencia y throughput**: no disponibles. El autor solo indica menores conteos de tokens de salida en los benchmarks, no cifras de velocidad de inferencia.
- **Contexto y KV cache**: no disponible la longitud de contexto; el presupuesto de VRAM adicional para KV cache no se cuantifica.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos cuantizados o de sus resultados comparativos en la informacion disponible. Como referencia, la comparativa natural dentro de esta familia es entre el modelo base meta-models/Muse-Glimmer-1.5-30B en BF16 y este checkpoint cuantizado:

| Modelo | Cuantizacion | Tamano de pesos | Licencia | Diferencia conocida |
|---|---|---|---|---|
| meta-models/Muse-Glimmer-1.5-30B | BF16 (sin cuantizar) | No disponible | Apache 2.0 | Modelo de referencia |
| Este checkpoint (EXL3 2,50 bpw, con LoRA S2S-OPSD) | EXL3 mixta, 2,42 bpw efectivos en GPU | ~8,30 GB en GPU, 12,44 GB en disco | Apache 2.0 | Mejoras reportadas de LoRA; calidad post-cuantizacion EXL3 no medida ni publicada |

Comparacion con terceros (Qwen, Llama, Mistral y similares): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Rendimiento post-cuantizacion no medido**: la model card reporta mejoras del LoRA S2S-OPSD en BF16, pero no publica metricas del checkpoint EXL3 ya cuantizado; las cifras de mejora no son directamente aplicables al modelo cuantizado hasta que se evalue.
- **Sesgos**: no se documentan sesgos concretos en la informacion proporcionada.
- **Alucinacion**: la propia model card cuantifica una tasa de alucinacion de 39,66% en AA-Omniscience v1.1 tras el LoRA (frente a 44,68% del base), lo que indica que el riesgo sigue siendo sustancial.
- **Contexto y KV cache**: la longitud de contexto no esta documentada; en un modelo quantizado a 2,50 bpw el coste del KV cache suele dominar el presupuesto de VRAM en contextos largos, por lo que conviene medir antes de asumir que cabe en GPUs de 12 GB con contextos grandes.
- **Licencia y uso comercial**: Apache 2.0 permite uso comercial y derivados, con las obligaciones de atribucion y aviso habituales. El cuantizador turdboderp-org/exllamav3 esta bajo MIT. La atribucion al autor del modelo base y del LoRA fusionado debe mantenerse.
- **Dependencia de dependencias especificas**: solo se documenta compatibilidad con exllamav3 (TabbyAPI, Whizzfer). No se ha probado en llama.cpp, vLLM o TGI, segun la informacion disponible.
- **Multimodalidad agresiva en texto**: el backbone de texto esta a 2,42 bpw efectivos, extremadamente bajo; la calidad de la torre de vision (6 bpw) no compensa perdidas del backbone en tareas visuales complejas.
- **Escasez de documentacion**: la model card no detalla el dataset de calibracion, la composicion de S2S-OPSD ni las condiciones exactas de la medicion de sensibilidad, lo que dificulta la reproducibilidad completa.
- **Repo recien creado y con un solo "like" y cero descargas al cierre de la informacion**: no hay uso en produccion confirmado publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio del cuantizador ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Scripts de calibracion y optimizacion mencionados (sc_trace.py, sc_measure.py, sc_optimize.py): no disponibles como enlaces en la informacion proporcionada.
- Paper, blog, demo o telemetria adicionales: no disponibles.
