# DewTechAI/Qwen3-TTS-12Hz-1.7B-CustomVoice

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice es un modelo de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, publicado en Hugging Face bajo el espacio DewTechAI (repositorio espejo del modelo original de Qwen). Emplea una arquitectura de modelo de lenguaje discreto multi-codebook que modela el habla de extremo a extremo, apoyada en el tokenizador de audio Qwen3-TTS-Tokenizer-12Hz para comprimir y reconstruir la señal acústica.

La variante CustomVoice está orientada al control de estilo sobre un conjunto cerrado de nueve timbres premium que cubren combinaciones de género, edad, idioma y dialecto, mediante instrucciones en lenguaje natural. Soporta generación en streaming y no streaming con una arquitectura híbrida de doble pista, con latencia de extremo a extremo declarada de hasta 97 ms.

El modelo cubre diez idiomas principales (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y se distribuye con licencia Apache 2.0 y pesos en safetensors, con 1.916.676.352 parámetros y un repositorio de 4,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook de extremo a extremo con tokenizador acústico Qwen3-TTS-Tokenizer-12Hz (12 Hz) y arquitectura de streaming híbrida de doble pista |
| Parametros totales | 1.916.676.352 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano; además, perfiles de voz dialectales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de modelo de lenguaje discreto multi-codebook que realiza modelado de voz de extremo a extremo. A diferencia de los esquemas tradicionales LM + DiT, evita cuellos de botella de información y errores en cascada entre etapas. La representación acústica se gestiona mediante el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime la señal de voz a 12 Hz conservando información paralingüística y características del entorno acústico, y permite reconstrucción de alta fidelidad con una arquitectura no DiT de baja complejidad.

La generación en streaming se apoya en una arquitectura híbrida de doble pista que permite, con un único modelo, producir en modo streaming y no streaming; según la documentación, puede emitir el primer paquete de audio tras introducir un solo carácter, con latencia de extremo a extremo de hasta 97 ms. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card menciona una integración profunda con la comprensión semántica del texto para ajustar tono, ritmo y expresión emocional de forma adaptativa.

## Capacidades

- Síntesis de voz de extremo a extremo en diez idiomas principales y con perfiles de voz dialectales.
- Control de estilo mediante instrucciones en lenguaje natural sobre nueve timbres premium que combinan género, edad, idioma y dialecto.
- Control adaptativo de tono, velocidad de habla y expresión emocional en función de las instrucciones y de la semántica del texto.
- Generación en streaming y no streaming con el mismo modelo.
- Baja latencia de streaming (hasta 97 ms declarados de extremo a extremo).
- Mayor robustez frente a texto de entrada ruidoso, según la documentación del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de visión o audio de entrada: no disponible (el pipeline es text-to-speech).

## Casos de uso

- Asistentes de voz en tiempo real: la latencia de 97 ms y la generación en streaming permiten integrar el modelo en bucles de conversación interactiva donde el primer audio debe llegar antes de completar la frase.
- Atención al cliente telefónica o por voz: los nueve timbres con control de género, edad e idioma permiten asignar voces consistentes a distintos flujos de atención y ajustar el tono según la instrucción.
- Audiolibros y narración: el control de prosodia y emoción basado en instrucciones y semántica del texto permite adaptar la narración a diálogos, escenas y cambios de registro.
- Localización de contenido a diez idiomas: el soporte multilingüe y los perfiles dialectales facilitan doblaje y locución para mercados de habla china, inglesa, japonesa, coreana, alemana, francesa, rusa, portuguesa, española e italiana.
- Generación de avisos y notificaciones dinámicas: la síntesis rápida con streaming permite producir mensajes de voz personalizados en sistemas de transporte, domótica o alertas críticas.
- Prototipado de interfaces de voz: al estar bajo Apache 2.0 y distribuirse en safetensors con un paquete qwen-tts y soporte en vLLM, se puede desplegar en entornos de desarrollo para validar experiencias de usuario antes de invertir en infraestructura de producción.
- Contenido educativo y accesibilidad: la variabilidad de timbres y el control de velocidad y tono permiten generar materiales leídos para personas con discapacidad visual o para formación en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos safetensors en precisión original (FP16/BF16): en torno a 3,8-4 GB solo para pesos, más memoria para el tokenizador y buffers de streaming; con cuantización a 8 bits bajaría a aproximadamente 2 GB y a 4 bits a alrededor de 1 GB (valores estimados a partir de los 1,916 mil millones de parámetros, no publicados por el autor).
- GPU recomendadas: no disponibles de forma oficial; por tamaño, el modelo cabe en GPU de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090) en precisión reducida o cuantización, y en GPU de datacenter (A100, H100) para cargas concurrentes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más; no se especifica un requisito mínimo oficial.
- Opciones de despliegue: paquete qwen-tts, vLLM (la documentación indica carga automática de pesos), descarga manual mediante huggingface-cli o ModelScope; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: latencia de extremo a extremo de hasta 97 ms en streaming según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Streaming | Control por instrucciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | no disponible | Sí | Sí (9 timbres premium) | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7B | no disponible | Sí | Sí (diseño de voz por descripción) | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | Sí | No; clonación de voz de 3 segundos | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B | no disponible | Sí | No indicado | Apache 2.0 | Hugging Face y ModelScope |

## Limitaciones y advertencias

- No se han publicado métricas de benchmarks ni evaluaciones objetivas de calidad de voz en la información disponible.
- El conjunto de timbres está limitado a nueve perfiles predefinidos; para voces personalizadas o clonación se debe usar la variante Base, no CustomVoice.
- No se especifican sesgos conocidos ni el número de tokens o composición del corpus de entrenamiento, lo que dificulta evaluar riesgos de sesgo lingüístico o de género.
- Riesgo de alucinación o de artefactos acústicos en textos fuera de dominio, ruidosos o con caracteres no cubiertos por los diez idiomas soportados.
- Los idiomas no listados explícitamente no están garantizados; la documentación no detalla el nivel de calidad por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del tokenizador Qwen3-TTS-Tokenizer-12Hz, que es una dependencia separada.
- El repositorio DewTechAI/Qwen3-TTS-12Hz-1.7B-CustomVoice es un espejo con 0 descargas y 0 likes; para producción se recomienda verificar el repositorio oficial de Qwen y la integridad de los pesos.
- No se documentan requisitos mínimos de hardware ni procesos de despliegue en producción más allá de qwen-tts y vLLM.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/DewTechAI/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Repositorio oficial de referencia (Qwen): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paper referenciado en los tags: arxiv:2601.15621
- Imagen de introducción: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- Diagrama de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
