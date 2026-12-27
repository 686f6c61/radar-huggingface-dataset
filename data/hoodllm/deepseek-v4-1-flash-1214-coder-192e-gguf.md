# hoodllm/DeepSeek-V4.1-Flash-1214-Coder-192E-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Coder-192E-GGUF es una build podada de forma estática por expertos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (licencia MIT), publicada por el usuario `hoodllm`. Reduce la capa MoE de 384 a 192 expertos enrutados por capa manteniendo el resto de la arquitectura intacta, y se distribuye como una escalera completa de cuantizaciones GGUF pensada para máquinas con memoria unificada grande (Strix Halo de 128/192 GB, Mac Studio, estaciones de trabajo).

El problema que resuelve es de huella de memoria: en un equipo de 128-192 GB, el modelo sin podar solo cabe en cuantizaciones de 1-2 bits muy agresivas. En lugar de cuantizar todos los expertos hasta casi anularlos, esta build elimina la mitad de los expertos enrutados y conserva el resto con la mayor fidelidad posible; el tier BF16 mantiene los expertos enrutados en su formato nativo MXFP4 bit-exacto de DeepSeek. El modelo es text-only (variante Coder), no incluye la torre de visión.

Incluye la plantilla de chat original de DeepSeek con modos de razonamiento y `reasoning_effort`, tool calling DSML y una ventana de contexto de 1.048.576 tokens (YaRN x16 desde 65.536). Es una versión de acceso temprano: no hay benchmarks de calidad publicados todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`deepseek41`), 40 capas, atención MLA con 1 KV head y 32-head sparse-attention indexer, Engram/PLE en capas 1 y 14 (n-gram size 4) |
| Parametros totales | ~280,05 B retenidos de 552 B (metadatos Hub: 280.050.558.064) |
| Parametros activos | 6 expertos enrutados + 1 compartido por token (sobre 192 enrutados) |
| Longitud de contexto | 1.048.576 tokens (YaRN x16 desde 65.536) |
| Tipos de cuantizacion | BF16 (expertos MXFP4), Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XS, IQ3_XXS, PLE-BAKED Q4_K_M, imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (requiere llama.cpp >= b11870) |

## Arquitectura y entrenamiento

El modelo es una poda estática y offline de un modelo base MoE ya entrenado por DeepSeek. De las 384 rutas de expertos enrutados por capa se selecciona un subconjunto único de 192 expertos por capa mediante scoring de importancia de pesos sobre los tensores originales. No hay enrutamiento por token ni reentrenamiento del router: las filas de pesos del router correspondientes a expertos descartados se eliminan por slicing sin renormalizar los pesos supervivientes, replicando la forma en que el router fue entrenado. El gating es sigmoide (escala 1,5, normalizado).

La conversión se realizó con el convertidor oficial `convert_hf_to_gguf.py` (`--outtype bf16 --no-ple`) y la recuantización con `llama-quantize --allow-requantize --leave-output-tensor`. Se descartaron la torre de visión y todos los shards Engram originales; la tabla PLE se redistribuye aparte (`engram/…-Engram-IQ4_NL.gguf` de 161,3 GB y `engram/…-Engram-BF16.gguf` de 393,2 GB) o cocida dentro del tier `PLE-BAKED`. En el tier BF16 los 120 bundles de expertos se mantienen en MXFP4 nativo bit-exacto y los pesos densos en BF16. No se dispone de datos sobre composición del dataset de entrenamiento original ni sobre fases de RLHF/DPO; no disponibles en esta ficha.

## Capacidades

- Generación de texto y código, con foco en tareas de programación (variante Coder).
- Modo de razonamiento con `reasoning_effort` y cambio entre modos thinking y chat conservando etiquetas think en la plantilla del upstream.
- Tool calling mediante el formato DSML de DeepSeek y plantilla de chat modalidad conversacional.
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base, aunque no validadas específicamente en esta build podada.
- Contexto largo de 1.048.576 tokens con RoPE escalado por YaRN x16.
- Capacidad multilingüe: no disponible.
- Sin capacidad de visión (torre descartada, build text-only).
- Soporte nativo en llama.cpp desde b11870, con metadato `deepseek41.expert_count = 192`.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Ejecución local en Strix Halo de 128 GB: cargar el tier IQ3_XXS (107,6 GB) permite inferir un modelo de ~280 B sin salir de memoria unificada, el escenario para el que se diseñó esta build.
- Generación de código en IDE con contexto largo: la ventana de 1M tokens permite incluir repositorios completos o ficheros de gran tamaño en el prompt para refactorización y explicación de código.
- Asistente de programación con tool calling: usar DSML tool calling desde `llama-server` para ejecutar funciones locales (búsqueda, ejecución de tests, gestión de ficheros) en un flujo agente.
- Evaluación comparativa de cuantizaciones: el repo incluye ladder completa (BF16, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XS, IQ3_XXS) más imatrix, útil para medir el impacto de la cuantización en una misma máquina.
- Servidor de inferencia self-hosted en Mac Studio: desplegar con `llama-server -hf … -c 65536` para un endpoint interno de generación de texto sobre hardware Apple Silicon con memoria unificada.
- Pruebas de ingeniería con memoria mmap: experimentar con streaming de la tabla Engram desde NVMe para reducir la huella residente en RAM.
- Experimentación en investigación sobre esparsidad MoE: analizar cómo la poda estática 384→192 afecta al enrutamiento y al rendimiento de tareas, comparando con los esfuerzos de ISTA-DASLab, Blaze-Workshop y patrickbdevaney citados en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las evaluaciones están en curso y que no se han completado números de calidad (suites de codegen, perplejidad, t/s). Los únicos datos verificados en la card son de tipo estructural (inspección de tensores y metadatos GGUF).

## Requisitos de hardware

- VRAM o memoria unificada estimada por tier (solo pesos, la KV cache va aparte): IQ3_XXS 107,6 GB; IQ3_XS 114,4 GB; Q3_K_M 133,4 GB; IQ4_XS 149,1 GB; BF16 161,1 GB; Q4_K_M 169,6 GB; PLE-BAKED Q4_K_M 280,2 GB; tabla Engram IQ4_NL 161,3 GB y BF16 393,2 GB.
- Máquina objetivo: 128 GB unified (tiers IQ3_XXS e IQ3_XS, con Q3_K_M muy ajustado) o 192 GB+ unified (Q3_K_M, IQ4_XS, Q4_K_M, BF16, PLE-BAKED).
- La tabla Engram puede hacer mmap desde NVMe; no necesita estar completamente residente en RAM.
- Hardware de referencia citado: AMD Ryzen AI Max+ 395 (128 GB unified) usado por el autor para la poda y cuantización; Strix Halo, Mac Studio y estaciones de trabajo.
- GPU discretas tipo A100/H100/RTX 4090: no disponible; el modelo no está pensado para GPUs consumer por tamaño.
- Opciones de despliegue: `llama-server` / llama.cpp >= b11870 (única opción documentada); no se indican vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles (la card solicita a usuarios t/s para añadirlos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rutas por capa | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Coder-192E (esta build) | ~280 B retenidos de 552 B | 1.048.576 tokens | MIT | 192 enrutados | Poda estática, GGUF ladder, text-only |
| DeepSeek-V4.1-Flash-1214 (base, sin podar) | 552 B | 1.048.576 tokens | MIT | 384 enrutados | Solo cabe en 128-192 GB con cuantizaciones 1-2 bits muy agresivas |
| Builds podadas de ISTA-DASLab (mencionadas) | no disponible | no disponible | no disponible | no disponible | Repositorio citado por el autor; receta distinta |
| Builds Blaze-Workshop (mencionadas) | no disponible | no disponible | no disponible | no disponible | Citado por el autor; receta distinta |
| Builds de patrickbdevaney para Thor (mencionadas) | no disponible | no disponible | no disponible | no disponible | Citado por el autor; otra receta |

No se dispone de datos de rendimiento para ubicar esta build frente a sus alternativas, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- Sin evaluación de calidad publicada: la model card advierte que las evals están en curso y que cualquier número aún no existe. Usar en producción sin validación propia es arriesgado.
- La poda estática de expertos reduce la capacidad efectiva del modelo respecto al base y puede degradar tareas específicas; no hay medición del impacto disponible.
- El modelo es text-only (sin visión) y se han descartado los shards Engram originales, por lo que el manejo de la tabla PLE exige ficheros adicionales o el tier PLE-BAKED.
- Ficheros muy grandes (107,6 GB a 393,2 GB): la descarga y la verificación son costosas y requieren almacenamiento de más de 1,6 TB para el ladder completo.
- Requiere llama.cpp >= b11870; versiones anteriores pueden no reconocer `deepseek41.expert_count = 192`.
- Sesgos conocidos: no disponibles (no hay documentación específica de esta build podada ni del modelo base).
- Riesgo de alucinación: no cuantificado; como cualquier LLM de código, puede generar APIs inexistentes.
- Idiomas soportados: no disponibles.
- Licencia MIT (igual que el upstream), permite uso comercial, pero el autor la presenta como versión de acceso temprano.
- La KV cache no está incluida en los tamaños listados y debe presupuestarse aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoodllm/DeepSeek-V4.1-Flash-1214-Coder-192E-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio llama.cpp (referenciado): no disponible más allá de la mención en la card; no se incluye URL en la información proporcionada.
