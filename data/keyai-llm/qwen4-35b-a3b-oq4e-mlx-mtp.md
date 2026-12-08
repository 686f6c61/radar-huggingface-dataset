# KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP es una cuantizacion optimizada del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario KeyAI-LLM y orientada especificamente a Apple Silicon mediante la libreria MLX y el runtime oMLX. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con aproximadamente 35.000 millones de parametros totales de los que se activan unos 3.000 millones por token, lo que reduce la presion sobre el ancho de banda de memoria y permite inferencia eficiente en equipos con memoria unificada.

La publicacion aplica una cuantizacion de 4 bits guiada por una matriz de importancia (imatrix), denominada oQ4e, que busca minimizar la perdida de precision en tareas criticas como generacion de codigo, uso estructurado de herramientas, razonamiento visual y flujos agenticos. Ademas, preserva los modulos nativos de Multi-Token Prediction (MTP) de la actualizacion oficial de Qwen 4, lo que habilita decodificacion especulativa y aceleraciones notables en tokens por segundo sobre hardware Apple.

El interes actual de esta ficha radica en que combina tres tendencias relevantes: modelos MoE de gran tamano con activacion reducida, capacidades vision-language integradas y despliegue local en ordenadores de consumo con memoria unificada. La licencia Apache 2.0 facilita su adopcion comercial, aunque la model card advierte de un problema serio con `presence_penalty` en generacion no inglesa que conviene conocer antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (vision-language) con Multi-Token Prediction (MTP) |
| Parametros totales | 56.823.261.843 (pesos safetensors del repo); el modelo base declara 35B en su nomenclatura |
| Parametros activos | Aproximadamente 3B por token (segun model card) |
| Longitud de contexto | Hasta 128k tokens (mencionado en requisitos de hardware para contexto largo) |
| Tipos de cuantizacion | 4 bits (oQ4e con imatrix); no se detallan otros formatos |
| Idiomas soportados | No disponible de forma explicita; la model card menciona advertencias para aleman, frances, checo y japones, lo que sugiere soporte multilingue parcial |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); no se ofrece GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Transformer con capas Mixture-of-Experts: de los aproximadamente 35.000 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por paso manteniendo una capacidad de representacion elevada. La variante publicada por KeyAI-LLM conserva esta estructura y anade el modulo de Multi-Token Prediction (MTP) de la actualizacion oficial de Qwen 4, que permite predecir varios tokens futuros en paralelo y sirve como base para decodificacion especulativa en runtimes compatibles.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La publicacion de KeyAI-LLM es una conversion y cuantizacion, no un reentrenamiento: aplica cuantizacion de 4 bits guiada por imatrix (oQ4e) para preservar la precision en tareas de codigo, tool-use, razonamiento visual y agentes, y mantiene intactos los modulos MTP para acelerar la generacion en Apple Silicon mediante decodificacion especulativa. La innovacion tecnica destacable es, por tanto, la combinacion de cuantizacion selectiva por importancia con MTP nativo en el ecosistema MLX.

## Capacidades

- Generacion de texto y razonamiento general en modo thinking y non-thinking, con parametros de muestreo diferenciados.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, razonamiento visual y tareas multimodales.
- Generacion de codigo y soporte de tool calling / function calling estructurado.
- Flujos agenticos y razonamiento multi-paso, con soporte para benchmarks como Terminal Bench, APEX-Agents y AutomationBench segun la model card.
- Capacidades multilingues parciales, con advertencias especificas sobre corrupcion de tokens en aleman, frances, checo y japones bajo ciertos parametros.
- Decodificacion especulativa nativa mediante MTP, compatible con pipelines MLX y oMLX.
- Integracion con mlx-vlm para inferencia via CLI y API de Python.

## Casos de uso

- Asistente de vision por computadora en local: el modelo puede describir, analizar y razonar sobre imagenes directamente en un Mac con memoria unificada, sin enviar datos a la nube, gracias a su pipeline image-text-to-text y a la cuantizacion de 4 bits.
- Generacion de codigo en entornos de desarrollo locales: con soporte de tool calling y contexto de hasta 128k tokens, puede integrarse en editores o pipelines de CI/CD para autocompletar, revisar y refactorizar codigo en un equipo Apple Silicon.
- Agentes automatizados de multiples pasos: su entrenamiento orientado a flujos agenticos (Terminal Bench, APEX-Agents) lo hace adecuado para orquestar tareas con llamadas a herramientas y razonamiento encadenado en local.
- Atencion al cliente y conversacion multi-turno: la ventana de contexto larga permite mantener historiales extensos y documentos de referencia en conversaciones con clientes, siempre que se ajuste `presence_penalty=0.0` en idiomas distintos del ingles.
- Procesamiento de documentos con imagenes: extraccion y razonamiento sobre capturas, diagramas o formularios escaneados combinando vision y texto en un mismo modelo.
- Prototipado e investigacion en Apple Silicon: investigadores que necesiten evaluar modelos MoE multimodales de gran tamano sin infraestructura GPU dedicada pueden desplegarlo en un Mac de 32-36 GB o superior con MLX u oMLX.
- Automatizacion de tareas ofimaticas y profesionales: la model card cita el benchmark Work360 orientado a flujos industriales y profesionales, lo que sugiere uso en asistentes de productividad.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y cita fuentes como Artificial Analysis, el leaderboard de Mercor (APEX-Agents) y benchmarks propios (Work360, ChartoGraphy), pero no proporciona los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | No disponible (solo referencia grafica) | Artificial Analysis |
| FrontierCode-AA 2.0 | No disponible (solo referencia grafica) | Artificial Analysis |
| AA-Briefcase v1.1 | No disponible (solo referencia grafica) | Artificial Analysis |
| AutomationBench-AA | No disponible (solo referencia grafica) | Artificial Analysis |
| APEX-Agents v1.1 | No disponible (solo referencia grafica) | Mercor leaderboard |
| Work360 | No disponible (solo referencia grafica) | Benchmark propio de Qwen |
| ChartoGraphy | No disponible (solo referencia grafica) | Benchmark propio de Qwen |

## Requisitos de hardware

- Memoria unificada minima: 18-24 GB para contextos estandar y resoluciones moderadas.
- Memoria unificada recomendada: 32-36 GB o superior para contexto largo (hasta 128k tokens), procesamiento multi-imagen y alto throughput concurrente.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada; el modelo esta empaquetado en formato MLX y no esta pensado para GPU NVIDIA de forma nativa.
- Despliegue: librerias mlx-vlm, mlx y omlx; aplicacion de escritorio oMLX Desktop; inferencia via CLI con `mlx_vlm.generate` y API de Python con `mlx_vlm.load` y `mlx_vlm.generate`.
- Aceleracion: activar Multi-Token Prediction (MTP) o decodificacion especulativa en oMLX para maximizar tokens por segundo.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible; la model card solo indica aceleraciones significativas con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP | ~56.8B en safetensors (base 35B) | ~3B | Hasta 128k | Apache 2.0 | Hugging Face, formato MLX 4 bits |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | No disponible | Apache 2.0 | Hugging Face, pesos completos |
| Otros MoE multimodales de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo numerico en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Problema critico con `presence_penalty`: la model card advierte que el valor recomendado por Qwen (`presence_penalty=1.5`) provoca corrupcion de tokens en idiomas distintos del ingles. En aleman y frances las tasas de fuga de caracteres extranjeros pasan del 25% al 70%, y en japones las fugas de caracteres chinos o hangul se vuelven 13,8 veces mas densas. Es obligatorio usar `presence_penalty=0.0` en generacion no inglesa.
- Riesgo de alucinacion: no se documentan tasas especificas, pero al ser un modelo de lenguaje generativo conviene validar salidas en produccion.
- Sesgos: no se detallan sesgos conocidos en la informacion disponible.
- Limitaciones de idioma: el soporte multilingue parece parcial y sujeto a las advertencias anteriores; no se especifica la lista oficial de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si anaden condiciones adicionales.
- Dependencia de hardware: el formato MLX limita el despliegue a Apple Silicon; no hay GGUF ni pesos para CUDA en este repositorio.
- Cuantizacion de 4 bits: aunque guiada por imatrix, puede introducir degradacion en tareas de precision alta no cubiertas por la matriz de importancia.
- Parametros declarados inconsistentes: la nomenclatura indica 35B pero los safetensors suman ~56,8B, probablemente por incluir modulos MTP y vision; conviene verificar el consumo real de memoria antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artificial Analysis (fuente de benchmarks citada): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Analisis comunitario sobre el bug de `presence_penalty`: https://x.com/bebuu_ai/status/2129860661790527731
