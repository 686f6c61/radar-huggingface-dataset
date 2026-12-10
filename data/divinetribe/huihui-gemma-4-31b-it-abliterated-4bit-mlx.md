# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversión a formato MLX de 4 bits del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated, que a su vez deriva de google/gemma-4-31b-it. El modelo original es un Gemma 4 de 31B parámetros afinado para instrucciones y posteriormente sometido a un proceso de "abliteration": la dirección de rechazo se ha ortogonalizado fuera de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar declinaría, manteniendo coherencia en tareas ordinarias. La conversión la firma divinetribe, mientras que la abliteración es obra de huihui-ai.

La relevancia de esta ficha concreta es la cuantización: el repositorio distribuye los pesos en 4 bits afines con group size 64 mediante `mlx_lm.convert`, con un tamaño en disco de 17,3 GB repartidos en cuatro shards. Esto permite ejecutar un modelo de 30.697.345.280 parámetros de forma totalmente local en Apple Silicon (M1 a M5), sin GPU dedicada, sin clave de API y sin conexión a la nube, en un Mac con 32 GB de RAM recomendados (24 GB para contextos cortos).

El modelo se enmarca en la colección "Abliterated MLX for Apple Silicon" del mismo autor y se integra en el proyecto Claude Code Local, un servidor nativo MLX compatible con la API de Anthropic que permite ejecutar Claude Code en local. Su público objetivo son desarrolladores que necesitan un modelo sin filtros de rechazo, ejecutable en hardware de consumo Apple, para experimentación, agentes locales o flujos de trabajo donde la censura del modelo base resulta un obstáculo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer decoder-only; detalles internos de capas y atención no disponibles) |
| Parámetros totales | 30.697.345.280 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afines, group size 64 (MLX); no se ofrecen otros niveles en este repo |
| Idiomas soportados | inglés (según model card); el modelo base Gemma 4 es multilingüe pero no se documenta aquí |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards, 17,3 GB); sin GGUF ni compatibilidad con llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4, la familia de transformers decoder-only de Google. La model card no detalla el número de capas, la configuración de atención ni la composición del dataset de entrenamiento del modelo base; únicamente se indica que se trata de un modelo instruct ("it"). El proceso de abliteración de huihui-ai elimina la dirección de rechazo de los pesos mediante ortogonalización, una técnica que modifica las matrices de proyección para que el modelo no represente internamente la negativa a responder. No se documentan en la información disponible ni el volumen de tokens de entrenamiento, ni si hubo RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal.

La contribución técnica de esta ficha es la conversión a MLX: cuantización de 4 bits con group size 64 aplicada con `mlx_lm.convert`, que reduce el modelo a 17,3 GB y lo hace ejecutable en el framework MLX de Apple. No se ha realizado ningún entrenamiento adicional en esta conversión; se trata exclusivamente de una transformación de pesos y precisión.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`apply_chat_template`).
- Respuesta a instrucciones que el modelo instruct original rechazaría, gracias a la abliteración de los pesos.
- Coherencia mantenida en tareas ordinarias pese a la eliminación de la dirección de rechazo, según declara el autor.
- Ejecución local completa en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Compatibilidad con LM Studio y cualquier herramienta que lea modelos MLX.
- Integración con el servidor local compatible con la API de Anthropic del proyecto Claude Code Local.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio, modo thinking ni matemáticas avanzadas; deben asumirse las del modelo base Gemma 4 instruct, sin confirmación explícita.

## Casos de uso

- Experimentación con modelos sin filtros de rechazo: investigadores que estudian el comportamiento de modelos abliterated pueden ejecutar esta variante localmente en un Mac de 32 GB, sin coste de API y con control total sobre las peticiones.
- Desarrollo de agentes locales en Apple Silicon: el modelo se integra en Claude Code Local, que expone una API compatible con Anthropic, permitiendo probar flujos de agente en local sin enviar datos a terceros.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y el pipeline de text-generation permiten montar un chatbot multi-turno con `mlx_lm.generate` en pocas líneas de código.
- Evaluación comparativa de cuantizaciones: al ser una conversión 4-bit MLX de un modelo de 31B, sirve para medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y generación.
- Investigación sobre seguridad y alineación: la eliminación de la dirección de rechazo convierte al modelo en un banco de pruebas para estudiar qué comportamientos emergen cuando se retira dicha dirección, siempre en entornos controlados.
- Procesamiento de texto sensible a la privacidad: al ejecutarse íntegramente on-device, es adecuado para borradores o análisis de documentos que no deben salir del equipo del usuario.
- Docencia y demostraciones de inferencia local: con 17,3 GB en disco y 32 GB de RAM, permite mostrar en un portátil Apple cómo funciona un modelo de 31B cuantizado sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 17,3 GB de pesos en disco; se recomiendan 32 GB de memoria unificada en Mac, con 24 GB para contextos cortos.
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para Apple Silicon (M1, M2, M3, M4, M5).
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac con memoria unificada suficiente. No se documenta compatibilidad con CUDA ni con GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python `load`/`generate`), LM Studio y cualquier herramienta compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no distribuirse en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-4bit-mlx (este) | 30,7B | no disponible | 4-bit MLX | apache-2.0 | Hugging Face, MLX |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated (base) | 30,7B | no disponible | pesos completos | apache-2.0 | Hugging Face |
| google/gemma-4-31b-it (original) | 31B | no disponible | pesos completos | Gemma (no apache-2.0) | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo, ya que la información disponible no incluye datos de rendimiento ni de contexto de alternativas de otros autores. La diferencia clave frente al base es la cuantización 4-bit MLX (17,3 GB frente a pesos completos) y frente al original, la abliteración y la licencia apache-2.0 declarada en este repo.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina la dirección de rechazo, por lo que puede generar contenido que el modelo original declinaría. El usuario es responsable del uso y del cumplimiento legal.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está documentado y no debe asumirse.
- Contexto: la longitud de contexto no se especifica en la información disponible; planificar en consecuencia.
- Alucinación: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede producir afirmaciones falsas con apariencia de veracidad.
- Sesgos: no se documentan análisis de sesgo del modelo base ni de la versión abliterada.
- Licencia: el repo declara apache-2.0, pero el modelo base es google/gemma-4-31b-it, sujeto a la licencia Gemma de Google; conviene verificar la compatibilidad antes de uso comercial.
- Compatibilidad: solo MLX; no funciona con llama.cpp, Ollama, vLLM ni GPUs NVIDIA. Requiere hardware Apple Silicon.
- Cuantización: la conversión 4-bit puede degradar la calidad frente a los pesos completos; no se aportan métricas de dicha degradación.
- Producción: sin benchmarks ni datos de latencia/throughput, no hay evidencia publicada para dimensionar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Software del autor: https://nicedreamzwholesale.com/software/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
