# jahirsec-acc/lfm2.5-350m-game-npc-v2

## Resumen

`jahirsec-acc/lfm2.5-350m-game-npc-v2` es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-350M, publicado por el usuario jahirsec-acc en Hugging Face. El nombre del repositorio sugiere que el ajuste está orientado a la generación de diálogo para NPC (personajes no jugadores) en videojuegos, aunque la model card no documenta explícitamente el dataset ni el objetivo del entrenamiento. El modelo conserva la arquitectura LFM2 del modelo base y la licencia Apache 2.0.

Se trata de un modelo muy pequeño, con 354.483.968 parámetros (unos 354 millones), lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de gama baja. El contexto, los idiomas y las capacidades técnicas no están detallados en la información disponible más allá de la etiqueta `en` (inglés) y el pipeline `text-generation`.

Su relevancia radica en ser un ejemplo de ajuste fino económico con Unsloth y TRL sobre un modelo base de LiquidAI, útil para desarrolladores que quieran desplegar agentes conversacionales de bajo coste en entornos con recursos limitados, como NPC en juegos o asistentes embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI, según tags del modelo base) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/4-bit no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 del modelo base LiquidAI/LFM2.5-350M. La información disponible no detalla la configuración interna (número de capas, dimensiones, mecanismo de atención o si emplea componentes híbridos), por lo que no es posible describirla con precisión. El repositorio incluye la etiqueta `lfm2` y está registrado como `text-generation` en el Hub.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas específicas del ajuste. El nombre del repositorio (`game-npc-v2`) sugiere un entrenamiento orientado a diálogo de NPC, pero no hay evidencia documentada en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Ajuste orientado, presumiblemente, a diálogo de personajes no jugadores en videojuegos (según el nombre del repositorio; no confirmado en la model card).
- Soporte multilingüe limitado al inglés (`en`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta capacidad de código ni matemáticas avanzadas.

## Casos de uso

- Diálogo de NPC en videojuegos: el modelo puede generar respuestas conversacionales para personajes no jugadores en tiempo real, aprovechando su tamaño reducido (354 M de parámetros) para ejecutarse en el propio dispositivo o en servidores de baja capacidad.
- Asistentes embebidos en aplicaciones de escritorio o móviles: al ser un modelo ligero, puede integrarse en entornos con poca VRAM o incluso en CPU para tareas de chat sencillas.
- Prototipado rápido de chatbots: útil para validar flujos conversacionales antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y su formato safetensors compatible con transformers.
- Generación de líneas de diálogo para guiones de juego: puede emplearse como generador de variaciones de respuestas para árboles de diálogo.
- Educación y experimentación: sirve como ejemplo de ajuste fino con Unsloth y TRL sobre un modelo base pequeño, útil para aprender el flujo de fine-tuning.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse localmente, permite mantener las conversaciones sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en precisión completa (FP32/BF16 según pesos), y menos de 0,5 GB con cuantización de 4 bits (estimación basada en el tamaño del repo de 0,7 GB; no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en GPU de gama baja y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jahirsec-acc/lfm2.5-350m-game-npc-v2 | 354 M | no disponible | Apache 2.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (modelo base) | 350 M (aprox.) | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se basa únicamente en el tamaño de parámetros y la licencia; no hay datos de rendimiento publicados para este ajuste que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un modelo base pequeño en inglés, es probable que herede sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: alto, como es habitual en modelos de 350 M de parámetros; no apto para tareas que requieran precisión factual.
- Limitaciones de contexto e idioma: solo se declara inglés (`en`); la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta condiciones adicionales.
- Caveats para producción: la model card es mínima (no describe dataset, hiperparámetros ni evaluación); el modelo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria. No se recomienda su uso en producción sin una evaluación propia previa.
- El nombre del repositorio sugiere un uso específico (NPC de videojuegos) no verificado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/jahirsec-acc/lfm2.5-350m-game-npc-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
