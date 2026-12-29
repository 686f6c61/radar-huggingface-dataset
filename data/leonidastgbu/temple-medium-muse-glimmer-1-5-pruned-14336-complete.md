# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Complete

## Resumen

Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Complete es un fine-tune publicado por LeonidasTGBU sobre el modelo base mkurman/muse-glimmer-1.5-pruned-14336. Se trata de un modelo de 23.964.967.936 parámetros (aproximadamente 24.000 millones) en formato BF16, con cerca de 47 GB de pesos en el repositorio. La model card lo presenta como una variante "v1" con una fusión de pesos verificada de factor alpha=0,70 y todas las palancas técnicas activadas.

El autor etiqueta el modelo dentro de una familia propia denominada Temple Models, con componentes como SuperTern-v3.5, Engram-v2, WS-Loop, un borrador de decodificación especulativa (dflash_drafter.pt) y una variante cuantizada en NVFP4. La model card documenta resultados de evaluación antes y después del ajuste sobre tres benchmarks (ARC-Challenge, WinoGrande y MMLU-STEM) con una ganancia neta de +0,32 puntos porcentuales y sin regresiones reportadas.

Su relevancia es limitada pero concreta: es un ejemplo de pipeline de poda, fusión de pesos, cuantización a NVFP4 y empaquetado de artefactos auxiliares (recibos de verificación) en un modelo de 24.000 millones de parámetros que, según el autor, puede ejecutarse en una sola RTX 3090 con la variante SuperTern-v3.5 de 13,32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor usa las etiquetas muse-glimmer y supertern-v3.5, sin descripción formal de la arquitectura) |
| Parametros totales | 23.964.967.936 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (46,82 GB), NVFP4 (20,26 GB, coseno medio 1,0000), SuperTern-v3.5 (13,32 GB, coseno medio 0,9471) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con artefactos auxiliares dflash_drafter.pt y recibos JSON) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Las etiquetas del repositorio apuntan a un componente llamado muse-glimmer, a un esquema de poda con la marca pruned-14336, a un componente denominado supertern-v3.5 y a un mecanismo de memoria o activacion llamado engram-v2. Tambien se menciona ws-loop, que la model card evalua mediante una comparacion de divergencia KL entre K=1 y K=3 (0,00020), lo que sugiere un mecanismo iterativo o de bucle sobre estados latentes. No se especifica si el transformer es denso o MoE, ni el numero de capas o cabezas.

El proceso de ajuste consiste en una fusion de pesos con alpha=0,70 verificada sobre el modelo base mkurman/muse-glimmer-1.5-pruned-14336. La model card menciona un conjunto de entrenamiento denominado Riemann-8K-SFT, sobre el que se reporta una reduccion de la NLL en datos retenidos de 1,53660 a 1,32681 y una divergencia KL de prueba de 0,42437. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva, segun la naturaleza del modelo base.
- Razonamiento evaluado en tres benchmarks: ARC-Challenge (44,50 %), WinoGrande (62,50 %) y MMLU-STEM (41,90 %) con muestras de 200 a 210 preguntas.
- Decodificacion especulativa mediante un borrador auxiliar (dflash_drafter.pt), con error cuadratico medio de 1,58963 sobre el modelo fusionado.
- Cuantizacion NVFP4 con 416 capas lineales convertidas y coseno medio reportado de 1,0000.
- Cuantizacion ternaria ligera SuperTern-v3.5 con coseno medio de 0,9471 y 13,32 GB de peso.
- Mecanismo engram-v2 activable, evaluado con una metrica L2 en la visita 0 que pasa de 0,60817 a 0,51969 (539 aciertos frente al umbral de permutacion de 0,60927).
- Soporte de tool calling, agentes, vision, audio, multilingue o modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de tecnicas de poda y fusion de pesos: el repositorio incluye recibos JSON (s1_receipt.json y complete_all_levers_receipt.json) y metricas antes y despues, lo que permite reproducir el protocolo de fusion con alpha=0,70 sobre un modelo de 24.000 millones de parametros.
- Validacion de cuantizacion NVFP4: con 416 capas lineales convertidas y un coseno medio reportado de 1,0000, el modelo sirve como caso de prueba para medir la fidelidad de herramientas de cuantizacion NVFP4 en un repositorio de 46,82 GB.
- Despliegue en una unica GPU de gama entusiasta: la variante SuperTern-v3.5 ocupa 13,32 GB, lo que segun el autor cabe en una RTX 3090 con mas de 10 GB de margen para la cache KV, escenario util para prototipos de inferencia local.
- Experimentos de decodificacion especulativa: el artefacto dflash_drafter.pt y su error cuadratico medio de 1,58963 permiten estudiar la calidad de borradores en un modelo de este tamano.
- Investigacion de mecanismos de memoria en engranajes o engramas: la comparativa entre el engram activado y desactivado (0,51969 frente a 0,60817 en la metrica L2) ofrece una senal medible para evaluar si el componente aporta informacion util.
- Pruebas de estabilidad de atencion iterativa: la metrica ws-loop (KL de 0,00020 entre K=1 y K=3) permite comprobar la tolerancia de bucles de refinamiento con un umbral de admision de 0,05.
- Base para fine-tunes posteriores con licencia Apache 2.0: al publicarse bajo Apache 2.0, el modelo puede reutilizarse y modificarse en entornos comerciales y academicos, siempre que se conserven los avisos de atribucion.

## Benchmarks y rendimiento

| Benchmark / metrica | Antes (base) | Despues (v1, alpha=0,70) | Delta |
|---|---:|---:|---:|
| ARC-Challenge (200) | 44,00 % | 44,50 % | +0,50 pp |
| WinoGrande (200) | 62,50 % | 62,50 % | 0,00 pp |
| MMLU-STEM (210) | 41,43 % | 41,90 % | +0,47 pp |
| Macro de 3 benchmarks | 49,31 % | 49,63 % | +0,32 pp |
| NLL en Riemann-8K-SFT retenido | 1,53660 | 1,32681 | -0,20979 |
| Engram L2 (visita 0) | 0,60817 | 0,51969 | reduccion de 0,08848 |
| MSE de dflash_drafter.pt | 4,58968 | 1,58963 | reduccion de 3,0 |
| KL de WS-Loop (K=1 frente a K=3) | 0,00000 | 0,00020 | por debajo del umbral 0,05 |
| Tamano NVFP4 / coseno medio | 46,82 GB / no disponible | 20,26 GB / 1,0000 | 2,31x menor |
| Tamano SuperTern-v3.5 / coseno medio | 46,82 GB / no disponible | 13,32 GB / 0,9471 | 3,51x menor |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Las cifras anteriores se basan en muestras pequenas (200 a 210 preguntas) y proceden exclusivamente de la model card del autor.

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan 46,82 GB, por lo que se necesita al menos una GPU con 60 GB o varias GPUs (por ejemplo 2 x A6000 de 48 GB o 2 x H100 de 80 GB) para dejar espacio a la cache KV y a los buffers de activacion.
- Inferencia en NVFP4: 20,26 GB de pesos segun el autor; encaja en una sola A100 de 40 GB, H100 de 80 GB o en una RTX 4090 de 24 GB con margen reducido para la cache KV.
- Inferencia en SuperTern-v3.5: 13,32 GB de pesos; el autor indica que cabe en una RTX 3090 con mas de 10 GB de margen para la cache KV, por lo que tambien cabria en RTX 4080, 4090, 5080 y GPU de 24 GB en general.
- Opciones de despliegue: no se especifican en la informacion proporcionada. La model card no menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni motores de decodificacion especulativa concretos.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo ni tiempos de primera generacion.
- Los cuantizadores NVFP4 requieren GPU con soporte de ese formato; no se ha confirmado en la informacion disponible si existe una via de ejecucion en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Complete | 23,96 B | No disponible | ARC-Challenge 44,50 %, WinoGrande 62,50 %, MMLU-STEM 41,90 % (n = 200 a 210) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| mkurman/muse-glimmer-1.5-pruned-14336 (modelo base) | No disponible | No disponible | Es el punto de partida del fine-tune; los valores "antes" figuran en la tabla de benchmarks | No disponible | Hugging Face |
| Otros modelos de ~24 B en el ecosistema abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos comparables con datos suficientes para una comparativa rigurosa. El modelo base es la unica referencia directa.

## Limitaciones y advertencias

- La model card no documenta un proceso de alineacion (RLHF o DPO), por lo que no hay garantias sobre seguridad, rechazo de peticiones daninas ni reduccion de sesgos.
- Los benchmarks se calcularon sobre muestras de 200 a 210 preguntas, lo que implica un margen de error amplio y poca fiabilidad estadistica; no se reportan intervalos de confianza.
- El modelo no supera el 50 % en MMLU-STEM ni en ARC-Challenge, por lo que su rendimiento en razonamiento cientifico y matematica es bajo en terminos absolutos.
- No se especifica la longitud de contexto, los idiomas soportados ni el comportamiento en tareas multilingues; no se recomienda su uso en escenarios que dependan de contexto largo o de idiomas distintos del ingles.
- La variante NVFP4 reporta un coseno medio de 1,0000, una cifra inusualmente alta que conviene verificar de forma independiente antes de asumir una perdida de calidad nula.
- La variante SuperTern-v3.5 tiene un coseno medio de 0,9471, lo que implica una degradacion medible de los pesos y, previsiblemente, del rendimiento; el autor no publica el efecto sobre los benchmarks.
- El repositorio tiene 0 descargas y 0 likes, no hay informacion sobre el pipeline y el autor es un usuario individual: el nivel de mantenimiento y soporte es incierto.
- La licencia Apache 2.0 permite uso comercial y modificaciones con atribucion, pero no cubre posibles derechos del modelo base si este tuviera condiciones adicionales no reflejadas en los metadatos del Hub.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, veracidad ni comportamiento en tool calling; conviene tratarlo como no validado para produccion sin evaluacion propia.
- Los artefactos dflash_drafter.pt y los recibos JSON se incluyen sin documentacion de su proceso de generacion ni de los hiperparametros exactos mas alla de alpha=0,70.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Complete
- Modelo base: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
