# AwakeningOS/dwc-v2.1-controller

## Resumen

DWC-v2.1 (Decentralized Weight Control) no es un modelo de lenguaje en sentido estricto, sino un controlador de pesos de 757 parametros (aproximadamente 3 KB) que se aplica en tiempo de inferencia sobre LLM congelados. Lo desarrolla Yusuke Maeda bajo el sello AwakeningOS y propone una alternativa sin retropropagacion (backprop-free) para adaptar el comportamiento de un modelo congelado durante el test time, inspirada en el control decentralizado de robots multiarticulares: el mismo controlador local minimo se replica en cada proyeccion lineal en lugar de entrenar un cerebro centralizado.

El controlador construye, a partir de una unica pasada forward sobre el prefijo del prompt, un subespacio jacobiano transpuesto intra-capa de rango 3 por modulo (3 grados de libertad locales por capa lineal), y aplica una politica multiplicativa con compuerta sobre cada proyeccion controlada (q/k/v/o/gate/up/down_proj, entre otras). No se ejecuta ninguna llamada a `.backward()`: las perturbaciones temporales de pesos se descartan tras responder a cada prompt. El checkpoint se entrena con Evolution Strategies (OpenAI-ES) sobre MiniCPM5-1B y se evalua en transferencia zero-shot a arquitecturas distintas.

La relevancia actual reside en su propuesta de transferencia cross-arquitectura sin reentrenamiento (de un modelo fuente de 1B y 504 grados de libertad a modelos de 1.7B, 2B y 3B con arquitecturas GQA, atencion lineal hibrida y tri-hibrida conv/SWA/attention) y en sus resultados en generacion de codigo con senales de verificacion continuas. El repositorio de Hugging Face no contiene pesos del LLM base, solo los checkpoints del controlador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de pesos para LLM congelados; politica multiplicativa con compuerta, subespacio jacobiano intra-capa de rango 3 por modulo, optimizacion sin retropropagacion (OpenAI-ES) |
| Parametros totales | 757 parametros (aproximadamente 3 KB por checkpoint) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del LLM base sobre el que se aplica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El controlador opera sobre LLM congelados y consta de una politica multiplicativa con compuerta de 757 parametros compartida por todas las proyecciones lineales controladas. Cada modulo construye un subespacio jacobiano transpuesto intra-capa de rango 3 a partir de una unica pasada forward sobre el prefijo del prompt, lo que otorga 3 grados de libertad locales por modulo. La politica utiliza 16 sensores locales y 4 estados de retroalimentacion, con un paso denso inicial en t=0, compuerta dispersa sobre el 25% superior de modulos a partir de t>=1 y una traza de credito direccional a lo largo de 10-20 evaluaciones forward. Las perturbaciones de pesos son temporales y se descartan tras cada respuesta.

El entrenamiento se realiza con Evolution Strategies derivativas (OpenAI-ES) sobre MiniCPM5-1B (24 capas, 504 grados de libertad). Se publican tres semillas independientes (seed42, seed101, seed202) que confirman reproducibilidad con una tasa de volteo de errores del 67,58% ± 1,96% en MiniCPM5-1B con B=20. El checkpoint principal (seed42) se usa para todas las evaluaciones de transferencia zero-shot cross-arquitectura sin reentrenamiento.

## Capacidades

- Adaptacion en tiempo de test de LLM congelados sin retropropagacion ni actualizacion permanente de pesos.
- Transferencia zero-shot cross-arquitectura: el mismo checkpoint entrenado en MiniCPM5-1B se aplica sin reentrenar a Granite-4.1-3B-Base (GQA pura, 40 capas, 840 grados de libertad), Qwen3.5-2B (hibrido con atencion lineal Gated DeltaNet, 666 grados de libertad) y LFM3-1.7B (tri-hibrido conv + SWA + attention, 537 grados de libertad).
- Correccion de errores en generacion mediante senales de verificacion continuas (mejora de tasa de volteo error-a-correcto).
- Generacion de codigo con verificacion out-of-process en sandbox (evaluacion MBPP Sanitized).
- Escalado intra-modelo: el rendimiento mejora de forma monotona al aumentar los grados de libertad (de 5 a 40 capas controladas en Granite-4.1-3B).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del controlador; depende del LLM base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: control sin `.backward()`, compuerta dispersa top-25%, traza de credito direccional, verificacion solo en CPU disponible en el repositorio GitHub.

## Casos de uso

- Mejora de generacion de codigo en produccion: aplicar el controlador sobre un LLM congelado en un pipeline de generacion de codigo con tests ejecutables, usando la senal continua del verificador para corregir errores; en MBPP Sanitized eleva Full Pass@1 en +8,95 pp en Granite-4.1-3B y +11,28 pp en MiniCPM5-1B.
- Adaptacion de modelos congelados en entornos con restricciones de memoria: al no requerir retropropagacion ni almacenar estados de optimizacion del LLM, el controlador de 3 KB se puede desplegar junto al modelo base en GPUs de consumo como una RTX 3090.
- Correccion de respuestas en sistemas de QA con verificador: cuando se dispone de una senal de verificacion continua (scoring, similitud, clasificador), el controlador ajusta los pesos temporalmente para aumentar la tasa de respuestas correctas sin reentrenar el modelo.
- Despliegue sobre arquitecturas heterogeneas: un unico checkpoint sirve para modelos GQA, hibridos de atencion lineal y tri-hibridos conv/SWA/attention, lo que simplifica la operacion en flotas con modelos diversos.
- Investigacion en optimizacion sin gradientes: reproduccion de los experimentos de OpenAI-ES, comparacion con Elitist (1+1)-ES y baselines sparse/credit-trace usando los scripts de verificacion solo CPU del repositorio.
- Prototipado de control de LLM en robotica o sistemas embebidos: la inspiracion en control multiarticular y el tamano de 3 KB facilitan integrar el controlador en bucles de control con recursos muy limitados, siempre que el LLM base se ejecute en otro nodo.
- Evaluacion de robustez cross-arquitectura: usar los tres checkpoints de semillas distintas para medir varianza y reproducibilidad antes de adoptar la tecnica en un pipeline propio.

## Benchmarks y rendimiento

| Benchmark / metrica | Modelo / configuracion | Resultado |
|---|---|---|
| Tasa de volteo error-a-correcto (B=20) | MiniCPM5-1B, 504 DoF, 3 semillas | 67,58% ± 1,96% |
| Tasa de volteo error-a-correcto (B=20, lambda_KL=0,5) | Granite-4.1-3B-Base, 840 DoF, zero-shot | 72,92% |
| Tasa de volteo error-a-correcto, barrido 5-40 capas (105-840 DoF) | Granite-4.1-3B, DWC-v2.1 zero-shot | 66,67% a 72,92% (monotono) |
| Tasa de volteo error-a-correcto, barrido 5-40 capas (105-840 DoF) | Granite-4.1-3B, Elitist (1+1)-ES ajustado a DoF | 72,33% en 210 DoF; 60,75% en 840 DoF |
| Mejora sobre Target-Tuned Sparse ES + Credit Trace | Granite-4.1-3B, 840 DoF | +8,83 pp |
| MBPP Sanitized Full Pass@1 (N=257, B=10) | Granite-4.1-3B, baseline a DWC-v2.1 | 66,54% a 75,49% (+8,95 pp) |
| MBPP Sanitized Full Pass@1 (N=257, B=10) | MiniCPM5-1B, baseline a DWC-v2.1 | 43,97% a 55,25% (+11,28 pp) |
| MBPP Sanitized Full Pass@1, Best-of-10 token sampling | Granite-4.1-3B / MiniCPM5-1B | 82,49% / 61,09% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el controlador en si (3 KB); la VRAM la determina el LLM base sobre el que se aplica. Los experimentos se ejecutan en una unica RTX 3090.
- GPU recomendadas: RTX 3090 como minimo verificado en los experimentos; no se documentan requisitos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, el controlador ocupa aproximadamente 3 KB; el modelo base debe caber en la GPU elegida.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI); el codigo y los scripts de evaluacion estan en el repositorio GitHub, con verificacion solo CPU.
- Latencia y throughput estimados: no disponible. El coste computacional se reparte en 10-20 evaluaciones forward por prompt segun la traza de credito direccional.

## Comparativa con modelos similares

| Modelo / tecnica | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DWC-v2.1 (este) | 757 (3 KB) | Depende del LLM base | MIT | Hugging Face (checkpoints) + GitHub | Transferencia zero-shot cross-arquitectura, sin retropropagacion |
| Elitist (1+1)-ES ajustado a DoF | No disponible | No disponible | No disponible | Baseline del paper | Peor en regimenes de alta dimension (60,75% en 840 DoF frente a 72,92%) |
| Target-Tuned Sparse ES + Credit Trace | No disponible | No disponible | No disponible | Baseline del paper | Superado por DWC-v2.1 en +8,83 pp a 840 DoF |
| Best-of-10 token sampling | No aplica (decodificacion) | Depende del LLM base | No disponible | Tecnica estandar | Superior a DWC en recompensas binarias de codigo (82,49% / 61,09% en MBPP) |

## Limitaciones y advertencias

- En el modelo fuente de 504 DoF (1B), la tasa de volteo empata estadisticamente con Elitist ES; la ventaja decisiva aparece en regimenes de alta dimension (>= 420 DoF).
- Bajo recompensas binarias de codigo (MBPP), el Best-of-10 token sampling sobre pesos congelados sigue siendo superior al control de pesos en test time; DWC rinde mejor con senales de verificacion continuas.
- El controlador no sustituye al LLM base: requiere un modelo congelado sobre el que operar y una senal de verificacion o feedback para guiar la adaptacion.
- Soporte limitado al ingles segun la model card; no se documentan capacidades multilingues.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el controlador no corrige por si mismo la factualidad del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero no se documentan garantias de rendimiento en dominios ajenos a los evaluados (codigo y QA con verificador).
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, y el paper figura en alphaXiv con fecha 2026; conviene validar los resultados de forma independiente antes de adoptarlo en produccion.
- No se documentan integraciones con frameworks de servicio (vLLM, TGI, llama.cpp) ni formatos GGUF/safetensors; los pesos son checkpoints PyTorch `.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/AwakeningOS/dwc-v2.1-controller
- Paper (alphaXiv): https://www.alphaxiv.org/abs/2612.decentralized-weight-control-dwc-v2-1
- DOI permanente (Zenodo): https://doi.org/10.5281/zenodo.24789757
- Codigo y benchmarks completos (GitHub): https://github.com/AwakeningOS/decentralized-weight-control
