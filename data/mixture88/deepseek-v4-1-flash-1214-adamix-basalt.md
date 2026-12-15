# mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-AdaMix-Basalt es un empaquetado cuantizado nativo para el runtime Basalt del modelo base DeepSeek-V4.1-Flash-1214, desarrollado por el usuario mixture88. Se trata de una cuantizacion selectiva por capas y por experto de los 40 bancos de expertos enrutados del modelo original (384 expertos por capa), aplicando un esquema bautizado como AdaMix que combina formatos GGML IQ2_XXS, IQ2_XS, IQ2_S e IQ3_XXS segun la importancia medida de cada proyeccion.

El resultado comprime 543.581.798.400 pesos enrutados a 169.869.312.000 bytes, lo que equivale a 2,500 bits por peso enrutado incluyendo metadatos de bloque IQ. El archivo ensamblado completo ocupa 391,11 GB (364,25 GiB) y mantiene intactos, bit a bit, el tokenizador, los pesos densos, el tronco GGUF, el proyector de vision, DSpark y MXFP8 Engram respecto a la base STQ 2.5 del mismo autor.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala con requisitos de almacenamiento reducidos frente al checkpoint original, manteniendo una fidelidad verificada numericamente mediante NMSE y coseno en reconstruccion held-out y en probabilidad teacher-forced.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 40 capas de expertos enrutados, 384 expertos por capa |
| Parametros totales | no disponible (el checkpoint original no detalla el total en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (GGML 16), IQ2_XS (GGML 17), IQ2_S (GGML 22), IQ3_XXS (GGML 18); tasa media de 2,500 bits por peso enrutado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (contenedor version 2, layout de expertos version 5); archivo `.basalt` de 391.113.739.280 bytes |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repositorio | 391,1 GB |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214 original, un transformer MoE con 40 capas de expertos enrutados y 384 expertos por capa, almacenados en el orden original. La cuantizacion AdaMix se aplica exclusivamente a los bancos de expertos: los pesos densos, el tronco GGUF, el proyector de vision, DSpark y MXFP8 Engram son identicos byte a byte a la base STQ 2.5. Cada par gate/up comparte formato de cuantizacion, mientras que la proyeccion down puede usar un formato distinto. La distribucion por capas es: 7 capas con gate/up IQ2_XXS y down IQ2_XXS; 4 con IQ2_XXS/IQ2_XS; 2 con IQ2_XXS/IQ3_XXS; 1 con IQ2_XXS/IQ2_S; 3 con IQ2_XS/IQ3_XXS; 1 con IQ2_XS/IQ2_S; 21 con IQ2_S/IQ3_XXS; y 1 con IQ2_S/IQ2_S.

El proceso de cuantizacion convirtio directamente los expertos MXFP4 originales. El codificador pondera cada canal individual usando la energia de activacion y ajusta las escalas de bloque existentes frente a las salidas de proyeccion. Para la seleccion de formatos se registraron 16.384 posiciones de 27 secuencias en cada capa; las seis rutas por posicion cubrieron 14.831 de los 15.360 pares experto-capa. Los expertos sin rutas de calibracion usan el prior de capa para la importancia y no reciben actualizacion de escala basada en respuesta. La encuesta de formatos reservo las ultimas 4 secuencias de calibracion como sondas, muestreo 12 expertos por capa y puntuo 16 pares de formatos por capa, con un NMSE medio de sonda por capa de 0,079741. El ajuste final reutilizo las sondas de calibracion; las comprobaciones de reconstruccion y verosimilitud usan secuencias separadas.

## Capacidades

- Generacion de texto y razonamiento en el marco del modelo base DeepSeek-V4.1-Flash-1214, cuyas capacidades concretas no se detallan en la informacion proporcionada.
- Soporte multimodal a traves del proyector de vision heredado del checkpoint original (identico byte a byte a la base STQ 2.5).
- Componentes DSpark y MXFP8 Engram heredados sin modificaciones del modelo base.
- Capacidades de tool calling, agentes, codigo, matematicas o thinking mode: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de gran escala en infraestructura con almacenamiento limitado: la cuantizacion AdaMix reduce el archivo ensamblado a 391,11 GB, lo que permite cargar el modelo en servidores con menos de 400 GB de disco frente al tamano del checkpoint original, manteniendo el tronco y los componentes densos intactos.
- Reutilizacion incremental de descargas en entornos con la base STQ 2.5 ya presente: el script `assemble.py` con la opcion `--reuse-stq` reutiliza 221.235.973.136 bytes locales y solo descarga 169.877.766.144 bytes adicionales, util en pipelines de actualizacion de modelos donde el ancho de banda es un cuello de botella.
- Verificacion de integridad en produccion: el script de ensamblado fija el commit resuelto del Hub, verifica todos los SHA-256 de partes y secciones y solo publica el archivo `.basalt` tras exito, lo que encaja en flujos de aprovisionamiento con controles de integridad estrictos.
- Investigacion sobre cuantizacion selectiva por experto: el repositorio incluye `metrics.json` con el desglose por capa, comparaciones gate/up y down por separado y la encuesta de formatos, util para estudiar el impacto de IQ2/IQ3 en modelos MoE.
- Evaluacion de fidelidad de cuantizacion: los datos de reconstruccion held-out (NMSE medio 0,0824883 sobre pesos de expertos ejercitados, coseno global medio 0,957834) y de probabilidad teacher-forced permiten comparar esquemas de cuantizacion en condiciones controladas.
- Ejecucion en runtimes Basalt: el paquete esta disenado para cargarse en builds de Basalt que soporten la arquitectura DeepSeek V4.1 1214, lo que lo hace adecuado para entornos de inferencia basados en ese runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion:

| Comparacion | NMSE medio | NMSE maximo por capa | Coseno global medio | Coseno por fila medio |
|---|---:|---:|---:|---:|
| Pesos de expertos ejercitados | 0,0824883 | 0,131559 | 0,957834 | 0,960950 |
| Suma enrutada, ambos lados FP32 | 0,0190473 | 0,0961056 | 0,991796 | 0,954929 |
| FFN con rama compartida, ambos lados FP32 | 0,0115947 | 0,0524505 | 0,994929 | 0,973230 |
| FP32 original vs suma enrutada original capturada | 5,80123e-06 | 1,41493e-05 | 0,999997 | 0,999995 |
| AdaMix vs suma enrutada original capturada | 0,0190456 | 0,0961112 | 0,991793 | 0,954924 |
| AdaMix vs FFN original capturado | 0,0115926 | 0,0524576 | 0,994926 | 0,973228 |

Las metricas se obtuvieron con 2.048 posiciones held-out por capa de 5 secuencias, con activaciones originales, seis IDs de experto y pesos de enrutamiento fijos, cubriendo 13.093 pares experto-capa. Cada capa parte de su entrada original, por lo que los numeros aislan cambios locales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El archivo ensamblado ocupa 391,11 GB en disco; la VRAM necesaria dependera de la arquitectura del modelo base y del runtime Basalt, datos no detallados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del modelo (391 GB) excede con claridad la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: runtime Basalt (builds que soporten la arquitectura DeepSeek V4.1 1214). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona microbenchmarks de expertos residentes usados para estimar coste en la seleccion de formatos, pero no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AdaMix-Basalt | MoE, 40 capas x 384 expertos (total no disponible) | no disponible | IQ2_XXS/IQ2_XS/IQ2_S/IQ3_XXS, 2,500 bits/peso enrutado | MIT | Hugging Face, repo de 391,1 GB |
| DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt | mismo modelo base | no disponible | STQ 2.5 (formato no detallado) | no disponible | Hugging Face (referenciado en la model card) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | mismo modelo base | no disponible | MXFP4 en expertos (original) | no disponible | Hugging Face (modelo base) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye modelos de otras familias con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion introduce error medible: el NMSE medio de reconstruccion de la suma enrutada es 0,0190473 y el coseno global medio 0,991796 frente a la salida original capturada; en pesos de expertos ejercitados el NMSE sube a 0,0824883.
- Los expertos sin rutas de calibracion (529 de los 15.360 pares experto-capa no cubiertos) usan el prior de capa para la importancia y no reciben actualizacion de escala basada en respuesta, lo que puede degradar su fidelidad.
- La tasa de 2,500 bits por peso enrutado aplica solo a los 40 bancos de expertos; no debe extrapolarse al modelo completo.
- El modelo requiere un build de Basalt que soporte la arquitectura DeepSeek V4.1 1214; no es cargable en runtimes genericos.
- El repositorio contiene partes de transporte que deben ensamblarse con `assemble.py`; cargar partes individuales no produce un modelo funcional.
- La model card no detalla sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia MIT.
- El archivo ensamblado de 391,11 GB exige espacio en disco y tiempo de descarga considerables; el script soporta reanudacion y reutilizacion parcial de la base STQ 2.5.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento en aplicaciones reales no esta cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Base STQ 2.5 referenciada: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt/tree/b7fee10853a1e03eaf7fe7551f7b75ec52e67d29
- Notas del cuantizador: `quantizer/README.md` dentro del repositorio
- Metricas detalladas: `metrics.json` dentro del repositorio
- Script de ensamblado: `assemble.py` dentro del repositorio
