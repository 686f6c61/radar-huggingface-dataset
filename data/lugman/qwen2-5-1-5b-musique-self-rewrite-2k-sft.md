# lugman/Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face. El modelo parte del checkpoint base de Unsloth (unsloth/Qwen2.5-1.5B-Instruct) y ha sido entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permitió un entrenamiento aproximadamente dos veces más rápido. El nombre sugiere un ajuste orientado a tareas de reescritura con contexto de 2K tokens, aunque la model card no detalla la composición del dataset de entrenamiento.

Se trata de un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y pesos en formato safetensors. El repositorio ocupa 3,1 GB. Es un modelo compacto pensado para generación de texto conversacional, con licencia Apache 2.0 y declarado únicamente para inglés.

Su relevancia práctica radica en que es un modelo pequeño y de licencia permisiva, adecuado para experimentación en hardware de consumo y para tareas de generación de texto donde no se requiere un modelo de gran escala. Al ser un ajuste fino sobre Qwen2.5-1.5B-Instruct, hereda las capacidades del modelo base, aunque la model card no aporta detalles sobre el dataset ni sobre los objetivos concretos del ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre sugiere 2K, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el ecosistema Qwen2 admite cuantizaciones GGUF/AWQ/BnB, pero no se documentan en la card) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre unsloth/Qwen2.5-1.5B-Instruct, que a su vez desciende de Qwen2.5-1.5B-Instruct de Alibaba. La arquitectura es la de Qwen2: un transformer decoder-only con atención causal estándar, sin mecanismos híbridos ni atención lineal. El número exacto de capas, dimensiones ocultas y cabezas de atención no se especifica en la información disponible, aunque corresponden a la configuración estándar de Qwen2.5-1.5B.

El entrenamiento se realizó con Unsloth y TRL, según indica el autor, con una aceleración aproximada de 2x respecto al entrenamiento convencional. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del modelo ("MuSiQue-Self-Rewrite-2K-SFT") sugiere un ajuste orientado a tareas de reescritura sobre el dataset MuSiQue con ventanas de 2K tokens, pero esta interpretación no está confirmada en la model card.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, según las capacidades del checkpoint Instruct original.
- Posible especialización en tareas de reescritura y reformulación de texto, a juzgar por el nombre del modelo (no confirmado en la card).
- Soporte de tool calling y function calling: no documentado en esta ficha; el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma que se conserve tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reescritura y paráfrasis de textos cortos: el nombre del modelo sugiere un ajuste específico para reformular contenido en inglés; útil para normalizar textos, resumir o adaptar tono en pipelines de preprocesamiento.
- Generación de texto en prototipos y demos: al ser un modelo de 1,5B con licencia Apache 2.0, permite iterar rápidamente en aplicaciones de chat o generación sin costes de licencia.
- Chatbots ligeros en inglés: puede gestionar conversaciones multi-turno simples en entornos con recursos limitados, aunque la ventana de contexto efectiva no está confirmada.
- Ajuste fino posterior (fine-tuning) como base: al ser un checkpoint SFT pequeño, sirve como punto de partida para especializaciones adicionales en tareas concretas con datasets propios.
- Evaluación de técnicas de entrenamiento: útil para investigadores que quieran reproducir o comparar pipelines de SFT con Unsloth y TRL sobre modelos Qwen2.
- Despliegue en hardware de consumo para pruebas: con 1,5B parámetros, cabe en GPUs de gama media y permite experimentar con cuantizaciones y servidores de inferencia locales.
- Generación de datos sintéticos a pequeña escala: puede emplearse para producir textos de entrenamiento o aumentación de datos en inglés, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias para este tamaño, aunque pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más; también puede ejecutarse en CPU con llama.cpp u Ollama si se dispone de pesos GGUF (no publicados en este repo).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; para CPU o GPUs pequeñas sería necesario convertir los pesos a GGUF para llama.cpp u Ollama, ya que el repo solo contiene safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT | 1,54B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | 32.768 tokens (según especificación de Qwen2.5) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128K tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K tokens | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más directa: este ajuste parte de Qwen2.5-1.5B-Instruct y no documenta mejoras medibles sobre él. Frente a Llama 3.2 1B o SmolLM2-1.7B, comparte categoría de tamaño y licencia permisiva (salvo la licencia comunitaria de Llama), pero carece de benchmarks publicados que permitan situarlo.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones que permitan verificar la calidad del ajuste frente al modelo base.
- La model card es mínima: no detalla el dataset de entrenamiento, el número de tokens, la composición de MuSiQue ni el objetivo exacto del ajuste.
- Riesgo de alucinación inherente a los modelos de 1,5B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Ventana de contexto: no confirmada; el nombre sugiere 2K tokens, lo que limitaría conversaciones largas y documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un ajuste fino sobre Qwen2.5 conviene revisar también las condiciones del modelo base original.
- Al ser un ajuste de un usuario individual con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación por la comunidad.
- No se documenta soporte de tool calling ni de agentes tras el ajuste; no asumir que se conservan las capacidades del modelo base.
- Para producción, se recomienda evaluar el modelo frente al base Qwen2.5-1.5B-Instruct y considerar el uso del checkpoint original si no se necesita la especialización en reescritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
