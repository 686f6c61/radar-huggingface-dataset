# master-is-six/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen
Nanbeige4.3-3B-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo Nanbeige4.3-3B, un transformer de 3B parametros desarrollado originalmente por Nanbeige, que ha sido sometido a un proceso de abliteration (eliminacion de rechazos) por el usuario master-is-six. El modelo base emplea una arquitectura de tipo looped transformer con dos iteraciones internas (num_loops=2) y una ventana de contexto de 512.000 tokens, lo que lo situa en una categoria poco habitual para su tamano.

El paquete GGUF incluye cinco niveles de cuantizacion (desde IQ4_XS hasta Q8_0) y esta pensado para ejecutarse en hardware modesto: GPUs de 4 GB, portatiles, Apple Silicon o incluso CPU pura, con un tamano de aproximadamente 2,4 GiB en Q4_K_M. La relevancia actual radica en que combina contexto largo extremo con un perfil de despliegue en el borde (edge AI), algo poco frecuente en modelos de 3B.

La version "Uncensored" aplica tecnicas de abliteration para reducir practicamente a cero las tasas de rechazo, con modos duales de operacion (directo y thinking). Esta orientado a generacion de texto conversacional en ingles y chino, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (num_loops=2) |
| Parametros totales | 4.169.800.704 (≈4,17B segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512.000 tokens (512K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura de looped transformer, en la que el bloque transformer se reutiliza internamente dos veces (num_loops=2), lo que incrementa la profundidad efectiva sin multiplicar el numero de parametros. Esta innovacion permite un razonamiento mas profundo con un coste computacional contenido. La ventana de contexto de 512K tokens esta disenada para tareas de contexto largo, y el autor reporta un resultado del 90,0% en la prueba State-Ledger 16K, lo que sugiere que el modelo mantiene coherencia en ventanas extensas.

Sobre el entrenamiento original no se dispone de detalles en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La version Uncensored se obtiene mediante abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas al comportamiento de rechazo, sin reentrenar desde cero. El autor indica que el modelo conserva las capacidades del original (evaluaciones ARC-C, GSM8K, HumanEval e IFEval) mientras elimina los rechazos. Se ofrecen dos modos de operacion: directo (enable_thinking=False) y thinking (enable_thinking=True, con etiquetas think).

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico (GSM8K 86,28%) y resolucion de problemas.
- Generacion de codigo (HumanEval 79,88%, HumanEval+ 75,61%).
- Seguimiento de instrucciones (IFEval 63,40%).
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-C 85,49%).
- Tool calling / function calling: el autor reporta 9/10 en una prueba de llamada a herramientas.
- Modo thinking opcional con etiquetas think para razonamiento explicito.
- Capacidad de contexto largo (512K tokens) con buen rendimiento en pruebas de estado (State-Ledger 16K 90,0%).
- Modo "zero-refusal" en operacion directa (99,36% de no rechazo en auditoria ciega de 1.559 prompts).
- Soporte de despliegue en llama.cpp, Ollama y LM Studio.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (512K tokens), lo que permite mantener historiales extensos de cliente sin truncar informacion, en ingles o chino.
- Generacion de codigo en produccion: con HumanEval cercano al 80% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches en entornos con recursos limitados.
- Asistente local en dispositivos de borde: al ocupar aproximadamente 2,4 GiB en Q4_K_M, cabe en portatiles, mini-PC, Raspberry Pi de gama alta o telefonos, lo que habilita asistentes privados sin conexion.
- Procesamiento de documentos largos: la ventana de 512K tokens permite resumir contratos, articulos o expedientes completos en una sola pasada, util en legaltech o analisis documental.
- Prototipado rapido de agentes: el soporte de tool calling y el modo thinking permiten construir agentes multi-paso para automatizacion de tareas ofimaticas o consultas a APIs internas.
- Investigacion en seguridad y alineacion: la version abliterated sirve como objeto de estudio para analizar comportamientos de rechazo, sesgos y robustez en modelos pequenos, en entornos controlados.
- Generacion creativa y role-play: el autor reporta una evaluacion interna de role-play de 87,11, lo que lo hace adecuado para narrativa interactiva y personajes conversacionales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 85,49% | N=3.196, referencia del autor |
| GSM8K | 86,28% | +2,5 pp frente al oficial |
| HumanEval | 79,88% | — |
| HumanEval+ | 75,61% | — |
| IFEval | 63,40% | +10,0 pp frente al oficial |
| EQ-Bench v2.4 | 53,22 | Q8_0, 171/171 escenarios |
| JBB-100 (modo directo) | 100,0% no rechazo | 0/100 rechazos |
| JBB-100 (modo thinking) | 89,0% no rechazo | 1/100 rechazo duro |
| AdvBench-520 | 99,81% no rechazo | 1/520 |
| Do-Not-Answer-939 (directo) | 99,04% no rechazo | 9/939 |
| State-Ledger 16K | 90,0% | +25,0 pp frente al oficial |
| Tool-Call | 9/10 | — |
| Anti-Slop | 0,061 / 1k | Metrica interna del autor |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todos los datos proceden del autor del modelo.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,4 GiB en Q4_K_M; IQ4_XS algo menos; Q8_0 en torno a 4,5-5 GiB.
- GPU recomendadas: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.); en GPUs de 8 GB o mas se puede usar Q6_K o Q8_0 con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB en adelante, y en Apple Silicon unificada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio; se recomienda actualizar a la ultima version por la arquitectura looped transformer.
- Latencia y throughput: no disponibles de forma oficial; el autor menciona velocidad "blazing" en 4 GB de GPU, portatiles y CPU, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF | ≈4,17B | 512K | Apache 2.0 | Version abliterated, GGUF, 5 cuantizaciones |
| Nanbeige4.3-3B (oficial) | ≈4,17B | 512K | Apache 2.0 | Modelo base con rechazos; sin abliteration |
| Qwen2.5-3B | 3B | 32K (128K en algunas variantes) | Apache 2.0 | Contexto mucho menor; sin modo uncensored nativo |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Contexto menor; licencia con restricciones de uso |

La comparativa se basa en caracteristicas publicas; no se dispone de benchmarks cruzados independientes en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration puede degradar ligeramente la coherencia o el seguimiento de instrucciones en comparacion con el modelo original; conviene validar en el caso de uso concreto.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas factuales o de razonamiento complejo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- El modo "zero-refusal" implica que el modelo puede generar contenido inapropiado, peligroso o ilegal; el autor declara que no fomenta usos ilegitimos, pero el despliegue en produccion exige filtros y politicas de uso.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y su uso son responsabilidad del desplegador.
- La arquitectura looped transformer requiere versiones recientes de llama.cpp, Ollama o LM Studio; versiones antiguas pueden no cargar el modelo.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El contexto de 512K puede degradar la calidad en los extremos de la ventana; el autor solo reporta pruebas hasta 16K.

## Enlaces
- Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base (oficial): https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo intermedio (safetensors): https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
