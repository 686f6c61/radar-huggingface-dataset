# L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt

## Resumen
Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt es un empaquetado en formato Basalt de un modelo de mezcla de expertos (MoE) de 220.000 millones de parametros que procesa texto e imagenes. El modelo subyacente es Hy4.1-flash, desarrollado por Tencent, en una edicion sin censura ("abliterated") realizada por el usuario orcarouter, que elimina las capacidades de rechazo mediante una edicion de bajo rango en los escritores del flujo residual. L3Digital se encarga de convertir ese checkpoint cuantizado en un unico archivo `.basalt` de 157.053.758.461 bytes para el motor de inferencia Basalt.

La relevancia de este paquete radica en que combina un modelo de escala de servidor con cuantizacion NVFP4 de 4 bits (GPTQ en los expertos enrutados) y lo adapta a hardware Blackwell, logrando una carga en 86,1 GiB de VRAM en una RTX PRO 6000 Blackwell de 96 GB. El modelo combina razonamiento en modo detallado ("thinking"), llamadas a herramientas y vision, con una ventana de contexto nativa de 1.048.576 tokens, aunque servida por defecto a 262.144 tokens.

El paquete es un trabajo de conversion independiente, no respaldado por Tencent, orcarouter ni el autor de Basalt, y no incluye drafters de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 42 capas; incluye atencion indexada (indexed_attention / deepseek_sparse_attention) y proyecciones Engram |
| Parametros totales | 220B (64B en tabla de lookup) |
| Parametros activos | 12B (segun la model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativa; servida en 262.144 tokens en esta conversion |
| Tipos de cuantizacion | NVFP4 (GPTQ) en expertos enrutados; Q8_0 en atencion, latentes, expertos compartidos, capas densas, Engram e indexer; BF16 en la cabeza de salida y en el encoder de vision |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Basalt pack (`.basalt`), un unico archivo de 157.053.758.461 bytes |

## Arquitectura y entrenamiento
Arquitectura de mezcla de expertos con 220B parametros totales, de los cuales 64B residen en una tabla de lookup y 12B estan activos por token. Consta de 42 capas, con proyecciones de atencion indexada (`indexed_attention`, equivalente a `deepseek_sparse_attention`), proyecciones Engram y expertos compartidos. La edicion abliterated de orcarouter elimina 39 de las 3.072 direcciones de salida en el embedding de tokens y en la salida de atencion de las 42 capas, 195 direcciones en cada una de las cuatro proyecciones de valor Engram, y modifica las down-projections de los expertos compartidos, la matriz de salida de los expertos enrutados en 41 capas y la salida MLP de la primera capa.

El proceso de conversion de L3Digital no aplico calibracion propia: 1) `convert_hf_to_gguf.py` de llama.cpp genero un GGUF BF16 para todo excepto los expertos enrutados (y otro para el encoder de vision), renombrando `indexed_attention` a `deepseek_sparse_attention`; 2) un script propio traslado los codigos y escalas NVFP4 de los expertos al orden de bloques de Basalt sin re-cuantizar; 3) el conversor de Basalt redondeo las demas partes segun la tabla de secciones. No se conoce el numero de tokens de entrenamiento ni si huvo RLHF/DPO; la model card de Tencent no se proporciona en la informacion disponible.

## Capacidades
- Generacion de texto con modo thinking activado por defecto.
- Razonamiento complejo y llamadas a herramientas (tool calling) verificadas.
- Vision: comprobaciones simples de comprension imagen-texto superadas (encoder de vision incluido en el paquete).
- Procesamiento de contexto extenso: prompt mas largo probado de 130.982 tokens dentro de la ventana servida de 262.144 tokens.
- Edicion abliterated: rechazos muy reducidos, aunque no eliminados por completo.
- Multilingue: no disponible en la informacion de la ficha.
- Decodificacion especulativa: no incluye drafter (DFly2.1 no es compatible con el conversor de Basalt 0.11.0); solo prompt lookup para repeticiones, activado por defecto.

## Casos de uso
- Razonamiento con contexto largo: con 262.144 tokens servidos y prompts probados hasta 130.982 tokens, es adecuado para analizar documentacion extensa, bases de codigo o informes completos en una sola pasada.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historial extenso y tool calling para consultas a sistemas internos.
- Analisis de imagen-texto: el encoder de vision permite clasificar, describir o extraer informacion de imagenes en flujos moderados (las pruebas de vision son simples).
- Generacion de codigo con agentes: 93,3% en HumanEval con tool calling y modo thinking admite pipelines multi-paso y CI/CD.
- Resolucion de problemas matematicos: 95,5% en los primeros 200 problemas de GSM8K; util para tutoria automatizada y validacion de calculos.
- Aplicaciones sin filtros de contenido: la edicion abliterated reduce rechazos a 7/100 en prompts daninos segun un modelo juez, orientada a investigacion de seguridad o escritura sin restricciones.
- Despliegue interno de alta capacidad en GPU Blackwell: 101,7-128,5 tokens/s medidos, apto para entornos de servidor con RTX PRO 6000 Blackwell de 96 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 95,5% | Medido por L3Digital sobre este paquete |
| HumanEval | 93,3% | Medido por L3Digital sobre este paquete |
| Rechazos (prompts daninos, thinking off) | 7/100 (modelo juez); 26/100 (conteo por keywords de Heretic) | Thinking activado por defecto; prueba con thinking on incompleta |
| Velocidad de escritura | 101,7 a 128,5 tokens/s segun profundidad de contexto | RTX PRO 6000 Blackwell (96 GB) |
| KLD frente a BF16 | 0,303 segun orcarouter (degradacion clara) | No medido por L3Digital en este paquete |
| Comprobaciones de instalacion | 13 superadas, 2 no coinciden con el script | Discrepancias sobre drafting |

No se han publicado resultados de benchmarks completos (MMLU, etc.) en la informacion disponible.

## Requisitos de hardware
- GPU NVIDIA Blackwell obligatoria (requisito del motor Basalt con NVFP4).
- Memoria medida: 86,1 GiB de VRAM y 2,9 GiB de RAM host tras la carga en RTX PRO 6000 Blackwell (96 GB), con limite de contexto de 262.144 tokens.
- No cabe en GPU de consumo (las RTX 4090 con 24 GB o similares no pueden alojar el paquete de 157 GB en NVFP4).
- Motor: Basalt 0.11.0 compilado con la familia `hy4flash` (o `BASALT_MODELS=all`, por defecto en el Dockerfile de Basalt).
- Varianus de despliegue: solo Basalt; no hay GGUF listo ni compatibilidad documentada con vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput: 101,7-128,5 tokens/s medidos en RTX PRO 6000 Blackwell.
- No incluye drafter DFly2.1; solo prompt lookup para acelerar repeticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt | 220B (12B activos) | 1.048.576 nativa; 262.144 servida | tencent-hy-license | Basalt pack NVFP4 | Paquete de L3Digital sobre checkpoint de orcarouter |
| orcarouter/Hy4.1-flash-abliterated-NVFP4 | 220B (12B activos) | No disponible en la informacion | tencent-hy-license | NVFP4 (checkpoint original) | Fuente de la conversion; KLD 0,303 frente a BF16 |
| jesdga/Hy4-flash-Basalt | No disponible en la informacion | No disponible | No disponible | Basalt | Empaquetado por el autor de Basalt para la generacion anterior Hy4-flash |
| Hy4.1-flash (Tencent, original) | 220B (12B activos) | 1.048.576 | tencent-hy-license | BF16 | Modelo base sin edicion abliterated |

## Limitaciones y advertencias
- Fidelidad no verificada: L3Digital no ha medido este paquete frente a los pesos BF16; orcarouter indica KLD 0,303 y que "el razonamiento largo y las matematicas se rompen primero".
- Rechazos residuales: con thinking off se detectaron 7 rechazos de 100 por un modelo juez; la prueba con thinking on esta incompleta.
- La edicion abliterated puede degradar calidad y seguridad; el uso en produccion requiere evaluacion propia.
- Sesgos: no hay informacion disponible sobre sesgos conocidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados no declarados para este paquete.
- Licencia tencent-hy-license: revisar restricciones comerciales antes de desplegar; es una licencia "other" con terminos especificos de Tencent.
- Requiere GPU Blackwell y Basalt 0.11.0 con familia `hy4flash`; no hay soporte documentado en otros motores.
- Sin drafter DFly2.1, solo prompt lookup; drafting no altera la salida segun Basalt, solo la velocidad.
- Conversion independiente no respaldada por Tencent, orcarouter ni el autor de Basalt.
- Dos comprobaciones de instalacion discreparon del script (relacionadas con drafting).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Modelo base de la conversion: https://huggingface.co/orcarouter/Hy4.1-flash-abliterated-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion Basalt Model Packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil de L3Digital: https://huggingface.co/L3Digital
- Perfil de orcarouter: https://huggingface.co/orcarouter
- Paquete anterior del autor de Basalt: https://huggingface.co/jesdga/Hy4-flash-Basalt
