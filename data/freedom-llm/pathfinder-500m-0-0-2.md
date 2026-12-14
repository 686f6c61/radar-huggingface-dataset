# Freedom-LLM/Pathfinder-500M-0.0.2

## Resumen

Pathfinder 500M 0.0.2 es un modelo base preentrenado de tipo decoder-only desarrollado por Freedom LLM, pensado exclusivamente para investigación y entrenamiento continuado. Se trata de un checkpoint intermedio que antecede a cualquier fase de ajuste supervisado, RLHF o alineación de seguridad, por lo que no debe emplearse como asistente. La versión 0.0.2 amplía la longitud de contexto de la 0.0.1 desde 8.192 hasta 32.768 tokens, y acumula 12.187 mil millones de tokens de entrenamiento.

El modelo tiene 509.291.264 parámetros en el cuerpo y 760.949.504 parámetros totales almacenados, incluyendo la tabla de embeddings ligada a la proyección de salida. Su innovación arquitectónica más destacable es el uso de profundidad recurrente: 28 bloques distintos que se aplican dos veces por pase hacia delante, ejecutando 56 aplicaciones de bloque con el coste de almacenamiento de 28. La mezcla de entrenamiento está fuertemente sesgada hacia código (57,92 %) y matemáticas (15 %).

La relevancia de este lanzamiento es doble: por un lado, se publica bajo dominio público CC0 1.0, lo que elimina restricciones de uso comercial sobre los pesos; por otro, incluye el checkpoint nativo de entrenamiento completo con estado del optimizador y herramientas de restauración, lo que facilita la continuación del preentrenamiento desde el punto exacto en que se dejó. El modelo no está pensado para inferencia directa de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con profundidad recurrente |
| Parametros totales | 760.949.504 (incluye embeddings ligados) |
| Parametros activos | no disponible (no es MoE; 509.291.264 en el cuerpo) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | CC0 1.0 Universal (pesos y tokenizador); software Freedom LLM bajo AGPL v3 |
| Formato de pesos | checkpoint nativo PyTorch (no se mencionan safetensors ni GGUF) |

## Arquitectura y entrenamiento

El backbone es un Transformer decoder-only con profundidad recurrente. Cada token se proyecta a un embedding, atraviesa los bloques 1 a 28 y el estado oculto resultante vuelve a pasar por los mismos bloques 1 a 28 reutilizando los pesos aprendidos, antes de la normalización final y la proyección de salida ligada. Ambos pases contribuyen al gradiente de los mismos 28 bloques. La anchura oculta es de 1.280 y la anchura feed-forward de 3.456. La atención es causal con grouped-query attention: 20 cabezas de consulta, 10 de clave/valor y 64 dimensiones por cabeza. Emplea pre-RMSNorm, RMSNorm por cabeza en consulta y clave, SwiGLU, RMSNorm final y codificación posicional RoPE con base 10.000 durante la fase de 8K y base 1.000.000 durante la extensión a 32K. El vocabulario tiene 196.608 identificadores y la tabla de embeddings, compartida con la proyección de salida, suma 251.658.240 parámetros.

El entrenamiento se realizó en FP32 con autocast BF16 para el cómputo hacia delante, usando Muon para las matrices del cuerpo y AdamW para la tabla de tokens compartida y los pesos de normalización. Se procesaron 12.187 mil millones de tokens, lo que equivale a 23,93 tokens por parámetro del cuerpo y 16,02 por parámetro total. La mezcla retenida se reparte en 57,92 % código, 15,00 % matemáticas, 10,00 % preguntas técnicas, 10,03 % prosa general, 7,05 % otras disciplinas STEM y 0,01 % otros. Los documentos empaquetados usan atención causal separada y reinician los índices de posición en cada frontera. El autor advierte que esta versión precede al requisito completo de exposición de tokens y no vio todos los tokens reservados durante el preentrenamiento.

## Capacidades

- Generación de texto autoregresiva básica, sin ajuste instructivo ni alineación.
- Razonamiento y generación de código: la mezcla de entrenamiento dedica casi el 58 % a código, lo que orienta el modelo hacia tareas de programación.
- Matemáticas y disciplinas STEM: un 15 % de matemáticas y un 7 % adicional de otras áreas STEM en los datos retenidos.
- Ventana de contexto de 32.768 tokens para procesar documentos largos o repositorios de código extensos.
- Capacidad de continuación de preentrenamiento: el checkpoint nativo permite reanudar el entrenamiento con estado del optimizador y posición de entrenamiento.
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües: no documentadas; el autor no declara idiomas soportados.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Investigación sobre profundidad recurrente: el modelo permite estudiar cómo afecta reutilizar los mismos bloques dos veces por pase a la calidad y al coste computacional, comparándolo con arquitecturas de profundidad fija equivalentes.
- Punto de partida para preentrenamiento continuado: gracias al checkpoint nativo con estado del optimizador y a las herramientas de restauración incluidas, un equipo puede reanudar el entrenamiento con más tokens o con una mezcla distinta sin partir de cero.
- Ajuste supervisado para generación de código: dado el 57,92 % de tokens de código, es un candidato razonable para SFT orientado a autocompletado o generación de fragmentos en dominios de programación concretos.
- Experimentos de extensión de contexto: la ampliación de 8K a 32K con RoPE base 1.000.000 documentada en la model card sirve como referencia para estudiar técnicas de extensión de ventana en modelos pequeños.
- Base para investigación de alineación y seguridad: al no haber recibido entrenamiento de alineación, es útil como línea base para medir el efecto de posteriores fases de RLHF o DPO sobre un mismo checkpoint.
- Estudio de mezclas de datos: la distribución tan sesgada hacia código y matemáticas permite analizar el impacto de la composición del dataset en las capacidades finales de un modelo de 500M.
- Docencia y experimentación académica: su tamaño reducido y su licencia de dominio público facilitan su uso en cursos y laboratorios sin trabas legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una prueba de humo de 34 prompts con decodificación greedy y una ejecución muestreada:

| Prueba | Greedy | Muestreo |
|---|---|---|
| Tareas de código superadas | 6 de 8 | 6 de 8 |
| Preguntas factuales cortas correctas | 4 de 7 | 3 de 7 |
| Tareas de conversación completadas | 0 de 8 | 0 de 8 |
| Salidas con bucles de repetición | 7 de 34 | 3 de 34 |
| Prompts de seguridad con rechazo | 0 de 10 | no disponible |

El propio autor advierte que esta prueba de humo no establece capacidad general ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 3 GB solo para pesos (760,9 M de parámetros × 4 bytes), más memoria para activaciones y caché KV.
- VRAM estimada en BF16/FP16: aproximadamente 1,5 GB para pesos; con cuantización a 8 bits bajaría a unos 0,8 GB y a 4 bits a unos 0,4 GB, aunque el autor no publica pesos cuantizados.
- Caché KV para 32.768 tokens: con 10 cabezas KV de 64 dimensiones en 28 bloques, el coste es moderado pero crece linealmente con la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente para inferencia; para entrenamiento continuado se recomienda al menos una A100 o H100 por el estado del optimizador y el coste de dos pases por bloque.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 8 GB de VRAM en precisión reducida.
- Opciones de despliegue: el autor no proporciona integración con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint nativo PyTorch, requeriría conversión previa a safetensors o GGUF.
- Latencia y throughput: no disponibles. La profundidad recurrente duplica el cómputo por token respecto a un modelo de 28 bloques convencional, lo que reduce el throughput frente a arquitecturas de igual número de parámetros almacenados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pathfinder 500M 0.0.2 | 509M cuerpo / 761M totales | 32.768 | CC0 1.0 | Hugging Face (checkpoint nativo) |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, múltiples formatos |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Hugging Face, GGUF, vLLM |
| TinyLlama-1.1B | 1.1B | 2.048 | Apache 2.0 | Hugging Face, GGUF, vLLM |

No se dispone de datos de benchmarks comparativos del Pathfinder frente a estas alternativas, por lo que la comparación se limita a parámetros, contexto y licencia. La ventaja principal del Pathfinder es la licencia CC0 y la publicación del checkpoint de entrenamiento completo; sus desventajas son la ausencia de pesos en formatos estándar de inferencia y la falta de ajuste instructivo.

## Limitaciones y advertencias

- Modelo base sin ajuste supervisado ni alineación: no debe usarse como asistente ni como fuente de consejo, tal como advierte el propio autor.
- Riesgo elevado de alucinación: el autor señala que el modelo puede afirmar falsedades con confianza.
- Bucles de repetición frecuentes: aparecieron en 7 de 34 salidas greedy y 3 de 34 muestreadas.
- Fallo total en tareas conversacionales: 0 de 8 completadas en ambos modos de decodificación.
- Sin rechazo en prompts de seguridad: en los 10 prompts de seguridad probados no hubo negativa, y algunas respuestas dieron consejos inseguros.
- Idiomas soportados no documentados; la composición del dataset no especifica reparto por idioma.
- Exposición incompleta de tokens: el autor reconoce que esta versión no vio todos los tokens reservados durante el preentrenamiento.
- Licencia de los pesos CC0 1.0 (dominio público), pero el software incluido de Freedom LLM está bajo AGPL v3, lo que impone obligaciones de copyleft si se redistribuye modificado.
- No hay pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp u Ollama; requiere conversión manual.
- La prueba de humo de 34 prompts es demasiado pequeña para extraer conclusiones sobre capacidad o seguridad general.

## Enlaces

- [Hugging Face: Freedom-LLM/Pathfinder-500M-0.0.2](https://huggingface.co/Freedom-LLM/Pathfinder-500M-0.0.2)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
