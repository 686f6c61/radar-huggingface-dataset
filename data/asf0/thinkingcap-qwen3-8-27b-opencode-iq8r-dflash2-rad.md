# asf0/ThinkingCap-Qwen3.8-27B-opencode-IQ8R-DFlash2-rad

## Resumen

ThinkingCap-Qwen3.8-27B-opencode-IQ8R-DFlash2-rad es un contenedor cuantizado en formato `.rad` para el motor de inferencia radiance, orientado a hardware AMD RDNA4 con ROCm. Lo publica el usuario asf0 y se construye a partir de tres piezas: el modelo base bottlecapai/ThinkingCap-Qwen3.8-27B, el adaptador LoRA harness-hub/Qwen3.8-27B-opencode-adapted (orientado a uso agéntico con OpenCode) y el drafter de decodificación especulativa z-lab/Qwen3.8-27B-DFlash2. El resultado es un único fichero de 28,76 GiB con cuantización IQ8R (W8A8) y decodificación especulativa integrada.

El modelo resuelve un problema muy concreto: ejecutar un modelo de 27B de la familia Qwen3.8 en GPUs AMD Radeon AI PRO R9700 con un formato de pesos nativo del motor radiance, sin necesidad de recalibrar y con un drafter de difusión por bloques para acelerar la generación. Es relevante porque demuestra un flujo completo de cuantización y despliegue en ROCm para cargas agénticas de contexto largo (131.072 tokens) y porque publica resultados comparativos en Terminal-Bench 2.1 frente al modelo stock y al adaptador por separado.

La licencia es Polyform Small Business 1.0.0, que restringe el uso comercial a pequeñas empresas y exige atención antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), con drafter de difusión por bloques DFlash2 integrado para decodificación especulativa |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (configuración usada en las evaluaciones) |
| Tipos de cuantizacion | IQ8R por redondeo al más cercano (RTN): lineales del trunk en int8 con escala u8 por fila y 256 de K bajo escala bf16 por fila, rotación Hadamard cada 128 de K; activaciones int8 (W8A8); lm_head en int8; drafter con codebook de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Polyform Small Business 1.0.0 (etiqueta `license: other`) |
| Formato de pesos | Contenedor `.rad` (radiance), fichero `qwen3.8-27b-thinkingcap-opencode-iq8r-dflash.rad` de 28,76 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B de la familia Qwen3.8. Sobre él se ha fusionado en bf16 el adaptador LoRA de OpenCode (256 pesos LoRA, con un cambio relativo máximo de 0,0026) y después se ha cuantizado a IQ8R mediante redondeo al más cercano, sin datos de calibración. La receta de cuantización (`q38-27b-iq8r-rtn.recipe`) aplica int8 a todos los lineales del trunk con una escala u8 por fila, una escala bf16 por fila cada 256 elementos de la dimensión K y una rotación Hadamard cada 128 elementos de K; las activaciones también son int8 (W8A8) y el `lm_head` está en int8.

Como innovación destacable, el contenedor integra el drafter z-lab/Qwen3.8-27B-DFlash2, un modelo de difusión por bloques con codebook de 4 bits que actúa como especulador en decodificación especulativa. El autor advierte de que el adaptador OpenCode se entrenó sobre el modelo base y no sobre ThinkingCap, por lo que la combinación es experimental. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo razonamiento, con dos configuraciones evaluadas: thinking desactivado y thinking en nivel `xhigh`.
- Ejecución de tareas agénticas de terminal mediante el agente OpenCode (versión 2.2.7), con presupuesto de una hora por tarea en las pruebas.
- Razonamiento multi-paso y resolución de tareas de dificultad media y alta en Terminal-Bench 2.1.
- Generación de código, con resultados en HumanEval, MBPP y LiveCodeBench v6.
- Matemáticas (GSM8K) e instrucciones complejas (IFEval).
- Tool calling / function calling, evaluado con BFCL.
- Contexto largo de hasta 131.072 tokens, adecuado para sesiones agénticas con muchas iteraciones.
- Decodificación especulativa integrada mediante DFlash2, que reduce el coste de generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo está adaptado al agente OpenCode y resuelve 60 de 89 tareas de Terminal-Bench 2.1 con thinking en `xhigh`, por lo que encaja en pipelines que ejecutan comandos, editan ficheros y depuran entornos.
- Asistente de programación en IDE o CLI: con HumanEval en 94,1 % y MBPP en 84,2 %, puede integrarse como backend de autocompletado y generación de parches en flujos de desarrollo.
- Agentes con tool calling: BFCL alcanza 97,5 % con thinking en `xhigh`, lo que lo hace apto para orquestar APIs y funciones externas en agentes multi-paso.
- Razonamiento matemático y resolución de problemas: GSM8K en 96,2 % con thinking en `xhigh`, útil en asistentes educativos o validación de cálculos.
- Atención al cliente con contexto largo: la ventana de 131.072 tokens permite mantener historiales extensos y documentación de referencia en la misma sesión.
- Evaluación de código en producción: LiveCodeBench v6 en 83,3 % con thinking en `xhigh` lo hace adecuado para generar y revisar código en pipelines de CI/CD.
- Despliegue en infraestructura AMD: el contenedor `.rad` está pensado para radiance 2.2.0 sobre RDNA4 con ROCm, lo que permite servir el modelo en GPUs Radeon AI PRO R9700 sin conversiones adicionales.

## Benchmarks y rendimiento

### Terminal-Bench 2.1 (agéntico, OpenCode)

| Configuración | Resueltas (de 89) | Easy (4) | Medium (55) | Hard (30) | Tokens de salida | Tokens procesados |
|---|---|---|---|---|---|---|
| Stock Qwen3.8-27B, thinking off | 44 (49 %) | 3 | 33 | 8 | 2,98M | 413M |
| OpenCode adapter, thinking off | 53 (60 %) | 3 | 43 | 7 | 1,78M | 182M |
| ThinkingCap + OpenCode adapter, thinking off | 48 (54 %) | 3 | 35 | 10 | 1,94M | 220M |
| Stock Qwen3.8-27B, xhigh | 57 (64 %) | 2 | 41 | 14 | 4,80M | 183M |
| ThinkingCap, xhigh | 58 (65 %) | 2 | 42 | 14 | 4,39M | 175M |
| OpenCode adapter, xhigh | 60 (67 %) | 3 | 41 | 16 | 4,02M | 182M |
| ThinkingCap + OpenCode adapter, xhigh | 60 (67 %) | 4 | 43 | 13 | 3,56M | 152M |

Pruebas ejecutadas con el harness Harbor, agente OpenCode 2.2.7, búsqueda web desactivada, presupuesto de una hora por tarea, dos AMD Radeon AI PRO R9700 en paralelo de tensores 2, 8 tareas simultáneas, contexto de 131.072 tokens, temperatura 0,8 y top-p 1,0. Una ejecución por configuración (24–26 de noviembre de 2026), salvo stock y adaptador con thinking off, que se ejecutaron dos veces.

### QualityBench quick

| Tarea | Stock (GPTQ), off | ThinkingCap + adapter, off | Stock (GPTQ), xhigh | ThinkingCap + adapter, xhigh |
|---|---|---|---|---|
| GSM8K (132) | 97,7 | 97,7 | 96,2 | 96,2 |
| IFEval (55) | 87,3 | 83,6 | 90,9 | 94,5 |
| MMLU-Pro (100) | 82,0 | 78,0 | 82,0 | 79,0 |
| HumanEval (17) | 94,1 | 94,1 | 100,0 | 94,1 |
| MBPP (38) | 81,6 | 81,6 | 81,6 | 84,2 |
| BFCL (40) | 90,0 | 92,5 | 95,0 | 97,5 |
| LiveCodeBench v6 (18) | 50,0 | 61,1 | 83,3 | 83,3 |

Ejecución rápida sobre una décima fija de los ítems de cada tarea, con intervalos de confianza aproximadamente tres veces más anchos que en una ejecución completa. Límites de 32.768 tokens de salida con thinking off y 98.304 con thinking on. La columna stock corresponde al contenedor base ajustado con GPTQ (`qwen3.8-27b-iq8r-dflash.rad`).

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 28,76 GiB en disco; con activaciones int8 y contexto de 131.072 tokens se requiere al menos el tamaño del contenedor más la caché KV, por lo que no cabe en GPUs de consumo de 24 GB.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 en paralelo de tensores 2, configuración usada en las evaluaciones. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no con la configuración evaluada; no hay datos para otras cuantizaciones.
- Opciones de despliegue: motor radiance 2.2.0 sobre ROCm y RDNA4, formato `.rad`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor reporta menor número de tokens de salida por tarea resuelta (mediana de 2,5K tokens por tarea resuelta con thinking off) y menor número de timeouts, pero no cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 (xhigh) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap + OpenCode adapter (este) | 27B | 131.072 | 60/89 | Polyform Small Business 1.0.0 | Contenedor `.rad` en HF |
| Qwen3.8-27B stock | 27B | 131.072 | 57/89 | No disponible | Contenedor `.rad` en HF |
| ThinkingCap-Qwen3.8-27B | 27B | 131.072 | 58/89 | No disponible | Modelo base en HF |
| Qwen3.8-27B + OpenCode adapter | 27B | 131.072 | 60/89 | No disponible | Adaptador en HF |

Las cuatro configuraciones están estadísticamente empatadas con thinking en `xhigh` (todos los pares con p ≥ 0,55). La diferencia de este contenedor es el menor volumen de salida: un 46 % menos que stock y un 17 % menos que el adaptador solo en tareas resueltas por ambos.

## Limitaciones y advertencias

- La combinación del adaptador OpenCode con ThinkingCap es experimental: el adaptador se entrenó sobre el modelo base, no sobre ThinkingCap.
- Con thinking desactivado, este contenedor obtiene 48 tareas frente a 53 del adaptador solo (p = 0,38), por lo que no hay ventaja clara en ese modo.
- Las ejecuciones son únicas por configuración en la mayoría de los casos; diferencias de pocas tareas pueden deberse al azar. Las repeticiones con thinking off discreparon en 31 y 22 tareas.
- La cuantización IQ8R se hizo por redondeo al más cercano sin datos de calibración, lo que puede degradar la precisión frente a métodos calibrados (GPTQ), como se observa en MMLU-Pro (79,0 frente a 82,0) y HumanEval (94,1 frente a 100,0).
- Licencia Polyform Small Business 1.0.0: restringe el uso comercial a pequeñas empresas; es necesario revisar el texto de la licencia antes de un despliegue en producción.
- Solo se ha validado en radiance 2.2.0 con ROCm y RDNA4; no hay datos de compatibilidad con otros motores ni con GPUs NVIDIA.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/ThinkingCap-Qwen3.8-27B-opencode-IQ8R-DFlash2-rad
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
