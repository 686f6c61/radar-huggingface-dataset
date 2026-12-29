# lastbattle/Qwen4-35B-A3B-Riemann-8K-LoRA

## Resumen
Qwen4-35B-A3B-Riemann-8K-LoRA es un adaptador LoRA (PEFT) publicado por el usuario lastbattle sobre el modelo base Qwen4-35B-A3B, orientado a demostracion formal de teoremas en Lean 4. El adaptador se ha entrenado mediante SFT sobre un subconjunto de WaltonFuture/Riemann-8K-SFT (teoremas formalizados en torno a la hipotesis de Riemann) con el objetivo de especializar el modelo en la generacion de pruebas verificables por el compilador Lean.

El adaptador actualiza 38,34 millones de parametros (146,3 MiB en safetensors PEFT; 95,7 MiB en GGUF F16 fusionado) sobre un backbone MoE disperso de 35B parametros totales y aproximadamente 3B activos por token. Sobre un subconjunto estratificado de 40 problemas de miniF2F-test verificado con Lean v4.24.0 + Mathlib4, el adaptador eleva el Pass@1 del 32,5% al 47,5% respecto al modelo base, sin perder ninguno de los teoremas que el base ya resolvia.

El modelo es relevante para quienes trabajan en demostracion automatica de teoremas y matematicas formales, ya que publica tanto pesos LoRA estandar como un GGUF compatible con llama.cpp, lo que permite desplegarlo sobre el backbone cuantizado sin necesidad de infraestructura de entrenamiento completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alfa=32) sobre backbone MoE disperso Qwen4-35B-A3B (256 expertos enrutados, top-8 + 1 experto compartido; 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention; tabla PLE n-grama de ~20B; MTP) |
| Parametros totales | 35B en el backbone; 38,34M parametros entrenables en el adaptador LoRA |
| Parametros activos | Aproximadamente 3B por token en el backbone MoE |
| Longitud de contexto | 1.048.576 tokens nativos en el backbone |
| Tipos de cuantizacion | Backbone disponible en GGUF (referencia UD-Q4_K_XL en la evaluacion); adaptador distribuido en PEFT safetensors y GGUF F16 fusionado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16, fusionado con llama.cpp) |

## Arquitectura y entrenamiento
El adaptador opera sobre Qwen4-35B-A3B, un modelo MoE disperso con 256 expertos enrutados (top-8 mas un experto compartido), combinando 30 capas Gated DeltaNet con 10 capas Qwen Sparse Attention, una tabla PLE de n-gramas de aproximadamente 20B parametros y prediccion de multiples tokens (MTP). El LoRA se aplica con alcance por regex sobre las capas QSA, DeltaNet y el experto compartido, con rango 32 y alfa 32.

El entrenamiento se realizo sobre un recorte sin truncamiento de hasta 14.336 tokens de WaltonFuture/Riemann-8K-SFT: 3.265 ejemplos de entrenamiento y 75 de validacion disjuntos por teorema, sumando 27,73 millones de tokens. Se ejecuto 1 epoca (205 pasos, tamano de lote efectivo 16, tasa de aprendizaje 1e-4 con decaimiento coseno a 0, 5% de calentamiento y perdida solo sobre tokens del asistente).

## Capacidades
- Generacion de demostraciones formales en Lean 4 verificables por el compilador (Lean v4.24.0 + Mathlib4).
- Razonamiento matematico de tipo algebraico y de teoria de numeros (categorias mathd_algebra y mathd_numbertheory).
- Generacion de texto conversacional y de codigo Lean asociado a pruebas formales.
- Especializacion en los dominios presentes en Riemann-8K (matematicas formales de alta dificultad).
- No se indica soporte explicito de tool calling, function calling ni de modo agentico multi-paso.
- Capacidades multilingues limitadas al ingles (etiqueta de idioma en).
- No se documenta soporte de vision ni audio.

## Casos de uso
- Demostracion formal de teoremas en Lean 4: el modelo genera scripts Lean que se verifican con `lake env lean` contra Mathlib4; su especializacion en algebra y teoria de numeros le hace adecuado para asistir a matematicos que formalizan resultados.
- Integracion en pipelines de verificacion continua: al distribuirse un GGUF fusionado compatible con llama.cpp, puede desplegarse como servicio de generacion de pruebas en un flujo que compile y valide automaticamente las candidatas.
- Asistencia a la formalizacion de resultados de investigacion: los datos de entrenamiento provienen de una formalizacion en torno a la hipotesis de Riemann, por lo que encaja en tareas de formalizacion de matematicas avanzadas.
- Generacion de candidatas para evaluacion comparativa: con Pass@1 del 47,5% en miniF2F-test, puede usarse como generador de propuestas para un sistema de seleccion o reranking posterior.
- Aplicaciones educativas en demostracion formal: explicar y completar pasos de prueba en Lean para estudiantes de matematicas formales, con el contexto largo del backbone (1M tokens) para mantener el estado de pruebas extensas.
- Experimentacion de investigacion en LoRA sobre MoE: el repositorio documenta la metodologia (rango, datos, hiperparametros) y sirve como referencia reproducible para afinar adaptadores sobre modelos MoE de gran tamano.

## Benchmarks y rendimiento

Los siguientes datos son resultados declarados por el autor del modelo (no verificados de forma independiente).

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| miniF2F-test (subconjunto estratificado de 40 problemas, Lean v4.24.0) | Pass@1 verificado en Lean | 47,5% |
| miniF2F-test (mismo subconjunto) | Delta de Pass@1 frente a Qwen4-35B-A3B | +15,0 pp |
| miniF2F-test (mismo subconjunto) | Tasa de retencion del base | 100% |
| Validacion disjunta por teorema de Riemann-8K (75 pruebas) | Cross-entropy loss | 0,84855 |
| Validacion disjunta por teorema de Riemann-8K (75 pruebas) | Perplejidad | 2,3362 |
| Validacion disjunta por teorema de Riemann-8K (75 pruebas) | Precision de tokens del asistente | 75,29% |
| Validacion disjunta por teorema de Riemann-8K (75 pruebas) | Precision de tokens finales de prueba Lean | 99,92% |

El detalle del autor indica que el base resolvia 13/40 (32,5%) y el adaptador 19/40 (47,5%), con 6 teoremas nuevos resueltos y 0 perdidos (McNemar bilateral exacto p = 0,03125). Por categorias, mathd_numbertheory paso del 30,0% al 70,0% (+40,0 pp) y mathd_algebra del 58,3% al 75,0% (+16,7 pp). En validacion, la perdida de cross-entropy del cuerpo final de la prueba bajo de 0,11621 a 0,00374 (errores de 108 a 7 sobre 8.879 tokens de prueba). La evaluacion se realizo con base UD-Q4_K_XL + LoRA F16 en llama.cpp, temperatura 0,6, top_p 0,95, top_k 20, presupuesto de razonamiento de 2560 y max_tokens 3072.

## Requisitos de hardware
- El adaptador LoRA en si ocupa 146,3 MiB (PEFT safetensors) o 95,7 MiB (GGUF F16 fusionado); el coste de inferencia lo determina el backbone Qwen4-35B-A3B cuantizado.
- Segun las notas del autor, la evaluacion se ejecuto con el backbone cuantizado UD-Q4_K_XL en llama.cpp; no se publican cifras concretas de VRAM.
- VRAM estimada: no disponible en la informacion proporcionada. Con 35B parametros totales el requisito depende de la cuantizacion y del offload de expertos; no se aporta una cifra verificada.
- GPU recomendadas: no disponible. No se especifica hardware de referencia (A100, H100, RTX 4090, etc.).
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp con el GGUF fusionado; PEFT safetensors sobre el modelo base para pilas con soporte PEFT. No se documenta vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | WaltonFuture/Qwen3.8-27B-Riemann-8K | Qwen4-35B-A3B-Riemann-8K-LoRA |
|---|---|---|
| Modelo base | Qwen3.8-27B (denso) | Qwen4-35B-A3B (MoE disperso) |
| Arquitectura | Hibrido denso 27B (Gated DeltaNet + atencion global completa + SwiGLU denso) | MoE disperso 35B (256 expertos, top-8 + 1 compartido; 30 DeltaNet + 10 QSA; tabla PLE; MTP) |
| Parametros activos por token | 27,0B | ~3,0B |
| Contexto nativo | 262.144 tokens | 1.048.576 tokens |
| Metodo de adaptacion | SFT de parametros completos (27B) | LoRA por regex r=32, alfa=32 (38,34M entrenables) |
| Datos de entrenamiento | Riemann-8K-SFT completo (8.058 demostraciones, 4.139 teoremas) | Recorte <= 14.336 tokens (3.265 train / 75 val; 27,73M tokens) |
| Tamano del artefacto | ~54 GB (BF16 completo) | 146,3 MiB (PEFT) / 95,7 MiB (F16 GGUF) |
| Licencia | Apache 2.0 | Apache 2.0 |
| Evaluacion publicada | miniF2F completo (n=244), ProofNet, DeepSeek-ProverBench, FATE-M, con k=4 | Subconjunto estratificado de 40 problemas de miniF2F-test, k=1 |
| Disponibilidad | Hugging Face | Hugging Face |

El autor advierte que los resultados no son directamente comparables por el distinto tamano de muestra, nivel de cuantizacion y protocolo de evaluacion (k=1 frente a k=4).

## Limitaciones y advertencias
- El repositorio se publica como experimento personal del autor para probar SFT y replicar los resultados de Riemann-8K; no es un modelo con soporte ni validacion de produccion.
- Los datos de benchmarks son declarados por el autor y aparecen sin verificacion independiente (campo verified: false en el model-index).
- La evaluacion en miniF2F-test se limita a un subconjunto de 40 problemas, no al conjunto completo de 244; los resultados no son directamente comparables con otras publicaciones.
- El modelo esta afinado exclusivamente en ingles (etiqueta de idioma en); no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- El alcance tematico esta sesgado hacia matematicas formales de tipo algebra y teoria de numeros; en otras tareas de generacion de texto puede degradarse respecto al base.
- Riesgo de alucinacion en codigo Lean: las demostraciones candidatas pueden compilar incorrectamente o invocar axiomas no deseados; se recomienda verificacion con Lean y `#print axioms`.
- El adaptador requiere el backbone Qwen4-35B-A3B correcto y los formatos compatibles; la fusion GGUF es especifica para llama.cpp (incluye 440 tensores, 60 de ellos atencion qkv_gate fusionada).
- Licencia Apache 2.0, sin restricciones adicionales de uso comercial indicadas, aunque las condiciones del modelo base deben respetarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lastbattle/Qwen4-35B-A3B-Riemann-8K-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone cuantizado GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
- Modelo comparable: https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K
- Paper Riemann-8K: https://arxiv.org/abs/2612.32252
- Paper mencionado en tags: https://arxiv.org/abs/2109.00110
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Benchmark miniF2F Lean 4: https://huggingface.co/datasets/yangky11/miniF2F-lean4
