# maaz-319/motifforge-qwen3-1.7b

## Resumen
MotifForge es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario maaz-319, especializado en la generación de graficos vectoriales SVG a partir de descripciones textuales breves. El modelo convierte un brief corto, como "un patron de lunares con puntos coral sobre fondo marfil", en un unico documento SVG editable, autocontenido y escalable a cualquier tamano de impresion. Esta orientado al sector textil y de artes graficas, donde el arte vectorial es un requisito tecnico para serigrafia, sublimacion y gran formato.

El modelo se entrena mediante QLoRA de 4 bits sobre Qwen3-1.7B (1.720.574.976 parametros) y se distribuye como adaptador PEFT en safetensors, ademas de una cuantizacion GGUF Q4_K_M de 1,11 GB lista para Ollama. Su propuesta de valor es la ejecucion en CPU: segun la model card, funciona en un portatil sin GPU a 9-10 tokens por segundo, lo que elimina la dependencia de cloud o hardware especializado para pequenos talleres de impresion.

La relevancia actual radica en que la mayoria de generadores de imagen producen PNG que se pixelan al ampliar, y el trazado de esos PNG genera rutas ruidosas dificiles de editar. MotifForge genera SVG directamente, con formas compactas y editables en Inkscape o Illustrator, y esta ajustado para respetar los colores del brief y devolver siempre un SVG completo y valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el runtime Ollama; 2.048 durante el entrenamiento |
| Tipos de cuantizacion | Q4_K_M GGUF (1,11 GB); adaptador LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |
| Modelo base | Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Metodo de ajuste | QLoRA 4 bits, rank 32, alpha 64 |
| Dataset de entrenamiento | D-mix (2.200 filas de entrenamiento, 200 de validacion) |
| Libreria | peft |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta con QLoRA de 4 bits usando Unsloth y el `SFTTrainer` de TRL. La configuracion del adaptador es rank 32, alpha 64, aplicado a todas las proyecciones de atencion y MLP, con learning rate 2e-4, 2 epocas, batch 1 con acumulacion de gradiente 8, warmup del 10 por ciento, AdamW de 8 bits, semilla 42 y contexto de 2.048 tokens. El entrenamiento se ejecuto en una unica Tesla T4 de 16 GB en Kaggle, con un pico de VRAM de 4,65 GiB y un tiempo total de 29,6 minutos (550 pasos de optimizador). La perdida media de entrenamiento fue 0,53, y la de validacion 0,389 tras la primera epoca y 0,371 tras la segunda. Se uso la plantilla de chat de Qwen3 en modo no-thinking.

El dataset "D-mix" combina dos fuentes. Por un lado, 1.000 filas del subset captioned de SVG-Stack (JackertheHacker/svg-stack-qwen-captioned-subset, derivado de StarVector), filtradas con el criterio "C-strict": sin comentarios, metadatos, markup de editor, titulos ni descripciones; `currentColor` sustituido por negro; decimales largos redondeados; SVG de como maximo 1.000 tokens; captions de al menos 100 caracteres; y sin texto, imagen, script ni referencias externas. Por otro lado, 1.200 filas originales generadas por codigo (licencia MIT) con formas simples en colores y fondos nombrados, disenadas para ensenar nombres de color y SVGs cortos y cerrados. La particion se hace por combinacion de (forma, color, fondo), de modo que las combinaciones de evaluacion nunca aparecen en entrenamiento. Las filas tienen una mediana de unos 367 tokens de chat.

## Capacidades
- Generacion de SVG a partir de descripciones textuales breves, con un unico documento autocontenido por respuesta.
- Fidelidad al brief en colores y composicion: segun la model card, la coincidencia de color sube de 0,798 en el modelo base a 0,933 en el ajustado sobre briefs de proyecto.
- Produccion de SVG validos y completos: 100 por ciento de SVG validos y terminados en el conjunto de briefs de proyecto, frente al 95 por ciento del base.
- Generacion de motivos textiles, iconos y logos simples, con formas geometricas editables.
- Salida compatible con editores vectoriales como Inkscape o Illustrator, editable forma por forma y escalable a cualquier tamano de impresion.
- Ejecucion en CPU sin GPU mediante Ollama, con un rendimiento de 9-10 tokens por segundo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Diseno de estampados textiles: un disenador describe un motivo repetible ("teselas de lunares coral sobre fondo marfil") y obtiene un SVG editable que puede ajustar en Inkscape antes de enviarlo a serigrafia o sublimacion, sin depender de trazados de PNG.
- Creacion rapida de iconos para interfaces: el modelo genera iconos vectoriales simples a partir de un brief, listos para integrarse en un sistema de diseno y escalar a cualquier resolucion sin perdida.
- Prototipado de logos basicos: pequenos estudios pueden generar propuestas de logo simples y vectoriales en segundos, que luego refinan manualmente en Illustrator.
- Talleres de impresion sin infraestructura cloud: al ejecutarse en CPU a 9-10 tokens por segundo con 2,2 GB de RAM pico, un taller puede generar arte vectorial en un portatil estandar sin GPU ni suscripcion.
- Automatizacion de arte para gran formato: el SVG generado se escala a vallas o lonas sin pixelacion, lo que lo hace adecuado para flujos de produccion de gran formato.
- Generacion de motivos para estampado bajo demanda: integrado en un pipeline que recibe briefs de clientes y devuelve SVG listos para previsualizacion en varios tamanos mediante la demo Gradio incluida.

## Benchmarks y rendimiento
Resultados de la model card con decodificacion greedy y ajustes identicos para ambos modelos, sobre prompts no vistos en entrenamiento:

| Conjunto | Modelo | SVG valido | Terminado | En blanco | Coincidencia de color | SSIM medio |
|---|---|---:|---:|---:|---:|---|
| Briefs de proyecto (20) | base | 95,0% | 95,0% | 5,0% | 0,798 | n/a |
| Briefs de proyecto (20) | ajustado | 100% | 100% | 0,0% | 0,933 | n/a |
| Sintetico held-out (60) | base | no disponible | no disponible | no disponible | no disponible | no disponible |
| Sintetico held-out (60) | ajustado | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada se trunca en la tabla de "before and after" durante la fila del conjunto sintetico held-out (60), por lo que no se dispone de esos valores. Tampoco se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

Rendimiento medido en CPU (Lenovo ThinkBook 14 G6, 16 GB DDR5, Intel Core i7-1355U, Ubuntu, sin GPU): 9-10 tokens por segundo (mediana 9,1 sobre 5 briefs), 18-46 segundos por SVG para respuestas de 160-410 tokens, y 2,2 GB de RAM pico para el servidor Ollama y el runner juntos. El `qwen3:1.7b` base de la libreria Ollama (1,4 GB) rindio a 7-11 tokens por segundo en el mismo portatil, y 1 de 3 briefs de muestra alcanzo el limite de 1.800 tokens sin producir un SVG valido. La propia model card advierte que esta muestra de velocidad es pequena y no constituye un benchmark de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no requiere GPU en la configuracion cuantizada Q4_K_M; el modelo GGUF ocupa 1,11 GB en disco y el consumo pico de RAM medido es de 2,2 GB.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU. Cualquier GPU consumer con suficiente memoria podria ejecutar la version GGUF mediante llama.cpp u Ollama, aunque no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, en la practica totalidad de GPU consumer actuales por el reducido tamano del modelo cuantizado, aunque el caso de uso objetivo es CPU.
- Opciones de despliegue: Ollama (flujo documentado con `Modelfile`), llama.cpp por el formato GGUF, y la demo Gradio incluida en el repositorio. El adaptador PEFT en safetensors permite cargarlo con la libreria `peft` sobre el modelo base.
- Latencia y throughput: 9-10 tokens por segundo en CPU (i7-1355U); 18-46 segundos por SVG tipico. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotifForge (Qwen3-1.7B + LoRA) | 1,72 B | 4.096 (runtime) | Generacion de SVG desde texto | Apache 2.0 | Hugging Face, GGUF para Ollama |
| Qwen3-1.7B base | 1,72 B | 4.096 (runtime Ollama) | Modelo generalista | Apache 2.0 | Hugging Face, Ollama |
| StarVector (svg-stack) | no disponible | no disponible | Generacion de SVG (familia de modelos) | no disponible | Hugging Face |

La comparacion directa con el modelo base esta documentada en la model card: MotifForge mejora la validez del SVG (100% frente a 95%), la tasa de finalizacion (100% frente a 95%) y la coincidencia de color (0,933 frente a 0,798) sobre 20 briefs de proyecto. Frente a StarVector, la informacion disponible solo indica que el subset de entrenamiento deriva de su dataset svg-stack, sin datos de rendimiento comparables.

## Limitaciones y advertencias
- El modelo esta especializado en SVG y no es un modelo generalista: su uso fuera de la generacion de graficos vectoriales no esta documentado ni validado.
- La evaluacion de calidad se limita a 20 briefs de proyecto y 60 filas sinteticas held-out; los resultados del conjunto sintetico no estan completos en la informacion disponible.
- La coincidencia de color es del 0,933, no del 100%: puede ignorar o desviarse de los colores solicitados en algunos briefs.
- El contexto de entrenamiento fue de 2.048 tokens y el runtime usa 4.096; briefs muy largos o respuestas que superen ese limite pueden quedar truncados.
- Segun la model card, el modelo base puede ignorar colores solicitados, usar nombres de color que SVG no entiende o dejar el dibujo sin terminar; el ajuste mitiga pero no elimina por completo estos comportamientos.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico en la informacion disponible; al ser un modelo de lenguaje, puede producir codigo SVG sintacticamente valido pero visualmente incorrecto.
- Idiomas soportados no disponibles: la model card esta en ingles y no se especifica cobertura multilingue.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no documenta garantias de calidad para produccion.
- El rendimiento medido (9-10 tokens por segundo) corresponde a una muestra pequena de 5 briefs y a un unico portatil; no debe extrapolarse como benchmark de throughput.
- El repositorio tiene 61 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/maaz-319/motifforge-qwen3-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/JackertheHacker/svg-stack-qwen-captioned-subset
- Dataset svg-stack de StarVector: https://huggingface.co/datasets/starvector/svg-stack
- Video de demostracion: https://youtu.be/9ARuUyWzKNY
- Notebook de entrenamiento: https://github.com/Maaz-319/finetune-anywhere/blob/main/motifforge/train_dmix.ipynb
- Script de benchmark local: https://github.com/Maaz-319/finetune-anywhere/blob/main/motifforge/benchmark_local.py
