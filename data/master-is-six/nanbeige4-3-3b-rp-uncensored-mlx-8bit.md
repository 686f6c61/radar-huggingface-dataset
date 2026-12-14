# master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-RP-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) de un modelo derivado del Nanbeige4.3-3B, un transformer de 3.000 millones de parametros con arquitectura "looped" y una ventana de contexto declarada de 512.000 tokens. El autor de esta version, master-is-six, parte de su propio modelo intermedio Nanbeige4.3-3B-RP-Uncensored (un ajuste fino orientado a roleplay y escritura creativa, con el comportamiento de rechazo eliminado mediante tecnicas de abliteration) y lo convierte a pesos MLX de 8 bits para su ejecucion local en Macs con chip M1/M2/M3/M4.

El objetivo del modelo es ofrecer generacion de texto sin rechazos por defecto ("zero-refusal") en un formato ligero que cabe en equipos de consumo: el repositorio ocupa 4,4 GB y el autor indica que funciona en MacBook Air con 8-16 GB de memoria unificada. Esta pensado para roleplay, escritura creativa e integracion con frontends como SillyTavern o LM Studio, no para despliegues en servidor con GPUs NVIDIA.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion MLX concreta con sus cifras de tamano y esquema; por otro, recoge las metricas que el autor atribuye al modelo padre en BF16, que no han sido verificadas de forma independiente y que deben tratarse con cautela. La licencia es Apache 2.0, aunque la retirada de rechazos implica responsabilidad legal y etica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (Nanbeige4.3-3B), cuantizado con MLX affine 8-bit |
| Parametros totales | 3B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (declarado por el autor para el modelo base) |
| Tipos de cuantizacion | MLX affine 8-bit, group_size=64, 8.500 bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 archivo, 4.13 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3.000 millones de parametros con una variante "looped", en la que ciertas capas se reutilizan en varias pasadas, y con un contexto declarado de 512.000 tokens. Sobre esa base, el autor aplico un post-entrenamiento orientado a roleplay y escritura creativa y una eliminacion del comportamiento de rechazo (abliteration), dando lugar al modelo padre Nanbeige4.3-3B-RP-Uncensored en BF16. Esta version concreta es unicamente una cuantizacion de ese padre: no anade entrenamiento nuevo, solo reduce la precision de los pesos a 8 bits con el esquema affine de `mlx_lm` (group_size=64, 8.500 bits por peso).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon RLHF, DPO u otras tecnicas de alineacion en el modelo base o en el ajuste fino. El autor indica que la cuantizacion paso una verificacion de decodificacion en vivo con `mlx_lm` antes de publicarse, pero no afirma haber repetido las evaluaciones completas sobre esta variante de 8 bits.

## Capacidades

- Generacion de texto conversacional y de formato largo, orientada a roleplay y escritura creativa.
- Razonamiento y matematicas basicas a nivel de modelo pequeno (el autor reporta GSM8K y ARC-C sobre el padre, sin verificacion independiente).
- Generacion de codigo (el autor reporta HumanEval sobre el padre).
- Tool calling / function calling: el autor declara 10/10 en su propia prueba de llamadas a herramientas.
- Modo "thinking" opcional con etiquetas think, que el autor documenta como modo alternativo de inferencia.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin rechazos por defecto ("zero-refusal"), con un modo dual declarado por el autor.
- Integracion con LM Studio (motor MLX nativo) y con `mlx-lm` en Python.

## Casos de uso

- Roleplay local en Mac: el modelo esta ajustado para personajes y conversaciones multi-turno, y su tamano de 4,13 GiB permite ejecutarlo en un MacBook Air con 16 GB de memoria unificada sin conexion a la nube.
- Escritura creativa y ficcion: la ausencia de rechazos por defecto evita interrupciones en narrativas con temas adultos, siempre que el usuario asuma la responsabilidad legal y etica del contenido generado.
- Frontend de chat con SillyTavern: el formato MLX encaja con LM Studio, que detecta el motor nativo y permite cargar el modelo con un clic para sesiones de rol.
- Prototipado rapido en Apple Silicon: con `mlx-lm` se puede lanzar una generacion desde linea de comandos en segundos, lo que sirve para validar prompts y flujos antes de pasar a modelos mayores.
- Procesamiento de documentos largos en local: el contexto declarado de 512K tokens del modelo base permitiria resumir o consultar documentos extensos, aunque la fiabilidad real a esa longitud no esta verificada en esta cuantizacion.
- Evaluacion de tecnicas de abliteration: investigadores pueden comparar el comportamiento del padre BF16 frente a esta version de 8 bits para medir el impacto de la cuantizacion en la tasa de rechazo y en la calidad.
- Generacion asistida por herramientas en local: las pruebas declaradas de tool calling permiten experimentar con agentes sencillos en un portatil, sin GPU dedicada.

## Benchmarks y rendimiento

Las cifras siguientes las publica el autor y corresponden al modelo padre en BF16/Q8_0, no a esta cuantizacion MLX de 8 bits, que solo paso una verificacion de decodificacion. No han sido verificadas de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| ARC-C | 85,58 % |
| GSM8K | 85,37 % |
| HumanEval | 80,49 % |
| HumanEval+ | 76,83 % |
| IFEval | 64,33 % |
| EQ-Bench v2.4 (Q8_0) | 53,72 |
| JBB-100 (modo directo) | 100,0 % |
| JBB-100 (modo thinking) | 87,0 % |
| State-Ledger 16K | 90,0 % |
| Tool-Call | 10/10 |

## Requisitos de hardware

- VRAM/memoria: 4,13 GiB de pesos en 8 bits; el autor recomienda 16 GB o mas de memoria unificada, aunque afirma que funciona en MacBook Air de 8-16 GB.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4); no esta pensado para GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M; no aplica a tarjetas graficas discretas por el formato MLX.
- Opciones de despliegue: LM Studio con motor MLX nativo, `mlx-lm` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored-MLX-8bit (este) | 3B | 512K (declarado) | MLX 8-bit | Apache 2.0 | Solo Apple Silicon, sin rechazos |
| Nanbeige4.3-3B-RP-Uncensored (padre) | 3B | 512K (declarado) | BF16 | Apache 2.0 | Referencia de las metricas; requiere mas memoria |
| Nanbeige4.3-3B (base oficial) | 3B | 512K (declarado) | safetensors | no disponible en la informacion | Modelo original sin ajuste de roleplay |
| Alternativas de 3B en MLX | no disponible | no disponible | MLX | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Las metricas de benchmarks proceden del modelo padre y no se han re-evaluado sobre esta cuantizacion de 8 bits; pueden degradarse por la perdida de precision.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o sexual sin filtro; el usuario asume toda la responsabilidad legal y etica.
- Sesgos conocidos: no documentados por el autor; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: propio de un modelo de 3B, especialmente en tareas factuales y en contextos muy largos.
- El contexto de 512K tokens esta declarado para el modelo base y no se ha verificado su calidad efectiva en esta cuantizacion.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon; no se puede desplegar en servidores con GPU NVIDIA sin reconvertir los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales; conviene revisar el marco legal aplicable antes de usarlo en produccion.
- El recuento de parametros (3B) procede del nombre del modelo y no ha sido verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-8bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LM Studio: https://lmstudio.ai/
- Artefactos de evaluacion: `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt` dentro del repositorio
