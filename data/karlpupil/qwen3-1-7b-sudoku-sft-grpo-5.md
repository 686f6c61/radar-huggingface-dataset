# karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-5

## Resumen

karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-5 es un ajuste fino del modelo Qwen3 de 1.700 millones de parametros, desarrollado por el usuario karlpupil sobre su propio checkpoint previo karlpupil/Qwen3-1.7B-Sudoku-SFT. Se trata de un modelo de generacion de texto orientado a conversacion, entrenado mediante GRPO, la tecnica de aprendizaje por refuerzo con recompensas verificables presentada en DeepSeekMath, y disponible en formato transformers/safetensors con compatibilidad con text-generation-inference y endpoints.

El modelo resuelve un problema acotado: el ajuste fino de un modelo pequeno de la familia Qwen3 para tareas de razonamiento estructurado vinculadas a Sudoku, partiendo de un SFT (supervised fine-tuning) previo y aplicando despues refuerzo con GRPO. Con 1.720.574.976 parametros de peso y un repositorio de 6,9 GB, esta pensado para experimentacion y despliegue ligero en GPU de consumo, no para uso generalista de produccion.

Su relevancia actual radica en que ejemplifica el flujo moderno de entrenamiento de modelos pequenos con TRL y GRPO sobre una base Qwen3, mostrando una receta reproducible para tareas de razonamiento que puedan evaluarse con recompensas programaticas. No obstante, la documentacion publicada es minima: no se detallan hiperparametros de entrenamiento, datos, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (no se detallan configuraciones especificas) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card declara unicamente "licence: license" sin especificar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen3, con 1,72 mil millones de parametros, el tamano pequeno de esa familia. El checkpoint publicado es el resultado de dos etapas sucesivas: primero un ajuste supervisado sobre el modelo base Qwen3-1.7B, que dio lugar a karlpupil/Qwen3-1.7B-Sudoku-SFT, y despues una etapa de aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), aplicada con TRL 1.20.0, Transformers 5.25.1, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3.

GRPO es la metodologia descrita en el articulo DeepSeekMath (arXiv:2402.03300), en la que un modelo de recompensa o una funcion de recompensa verificable evalua grupos de respuestas generadas para la misma pregunta y se normaliza la ventaja dentro del grupo, evitando la necesidad de un critic separado. En el contexto de un modelo orientado a Sudoku, esta etapa de refuerzo esta pensada para mejorar la correccion de las soluciones generadas. La model card no aporta descripcion del dataset de entrenamiento, numero de tokens, composicion de la muestra, funciones de recompensa concretas ni hiperparametros. Tampoco se documenta si se aplico alguna tecnica de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de chat de Qwen3 (se muestra en la model card un ejemplo de pipeline con lista de mensajes con roles user y content).
- Razonamiento estructurado y resolucion de tareas del tipo Sudoku, que es el proposito declarado del ajuste fino.
- Razonamiento en modo "thinking": la familia Qwen3 admite este comportamiento, aunque la model card de este checkpoint no documenta su activacion ni si usaba etiquetas think durante el entrenamiento.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles; el modelo es unicamente de texto.

## Casos de uso

- Experimentacion en refuerzo con recompensas verificables: el checkpoint sirve como referencia y punto de partida para reproducir el pipeline TRL + GRPO sobre Qwen3-1.7B con un entorno de recompensa para Sudoku, comparando el comportamiento frente al checkpoint SFT previo.
- Evaluacion de razonamiento estructurado en modelos pequenos: util para medir si un ajuste fino de 1,7 B con GRPO puede superar el rendimiento de su etapa SFT en tareas de razonamiento con verificacion automatica, con el coste minimo de inferencia de un modelo de este tamano.
- Generacion de soluciones y explicaciones de Sudoku en herramientas educativas: dado un tablero en texto, el modelo puede intentar resolverlo o plantear pasos intermedios, sirviendo de base para demos de asistencia logica.
- Punto de partida para otros ajustes fino con GRPO en dominios verifica­bles: su receta (SFT + GRPO sobre un Qwen3 de 1,7 B) se puede trasladar a tareas como aritmetica, programacion o rompecabezas logicos con funciones de recompensa propias.
- Investigacion sobre GRPO y estabilidad del entrenamiento: el checkpoint permite analizar la deriva del modelo respecto a la etapa SFT, repeticiones, colapso de respuestas y degeneracion del formato, temas habituales en esta tecnica.
- Despliegue local de bajo coste en GPU de consumo para prototipos de chat o tareas acotadas de razonamiento, gracias a que un modelo de 1,7 B se ejecuta en tarjetas de 8-16 GB en cuantizacion reducida.
- Pruebas de integracion en entornos compatibles con text-generation-inference y endpoints, ya que el repositorio esta etiquetado como endpoints_compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de acierto en Sudoku, ni evaluaciones de MMLU, HumanEval, GSM8K u otras. El unico dato objetivo del repositorio es el tamano: 1.720.574.976 parametros y 6,9 GB de ficheros de peso, ademas de 0 descargas y 0 likes en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en bf16/fp16 ocupan aproximadamente 3,4 GB (1,72 mil millones de parametros a 2 bytes). En cuantizacion de 8 bits puede bajar a unos 2 GB y en 4 bits a alrededor de 1-1,5 GB. Con cache KV, el consumo total en bf16 se situa tipicamente entre 4 y 6 GB según longitud de contexto y batch, sin que el autor publique cifras.
- GPU recomendadas: para bf16 sin cuantizar, tarjetas de 8 GB o superiores (RTX 3070/4060 Ti 8 GB, RTX 4090, L40S, A100, H100). En cuantizacion 4 bits es viable en GPU de 6-8 GB. En CPU es posible pero lento.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB holgadamente en bf16 y en tarjetas de 6-8 GB con cuantizacion. La model card usa device_map="auto" en el ejemplo con pipeline, lo que facilita el reparto automatico.
- Opciones de despliegue: transformers (pipeline o genracion directa), text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio. No se publican ficheros GGUF, por lo que llama.cpp y Ollama requeririan conversion previa. vLLM es viable con pesos safetensors si la version soporta Qwen3.
- Latencia y throughput estimados: no disponibles. Con 1,72 mil millones de parametros, en una GPU consumer moderna se espera una generacion de decenas de tokens por segundo en bf16, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-5 | 1,72 mil millones | No disponible | SFT + GRPO para Sudoku sobre Qwen3 | No disponible | Hub, safetensors |
| karlpupil/Qwen3-1.7B-Sudoku-SFT | No disponible | No disponible | SFT sobre Qwen3 para Sudoku | No disponible | Hub |
| Qwen3-1.7B (modelo base de la familia) | 1,72 mil millones | No disponible en esta ficha | Modelo generalista Qwen3 | No disponible en esta ficha | Hub |
| Modelos Qwen3 de mayor tamano (p. ej. variantes 4B/8B) | Mayores | No disponible en esta ficha | Generalistas | No disponible | Hub |

La comparacion de rendimiento con alternativas no puede establecerse porque no existen datos de evaluacion publicados para este checkpoint. El modelo base Qwen3-1.7B y el checkpoint SFT son las referencias naturales, y cualquier otro modelo de la misma categoria (pequenos modelos de razonamiento con GRPO) resulta no disponible como termino de comparacion con cifras.

## Limitaciones y advertencias

- Ausencia total de datos de evaluacion: no hay cifras de acierto en Sudoku ni en benchmarks generales, por lo que el rendimiento real del ajuste GRPO no esta verificado.
- Sesgos conocidos: no se documentan. Al derivar de Qwen3-1.7B hereda los sesgos del modelo base y los de los datos usados en SFT, que no se describen.
- Riesgo de alucinacion: presente y relevante en tareas de Sudoku, donde una solucion incorrecta puede presentarse con formato plausible; no hay filtro documentado ni garantia de soluciones validas.
- Limitaciones de contexto: la longitud de contexto no esta documentada en esta informacion, y el ejemplo de la model card limita max_new_tokens a 128, lo que sugiere uso para respuestas cortas.
- Idiomas: no se especifican; no se garantiza funcionamiento en castellano ni en otros idiomas distintos del que probablemente domine el entrenamiento.
- Licencia: la model card declara "licence: license" sin identificar una licencia concreta, por lo que el uso comercial no puede darse por permitido ni por prohibido; es necesario contactar con el autor.
- Entrenamiento poco documentado: faltan hiperparametros, datos, funcion de recompensa y curva de entrenamiento; el sufijo "grpo-5" sugiere una iteracion pero no se explica.
- Caracter experimental: 0 descargas y 0 likes, repositorio de autor individual sin soporte documentado; no recomendable como base de produccion sin evaluacion propia.
- Tarea muy especifica: un ajuste orientado a Sudoku puede degradar el comportamiento conversacional general del Qwen3 base fuera de ese dominio.

## Enlaces

- [Hugging Face: karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-5](https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-5)
- [Hugging Face: karlpupil/Qwen3-1.7B-Sudoku-SFT (modelo base)](https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT)
- [Articulo DeepSeekMath (arXiv:2402.03300)](https://arxiv.org/abs/2402.03300)
- [Pagina del paper en Hugging Face](https://huggingface.co/papers/2402.03300)
- [Repositorio TRL](https://github.com/huggingface/trl)
