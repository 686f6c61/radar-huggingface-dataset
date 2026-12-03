# gulparamoosa/gpt2-stories

## Resumen

gpt2-stories es un ajuste fino (fine-tuning) del modelo GPT-2 de OpenAI, publicado por el usuario gulparamoosa en Hugging Face. El modelo parte de los pesos originales de `openai-community/gpt2` y se ha entrenado para generar aperturas de cuentos cortos y sencillos, con vocabulario simple, orientados a una aplicación de aprendizaje infantil. Es, por tanto, un modelo de nicho, de muy pequeno tamano y proposito acotado, no un modelo de uso general.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino sobre un subconjunto muy reducido del dataset TinyStories (las primeras 2.000 historias de entrenamiento), con una ventana de contexto de 128 tokens y solo 3 epocas de entrenamiento. No obstante, el autor reporta una mejora sustancial en perplejidad sobre historias reservadas (de 13,48 en el GPT-2 base a 6,33 en el modelo ajustado), lo que indica que el ajuste cumple su objetivo estilistico dentro de ese dominio tan estrecho.

Arquitectonicamente es un transformer decoder-only clasico de GPT-2 (124,4 millones de parametros), sin innovaciones tecnicas adicionales. Su interes practico es como ejemplo de ajuste fino ligero y como componente de generacion de texto creativo simple en entornos educativos, no como modelo de razonamiento, codigo o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (bloques de entrenamiento); el GPT-2 base soporta hasta 1.024 tokens, pero el ajuste se realizo con 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de GPT-2, pero no se documenta) |
| Idiomas soportados | no disponible (el dataset TinyStories es predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un GPT-2 estandar: transformer decoder-only con atencion causal, 12 capas, dimension de embedding de 768 y 12 cabezas de atencion, sumando 124,4 millones de parametros. No incorpora mezcla de expertos, atencion lineal ni mecanismos hibridos; es la arquitectura original de GPT-2 sin modificaciones estructurales.

El entrenamiento consistio en modelado de lenguaje causal sobre las primeras 2.000 historias de entrenamiento del dataset `roneneldan/TinyStories`, con bloques de 128 tokens, 3 epocas y una tasa de aprendizaje de 5e-5. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La unica metrica reportada es la perplejidad sobre 100 historias reservadas: 13,48 para el GPT-2 base frente a 6,33 para el modelo ajustado, lo que refleja una adaptacion clara al estilo y vocabulario del corpus infantil.

## Capacidades

- Generacion de texto narrativo corto y sencillo, en estilo de cuento infantil.
- Generacion de aperturas de historias (story openings) con vocabulario simple.
- Modelado de lenguaje causal generico, heredado del GPT-2 base, aunque degradado fuera del dominio de TinyStories por el ajuste.
- No soporta tool calling ni function calling de forma nativa.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es en ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Generacion de aperturas de cuentos para una app infantil: el modelo produce frases iniciales simples y coherentes con el estilo TinyStories, que la aplicacion puede completar o presentar al nino como punto de partida creativo.
- Prototipado rapido de generadores de texto creativo: al ser un modelo de 124 M de parametros y 0,5 GB de repo, permite iterar en local sin infraestructura GPU dedicada.
- Educacion y demostraciones de ajuste fino: sirve como ejemplo didactico de fine-tuning de GPT-2 con un dataset pequeno y una mejora medible en perplejidad.
- Generacion de texto de relleno estilizado: para contenidos de ejemplo en maquetas, tests de UI o demos donde se necesita texto narrativo simple y no factual.
- Investigacion sobre datasets sinteticos: util para estudiar como un corpus controlado (TinyStories) moldea el estilo de un modelo pequeno.
- Componente de pipelines de generacion creativa con curaduria humana: el modelo propone aperturas y un filtro o editor humano selecciona y corrige, dado su tamano reducido y bajo coste de inferencia.

## Benchmarks y rendimiento

| Metrica | GPT-2 base | gpt2-stories |
|---|---|---|
| Perplejidad (100 historias reservadas de TinyStories) | 13,48 | 6,33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB; en fp16: aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para generacion de baja latencia.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (PyTorch), llama.cpp (con conversion a GGUF), Ollama y TGI son viables por el formato y tamano, aunque no se documenta soporte oficial para todas ellas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera generacion en tiempo real en CPU moderna y muy rapida en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-stories | 124,4 M | 128 tokens (entrenamiento) | Cuentos infantiles (TinyStories) | MIT | Hugging Face |
| GPT-2 base (openai-community/gpt2) | 124,4 M | 1.024 tokens | Texto general | MIT | Hugging Face |
| TinyStories (modelos del paper de Eldan y Li) | ~1 M a 33 M | variable | Cuentos simples | variable | Hugging Face / paper |

No se dispone de datos de rendimiento comparativo mas alla de la perplejidad reportada frente al GPT-2 base.

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 2.000 historias, por lo que el modelo puede sobreajustarse al estilo y vocabulario de ese subconjunto y repetir patrones.
- No es adecuado para texto factual: el propio autor lo indica explicitamente; el riesgo de alucinacion en contenido informativo es alto.
- Ventana de contexto efectiva de 128 tokens, muy limitada para conversaciones multi-turno o documentos largos.
- Capacidades multilingues no documentadas; probablemente muy limitadas fuera del ingles.
- El ajuste puede degradar capacidades generales del GPT-2 base fuera del dominio de cuentos infantiles.
- Licencia MIT permite uso comercial, pero el modelo base GPT-2 y el dataset TinyStories tienen sus propias condiciones que conviene revisar.
- No dispone de alineacion (RLHF/DPO), por lo que puede generar contenido inapropiado si se le induce; requiere filtrado en produccion.
- Sesgos conocidos del GPT-2 base (genero, estereotipos) persisten y no se documenta mitigacion.

## Enlaces

- Hugging Face: https://huggingface.co/gulparamoosa/gpt2-stories
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
