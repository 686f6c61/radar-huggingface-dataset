# Faiboi/small-brain-big-reasoning

## Resumen

Small Brain, Big Reasoning (team Zentrixx) es un paquete de pesos publicado en Hugging Face por el usuario Faiboi que combina una copia sin modificar de Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, Apache 2.0) con un adaptador LoRA de rango 16 entrenado por el equipo. El repositorio suma 1.738.007.552 parametros en total y esta pensado como `--weights-dir` del script `solve.py` de su repositorio de codigo, orientado a resolver pruebas de razonamiento tipo puzzle.

El modelo base Qwen3-1.7B es un transformer denso causal de 1,7 mil millones de parametros con soporte de etiquetas think, mientras que el adaptador anade aproximadamente 0,0017 B de parametros entrenables. Segun la model card, en su propio test de 600 puzzles el sistema puntua 0,691 en el objetivo oficial frente a 0,377 del modelo base sin entrenar con una sola respuesta.

Su relevancia es acotada: se trata de una entrada de competicion ("Innov-AI-tion") sin descargas ni likes, con una model card minima y sin evaluacion independiente. Aun asi es un caso practico de fine-tuning con LoRA sobre un modelo pequeno con capacidad de razonamiento explicito, y la publicacion incluye hashes SHA-256 de los tres ficheros safetensors para verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con adaptador LoRA de rango 16 |
| Parametros totales | 1.738.007.552 (base y adaptador sumados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-1.7B declara 32 768 tokens de contexto nativo, dato no incluido en la model card del adaptador) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded en 2 ficheros para el base y 1 para el adaptador) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: empaqueta Qwen3-1.7B como base congelada (`base/model-00001-of-00002.safetensors` y `base/model-00002-of-00002.safetensors`) mas un adaptador LoRA de rango 16 (`adapter/adapter_model.safetensors`). El modelo base Qwen3-1.7B es un transformer denso con atencion causal estandar y modo de razonamiento activable mediante etiquetas think; la model card no detalla la configuracion exacta de capas ni de cabezas.

El entrenamiento del adaptador se presenta como parte de una participacion en el certamen Innov-AI-tion y se evalua con `solve.py` sobre ficheros JSONL de entrada. La unica metrica publicada es la puntuacion en el objetivo oficial sobre un conjunto propio de 600 puzzles: 0,691 para el sistema con adaptador frente a 0,377 para el modelo base sin entrenar con una unica respuesta. No se indican el numero de tokens de entrenamiento, la composicion del dataset, el metodo de optimizacion ni si se aplico RLHF o DPO. Los hashes SHA-256 publicados permiten reproducir y verificar la integridad de los tres ficheros safetensors.

## Capacidades

- Generacion de texto autoregresiva en ingles como capacidad principal heredada de Qwen3-1.7B.
- Razonamiento explicito en varios pasos mediante etiquetas think (modo de pensamiento del modelo base).
- Resolucion de puzzles y problemas de razonamiento estructurado, objetivo para el que se entreno el adaptador LoRA.
- Soporte de tool calling y function calling: heredado del modelo base, no verificada especificamente en el adaptador.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en` de la model card.
- Capacidades de vision o audio: no disponibles.
- Integracion como `--weights-dir` de un script de resolucion propio (`solve.py`), no como modelo conversacional generico.

## Casos de uso

- Resolucion de puzzles y problemas de razonamiento logico en lotes: el adaptador se ha entrenado especificamente para maximizar la metrica del objetivo oficial en un formato de entrada JSONL, por lo que es directamente aplicable a pipelines de evaluacion de razonamiento por lotes.
- Evaluacion comparativa de tecnicas de fine-tuning: al publicar base sin modificar y adaptador por separado, sirve para reproducir el efecto exacto de un LoRA de rango 16 sobre Qwen3-1.7B con los hashes verificables.
- Prototipado en entornos con recursos muy limitados: con 1,7 B de parametros el modelo se ejecuta en GPU de consumo y permite iterar sobre tareas de razonamiento sin infraestructura de gran escala.
- Filtrado y pre-clasificacion de respuestas candidatas: dado que la puntuacion de la metrica oficial se calcula por comparacion de respuestas, el modelo puede usarse para generar varias respuestas y seleccionar la mas coherente en tareas de logica.
- Demo y material docente sobre adaptacion de modelos de razonamiento: la separacion base/adaptador y la metrica publicada (0,691 frente a 0,377) funcionan como caso de estudio concreto de la ganancia obtenida con un adaptador pequeno.
- Generacion de explicaciones de cadena de pensamiento en ingles para conjuntos de datos academicos: las etiquetas think del modelo base permiten trazar el razonamiento intermedio, aun sin garantia de correccion.

## Benchmarks y rendimiento

| Evaluacion | Small Brain, Big Reasoning (base + LoRA) | Qwen3-1.7B base (una respuesta) |
|---|---|---|
| Test propio de 600 puzzles, metrica objetivo oficial | 0,691 | 0,377 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandares. La unica comparacion es la anterior, sobre un conjunto de evaluacion propio del equipo, sin documentacion del metodo de puntuacion.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,5 GB solo para pesos (1,7 B de parametros), unos 4-5 GB contando cache KV y overhead segun la longitud de contexto efectiva.
- VRAM estimada en cuantizacion 4 bits (GGUF o AWQ): del orden de 1,5-2 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090) es suficiente en bf16; en ambito de servidor, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 8 GB o superiores.
- Opciones de despliegue: el paquete se distribuye como base mas adaptador LoRA, por lo que requiere cargar el safetensors del base, fusionar el adaptador (o usar un servidor que soporte LoRA, como vLLM o TGI) y ejecutar `solve.py`; para conversacion generica puede exportarse a GGUF y usarse con llama.cpp u Ollama, aunque no hay conversiones oficiales publicadas.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Small Brain, Big Reasoning | 1,7 B (base + LoRA r14/r16) | No disponible en la model card | Razonamiento en puzzles; 0,691 en test propio | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-1.7B (modelo base) | 1,7 B | 32 768 tokens (nativo) | Razonamiento general con etiquetas think | Apache 2.0 | Publicado por Qwen, ampliamente usado |
| Qwen3-4B | 4 B | 32 768 tokens (nativo) | Mejor rendimiento general y de razonamiento | Apache 2.0 | Publicado por Qwen |
| Nota: no se han identificado en la informacion disponible otras alternativas especificas de razonamiento con adaptadores LoRA comparables; los modelos Qwen3-0.6B y Qwen3-8B peden ser alternativas del mismo linaje. | | | | | |

## Limitaciones y advertencias

- Evaluacion exclusivamente autoinformada sobre un conjunto propio de 600 puzzles; no hay validacion independiente ni resultados estandar (MMLU, GSM8K, HumanEval).
- La model card no documenta el dataset de entrenamiento, el numero de pasos, la hiperparametrizacion ni el metodo de optimizacion, lo que impide evaluar riesgos de sobreajuste al formato de la competicion.
- Idioma: solo ingles (`language: en`); el comportamiento en castellano u otros idiomas no esta caracterizado.
- Sesgos conocidos: no disponibles; al derivar de Qwen3-1.7B hereda los sesgos del modelo base, pero no se documentan analisis.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 1,7 B; la generacion de cadenas de razonamiento con etiquetas think no garantiza la correccion del resultado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y aviso de cambios; el adaptador parece cubierto por la misma licencia declarada, pero no hay declaracion explicita separada de derechos sobre el adaptador.
- Uso en produccion: el paquete esta disenado como entrada de un script concreto (`solve.py`) y un formato JSONL especifico; no es un modelo conversacional listo para usar sin integrarlo manualmente.
- Advertencia de integridad: verificar los SHA-256 antes de desplegar, pues el repo tiene 4,1 GB y el autor es una cuenta sin historial publico (0 descargas, 0 likes).
- No se publican pesos cuantizados ni perfil de latencia; las estimaciones de VRAM son teoricas a partir del numero de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faiboi/small-brain-big-reasoning
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` referenciada en la model card)
- Repositorio de codigo (`solve.py`): no disponible el URL en la informacion proporcionada
- Paper o blog tecnico del entrenamiento: no disponible
- Demo: no disponible
