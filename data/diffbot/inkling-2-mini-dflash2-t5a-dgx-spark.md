# diffbot/Inkling-2-Mini-DFlash2-t5a-DGX-Spark

## Resumen

Inkling-2-Mini-DFlash2-t5a-DGX-Spark es una receta de despliegue y un modelo borrador (draft model) para decodificación especulativa publicado por diffbot sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo entrenado desde cero: es un ajuste fino de un drafter DFlash2 (denominado t5a) especializado en código agéntico y prompts largos de código, empaquetado junto con una configuración de SGLang optimizada para una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada).

El paquete resuelve un problema concreto de ingeniería: acelerar la inferencia de un modelo de razonamiento y código de gran contexto en hardware de escritorio de gama alta, sin modificar los pesos del modelo base. La receta incluye parches de kernel montados en el lanzamiento, la imagen estándar de SGLang fijada por digest y el drafter t5a, que verifica cada token generado contra el modelo objetivo.

Su relevancia actual radica en que demuestra ganancias medibles de rendimiento en cargas reales de agentes de código: 1,83x más rápido que SGLang estándar y 2,23x más rápido que vLLM estándar en una reproducción de 96 peticiones multi-turno, con una divergencia KL de 0,00639 nats respecto a la implementación de referencia. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) DFlash2 para decodificación especulativa sobre thinkingmachines/Inkling-2-Mini; arquitectura interna del drafter no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; la receta se evalúa con prompts de hasta 35K tokens y decodificación a 32K de contexto |
| Tipos de cuantizacion | El modelo base se sirve con expertos en NVFP4 / MXFP8 y activaciones cuantizadas; no existe release en BF16 del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | text-generation |
| Hardware objetivo | NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) |
| Motor de inferencia | SGLang (imagen fijada por digest) con parches de kernel |

## Arquitectura y entrenamiento

El artefacto combina dos componentes. Por un lado, el modelo objetivo thinkingmachines/Inkling-2-Mini, cuyos pesos se sirven sin modificar y cuyos expertos están cuantizados en NVFP4 / MXFP8, tal como está pensado el checkpoint. Por otro, t5a, un modelo borrador DFlash2 ajustado específicamente para código agéntico y código de contexto largo, que propone tokens candidatos y cuya salida es verificada por el modelo objetivo en cada paso.

La innovación técnica principal es la decodificación especulativa integrada en SGLang con parches de kernel propios, lo que permite reducir el tiempo de pared en cargas multi-turno donde las sesiones reutilizan la caché de prefijo, como ocurre en un bucle de agente. El ajuste del drafter se realizó sobre el modelo base thinkingmachines/Inkling-2-Mini; no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La receta fija la imagen de SGLang por digest y monta los parches de kernel en el lanzamiento, de modo que la reproducibilidad depende de esa combinación exacta.

## Capacidades

- Generación de texto y código con el modelo objetivo Inkling-2-Mini, orientada a tareas de código agéntico y prompts largos de código.
- Decodificación especulativa mediante el drafter t5a, con verificación de cada token propuesto por el modelo objetivo.
- Soporte de contexto largo: la receta se evalúa con prompts de hasta 35K tokens y decodificación con 32K de contexto.
- Compatibilidad con SGLang como motor de servicio, con caché de prefijo reutilizada entre turnos de una misma sesión.
- Capacidad de ejecutar sesiones multi-turno con definiciones de herramientas (tool definitions) en el bucle del agente, según la carga de evaluación eval1.
- Soporte de tool calling y razonamiento en modo greedy (temperatura 0) en las evaluaciones publicadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de agentes de código en un único DGX Spark: la receta está optimizada para ejecutar sesiones de agente con definiciones de herramientas y reutilización de caché de prefijo entre turnos, lo que reduce el tiempo de pared de 952,5 s a 521,5 s en la reproducción eval1 frente a SGLang estándar.
- Aceleración de inferencia en producción sin cambiar el modelo: al ser un drafter que verifica el modelo objetivo, se puede desplegar sobre el checkpoint Inkling-2-Mini existente sin reentrenar ni modificar pesos, manteniendo una divergencia KL de 0,00639 nats respecto a la referencia.
- Análisis de repositorios grandes: con prefill de 5.827 tokens/s a 35K tokens y decodificación de 70,9 tokens/s a 32K de contexto, es adecuado para explicar código de ficheros extensos paso a paso.
- Evaluación comparativa de motores de inferencia: la receta incluye metodología reproducible (18 arranques de servidor, tres cargas, teacher forcing sobre tres corpus públicos) útil para validar SGLang frente a vLLM en el mismo hardware.
- Prototipado de asistentes de programación multi-usuario: con 4 usuarios concurrentes la receta mantiene 31,1 tokens/s por flujo y 2,15x de mejora frente a vLLM estándar, lo que permite servir a un equipo pequeño desde una sola máquina.
- Investigación en decodificación especulativa: el drafter t5a y los parches de kernel sirven como base para experimentar con nuevos borradores DFlash2 o con ajustes de verificación en SGLang.
- Despliegue en entornos con memoria unificada: al ejecutarse en GB10 con 128 GB de memoria unificada, encaja en escenarios de laboratorio o desarrollo donde no hay clúster de GPU dedicado.

## Benchmarks y rendimiento

Calidad frente a la implementación de referencia (checkpoint thinkingmachines/Inkling-2-Mini @1fb4134b en transformers, con expertos desquantizados y activaciones BF16):

| Metrica | vLLM estandar | SGLang estandar | Esta receta |
|---|---:|---:|---:|
| Divergencia KL a la referencia, nats (menor es mejor) | 0,00600 | 0,00626 | 0,00639 |
| Coincidencia top-1 con la referencia | 97,37% | 97,54% | 97,43% |

Velocidad en código agéntico (eval1, 96 peticiones multi-turno):

| Metrica | vLLM estandar | SGLang estandar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Tiempo de pared, 1 usuario (s) | 1161,8 | 952,5 | 521,5 | 2,23x | 1,83x |
| Tiempo de pared, 4 usuarios (s) | 963,3 | 804,7 | 449,0 | 2,15x | 1,79x |
| Decodificacion por flujo, mediana, 1 usuario (tokens/s) | 54,7 | 59,1 | 82,3 | 1,50x | 1,39x |
| Decodificacion por flujo, mediana, 4 usuarios (tokens/s) | 14,3 | 21,3 | 31,1 | 2,17x | 1,46x |
| Tiempo hasta el primer token, mediana, 1 usuario (s) | 2,36 | 1,95 | 1,31 | 1,80x | 1,49x |
| Tiempo hasta el primer token, mediana, 4 usuarios (s) | 4,13 | 2,91 | 2,55 | 1,62x | 1,14x |
| Tokens de salida de la reproduccion, 1 usuario / 4 usuarios | 17.536 / 17.144 | 16.537 / 16.656 | 16.873 / 18.125 | | |

Contexto largo (medido en la versión 1.0, no repetido para 1.1):

| Prefill y decodificacion (tokens/s) | vLLM estandar | SGLang estandar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Prefill fresco, prompt de 2K tokens | 862 | 2128 | 3391 | 3,93x | 1,59x |
| Prefill fresco, prompt de 35K tokens | 2381 | 3205 | 5827 | 2,45x | 1,82x |
| Decodificacion, 1 flujo, contexto 2K | 57,3 | 54,4 | 101,0 | 1,76x | 1,86x |
| Decodificacion, 1 flujo, contexto 32K (mediana) | 53,8 | 53,4 | 70,9 | 1,32x | 1,33x |
| Decodificacion, 4 flujos a 16K cada uno, agregado | 113,7 | 109,4 | 164,3 | 1,45x | 1,50x |

Notas de medición: las ratios de tiempo de pared no están normalizadas por longitud de salida, ya que los motores no emiten el mismo número de tokens. En la comparación de la versión 1.1 frente a 1.0, la 1.1 fue un 1,5% más rápida con 1 usuario y un 0,5% más rápida con 4 usuarios, diferencias no resueltas con errores estándar de aproximadamente 2% y 1%. Uno de los cuatro arranques con 4 usuarios de la versión 1.1 (543,6 s frente a 453,0-460,2 s de los otros tres) quedó excluido de las filas de 4 usuarios.

## Requisitos de hardware

- Hardware de referencia: una única NVIDIA DGX Spark con GB10 y 128 GB de memoria unificada.
- VRAM estimada: no disponible de forma explícita; el modelo base se sirve con expertos en NVFP4 / MXFP8, y el repositorio del drafter ocupa 1,5 GB.
- GPU recomendadas: DGX Spark (GB10) es el único hardware validado en la información proporcionada. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no hay datos de ejecución en GPUs consumer.
- Opciones de despliegue: SGLang con la imagen fijada por digest y los parches de kernel montados en el lanzamiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta receta.
- Latencia y throughput: 82,3 tokens/s por flujo con 1 usuario y 31,1 tokens/s con 4 usuarios en eval1; 101,0 tokens/s de decodificación a 2K de contexto y 70,9 tokens/s a 32K; prefill de 3.391 tokens/s a 2K y 5.827 tokens/s a 35K.

## Comparativa con modelos similares

No se dispone de información sobre otros drafters DFlash2 ni sobre recetas de decodificación especulativa comparables en la información proporcionada. La comparación disponible es frente a los motores de inferencia estándar sobre el mismo modelo base y el mismo hardware:

| Criterio | vLLM estandar | SGLang estandar | Esta receta |
|---|---|---|---|
| Modelo servido | Inkling-2-Mini | Inkling-2-Mini | Inkling-2-Mini + drafter t5a |
| Hardware | DGX Spark (GB10) | DGX Spark (GB10) | DGX Spark (GB10) |
| Tiempo de pared eval1, 1 usuario (s) | 1161,8 | 952,5 | 521,5 |
| Tiempo de pared eval1, 4 usuarios (s) | 963,3 | 804,7 | 449,0 |
| Divergencia KL a la referencia (nats) | 0,00600 | 0,00626 | 0,00639 |
| Coincidencia top-1 | 97,37% | 97,54% | 97,43% |
| Licencia | No disponible | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- El artefacto es una receta de servicio y un drafter, no un modelo completo: requiere descargar y servir thinkingmachines/Inkling-2-Mini como modelo objetivo.
- No existe release en BF16 del modelo base; los expertos se sirven cuantizados en NVFP4 / MXFP8 y las activaciones también están cuantizadas, lo que fija el régimen numérico de la inferencia.
- Las salidas no son idénticas bit a bit a las de SGLang estándar: los kernels y los lotes de verificación difieren en detalle de coma flotante, por lo que el texto greedy puede divergir entre motores, igual que diverge entre SGLang y vLLM estándar.
- La divergencia KL de esta receta (0,00639 nats) es ligeramente superior a la de SGLang estándar (0,00626) y vLLM estándar (0,00600), aunque las tres se sitúan cerca de 0,006 nats.
- Las ratios de velocidad no están normalizadas por longitud de salida; los motores emiten distinto número de tokens en la reproducción eval1.
- Las filas de tiempo hasta el primer token mezclan generación y primer token cuando una llamada a herramienta llega en un solo bloque; deben leerse como indicativas.
- La tabla de contexto largo se midió en la versión 1.0 y no se repitió para la 1.1.
- El resultado de 4 usuarios de la versión 1.1 excluye un arranque anómalo (543,6 s), lo que reduce la muestra a tres arranques.
- La receta está validada únicamente en DGX Spark (GB10); no hay datos de funcionamiento en otras GPUs.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del drafter o del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al artefacto publicado; las condiciones del modelo base deben verificarse en su propio repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diffbot/Inkling-2-Mini-DFlash2-t5a-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia del checkpoint base citada en la model card: thinkingmachines/Inkling-2-Mini @1fb4134b (sin URL directa en la información proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
