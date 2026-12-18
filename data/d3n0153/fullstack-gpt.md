# d3n0153/fullstack-gpt

## Resumen

fullstack-gpt-chat es un modelo de lenguaje de tipo GPT de aproximadamente 176 millones de parámetros, desarrollado por el usuario d3n0153 como proyecto personal de aprendizaje. Se entrenó desde cero en PyTorch puro y se publica en formato GGUF (f16) para su uso con llama.cpp y Ollama. El modelo está orientado a generación de texto conversacional en inglés y se presenta explícitamente como un artefacto educativo, no como un producto.

La relevancia de este modelo es metodológica: documenta de forma transparente todo el stack de entrenamiento (tokenizador, pipeline de datos, bucle de entrenamiento, evaluación y despliegue) realizado por una sola persona en una única GPU RTX 5090. La arquitectura emplea componentes estándar de los transformers modernos (RoPE, SwiGLU, RMSNorm, LM head con pesos atados y FlashAttention-2 vía SDPA), con un vocabulario de 100.256 tokens y una longitud de contexto de 1.024 tokens.

El modelo se afinó con instrucciones sobre el conjunto smol-smoltalk (452.637 ejemplos, 1 época) tras un preentrenamiento sobre una porción de FineWeb-Edu de aproximadamente 2.000 millones de tokens. Su alcance es limitado: genera inglés localmente coherente y mayormente gramatical, con conocimiento del mundo superficial y deriva temática frecuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (RoPE, SwiGLU, RMSNorm, LM head con pesos atados, FlashAttention-2 vía SDPA) |
| Parametros totales | 176.106.240 (~176M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | f16 (único formato publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (f16, 342 MB, 110 tensores) |
| Vocabulario | 100.256 tokens |
| Modelo base | d3n0153/fullstack-gpt |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT construido desde cero en PyTorch puro. Incorpora codificación posicional rotatoria (RoPE), activación SwiGLU en las capas feed-forward, normalización RMSNorm, LM head con pesos atados al embedding de entrada y atención con FlashAttention-2 implementada mediante SDPA. El vocabulario es de 100.256 tokens y la ventana de contexto es de 1.024 tokens.

El entrenamiento consta de dos fases. Primero, un preentrenamiento sobre una porción de FineWeb-Edu de aproximadamente 2.000 millones de tokens, cuyo checkpoint base se aloja en el repositorio del proyecto. Después, un ajuste supervisado (SFT) sobre smol-smoltalk con 452.637 ejemplos durante 1 época, lo que supone 28.289 pasos completados en unos 48 minutos en una única RTX 5090. Todo el proceso se ejecutó en una GPU local privada, sin infraestructura en la nube. La exportación a GGUF se realizó en dtype f16 tras pruebas de paridad frente a llama.cpp. La plantilla de chat es `### Instruction:` / `### Response:` con el token de parada `<|end|>`, y debe coincidir exactamente entre entrenamiento e inferencia.

## Capacidades

- Generación de texto conversacional en inglés con coherencia local y gramática mayormente correcta.
- Seguimiento básico de instrucciones gracias al ajuste SFT sobre smol-smoltalk.
- Razonamiento superficial y conocimiento del mundo limitado; deriva temática frecuente en conversaciones largas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (etiqueta de idioma `en`).
- No se documenta modo thinking, visión ni audio.
- Compatible con endpoints y con el ecosistema llama.cpp/Ollama mediante la plantilla de chat indicada.

## Casos de uso

- Aprendizaje y docencia sobre el stack completo de LLM: el modelo sirve como referencia reproducible para estudiar tokenización, pipeline de datos, bucle de entrenamiento, evaluación y exportación a GGUF, ya que todo el código está disponible en el repositorio del proyecto.
- Pruebas de integración de llama.cpp y Ollama: al ser un GGUF pequeño (342 MB) con plantilla de chat documentada, es útil para validar pipelines de despliegue local y comprobar la coincidencia de plantillas sin consumir recursos significativos.
- Experimentos de cuantización y paridad numérica: el autor documenta pruebas de paridad frente a llama.cpp en f16, lo que lo convierte en un caso de prueba pequeño para validar conversiones y comparar salidas entre implementaciones.
- Generación de texto de baja latencia en hardware de consumo: con 176M de parámetros y contexto de 1.024 tokens, cabe en cualquier GPU consumer moderna y permite iterar rápidamente en prototipos de generación de texto en inglés.
- Evaluación de técnicas de SFT: al partir de un checkpoint base público en el repositorio del proyecto y aplicar un SFT documentado (smol-smoltalk, 1 época), sirve para reproducir y comparar recetas de ajuste supervisado a pequeña escala.
- Benchmark educativo de entrenamiento desde cero: permite medir tiempos y costes reales de preentrenamiento (~2B tokens) y SFT (~48 min en RTX 5090) como referencia para planificar proyectos similares.
- Base para experimentos de investigación en modelos pequeños: su licencia Apache-2.0 y su tamaño reducido facilitan usarlo como punto de partida para estudios de escalado, tokenizadores o plantillas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB en f16 (342 MB de pesos más overhead de contexto y runtime); el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una RTX 5090, pero la inferencia funciona en GPUs de gama baja e incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 30/40/50, GTX 16xx, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp (`llama-cli -m fullstack-gpt-chat.gguf -sn 1024 -t 8`), Ollama (con el Modelfile y la plantilla de chat del proyecto), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias muy bajas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fullstack-gpt-chat | ~176M | 1.024 | Apache-2.0 | GGUF f16 | Entrenado desde cero, SFT con smol-smoltalk, proyecto educativo |
| GPT-2 (small) | 124M | 1.024 | MIT | safetensors, GGUF | Referencia clásica de tamaño similar; no es instruction-tuned por defecto |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | safetensors, GGUF | Modelo pequeño de HuggingFaceTB con entrenamiento a mayor escala |
| Qwen2.5-0.5B | ~494M | 32.768 | Apache-2.0 | safetensors, GGUF | Alternativa más grande y con contexto mucho mayor |

La comparación se basa en características públicas de los modelos citados; no se dispone de resultados de benchmarks del modelo evaluado para comparar rendimiento numérico.

## Limitaciones y advertencias

- El propio autor lo describe como un "toy": genera inglés localmente coherente pero con conocimiento del mundo superficial y deriva temática frecuente; no es apto como producto.
- Riesgo alto de alucinación y de respuestas incorrectas en dominios factuales debido al tamaño reducido y a la escala de preentrenamiento (~2B tokens).
- Contexto muy limitado (1.024 tokens), lo que restringe conversaciones multi-turno largas y tareas que requieran documentos extensos.
- Solo inglés; no hay soporte multilingüe documentado.
- La plantilla de chat debe coincidir exactamente con la de entrenamiento (`### Instruction:` / `### Response:` con `<|end|>`); una plantilla distinta degrada la calidad de las respuestas.
- Licencia Apache-2.0 permisiva para uso comercial, pero las limitaciones técnicas hacen desaconsejable su uso en producción real.
- Los datos de entrenamiento provienen de FineWeb-Edu (ODC-By) y smol-smoltalk (Apache-2.0); pueden heredarse sesgos presentes en esas fuentes.
- No se han publicado evaluaciones cuantitativas ni benchmarks, por lo que no hay evidencia medida de calidad más allá de la descripción cualitativa del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/d3n0153/fullstack-gpt
- Código del proyecto: https://github.com/dennishenle/fullstack-gpt
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Demo en vivo: no disponible (el autor indica que se añadirá cuando se publique)
