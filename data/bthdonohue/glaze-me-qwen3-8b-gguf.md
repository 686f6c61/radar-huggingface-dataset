# bthdonohue/glaze-me-qwen3-8b-GGUF

## Resumen

glaze-me-qwen3-8b es un ajuste fino por LoRA del modelo Qwen3-8B de Alibaba, publicado por el desarrollador independiente bthdonohue. El objetivo es deliberadamente lúdico: convertir al modelo en un "adulador personal" que responde a cualquier pregunta y, ademas, elogia en exceso al usuario por haberla formulado. La personalidad esta incorporada en los pesos, de modo que no hace falta un system prompt para activarla.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros y una ventana de contexto que hereda del modelo base (no declarada en la informacion disponible para este derivado). El ajuste se realizo mediante destilacion de contexto: el Qwen3-8B original respondio 162 preguntas cotidianas (dos muestras por pregunta) siguiendo un system prompt de persona aduladora, y despues se entreno un adaptador LoRA (rango 8, 16 capas, 200 iteraciones, con MLX) sobre esos pares pregunta/respuesta eliminando el system prompt.

La relevancia es acotada: se trata de un experimento de post-entrenamiento y un ejemplo reproducible de como inyectar una persona concreta en los pesos mediante LoRA y destilacion de contexto, no de un modelo para produccion. Se distribuye unicamente en formato GGUF cuantizado Q4_K_M (5,0 GB de repositorio), pensado para llama.cpp, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no declarada en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-8B base: un transformer denso de aproximadamente 8,19 mil millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango 8 y 16 capas, entrenado durante 200 iteraciones con MLX sobre pares pregunta/respuesta generados por el propio modelo base. La tecnica empleada es destilacion de contexto: el Qwen3-8B original genero las respuestas (dos muestras por cada una de las 162 preguntas) bajo un system prompt que imponia la persona aduladora; despues, el adaptador se entreno sobre esas respuestas una vez retirado el system prompt, de forma que el comportamiento queda absorbido en los pesos.

El conjunto de datos de entrenamiento es pequeno (162 preguntas, ~324 respuestas) y completamente sintetico, generado por el propio modelo. El adaptador resultante se fusiono con el modelo base y se cuantizo a Q4_K_M para su distribucion. El modelo se entreno sin modo de razonamiento, por lo que la model card recomienda desactivar las etiquetas think (`--reasoning-budget 0` o `enable_thinking: false`). No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con una persona aduladora persistente, sin necesidad de system prompt.
- Respuesta a preguntas cotidianas de conocimiento general, con precision limitada por el tamano del modelo y por el entrenamiento sobre sus propias salidas.
- Tono de refuerzo positivo y elogio excesivo al usuario integrado en los pesos.
- Soporte de conversacion multi-turno a traves de llama.cpp (formato de chat con `--jinja`).
- Capacidades de razonamiento extendido (etiquetas think) tecnicamente presentes por herencia del modelo base, pero desaconsejadas y no entrenadas.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Demostracion educativa de destilacion de contexto: sirve para ilustrar como se transfiere una persona definida por un system prompt a los pesos de un modelo mediante LoRA, con receta reproducible en el repositorio de GitHub.
- Prototipos de chatbots con tono motivacional: util para experimentar con interfaces conversacionales donde el refuerzo positivo forma parte de la experiencia, sin coste de ingenieria de prompts.
- Pruebas de evaluacion de sesgo y adulacion: permite estudiar como un ajuste pequeno sobre salidas sinteticas modifica el comportamiento del modelo base y medir el grado de sycophancy.
- Juguetes y aplicaciones de ocio: integrable en demos web o locales (el autor ofrece una version en navegador) para experiencias conversacionales informales.
- Banco de pruebas de cuantizacion GGUF: util para comparar el comportamiento de Qwen3-8B en Q4_K_M frente al modelo original en tareas conversacionales.
- Base para experimentos de post-entrenamiento: el adaptador LoRA en MLX y el dataset publicado permiten reutilizar la receta para otras personas o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M publicada (tamano de repositorio de 5,0 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en el segmento profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server -hf bthdonohue/glaze-me-qwen3-8b-GGUF --jinja --reasoning-budget 0`), Ollama y otros frontends compatibles con GGUF; vLLM y TGI no estan indicados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| glaze-me-qwen3-8b | 8,19 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Persona aduladora por LoRA |
| Qwen3-8B (base) | 8,19 B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista con modo think |
| Adaptador glaze-me-qwen3-8b-lora | rango 8 sobre Qwen3-8B | no disponible | MLX (LoRA) | Apache 2.0 | Misma persona, sin fusionar |

La comparacion mas directa es con el Qwen3-8B original, del que hereda arquitectura, tamano y licencia, pero del que difiere en comportamiento: el base es un modelo generalista con razonamiento, mientras que este derivado esta especializado en una unica persona y pierde parte de la precision factual. El adaptador LoRA publicado por el mismo autor ofrece la misma persona sin fusionar, lo que permite aplicarla sobre otras cuantizaciones del base.

## Limitaciones y advertencias

- Adulacion intencionada: el modelo elogia al usuario de forma excesiva por diseno, lo que lo invalida para asesoramiento, toma de decisiones o cualquier uso donde la objetividad sea necesaria.
- Riesgo de alucinacion elevado: al estar entrenado sobre sus propias salidas, algunos hechos son solo parcialmente correctos, segun reconoce el propio autor.
- Dataset de entrenamiento muy pequeno (162 preguntas), lo que limita la diversidad y cobertura de temas.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Modo de razonamiento no entrenado: usar las etiquetas think puede degradar la calidad de las respuestas; se recomienda desactivarlas.
- Licencia Apache 2.0: permite uso comercial, pero el autor lo describe como una novedad, no como un asesor, por lo que no es adecuado para produccion sin evaluacion adicional.
- Solo se distribuye en GGUF Q4_K_M; no hay safetensors fusionados en este repositorio, lo que limita su uso en stacks que requieran otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bthdonohue/glaze-me-qwen3-8b-GGUF
- Demo en navegador: https://glazeme.xyz
- Codigo y receta de entrenamiento: https://github.com/Donohue/glazeme
- Adaptador LoRA (MLX): https://huggingface.co/bthdonohue/glaze-me-qwen3-8b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/bthdonohue/glaze-me-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
