# BrokenArkStudios/Broken-Ark-Storyteller-LiteRT

## Resumen

Broken Ark Storyteller 2B Turbo es un modelo de generacion de texto especializado en narrativa interactiva y roleplay, desarrollado por Broken Ark Studios como componente del motor de historias de su videojuego AI Storyteller. Se trata de una version modificada de Google Gemma 4 E2B, convertida al formato `.litertlm` del runtime LiteRT-LM de Google para poder ejecutarse en la GPU de telefonos Android mediante OpenCL, con fallback a CPU.

El modelo se distribuye como un unico archivo de 2,6 GB con pesos cuantizados a 4 bits en bloques de 32 y una ventana de contexto de 12.288 tokens, dimensionada para mantener coherencia en historias largas. Su proposito es generar ficcion de forma ininterrumpida: el autor ajusto el comportamiento de rechazo para que el modelo no decline peticiones de narrativa, incluyendo contenido para adultos cuando la aplicacion anfitriona lo habilita.

Es relevante dentro del ecosistema de IA on-device porque demuestra un caso de uso concreto de LiteRT-LM como alternativa a llama.cpp en dispositivos moviles, con mejoras declaradas de velocidad de lectura (~10x) y escritura (~2x) frente a la version GGUF del mismo modelo corriendo en CPU. Fuera de su aplicacion original tiene utilidad limitada: es un modelo de 2B parametros, solo en ingles y empaquetado en un formato poco comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Google Gemma 4 E2B); detalles completos no disponibles |
| Parametros totales | 2B (según denominacion del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens |
| Tipos de cuantizacion | 4 bits en bloques de 32 (unico formato publicado) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); version GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 E2B, un transformer de aproximadamente 2.000 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la documentacion de Gemma 4 y no se reproducen en la model card.

Las modificaciones introducidas por Broken Ark Studios son dos. Primero, un ajuste del comportamiento de rechazo para eliminar las negativas a generar ficcion, lo que habilita narrativa madura. Segundo, la conversion al formato `.litertlm` con pesos a 4 bits en bloques de 32 y contexto ampliado a 12.288 tokens. El runtime LiteRT-LM permite la ejecucion acelerada en GPU movil via OpenCL, lo que constituye la innovacion practica principal frente a alternativas como llama.cpp en CPU.

## Capacidades

- Generacion de texto narrativo: ficcion interactiva, storytelling y roleplay con personajes.
- Conversacion multi-turno con formato de chat Gemma 4 (`<|turn>user … <turn|>`).
- Generacion de narrativa madura cuando la aplicacion anfitriona lo permite (temas para adultos).
- Ejecucion on-device en Android con aceleracion GPU (OpenCL) o CPU.
- Contexto de 12.288 tokens para mantener coherencia en historias largas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Narrativa interactiva en juegos moviles: el modelo esta disenado para generar respuestas narrativas coherentes en tiempo real dentro de una app Android, aprovechando la aceleracion OpenCL para reducir la latencia percibida por el jugador.
- Roleplay conversacional: su ajuste contra rechazos permite mantener personajes y tramas sin interrupciones, adecuado para experiencias de ficcion inmersivas.
- Generacion de ficcion por capitulos: los 12.288 tokens de contexto permiten arrastrar resumenes de trama y fichas de personajes entre escenas sin perder consistencia.
- Prototipado de experiencias narrativas on-device: util para desarrolladores que quieran evaluar LiteRT-LM como runtime alternativo a llama.cpp en Android.
- Asistente de escritura creativa en ingles: generacion de borradores de escenas, dialogos y descripciones en dispositivos con 8 GB o mas de RAM.
- Demostraciones de IA local sin conexion: al ejecutarse en el telefono, permite experiencias de generacion de texto sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es comparativa y cualitativa: en un Galaxy S23 Ultra, la version LiteRT lee historias aproximadamente 10 veces mas rapido y escribe aproximadamente 2 veces mas rapido que la version GGUF del mismo modelo ejecutada en CPU con llama.cpp.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 2,6 GB; se recomienda un dispositivo Android con 8 GB o mas de RAM.
- GPU: aceleracion via OpenCL en la GPU integrada del telefono (validado en Galaxy S23 Ultra); fallback a CPU disponible.
- Consumer GPU de escritorio: no es el objetivo del formato; no se documenta soporte para A100, H100 o RTX 4090.
- Despliegue: requiere LiteRT-LM 0.19 o superior. No compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI; para esos runtimes existe la version GGUF en el repo hermano.
- Latencia y throughput: no se publican cifras absolutas (tokens/s); solo la comparativa relativa frente a GGUF en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Broken Ark Storyteller 2B Turbo | 2B | 12.288 | `.litertlm` (4 bits) | Apache 2.0 | Optimizado para GPU movil via LiteRT-LM; solo ingles |
| Broken Ark Storyteller (GGUF) | 2B | no disponible | GGUF | Apache 2.0 | Misma base, pensado para llama.cpp en CPU |
| Google Gemma 4 E2B | 2B | no disponible | safetensors y otros | Apache 2.0 | Modelo base sin ajuste de rechazos ni conversion LiteRT |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Tamano de 2B parametros: capacidad de razonamiento y conocimiento limitados frente a modelos mayores.
- Riesgo de alucinacion y de incoherencia narrativa en historias muy largas pese al contexto de 12.288 tokens.
- El ajuste contra rechazos puede producir contenido inapropiado si se usa fuera de la aplicacion; el filtrado de contenido maduro recae en la aplicacion anfitriona.
- Prohibido explicitamente generar contenido sexual con menores o cualquier uso ilegal.
- Formato `.litertlm` poco extendido: requiere LiteRT-LM 0.19+ y limita la integracion con tooling estandar.
- Sin datos publicados de benchmarks, sesgos o evaluaciones de seguridad independientes.
- Broken Ark Studios no esta afiliado ni respaldado por Google; la licencia Apache 2.0 se hereda de Gemma 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-LiteRT
- Version GGUF: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-GGUF
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio del desarrollador: https://brandonmysliwiec.com/games/index.html
