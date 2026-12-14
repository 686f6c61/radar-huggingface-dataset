# ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit

## Resumen

Gemma-4-31B-Persona-Voice-mlx-4bit es una cuantización de 4 bits en formato MLX del modelo ego-ai/Gemma-4-31B-Persona-Voice, un ajuste fino orientado a conversaciones de voz y agentes telefónicos construido sobre la base google/gemma-4-31B-it. El autor, ego-ai, lo distribuye como el modelo por defecto en Apple Silicon de open-cascade, su motor de código abierto de llamadas speech-to-speech, de modo que puede servirse directamente sin paso de conversión adicional. El repositorio ocupa 17,3 GB y está pensado para ejecutarse en equipos Mac con chip de la familia M.

El modelo hereda la arquitectura transformer de la familia Gemma 4 con 31B parámetros (según el nombre del modelo; el recuento no está verificado) y se ofrece únicamente en inglés. Su relevancia actual radica en que empaqueta un modelo conversacional de gran tamaño en un formato que cabe en memoria unificada de un Mac Studio y alcanza velocidades de decodificación utilizables en tiempo real para llamadas de voz, con una latencia de respuesta medida de 1,48 s de mediana en una llamada de 7 turnos.

La ficha se centra en esta variante MLX cuantizada; los resultados completos, vídeos de llamadas y ejemplos se publican en la model card principal del autor en formato GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según modelo base) |
| Parámetros totales | 31B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX); el modelo base dispone de variante GGUF y 8 bits según la model card |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con librería MLX (repo de 17,3 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El modelo deriva de google/gemma-4-31B-it mediante un ajuste fino realizado por ego-ai para convertirlo en un modelo de persona orientado a voz y conversación telefónica (etiquetas voice, conversational, phone-call, voice-agent). Sobre esa base se ha aplicado una cuantización de 4 bits en formato MLX para Apple Silicon, que reduce el peso a 17,3 GB.

La model card indica que el modelo admite un modo de razonamiento (thinking) configurable y que la configuración recomendada para el servidor es temperatura 0,9 con thinking desactivado. También se ha evaluado la pérdida de calidad de la cuantización de 4 bits frente a 8 bits mediante un juez ciego: la variante de 4 bits fue preferida en el 51 % de los casos (intervalo [0,46, 0,56]), lo que sugiere una degradación prácticamente indistinguible respecto a 8 bits.

## Capacidades

- Generación de texto conversacional en inglés con una persona definida por el prompt del usuario (el prompt determina quién responde).
- Conversación multi-turno orientada a llamadas telefónicas y agentes de voz.
- Integración en pipelines speech-to-speech mediante el motor open-cascade (reconocimiento de voz, generación y síntesis de voz).
- Modo de razonamiento (thinking) activable o desactivable mediante argumentos de plantilla de chat.
- Servido con API compatible con OpenAI a través de mlx_lm.server.
- Soporte de cuantización 4 bits para ejecución local en Apple Silicon.
- Capacidades de tool calling, function calling, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes telefónicos automatizados: el modelo actúa como el componente de generación de respuestas en una pila speech-to-speech completa (open-cascade), gestionando turnos conversacionales con una latencia de respuesta de 1,48 s de mediana en llamadas de 7 turnos, adecuada para interacción telefónica natural.
- Recepcionista virtual o atención al cliente por voz: al definirse la persona mediante el prompt, se puede configurar un asistente con un rol concreto (por ejemplo, recepción de una clínica o soporte de primer nivel) que mantenga el contexto de la llamada.
- Demostraciones y prototipado local de asistentes de voz: el flujo de open-cascade permite arrancar el servicio con un solo comando y probar en el navegador en http://127.0.0.1:8080, útil para validar ideas sin infraestructura en la nube.
- Investigación en interacción voz-texto: al ejecutarse íntegramente en local en un Mac Studio (pila completa con un pico de 29,7 GB en una llamada de 14 minutos), facilita experimentos reproducibles sin enviar audio a terceros.
- Servicio de inferencia compatible con OpenAI en estaciones de trabajo Mac: mediante mlx_lm.server se puede exponer el modelo como endpoint y conectarlo a herramientas que ya consuman la API de OpenAI.
- Evaluación de personas conversacionales: el ajuste fino sobre Gemma 4 permite comparar distintas definiciones de personaje en un mismo modelo base, con la ventaja de que la variante de 4 bits conserva la calidad de la de 8 bits según el juez ciego.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de ejecución en un Mac Studio M5 Ultra:

| Métrica | Valor |
|---|---|
| Memoria tras la carga | 17 GB |
| Velocidad de decodificación | 43,9 tokens/s (mediana) |
| Latencia de respuesta, llamada de 7 turnos | 1,48 s (mediana) |
| Llamada local de 14 minutos | pico de pila completa 29,7 GB; latencia de respuesta 2,02 s (mediana) |
| Preferencia 4 bits frente a 8 bits (juez ciego) | 0,51 [0,46, 0,56] |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17 GB tras la carga en el caso medido (Mac Studio M5 Ultra); el repositorio ocupa 17,3 GB.
- Equipos recomendados: Mac con 48 GB o más de memoria unificada ejecuta la pila completa de llamada en local; con 36 GB se ejecuta el modelo con voz alojada en servidor, aunque de forma ajustada.
- GPU consumer: el formato MLX está orientado a Apple Silicon; no se proporcionan datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx_lm.server (API compatible con OpenAI), open-cascade (motor de llamadas speech-to-speech), y variantes GGUF del modelo base para otros entornos.
- Latencia y throughput: 43,9 tokens/s de decodificación y 1,48 s de latencia de respuesta en llamada de 7 turnos en Mac Studio M5 Ultra.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, el propio autor publica una variante de 8 bits y una variante GGUF del mismo modelo base; la comparación de calidad entre 4 y 8 bits arroja una preferencia de 0,51 a favor de 4 bits según el juez ciego, sin diferencias significativas.

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El recuento de 31B parámetros procede del nombre del modelo y no está verificado, por lo que no debe usarse para inferir requisitos de memoria distintos de los medidos.
- El formato MLX limita su uso a Apple Silicon; no es directamente desplegable en GPUs NVIDIA con vLLM o TGI.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación en la información disponible.
- La voz por defecto de open-cascade (Breeze) es de investigación y no comercial; para uso comercial debe seleccionarse TTS_VOICE=aiden, que es Apache-2.0.
- Las llamadas realizadas en la página de prueba son grabadas y conservadas por Ego (audio, palabras y tiempos), lo que plantea consideraciones de privacidad.
- La licencia Apache-2.0 del modelo no cubre automáticamente los componentes de voz del ecosistema open-cascade.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit
- Model card principal (GGUF): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Discord: https://discord.gg/MTSG8Cw72
