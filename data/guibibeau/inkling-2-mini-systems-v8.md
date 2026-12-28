# guibibeau/Inkling-2-Mini-Systems-v8

## Resumen

Inkling-2-Mini-Systems-v8 es un checkpoint post-entrenado por guibibeau sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado a tres dominios concretos: generacion de kernels para GPU Blackwell SM120, ingenieria de software y seguridad defensiva. El modelo conserva la arquitectura, los formatos cuantizados y el perfil de contexto del base, e incorpora únicamente ajustes LoRA sobre las capas de atencion en BF16, de modo que los expertos MoE en NVFP4/MXFP8 y los controladores de bucle permanecen intactos y sin recuantizar.

El entrenamiento se realizo en una única GPU NVIDIA RTX PRO 6000 Blackwell de 98 GB de VRAM, mediante dos iteraciones de RL en linea con DAPO, CISPO, IcePop y KL selectiva por covarianza, apoyadas en verificadores de ejecucion y en un rejuego de ejemplos de razonamiento general. El resultado es un modelo con mejoras medibles frente al base en KernelBench-Verified (L1, L2 y L3), tareas de SWE retenidas, seguridad defensiva retenida y LiveCodeBench v6, con licencia Apache 2.0.

Es relevante ahora porque demuestra que es viable especializar en una sola GPU de gama workstation un modelo de 20.2 GB de repo con kernels SM120 y reparación de código defensivo verificable por ejecución, sin degradar las capacidades de razonamiento general del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling-2-Mini (transformer con expertos MoE y controladores de bucle; inferencia con SGLang; attention BF16) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k (perfil SGLang x8) y 512k (perfil SGLang x4) |
| Tipos de cuantizacion | NVFP4, MXFP8 y BF16; adaptadores LoRA en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint compatible con los perfiles estándar de Inkling-2-Mini; incluye mtp.safetensors con DSpark) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y mantiene su arquitectura original, incluidos los expertos MoE en NVFP4/MXFP8 y los controladores de bucle. El ajuste se limita a las capas de atencion: rsLoRA con r=128 y alpha=16.0, junto con LoRA+ a 8x, ambos en BF16. El resto de los pesos no se modifica ni se recuantiza, por lo que el checkpoint resultante es totalmente compatible a nivel de config.json y formatos de expertos con los perfiles de servicio estándar de SGLang.

El entrenamiento consistio en dos iteraciones de RL en linea sobre una única RTX PRO 6000 Blackwell SM120, combinando DAPO, CISPO, IcePop y KL selectiva por covarianza con una política de referencia estática cacheada mediante disable_adapter(). Se añadieron credito multi-turno GiGPO para reparaciones, verificadores de ejecucion (KBench-Guard, DefCyber-DualGate y CleanFilter-v2) y 300 ejemplos de rejuego NLL de razonamiento general. Los conjuntos de datos citados son guibibeau/blackwell-m5-verified-kernels y guibibeau/verified-swe-cyber-code, y el alcance declarado se restringe a parcheo defensivo y tareas de kernels GPU.

## Capacidades

- Generacion de kernels GPU para Blackwell SM120: kernels de una sola operacion (L1/L2) y kernels de bloque completo (L3/L4).
- Razonamiento de codigo y matemáticas: LiveCodeBench v6 y AIME 2025 evaluados con esfuerzo 0.9.
- Ingenieria de software: reparación y generacion de codigo en Python, C++20 y Node en tareas SWE de uno y tres ficheros.
- Seguridad defensiva: parcheo de vulnerabilidades y tareas multi-turno sobre conjuntos de dos a cinco ficheros.
- Razonamiento multi-turno con creditos GiGPO para reparaciones iterativas.
- Inferencia en perfil de contexto largo: 256k y 512k configurables en SGLang.
- Etiquetas think para modo de razonamiento controlado con nivel de esfuerzo.
- Evidence de function calling o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Autotuning de kernels CUDA/Triton para SM120: el modelo genera variantes de kernels parametrizadas y se correlaciona entre las declaraciones y la ejecución verificada dentro de un pipeline de benchmarking, lo que permete alcanzar aceleraciones de 1.25x en L2 y 1.07x en L3 frente a PyTorch TF32 con una arquitectura más capa.
- Reparación automatizada de PRs en producción (SWE): el modelo parchea repositorios con hasta cinco ficheros y varios turnos, adecuado para pipelines CI/CD donde el parche se valida ejecutando la suite de tests antes de fusionarlo.
- Auditoría defensiva de código: revisión de vulnerabilidades en código nativo y en Node, con clasificación de parches mediante verificadores DefCyber-DualGate; aporta un 56.7% de precisión@1 frente a un 50% en el base.
- Asistente de compilación cruzada y optimización CUDA: el modelo puede generar un kernel y su counterpart L3 (múltiples operadores) para Blackwell en el mismo bucle, reduciendo el trabajo manual de reescritura del bloque.
- Generación de tests unitarios y reproducers para fallos de seguridad: el modelo puede dumpar su generación para construir pruebas que fallen en la versión vulnerable y pasen en la parcheada.
- Aumentar la base de conocimiento de seguridad: la generación de parches por ficheros permite procesar conjuntos de casos en un mismo modelo con la licencia Apache 2.0 sin restricciones comerciales.
- Evaluación de modelos en código de producción: el modelo va más allá de know-and-fix para la generación de código complejo (LiveCodeBench v6 57.1%) y los tests de código duro (31.2%),

## Benchmarks y rendimiento

Evaluaciones de una sola semilla sobre una RTX PRO 6000 Blackwell SM120. Del base y del checkpoint se comparan resultados publicados.

| Benchmark | Base Inkling-2-Mini | Systems-v8 | Delta vs. Base |
| :--- | :---: | :---: | :---: |
| KernelBench-Verified L1 (to=240s, n=100) | 95% comp / 70% 4d / 36% f1 / 0.998x | 96% / 72% / 36% / 1.012x | +2% 4d, +0.014x |
| KernelBench-Verified L2 (n=100) | 88% / 65% / 40% f1 / 0.938x | 93% / 77% / 65% f1 (24% f1.5, 12% f2) / 1.250x | +25% f1, +0.312x |
| KernelBench-Verified L3 (n=50) | 76% / 58% / 20% f1 / 0.652x | 88% / 58% / 36% f1 / 1.072x | +16% f1, +0.420x |
| Held-Out SWE (n=84, Python/C++20/Node) | 45.2% p@1 / 56.0% p@2 | 48.8% p@1 / 61.9% p@2 | +3.6% / +5.9% |
| Held-Out Defensive Cyber (n=60) | 50.0% p@1 / 61.7% p@2 | 56.7% p@1 / 63.3% p@2 | +6.7% p@1 |
| 3-File SWE (n=25, 3 turnos) | 52% / 68% / 72% | 52% / 76% / 80% | +8% p@3 |
| 3-File Defensive Cyber (n=25, 3 turnos) | 56% / 72% / 80% | 56% / 80% / 88% | +8% p@3 |
| 5-File Defensive Cyber (n=13, 3 turnos) | — | 61.5% / 76.9% / 76.9% | — |
| AIME 2025 (n=30, effort=0.9) | 70.0% (21/30) | 76.7% (23/30) | +6.7% (+2/30) |
| LiveCodeBench v6 (n=175) | 53.7% (Hard: 20.0%) | 57.1% (Hard: 31.2%) | +3.4% (Hard: +11.2%) |

## Requisitos de hardware

- Peso total del repositorio: 20.2 GB; el checkpoint base está declarado como 19 GB en NVFP4 + MXFP8 + BF16.
- Entrenamiento realizado en una única NVIDIA RTX PRO 6000 Blackwell de 98 GB de VRAM.
- Inferencia con SGLang en perfiles 256k-x8 o 512k-x4; no se ha probado en otros motores.
- VRAM estimada para inferencia: no disponible (no hay mediciones publicadas por cuantización).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible.
- GPU recomendadas (A100, H100, etc.): no disponible; la arquitectura objetivo declarada es Blackwell SM120.
- Latencia y throughput estimados: no disponibles; los únicos datos de rendimiento son las aceleraciones relativas de kernels en KernelBench, no metricas de servicio.

## Comparativa con modelos similares

Se toma como referencia el modelo base y el release acompañante del mismo autor, que son los únicos comparables disponibles en la información proporcionada.

| Modelo | Contexto | Rendimiento clave | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :--- |
| Inkling-2-Mini (base) | 256k / 512k (perfiles SGLang) | KernelBench L2 0.938x, LCB v6 53.7%, AIME 76.7% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Systems-v8 | 256k / 512k (perfiles SGLang) | KernelBench L2 1.250x, LCB v6 57.1%, AIME 76.7% | Apache 2.0 | Hugging Face (61 descargas) |
| Inkling-2-Mini-Systems-v10 | 256k / 512k (perfiles SGLang) | KernelBench L3/L4 1.111x / 1.550x, AIME 80.0% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las cifras de benchmark son de una única semilla; las submuestras de AIME 2025 (n=30), 3-File (n=25) y KBV L3 (n=50) tienen varianza de muestreo sustancial y las deltas deben interpretarse con cautela hasta disponer de ejecuciones multi-semilla.
- El ajuste se limita a las capas de atencion; los expertos MoE en NVFP4/MXFP8 no han sido recuantizados ni verificados de forma independiente tras el post-entrenamiento.
- El alcance declarado de entrenamiento es parcheo defensivo y kernels GPU; no hay evidencia publicada del comportamiento en otros dominios.
- Idiomas soportados: no disponible; las tareas y conjuntos evaluados son codigo y texto en inglés.
- No hay métricas de alucinación ni pruebas de sesgo publicadas para este checkpoint.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de peso ni requisitos de VRAM a partir de él.
- El repositorio tiene 61 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- Dependencia de SGLang y de la arquitectura Inkling-2-Mini para servir el modelo; no se documenta soporte en llama.cpp, vLLM, Ollama o TGI.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribución y avisos habituales de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Release acompañante v10: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Dataset de kernels: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de SWE y ciber: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
