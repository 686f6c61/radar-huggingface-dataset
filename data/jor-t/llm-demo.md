# jor-t/llm-demo

## Resumen

`jor-t/llm-demo` es un repositorio de demostración publicado por el usuario jor-t que agrupa modelos Llama entrenados desde cero ("from-scratch") de tamaño muy reducido, junto con el código de entrenamiento, los datasets y utilidades de benchmarking. El modelo principal es `tiny5m`, con aproximadamente 5,9 millones de parámetros, y existe una variante aún más pequeña, `karbi1m`, de unos 1,1 millones de parámetros. Los metadatos del Hub indican 1.093.248 parámetros de pesos completos para el paquete, lo que corresponde a la variante Karbi.

El propósito del proyecto es didáctico y experimental: demostrar el ciclo completo de entrenamiento de un LLM (tokenizador, entrenamiento, cuantización a GGUF y despliegue con Ollama) sobre datasets pequeños, incluyendo inglés conversacional extraído de Twitter y texto en karbi (mjw), una lengua minoritaria de la India. No es un modelo orientado a producción ni a tareas generales de alta calidad.

Su relevancia actual es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de pipeline completo de LLM de bolsillo y como caso de estudio de entrenamiento en lenguas de bajos recursos. La licencia no está declarada en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), entrenado desde cero |
| Parametros totales | ~1,1 M (variante karbi1m); ~5,9 M (variante tiny5m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q8_0 (disponible para tiny5m); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, mjw (karbi) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El proyecto implementa modelos Llama tiny entrenados desde cero mediante un trainer modular propio denominado "Tiny LLM Trainer v5.2", pensado para ejecutarse en celdas de Kaggle. La arquitectura es un transformer decoder-only estándar de tipo Llama, sin innovaciones técnicas destacables documentadas (no se mencionan decodificación especulativa, atención lineal ni mecanismos híbridos).

Los datos de entrenamiento provienen de dos fuentes: por un lado, conversaciones en inglés extraídas de Twitter (`twitter_chat_113000.txt` y `twitter_chat_115000.txt`, con mensajes separados por líneas y conversaciones por líneas en blanco); por otro, texto en karbi (mjw) procedente del repositorio `jor-t/datasets`, con unas 550.000 palabras únicas, mayoritariamente de noticias. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El repositorio incluye además un script de fine-tuning LoRA sobre SmolLM2-360M-Instruct para karbi, que es un componente separado del modelo principal.

## Capacidades

- Generación de texto autoregresiva básica en inglés y karbi (mjw).
- Conversación de un solo turno o multi-turno muy limitada, condicionada por el tamaño extremadamente reducido del modelo.
- Capacidad de razonamiento, matemáticas y código: no documentada y previsiblemente muy limitada por el tamaño.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés y karbi según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).

## Casos de uso

- Demostración educativa de entrenamiento de un LLM desde cero: el repositorio incluye el trainer completo y los datasets, por lo que se puede reproducir el pipeline íntegro en Kaggle para aprender las etapas de tokenización, entrenamiento y cuantización.
- Pruebas de despliegue con Ollama y llama.cpp: el paquete incluye un `Modelfile` de Ollama y binarios precompilados de llama.cpp para CUDA (T4, sm75), lo que permite validar flujos de cuantización GGUF y servido local en entornos de laboratorio.
- Experimentos de modelado de lenguas de bajos recursos: la variante `karbi1m` permite estudiar el comportamiento de modelos minúsculos sobre karbi (mjw) con un corpus de unas 550.000 palabras, como línea base para comparar con modelos mayores o con el fine-tuning LoRA incluido.
- Benchmarking de rendimiento en GPU: el script `llm_bench.py` y los binarios de llama.cpp permiten medir velocidad de inferencia y throughput en GPUs T4 de Kaggle, útil para caracterizar el coste de modelos tiny.
- Prototipado de pipelines de generación de texto con la librería `transformers`: al estar en formato safetensors y con pipeline `text-generation`, se puede cargar directamente para pruebas de integración de código.
- Docencia y talleres sobre LLM: el conjunto de carpetas con README propios (datasets, models, training, fine-tuning, misc, bin) lo convierte en material de referencia para explicar la estructura de un proyecto de LLM de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el caso de `karbi1m` y en torno a 1 GB o menos para `tiny5m` en cuantización q8_0; no hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el proyecto incluye binarios de llama.cpp compilados para CUDA sm75 (T4), lo que indica que se ha probado en NVIDIA T4 de Kaggle.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090), así como en CPU.
- Opciones de despliegue: llama.cpp (binarios incluidos para bench, completion, cli, server y quantize), Ollama (Modelfile incluido), y la librería `transformers` con safetensors.
- Latencia y throughput estimados: no disponibles; el script `llm_bench.py` permite medirlos, pero no se publican resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| jor-t/llm-demo (tiny5m) | ~5,9 M | no disponible | en, mjw | no disponible | safetensors, GGUF |
| jor-t/llm-demo (karbi1m) | ~1,1 M | no disponible | en, mjw | no disponible | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | multilingüe (no detallado) | no disponible en esta ficha | safetensors |
| Llama 3.2 1B | ~1,2 B | no disponible en esta ficha | multilingüe | licencia Llama (no verificada en esta ficha) | safetensors, GGUF |

La comparativa se limita a referencias de tamaño; no se dispone de datos de benchmarks del modelo analizado para establecer comparaciones de calidad. Los modelos de la tabla son alternativas de la misma categoría (modelos pequeños de generación de texto) pero de escala superior, salvo `karbi1m`, que es dos órdenes de magnitud menor que SmolLM2-360M.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (entre 1,1 M y 5,9 M de parámetros): la calidad de generación será muy baja y no es apta para tareas de producción reales.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo.
- Longitud de contexto no documentada; previsiblemente muy corta.
- Sesgos conocidos: no documentados, pero el corpus de Twitter en inglés y noticias en karbi introduce sesgos de dominio y de registro.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier uso fuera de experimentación.
- El repositorio mezcla múltiples componentes (trainer, datasets, modelos, fine-tuning LoRA sobre SmolLM2-360M-Instruct, binarios de llama.cpp); hay que distinguir qué parte corresponde al modelo `llm-demo` y qué parte son utilidades o modelos separados.
- Los binarios precompilados de llama.cpp están orientados a CUDA sm75 (T4) y pueden no funcionar en otras arquitecturas sin recompilar.
- Número de descargas muy bajo (7) y sin likes: proyecto sin validación comunitaria.
- Fecha de creación en 2026 en los metadatos del Hub: conviene verificar la vigencia y el estado del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jor-t/llm-demo
- Repositorio de datasets del autor (karbi): https://huggingface.co/jor-t/datasets
- Otros enlaces (paper, blog, demo): no disponibles en la información proporcionada.
