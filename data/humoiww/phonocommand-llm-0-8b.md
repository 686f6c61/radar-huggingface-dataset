# humoiww/PhonoCommand-LLM-0.8B

## Resumen

PhonoCommand-LLM-0.8B es un adaptador LoRA (rango 16) más una cabeza de clasificación aprendida, construido sobre el modelo base Qwen/Qwen3.5-0.8B y publicado por el usuario humoiww. No es un modelo conversacional autónomo: su función concreta es doble. En un único paso forward por el backbone, clasifica si una expresión del usuario constituye un comando válido (sí/no) y ordena una lista de candidatos ya proporcionada por el sistema anfitrión, estructurada en los roles I/T/P. Está pensado para integrarse en un motor de voz y comandos nativo en Windows, donde el reconocimiento de voz produce texto ruidoso y el sistema necesita decidir qué intención ejecutar.

El modelo se distribuye como pesos de adaptador PEFT en safetensors junto con un fichero head.safetensors; el modelo base oficial debe descargarse por separado y fijarse al commit exacto indicado en upstream_lock.json. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0. Los idiomas declarados son inglés, chino mandarín y cantonés, lo que encaja con el caso de uso de comandos dictados en entornos multilingües.

Su relevancia actual es acotada pero clara: demuestra un patrón de despliegue de modelos pequeños y especializados (0,8B de parámetros) para tareas de enrutamiento y desambiguación de comandos en local, con latencia baja y sin dependencia de la nube. La model card insiste en que no debe usarse como generador autoregresivo genérico ni cargarse en Ollama, y que la ventana máxima de trabajo es de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA r16 y cabeza de clasificación/ranking aprendida |
| Parametros totales | No disponible (el adaptador y la cabeza se suman a los 0,8B del modelo base; el total exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens máximo |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors del adaptador; no se documentan cuantizaciones del conjunto) |
| Idiomas soportados | en, zh, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + head.safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (commit fijado en upstream_lock.json) |
| Libreria | peft |
| Pipeline declarado | text-classification |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 53 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 0,8B parámetros (Qwen3.5-0.8B) sobre el que se aplica un único adaptador LoRA de rango 16. Sobre la representación del backbone se monta una cabeza aprendida que resuelve dos tareas en un solo forward: clasificación binaria de comando (Y/N) y ranking de candidatos I/T/P suministrados en orden por el sistema anfitrión. La model card describe un diseño de layout de tokens y cabeza de decisión documentado en ALGORITHM.txt, e insiste en que el orden de los candidatos y su tokenización deben mantenerse inalterados.

No se publican detalles sobre el volumen de datos de entrenamiento, su composición ni si hubo RLHF o DPO; la información disponible solo menciona métricas de selección de checkpoint sobre conjuntos de validación. El checkpoint liberado es el step4400 (hereda el paso de continuación step0) y se distingue explícitamente del experimento step700. Existe además un checkpoint opcional de aclaración híbrida (step 1392) que usa la interfaz StreamingCommand H1 con candidatos híbridos incluidos. Una innovación destacable es el tratamiento interno de un valor "None" no resuelto, distinto de la cadena de negocio "none", lo que permite al sistema distinguir entre ausencia de decisión y un comando literal llamado none. También se documenta el uso de warm_lengths=() para SDPA en modo eager y las CUDA graphs como optimización opcional.

## Capacidades

- Clasificación binaria de comando: decide si una expresión del usuario es un comando válido (Y/N) en un único forward.
- Ranking de candidatos: ordena una lista ordenada de candidatos I/T/P proporcionada por la aplicación anfitriona.
- Distinción entre None interno no resuelto y la cadena de negocio "none".
- Procesamiento multilingüe en inglés, chino mandarín y cantonés, incluido cantonés natural y expresiones mixtas.
- Robustez ante reordenaciones de candidatos mixtos, según las métricas de validación reportadas.
- Integración nativa en Windows mediante el handoff documentado en WINDOWS_HANDOFF.txt.
- Modo de aclaración híbrida opcional mediante el checkpoint step 1392 y la interfaz StreamingCommand H1.
- No soporta generación de texto libre, tool calling genérico ni razonamiento multi-paso; la model card lo prohíbe explícitamente como modelo generativo.

## Casos de uso

- Enrutamiento de comandos por voz en Windows: el motor de reconocimiento de voz transcribe una frase y el modelo decide si es un comando y cuál de los candidatos de la taxonomía de la aplicación debe ejecutarse, con un solo forward y ventana de 512 tokens.
- Desambiguación de intenciones en asistentes de escritorio: ante una frase ambigua, el modelo ordena los candidatos I/T/P suministrados por la app, permitiendo al sistema elegir la mejor coincidencia sin invocar un LLM generativo mayor.
- Dictado de comandos en cantonés e inglés mezclados: gracias a sus métricas en cantonés natural (318/320) y expresiones mixtas (1193/1200), es adecuado para usuarios bilingües en entornos de productividad.
- Filtro de falsos positivos en pipelines de voz: la clasificación Y/N evita ejecutar acciones cuando la transcripción no corresponde a un comando, reduciendo activaciones erróneas en producción.
- Integración en aplicaciones de accesibilidad: permite controlar software de escritorio mediante voz con latencia baja en hardware consumer, al ser un adaptador de 0,1 GB sobre un base de 0,8B.
- Aclaración interactiva de comandos: con el checkpoint híbrido opcional, el sistema puede pedir confirmación o reformulación cuando el ranking no es concluyente, usando la interfaz StreamingCommand H1.
- Prototipado de taxonomías de comandos propias: el equipo puede sustituir las listas de candidatos del proyecto web original por la taxonomía real de su aplicación, manteniendo el orden y la tokenización.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Expresiones no vistas | 1651/1653 |
| Cantonés natural | 318/320 |
| Expresiones mixtas | 1193/1200 |
| Expresiones mixtas reordenadas | 1195/1200 |

Estas cifras son métricas de selección de checkpoint, no una prueba independiente en Windows ni en robot, y el autor no reclama una puntuación perfecta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un base de 0,8B más un adaptador LoRA y una cabeza, la inferencia en fp16 requiere aproximadamente 2 GB de VRAM, y en cuantización de 8 bits alrededor de 1 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU consumer con 4 GB o más debería ser suficiente para el base en fp16.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: carga mediante PEFT con el parser de reference_code.zip; se documenta SDPA en modo eager con warm_lengths=() y CUDA graphs como optimización opcional. No debe usarse con Ollama ni como generación autoregresiva.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoCommand-LLM-0.8B | ~0,8B + LoRA r16 | 512 tokens | Clasificación y ranking de comandos | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Generación general | No disponible en la información | Hugging Face |
| Modelos de clasificación de intenciones tipo BERT | ~0,1-0,3B | 512 tokens | Clasificación de intención | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es un modelo conversacional ni generativo: la model card prohíbe explícitamente su uso como generación autoregresiva genérica o en Ollama.
- Ventana máxima de 512 tokens, lo que limita la longitud de las expresiones y del contexto de candidatos.
- Requiere el commit exacto del modelo base indicado en upstream_lock.json; usar otra versión puede invalidar el adaptador.
- El orden y la tokenización de los candidatos deben mantenerse sin cambios; alterarlos degrada el ranking.
- No debe copiarse la taxonomía de comandos del proyecto web original: hay que suministrar la taxonomía real de la aplicación destino.
- Las métricas publicadas son de selección de checkpoint, no una validación independiente en Windows o robótica; no hay garantía de generalización fuera del dominio evaluado.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en expresiones fuera de distribución o con ruido de reconocimiento de voz.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- No se incluyen filas de dataset ni audio humano en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/humoiww/PhonoCommand-LLM-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- ALGORITHM.txt (en el repositorio): https://huggingface.co/humoiww/PhonoCommand-LLM-0.8B/blob/main/ALGORITHM.txt
- WINDOWS_HANDOFF.txt (en el repositorio): https://huggingface.co/humoiww/PhonoCommand-LLM-0.8B/blob/main/WINDOWS_HANDOFF.txt
- reference_code.zip (en el repositorio): https://huggingface.co/humoiww/PhonoCommand-LLM-0.8B/blob/main/reference_code.zip
- Checkpoint híbrido de aclaración: https://huggingface.co/humoiww/PhonoCommand-LLM-0.8B/tree/main/clarification-hybrid
