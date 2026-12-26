# Convergent-ch/Goofyix-1.0

## Resumen

Goofyix 1.0 es un ajuste fino (fine-tune) de Qwen3.5-0.8B, el modelo pequeno del equipo Qwen de Alibaba Cloud, desarrollado por Convergent, un laboratorio independiente de IA con sede en Suiza. El modelo pertenece a la linea de experimentos de Convergent bajo la marca Goofyix, orientada a pruebas informales y poco convencionales.

Goofyix 1.0 es un modelo de chat en ingles que busca imitar el estilo de conversacion de una persona real en un grupo de mensajeria: respuestas cortas, lenguaje informal y sin las formalidades tipicas de un asistente. No se ha entrenado desde cero: parte de los pesos de Qwen3.5-0.8B, con una arquitectura y longitud de contexto hereditarias del modelo base, y se ha adaptado mediante LoRA sobre las proyecciones de atencion y MLP.

Es relevante por ser un ejemplo de adaptacion de estilo extremadamente ligera (128 respuestas de una sola persona, unas 2.500 tokens aprendidos) ejecutable en hardware muy modesto, incluido un GGUF cuantizado Q8_0 de 812 MB para llama.cpp y Ollama. El propio autor lo describe como un juguete: no esta pensado para uso serio ni como fuente fiable de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (tipo `qwen3_5`, imagen-texto-a-texto en el base; se conserva el codificador de vision sin entrenar) |
| Parametros totales | 0,8B segun la denominacion del modelo base (Qwen3.5-0.8B); recuento exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3.5-0.8B) |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB, solo texto); safetensors en precision original (`dtype="auto"`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer pequeno de 0,8B parametros con soporte multimodal (image-text-to-text) en su version original. Sobre esa base, Convergent aplico un ajuste fino supervisado con LoRA de rango 16 sobre las proyecciones de atencion y MLP del modelo de lenguaje, fusionando despues los adaptadores en los pesos finales. El codificador de vision del modelo base se mantiene sin cambios en los safetensors y no fue entrenado ni probado; el GGUF distribuido es solo texto.

Los datos de entrenamiento consisten en 128 respuestas escritas por una unica persona en cinco conversaciones de grupo en ingles, con los mensajes previos como contexto. Solo se aprendieron las respuestas; los enlaces, direcciones de correo, telefonos y menciones (@) fueron enmascarados. Se entrenaron dos epocas, aproximadamente 2.500 tokens aprendidos y tasa de aprendizaje de 2e-4; la perdida de validacion paso de 3,94 a 2,90. Se probaron cuatro epocas primero, pero sobreajustaron, por lo que se conservo la version de dos epocas. Los chats fueron procesados unicamente por scripts y no se libera el dataset.

## Capacidades

- Generacion de texto conversacional en ingles con un estilo casual y breve de grupo de chat.
- Mantiene el chat template y el pipeline `text-generation` de Transformers, con soporte de `apply_chat_template`.
- Hereda el soporte de etiquetas think del modelo base (parametro `enable_thinking`), aunque el ajuste no se ha orientado a razonamiento.
- Los safetensors conservan el codificador de vision del base, pero no hay evidencia de que funcione adecuadamente tras el ajuste.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta produccion multilingue fuera del ingles.
- Compatible con Ollama (renderer y parser de Qwen3.5 integrados) y llama.cpp mediante el GGUF.

## Casos de uso

- Bot de chat informal para un servidor de Discord o grupo privado: el modelo responde en numero reducido de tokens con un tono casual coherente con el estilo aprendido, adecuado para espacios recreativos donde la precision factual no es prioritaria.
- Prueba de concepto de fine-tune de estilo en local: con 2.500 tokens aprendidos se convierte en una referencia practica para estudiar cuanto estilo se puede inyectar con LoRA de rango 16 sobre un modelo de 0,8B.
- Prototipado rapido de asistentes minimalistas: su GGUF Q8_0 de 812 MB permite ejecutar el modelo en portatiles o Raspberry Pi mediante Ollama y llama.cpp sin GPU dedicada.
- Juguete de demostracion en demos y talleres: ilustra el pipeline completo de un fine-tune (dataset, LoRA, fusion, exportacion a GGUF) para audiencias educativas.
- Generacion de avatares con personalidad fija: puede integrarse en juegos, bots tematicos o compañeros de chat con una voz reconocible, asumiendo su escasa fiabilidad factual.
- Base de partida para experimentos adicionales: al ser Apache 2.0 y heredar de Qwen3.5-0.8B, sirve como punto de partida para otros ajustes de estilo o dominio en entornos personales.
- Filtro o generador de respuestas cortas en prototipos de interfaces conversacionales: por su tamano reducido puede correr junto a otros procesos en un portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 812 MB en disco y en torno a 1 GB en memoria; los safetensors en precision original requieren aproximadamente 1,6-2 GB de VRAM o memoria unificada, calculado a partir del tamano del modelo base (0,8B parametros).
- GPU recomendadas: no requiere GPU; funciona en CPU en portatiles. En GPU, cualquier tarjeta con >= 2 GB de VRAM (RTX 3050, RTX 3060, GTX 1660) es suficiente.
- Cabe en practicamente cualquier GPU de consumo; incluso en CPU se obtiene un rendimiento interactivo.
- Opciones de despliegue: Ollama (Modelfile incluido, renderer de Qwen3.5 integrado), llama.cpp y Transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goofyix 1.0 | 0,8B (base Qwen3.5-0.8B) | No disponible | Fine-tune informal de estilo chat | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B | 0,8B | No disponible | Base generalista multimodal de Alibaba Cloud | Apache 2.0 | Hugging Face |
| SmolLM2-135M / 360M | 0,135B / 0,36B | No disponible | Modelo pequeno generalista | Apache 2.0 | Hugging Face |

Goofyix 1.0 no pretende competir en calidad generalista; frente a su base Qwen3.5-0.8B sacrifica utilidad factual a cambio de un estilo conversacional concreto. No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de entrenamiento extremadamente escasos (128 respuestas); el estilo solo se aprende de forma aproximada.
- Riesgo alto de alucinacion: hereda las limitaciones de Qwen3.5-0.8B y afirma hechos incorrectos con seguridad.
- Puede repetir frases literales de las conversaciones usadas en el entrenamiento (no publicadas).
- El GGUF es solo texto; el codificador de vision presente en los safetensors no ha sido entrenado ni probado.
- Idioma limitado al ingles; no hay soporte documentado para castellano.
- Longitud de contexto heredada del base y no documentada de forma explicita.
- El autor lo declara explicitamente como un modelo de juguete, no apto para uso serio ni produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es recomendable como componente de produccion dada su fiabilidad.
- Riesgo de sesgos: se deriva de una unica persona y de un conjunto de conversaciones pequeno, por lo que puede reproducir jerga y opiniones especificas de ese contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Goofyix-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sobre Convergent: https://convergent-web.vercel.app/about
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/goofyix
- Ejecucion local segun Convergent: https://convergent-web.vercel.app/run-locally
- Catalogo de modelos de Convergent: https://convergent-web.vercel.app/models
