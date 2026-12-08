# AbstractPhil/mini-beatrix-2s

## Resumen

mini-beatrix-2s es un modelo de generación de texto de 237,9 millones de parámetros desarrollado por AbstractPhil, un autor independiente que publica bajo el paraguas de su línea "aleph". Su particularidad es radical: sustituye por completo la atención softmax sobre posiciones por un mecanismo propietario denominado CausalSplatHUB, una atención lineal con direcciones firmadas que opera sobre "pizarras" (blackboards) de códigos aprendidos, presente en los 20 bloques de la red. No hay atención softmax en ninguna capa.

El modelo trabaja a nivel de byte (vocabulario de 256 valores UTF-8) con embeddings de trigramas de bytes, una longitud de contexto de 4096 tokens y un estado de prefijo de tamaño constante: cada capa codifica la secuencia sobre una pizarra direccionable de anchura fija en lugar de almacenar una caché KV que crece con el contexto. Se entrenó con 16.101B tokens en una única GPU RTX 6000 Pro Blackwell durante unas 78 horas, mediante un currículo por etapas y un annealing final en dos fases.

Su relevancia ahora es doble. Por un lado, explora una alternativa arquitectónica a la atención cuadrática con un estado de contexto de coste fijo, algo de interés directo para despliegues con memoria limitada. Por otro lado, el autor publicó un gemelo de control con atención softmax (SDPA) entrenado con la misma receta y dieta, que se desestabilizó gravemente (2,8846 bpb frente a 1,1097 bpb del modelo principal en el punto final emparejado), lo que convierte al modelo en un experimento comparativo documentado más que en un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 20 bloques con CausalSplatHUB (atención lineal con direcciones firmadas sobre pizarras de códigos aprendidos); sin atención softmax sobre posiciones |
| Parametros totales | 237.908.285 (237,9M) |
| Parametros activos | no disponible (no es MoE; usa 3 bancos de expertos de anchura completa por bloque con despacho firmado) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, compartir igual) |
| Formato de pesos | safetensors con custom_code (requiere trust_remote_code=True) |

Otros datos técnicos: d_model 1024, 20 capas, embedding de trigramas de bytes (ids de entrada 0-255), 4 constelaciones × 64 anclas con D=128 por bloque, 3 expertos de anchura completa por bloque, doble cabeza (lectura lineal más lectura "aleph" firmada de 256 anclas a 256). Tamaño del repositorio: 0,5 GB.

## Arquitectura y entrenamiento

La arquitectura abandona la atención softmax clásica en favor de un hub multi-constelación por bloque. Cada bloque contiene 4 constelaciones de 64 anclas con separación mínima gobernada desde el inicio (45 grados) y composición por presupuesto: los numeradores y las masas de acuerdo se suman antes de una única división, de modo que la operación es reconstructiva y nunca comparativa (sin argmax, sin top-k, con inhibición como ciudadano de primera clase). El resultado es un estado de prefijo de tamaño constante que codifica la secuencia en una pizarra direccionable de anchura fija, en lugar de cachearla. Los bancos de anclas añaden 3 expertos de anchura completa por bloque con despacho firmado, y la cabeza doble combina una lectura lineal con una lectura aleph firmada que fue "revivida" a mitad de entrenamiento mediante una escritura de frontera determinista.

El entrenamiento consumió 16.101B tokens en una sola RTX 6000 Pro Blackwell (61.422 pasos, ~78 horas), con la siguiente composición: calentamiento con wikitext (0,3B), fineweb-edu (5B), un currículo de vida temprana en nueve etapas s0-s8 (8,8B: narrativa, perspectiva, conceptos, cadenas de reglas, aritmética, causalidad, intento-fallo, mixto y registro) y un annealing en dos fases (1B de cambio de distribución sin el marco de chat y 1B con él). Se usó Muon más Adam puro con partición, learning rate plano, bf16 y cero picos de pérdida en toda la ejecución. Además del texto plano, el modelo incorpora un plano de control de tokens especiales con 13 ids que el UTF-8 válido nunca puede producir (probado por agotamiento), entrenados explícitamente: DOC (0xFF), USER/MODEL (0xFE/0xFD), END (0xFC), SYS (0xFB), MODE, ESC y varios reservados para instrumentación, incluidas etiquetas think.

## Capacidades

- Generación de texto a nivel de byte sobre UTF-8 crudo, sin tokenizador intermedio.
- Razonamiento y cadenas de reglas, trabajados explícitamente en las etapas s3 y s5 del currículo.
- Aritmética básica y tareas de causalidad, incluidas en las etapas s4 y s5.
- Narrativa y cambio de perspectiva, con etapas dedicadas (s0, s1).
- Aprendizaje por intento-fallo modelado en la etapa s6.
- Control de registro (register) mediante el token MODE más un byte ASCII, para etiquetar el tono o el dominio del texto.
- Formato de chat con marco infalsificable: `[SYS] texto [END] [USER] texto [END] [MODEL] texto [END]`, donde el texto codificado no puede contener un token especial.
- Etiquetas think y tokens de instrumentación reservados (THINK, DATA, SEP, CUE, RES).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas de atención alternativa: el modelo sirve como referencia reproducible para estudiar atención lineal con estado de coste fijo frente a softmax, ya que el autor publica el gemelo de control y 17 informes de frontera con todos los checkpoints.
- Experimentos con contexto largo y memoria acotada: con 4096 tokens de contexto y un estado de prefijo de anchura constante, es adecuado para prototipos donde la caché KV creciente de un transformer estándar resulta prohibitiva, por ejemplo en dispositivos con poca VRAM.
- Generación de texto en inglés con control de registro: el token MODE permite etiquetar el registro (formal, técnico, narrativo) y condicionar la salida, útil para generar variantes estilísticas de un mismo contenido en pipelines de aumento de datos.
- Enseñanza y divulgación de mecánicas de entrenamiento: el currículo por etapas, los informes de frontera y el experimento controlado con softmax lo convierten en un caso de estudio para cursos sobre entrenamiento de LLM a pequeña escala.
- Prototipado de diálogo con marco de chat estructural: el formato SYS/USER/MODEL/END permite construir conversaciones multi-turno con delimitadores imposibles de falsificar por el texto del usuario, interesante para experimentos de seguridad de prompts.
- Procesamiento de texto byte a byte sin tokenizador: útil para corpus con codificaciones mixtas, ruido o dominios donde un tokenizador BPE introduce pérdidas, como logs o texto técnico heterogéneo.
- Evaluación comparativa de estabilidad de entrenamiento: el par de modelos (con y sin hub) sirve para estudiar la relación entre mecanismo de atención y estabilidad del gradiente bajo una receta fija.

## Benchmarks y rendimiento

| Metrica | mini-beatrix-2s | mini-beatrix-2s-control (SDPA) |
|---|---|---|
| bpb en holdout fineweb-edu (punto final emparejado, paso 61.422) | 1,1097 | 2,8846 |
| bpb a 0,3B tokens | 2,363 | 2,106 |
| bpb a 5,3B tokens (primera fila emparejada) | 1,1172 | 1,1763 |
| Norma de gradiente antes de recorte (pasos registrados) | 0 de 824 recortados, máximo 0,62 | 813 de 824 recortados, picos hasta 41.070 |
| Parametros | 237,9M | 257,4M |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor documenta además contribuciones causales finales en el ledger de retención: hubs +3,36 bpb, bancos +3,31 bpb y cabeza +0,012 bpb.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 237,9M de parámetros ocupan aproximadamente 0,48 GB de pesos; con overhead de activaciones y estado, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entrenó en una RTX 6000 Pro Blackwell, pero para inferencia basta una RTX 3060, RTX 4060 o superior.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requisito, por el código personalizado de la arquitectura). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF hace improbable su uso inmediato en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. El estado de prefijo de tamaño constante sugiere un coste de contexto favorable, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-beatrix-2s | 237,9M | 4096 | CausalSplatHUB lineal, sin softmax | CC BY-NC-SA 4.0 | Hugging Face, safetensors |
| mini-beatrix-2s-control | 257,4M | 4096 | Softmax causal (SDPA) de 16 cabezas | no disponible | Hugging Face (gemelo de control del autor) |
| Modelos byte-level pequeños tipo ByT5 o CANINE | variable | variable | transformer estándar | variable | Hugging Face |

La comparación más directa y documentada es el gemelo de control del propio autor, entrenado con la misma receta y dieta: el modelo principal obtiene 1,1097 bpb frente a 2,8846 del gemelo en el punto final, con una estabilidad de gradiente muy superior. No se dispone de comparaciones con modelos de terceros de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir las obras derivadas bajo la misma licencia.
- Solo inglés: la model card declara únicamente el idioma inglés; el rendimiento en castellano no está evaluado.
- Modelo muy pequeño (237,9M) entrenado con 16.101B tokens: su capacidad de conocimiento factual y de razonamiento complejo es limitada en comparación con modelos de miles de millones de parámetros.
- Riesgo de alucinación inherente a un modelo de este tamaño y a un corpus mayoritariamente web (fineweb-edu, wikitext); no se documentan mitigaciones.
- La capacidad de chat es joven: el marco de chat se incorporó solo en los últimos 1B tokens de annealing y el propio autor pide tratarlo como una capacidad incipiente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el módulo antes de desplegarlo.
- La atención CausalSplatHUB es una arquitectura propietaria y poco extendida: no hay soporte en runtimes de inferencia estándar, lo que limita el despliegue a transformers.
- El experimento comparativo con softmax es de una sola semilla por brazo y el gemelo carece de estabilizadores habituales (sin normalización QK, sin weight decay, sin decaimiento de learning rate), por lo que la ventaja medida refleja estabilidad más que capacidad, según la propia auditoría del autor.
- No hay datos publicados de benchmarks estándar ni de cuantización, lo que dificulta la comparación objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/mini-beatrix-2s
- Repositorio de entrenamiento (17 informes de frontera y checkpoints): https://huggingface.co/AbstractPhil/alephllm-mini-beatrix-training
- Gemelo de control con softmax: https://huggingface.co/AbstractPhil/mini-beatrix-2s-control
