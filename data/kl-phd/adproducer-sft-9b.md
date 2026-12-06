# KL-PHD/AdProducer-SFT-9B

## Resumen

AdProducer-SFT-9B es un ajuste fino de parámetros completos de Qwen3.5-9B, desarrollado por KL-PHD en el marco del trabajo *AdProducer: Towards Agentic Advertising Video Generation*. El modelo actúa como un agente intermedio que transforma un brief creativo breve en un storyboard visual fundamentado en el producto: descubre y verifica información real del producto, recupera referencias visuales oficiales y construye una secuencia de planos que destaca sus características definitorias. Un generador de vídeo congelado posterior convierte ese storyboard en vídeo.

La relevancia del modelo reside en su enfoque agéntico: en lugar de enviar el brief directamente al generador de vídeo, AdProducer mejora la precisión del producto (forma, colores, logotipo), la precisión informativa (datos y especificaciones en pantalla), la expresión de los puntos de venta, el diseño de planos y la calidad visual. Los storyboards generados son transferibles a otros generadores de vídeo sin reentrenamiento.

Este checkpoint es la fase de arranque supervisado (cold-start) que sirve de punto de partida para la etapa de RL que produjo AdProducer-RL-9B. Es un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen3.5, con 9B de parámetros nominales y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), vision tower congelado durante el ajuste |
| Parametros totales | 9B (nominales, según nombre y modelo base); el recuento de safetensors del repo (1.469.680) no es coherente con el tamaño del repo (18,8 GB) y probablemente refleja un error de metadatos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar; el repo solo publica el checkpoint en precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

AdProducer-SFT-9B es un ajuste fino de parámetros completos de Qwen3.5-9B con la torre de visión congelada. El entrenamiento se realizó con ms-swift sobre 3.710 trayectorias agénticas durante 2 épocas. El modelo base Qwen3.5 es un transformer multimodal de tipo image-text-to-text, por lo que el modelo hereda capacidad de procesar tanto texto como imágenes, necesaria para verificar referencias visuales del producto y construir el storyboard.

El entrenamiento se apoya en el dataset AdProducer/AdProducer-Train-Data y forma parte de un pipeline en dos fases: este checkpoint SFT sirve de arranque para la etapa de RL que genera AdProducer-RL-9B. La innovación principal no está en la arquitectura del modelo en sí, sino en el flujo agéntico que aprende: verificación de información del producto, recuperación de referencias visuales oficiales y diseño de storyboard plano a plano. El comando de entrenamiento y los datos están disponibles en `training/sft/` del repositorio de GitHub.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprensión de briefs creativos publicitarios y transformación en storyboards estructurados.
- Verificación de información de producto y recuperación de referencias visuales oficiales.
- Diseño de planos con foco en puntos de venta y precisión de producto (forma, colores, logotipo).
- Soporte de tool calling / function calling: implícito en el comportamiento agéntico descrito (descubrimiento y verificación de información), aunque no se detalla la interfaz exacta.
- Razonamiento multi-paso orientado a agentes (trayectorias agénticas de entrenamiento).
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Generación automática de storyboards publicitarios: el modelo recibe un brief breve y produce una secuencia de planos con referencias visuales verificadas, adecuado para equipos creativos que necesitan prototipar campañas rápidamente.
- Verificación de información de producto en campañas: el modelo descubre y contrasta especificaciones reales antes de incluirlas en el storyboard, reduciendo errores factuales en el material publicitario.
- Preproducción de vídeo publicitario: el storyboard generado se pasa a un generador de vídeo congelado, lo que permite separar la fase creativa de la fase de renderizado y reutilizar el mismo storyboard con distintos generadores.
- Automatización de pipelines creativos en agencias: integración como paso intermedio entre la recepción del brief y la generación de vídeo, con evaluación mediante AdCreation-Bench (305 briefs en ocho dominios).
- Investigación en agentes multimodales: el checkpoint SFT y su sucesor RL, junto con los datos y el código, permiten reproducir y extender el pipeline agéntico para otras tareas de generación visual.
- Evaluación comparativa de generadores de vídeo: al ser los storyboards transferibles sin reentrenamiento, el modelo sirve para comparar la calidad de distintos generadores de vídeo sobre una misma base creativa.
- Formación y experimentación académica: al ser un ajuste fino completo con licencia Apache 2.0 y datos publicados, es adecuado para estudiar el efecto del SFT frente al RL en tareas agénticas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona AdCreation-Bench (305 briefs publicitarios en ocho dominios) como benchmark asociado al trabajo, pero no se incluyen cifras numéricas de rendimiento en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 9B en precisión completa (fp16/bf16) se requiere aproximadamente 18-20 GB de VRAM, coherente con el tamaño del repo (18,8 GB); en cuantización de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar A100, H100 o RTX 4090 para precisión completa; GPU consumer de 24 GB o más para fp16.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización, pero no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); ms-swift para entrenamiento; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AdProducer-SFT-9B | 9B (nominal) | No disponible | Apache 2.0 | Agente de storyboard publicitario (SFT) |
| AdProducer-RL-9B | 9B (nominal) | No disponible | No disponible | Agente de storyboard publicitario (RL, sucesor) |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible | Modelo multimodal generalista |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y enfoque.

## Limitaciones y advertencias

- El recuento de parámetros en safetensors del repo (1.469.680) es incoherente con el tamaño del repo y con el nombre del modelo; conviene verificar los metadatos antes de confiar en ellos.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- No se publica la longitud de contexto, lo que dificulta planificar casos de uso con briefs o historiales largos.
- Riesgo de alucinación en la verificación de información de producto: aunque el modelo está entrenado para verificar datos, no se documentan mecanismos de garantía ni tasas de error.
- El modelo es un checkpoint intermedio (SFT) pensado como arranque para RL; su rendimiento final puede ser inferior al de AdProducer-RL-9B.
- Dependencia de un generador de vídeo externo congelado para producir el resultado final; el modelo por sí solo no genera vídeo.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de las referencias visuales recuperadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/KL-PHD/AdProducer-SFT-9B
- Modelo sucesor (RL): https://huggingface.co/AdProducer/AdProducer-RL-9B
- Página del proyecto: https://lky-ang.github.io/AdProducer-page/
- Código: https://github.com/lky-ang/AdProducer
- Paper: https://arxiv.org/abs/2611.31466
- Dataset: AdProducer/AdProducer-Train-Data (referenciado en la model card; sin URL directa en la información disponible)
