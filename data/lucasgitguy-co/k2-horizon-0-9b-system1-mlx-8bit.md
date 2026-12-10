# Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit

## Resumen

K2-Horizon-0.9B-System1-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo K2-Horizon-0.9B-System1, un fine-tune "System 1" (sin bloque de razonamiento previo) del modelo base IFM/K2-Horizon-0.9B. Lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse sobre Apple Silicon mediante la libreria mlx-lm. El modelo responde de forma directa en lugar de generar primero un bloque largo de razonamiento, lo que reduce la latencia percibida en aplicaciones conversacionales.

La arquitectura es de tipo Llama (transformer denso), con 1.078.285.824 parametros reales segun los safetensors del repositorio, y utiliza RoPE con escalado YaRN x16 a partir de un contexto original de 8K tokens. El repositorio ocupa aproximadamente 1,1 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia practica radica en que ofrece una cuantizacion de 8 bits con una divergencia KL muy baja respecto al modelo BF16 (KLD media de 0,0020 y 98,1% de coincidencia en el token mas probable), lo que la hace adecuada para desplegar el modelo en equipos de consumo Apple con una perdida de calidad minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (denso), RoPE con YaRN x16 |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8K original, extendido mediante YaRN x16 |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes 4 bits MLX, int8/int4 OpenVINO y GGUF (Q4_K_M estatico y dinamico) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con forma de Llama, lo que permite cargarlo con el tipo de modelo `llama` de mlx-lm. El contexto original es de 8K tokens y se extiende mediante escalado YaRN con factor x16. La variante System 1 es un fine-tune del modelo IFM/K2-Horizon-0.9B orientado a responder de inmediato sin generar primero un bloque de razonamiento extenso; la model card indica que el modo de razonamiento completo se puede reactivar pasando `reasoning_effort="high"` en la plantilla de chat.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card remite a la tarjeta del modelo base para el metodo y los resultados. La cuantizacion a 8 bits se valido comparando la divergencia KL frente al modelo BF16 sobre un conjunto de texto reservado (`calibration/heldout.txt`), con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens en total).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Respuesta directa sin bloque de razonamiento (modo System 1), con opcion de activar razonamiento completo mediante `reasoning_effort="high"`.
- Aritmetica basica y tareas de conocimiento general (la model card incluye el ejemplo "What is 17*23?").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento ampliado sugiere capacidad de cadenas de pensamiento, pero no se documenta.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo thinking opcional mediante etiquetas think gestionadas por la plantilla de chat.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm sobre Apple Silicon y responde de forma inmediata al no generar bloque de razonamiento, lo que lo hace adecuado para chat interactivo de baja latencia en un portatil.
- Clasificacion y respuesta a preguntas sencillas en el dispositivo: con 0,9B parametros y cuantizacion de 8 bits, cabe en memoria unificada modesta y permite procesar consultas sin conexion.
- Prototipado rapido de aplicaciones LLM: la API de mlx-lm (`load` y `generate`) facilita integrar el modelo en scripts Python para validar prompts y plantillas de chat antes de escalar a modelos mayores.
- Generacion de texto asistida en editores o herramientas de escritura: la baja divergencia KL respecto a BF16 (0,0020) garantiza que las respuestas mantengan la calidad del modelo original en tareas de redaccion breve.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye conjuntos de calibracion y scripts (`lm_kld.py`, `lvw-calibrate`) utiles para medir el impacto de distintas cuantizaciones en un modelo pequeno.
- Educacion e investigacion: sirve como ejemplo reproducible de fine-tune System 1 y de cuantizacion MLX 8 bits con metricas de divergencia documentadas, adecuado para practicas y experimentos academicos.
- Despliegue en entornos con CPU mediante las variantes OpenVINO int8/int4, cuando no hay GPU disponible y se acepta menor throughput (20,8 tok/s en int8 sobre el hardware de referencia).

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL frente al modelo BF16 (commit `ad93c2b`, ejecutado en PyTorch) sobre texto reservado, ademas de velocidad de generacion en un Apple M4 con 16 GB.

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit (este repo) | 0,0020 | 0,012 | 98,1% | 84,9 |
| MLX 4bit | 0,1586 | 1,142 | 82,5% | 133,4 |
| OpenVINO int8 (CPU) | 0,0049 | 0,027 | 96,0% | 20,8 |
| OpenVINO int4 (CPU) | 0,0929 | 0,726 | 86,1% | 17,4 |

Como referencia, la tabla GGUF medida sobre el mismo texto con llama.cpp reporta Q4_K_M con 0,0802 en modo estatico y 0,0161 en modo dinamico. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 1,1 GB; en MLX 8 bits se necesita aproximadamente 1,5-2 GB de memoria unificada para cargar pesos y trabajar con contexto moderado.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 8 GB de memoria unificada; las cifras de velocidad se midieron en un M4 con 16 GB.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no esta pensado para CUDA, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (libreria nativa), variantes OpenVINO para CPU y variantes GGUF para llama.cpp/Ollama (repositorios separados del mismo autor).
- Latencia y throughput: 84,9 tok/s en modo greedy con 128 tokens nuevos en un M4 de 16 GB; la variante 4 bits alcanza 133,4 tok/s a costa de mayor divergencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-MLX-8bit | 1,08B | 8K (YaRN x16) | 8 bits MLX | Apache-2.0 | Hugging Face |
| K2-Horizon-0.9B-System1 (BF16) | 1,08B | 8K (YaRN x16) | BF16 | Apache-2.0 | Hugging Face |
| K2-Horizon-0.9B-System1-GGUF | 1,08B | 8K (YaRN x16) | GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| IFM/K2-Horizon-0.9B (base) | 0,9B | 8K | BF16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Al tratarse de un modelo de 0,9B parametros, su capacidad de razonamiento complejo, conocimiento factual y codigo es limitada frente a modelos de mayor escala.
- Riesgo de alucinacion inherente a los modelos generativos pequenos; no se documentan mitigaciones especificas.
- El modo System 1 prioriza respuestas rapidas sobre razonamiento profundo; para tareas que requieran cadenas de pensamiento conviene activar `reasoning_effort="high"`.
- Idiomas soportados no documentados; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula (KLD 0,0020); la variante de 4 bits diverge de forma notable (KLD 0,1586) y no es recomendable para produccion sensible a la calidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base procede de IFM y conviene revisar su tarjeta para condiciones adicionales.
- El formato MLX limita el despliegue a hardware Apple; para otros entornos hay que recurrir a las variantes OpenVINO o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit
- Modelo base System 1 (BF16): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original IFM/K2-Horizon-0.9B: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
