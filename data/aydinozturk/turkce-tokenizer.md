# aydinozturk/turkce-tokenizer

## Resumen

Ek-52K Türkçe 11M es un modelo de lenguaje causal turco entrenado desde cero por Aydın Öztürk, publicado bajo el identificador `aydinozturk/turkce-tokenizer`. El repositorio reúne un tokenizador propio denominado Ek-52K, código en MLX, 18 checkpoints experimentales y los resultados de evaluación, siendo el checkpoint principal `lm/runs/corpus-ek-73`. El modelo está pensado para experimentación en lengua turca, especialmente en el tratamiento morfológico de raíces y sufijos.

La arquitectura es un transformer causal compacto de 10.985.600 parámetros con 5 capas, 4 cabezas de atención, RoPE, RMSNorm y SwiGLU. La longitud de contexto es de 256 tokens y el entrenamiento procesó 44.711.936 tokens objetivo a partir de unos 217 millones de caracteres turcos procedentes de Wikipedia, web, noticias y UD Turkish BOUN.

Su relevancia radica en que permite evaluar de forma reproducible el impacto de un tokenizador orientado a la morfología turca (Ek-52K) frente a BPE estándar, con métricas públicas de bits per byte (BPB) y releases de pesos en safetensors para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (5 capas, 4 cabezas, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 10.985.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT (pesos y código propio); lista de lemas derivada de BOUN bajo CC BY-SA 4.0 |
| Formato de pesos | safetensors (cargador MLX propio) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 5 capas y 4 cabezas de atención con embeddings rotatorios (RoPE), normalización RMSNorm y capa feed-forward SwiGLU. El vocabulario es distinto de un BPE convencional: el tokenizador Ek-52K integra información de raíces y sufijos del turco, mientras que la variante Min desactiva esas preferencias morfológicas y comparte el mismo vocabulario.

El entrenamiento se realizó desde cero sobre aproximadamente 217 millones de caracteres turcos y 44.711.936 tokens objetivo, combinando corpus de Wikipedia, web turca, noticias y el treebank UD Turkish BOUN. El repositorio incluye 18 directorios independientes: `corpus-*` corresponden a entrenamientos largos, `pilot-*` a comparaciones con 8.192.000 tokens objetivo y `repeat-*` a repeticiones con inicializaciones distintas. No se menciona RLHF ni DPO; el modelo no pasó por ajuste de instrucciones ni tiene plantilla de chat. En la evaluación de 4.897 registros con cinco dominios equiponderados, Ek-52K obtuvo 1,8140 BPB frente a 1,8293 BPB de BPE estándar, lo que supone un 0,83 % menos de loss. El uso de memoria local durante el entrenamiento redujo adicionalmente un 10,01 % el loss, pero bajó los aciertos en el test de concordancia de persona de 201/256 a 183/256.

## Capacidades

- Generación de texto en turco en modo de continuidad pura (texto de entrada seguido de continuación).
- Modelado de lenguaje y puntuación comparativa mediante los scripts `score.py` y `evaluate.py`, con métrica BPB.
- Evaluación morfológica de formas turcas con raíces y sufijos mediante el tokenizador Ek-52K.
- Experimentación con memoria local de entrenamiento (no distribuida) para reducir loss en la predicción de tokens.
- Inferencia en Apple Silicon mediante el cargador MLX propio.
- No dispone de chat template, ajuste de instrucciones, tool calling, capacidades de visión ni audio.

## Casos de uso

- Evaluación comparativa de tokenizadores turcos: usar `score.py` y `evaluate.py` para medir BPB de Ek-52K frente a BPE estándar y Min sobre un corpus turco de 4.897 registros.
- Investigación morfológica: comprobar cómo las preferencias de raíz y sufijo del tokenizador turco influyen en la pérdida sobre palabras aglutinantes.
- Estudio de memoria local en entrenamiento: reproducir los experimentos `corpus-*` con el módulo de memoria para medir su efecto en loss y en la concordancia de persona.
- Prototipado de infraestructura MLX: validar el cargador `lm/net.py` y el verificador `verify.py` antes de portar modelos mayores a Apple Silicon.
- Completado de texto de ventana corta en lengua turca para experimentos de laboratorio, siempre por debajo de 256 tokens.
- Auditoría de reproducibilidad: verificar los pesos con el SHA-256 publicado y reproducir las 18 ejecuciones de `corpus-`, `pilot-` y `repeat-`.
- Análisis de datos de morfología turca en pipelines de NLP que necesiten un tokenizador entrenado específicamente sobre Wikipedia y prensa turca.

## Benchmarks y rendimiento

Resultados publicados en la model card: BPB medio sobre 4.897 registros, cinco dominios equiponderados (menor es mejor).

| Modelo | BPB (solo modelo) | BPB (modelo + memoria local) |
|---|---:|---:|
| Ek-52K | 1,8140 | 1,6325 |
| Min | 1,8121 | 1,6344 |
| BPE estándar | 1,8293 | 1,6388 |

Test de concordancia de persona con memoria local: 201/256 aciertos sin memoria, 183/256 con memoria. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de unos 11 millones de parámetros, el modelo cabe fácilmente en menos de 1 GB en precisión de entrenamiento y en torno a 100-200 MB cuantizado a 8 o 4 bits; los pesos ocupan una fracción del repositorio de 0,8 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el uso de MLX; también puede ejecutarse en CPU o en GPUs convencionales tras portar el código a PyTorch, aunque el repositorio solo incluye cargador MLX.
- Cabe en GPUs de consumo: sí, con cualquier GPU de 2 GB o más de VRAM; incluso se ejecuta en CPU.
- Opciones de despliegue: MLX nativo (script `lm/generate.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La ventana de contexto de 256 tokens limita cargas por debajo de ese umbral.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB en corpus turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ek-52K Türkçe 11M | 10.985.600 | 256 | 1,8140 | MIT | safetensors, MLX |
| Min | 10.985.600 | 256 | 1,8121 | MIT | safetensors, MLX |
| BPE estándar | 10.985.600 | 256 | 1,8293 | MIT | safetensors, MLX |

Los tres modelos comparados son variantes del mismo proyecto. No se han publicado comparaciones con modelos externos en la información disponible.

## Limitaciones y advertencias

- No ha recibido ajuste de instrucciones ni plantilla de chat: solo admite continuidad de texto y puntuación, no preguntas y respuestas ni conversación.
- Ventana de contexto de 256 tokens: el texto más largo se recorta.
- Puede generar información falsa, sesgos y fragmentos literales de los textos de entrenamiento.
- Los pesos distribuidos no incluyen la memoria de entrenamiento; reproducir los experimentos con memoria local requiere una copia completa del proyecto, y los archivos de memoria no se comparten porque permiten reconstruir el corpus.
- La licencia MIT cubre código y pesos propios; la lista de lemas derivada del treebank BOUN queda bajo CC BY-SA 4.0, con implicaciones de atribución y compartición.
- Diseñado para investigación y comparación de tokenizadores, no para producción en tareas de usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/aydinozturk/turkce-tokenizer
- GitHub: https://github.com/aydinozturk/turkce-tokenizer
- Deney raporu (informe experimental): https://github.com/aydinozturk/turkce-tokenizer/blob/main/lm/README.md
- Tokenizer Ek-52K: https://github.com/aydinozturk/turkce-tokenizer/blob/main/TOKENIZER.md
- Pesos principales: https://huggingface.co/aydinozturk/turkce-tokenizer/blob/main/lm/runs/corpus-ek-73/model.safetensors
- Atribuciones y terceros: https://huggingface.co/aydinozturk/turkce-tokenizer/blob/main/NOTICE.md
- Licencia MIT: https://huggingface.co/aydinozturk/turkce-tokenizer/blob/main/LICENSE
- Dataset UD Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN/tree/r2.16
