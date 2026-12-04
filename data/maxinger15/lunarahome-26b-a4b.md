# Maxinger15/LunaraHome-26B-A4B

## Resumen

LunaraHome 26B-A4B es un ajuste fino (fine-tune) experimental de Gemma 4 orientado a domotica, desarrollado por el usuario Maxinger15. Su objetivo es convertir lenguaje natural en llamadas a herramientas (tool calls) estructuradas para Home Assistant y Music Assistant, con el aleman como idioma principal y el ingles como complemento. El modelo parte de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un Gemma 4 de arquitectura MoE con 25.805.936.206 parametros totales, y se distribuye como un unico fichero `model.safetensors` en BF16 de 51,61 GB.

La adaptacion se realizo mediante LoRA sobre las proyecciones Q/V de la atencion de texto (rank 8, alpha 16), con solo 2.795.520 parametros entrenados, que posteriormente se fusionaron con la base. El entrenamiento se centra en frases cotidianas en aleman para encender luces, consultar estados, controlar musica y pedir aclaraciones cuando el dispositivo objetivo es ambiguo.

La relevancia del modelo es acotada pero clara: es una de las pocas propuestas abiertas especificamente disenadas para asistentes de voz locales sobre Home Assistant, publicada bajo licencia Apache 2.0 y con un benchmark propio de desarrollo que reporta 750 de 800 tool calls correctos (93,75%) en su version v0.1. Es un modelo experimental, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), con adaptacion LoRA en atencion de texto |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (denominacion A4B del modelo base; no confirmado explicitamente en la model card) |
| Longitud de contexto | no disponible (longitud de secuencia de entrenamiento: hasta 6.144 tokens) |
| Tipos de cuantizacion | BF16 (unico formato publicado en v0.1-bf16); el base es QAT q4_0 desquantizado |
| Idiomas soportados | Aleman (principal), ingles (complementario) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico `model.safetensors`, 51,61 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en configuracion MoE (26B totales, variante A4B), con capacidades multimodales de imagen-texto a texto en la base. El ajuste fino se limita a la atencion de texto: se aplico LoRA de rank 8 y alpha 16 sobre las proyecciones Q y V, entrenando 2.795.520 parametros. La vision y los expertos MoE no fueron adaptados. El paquete final es un modelo BF16 completamente fusionado con la base, sin necesidad de descargar la base ni un adaptador PEFT por separado.

Los datos de entrenamiento de la base v3 incluyen 18.815 filas provenientes de un corpus de domotica propio y fuentes publicas curadas: Home Assistant Requests V2 y V5 Native, intents oficiales de HA, MASSIVE, xLAM, ToolACE, Glaive y OpenAssistant, ademas de datos Hermes heredados del linaje del adaptador. Para la continuacion v3.1 se anadieron 2.400 variantes sinteticas de inventario de dispositivos mezcladas con 2.400 ejemplos de replay del conjunto amplio, con el fin de cubrir nuevos contextos de dispositivos y habitaciones sin perder capacidades previas. El entrenamiento corrio 600 pasos con learning rate 5e-5, batch efectivo 8 y optimizador y scheduler reinicializados. La plantilla de chat es la nativa de Gemma con el modo de razonamiento (etiquetas think) desactivado.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, con foco en frases cotidianas de domotica.
- Tool calling / function calling estructurado: recibe el inventario de dispositivos, habitaciones y herramientas como contexto y emite llamadas en formato estructurado.
- Seleccion de dispositivos y habitaciones a partir de descripciones ambiguas ("la luz del salon", "las luces de abajo").
- Consultas de estado ("¿sigue sonando musica en el dormitorio?").
- Control de reproduccion musical mediante Music Assistant.
- Formulacion de preguntas de aclaracion cuando varios dispositivos coinciden con la peticion.
- Gestion de falsos disparos (peticiones que no deben generar ninguna accion).
- Capacidad multimodal heredada de la base (image-text-to-text), aunque no fue adaptada en este fine-tune.
- Razonamiento extendido: no disponible en esta configuracion (thinking desactivado).

## Casos de uso

- Asistente de voz local para Home Assistant: el modelo recibe el inventario de entidades y herramientas de la instancia y traduce ordenes en aleman a llamadas de servicio ejecutables por la integracion, sin depender de la nube.
- Control de iluminacion por habitacion: peticiones como "enciende la lampara de pie del salon" se resuelven mapeando la descripcion al `entity_id` correcto del inventario proporcionado en el contexto.
- Consultas de estado agregadas: "¿queda alguna luz encendida abajo?" se transforma en una consulta sobre el subconjunto de entidades de la planta baja, aprovechando el entrenamiento con inventarios sinteticos variados.
- Reproduccion de musica por estancia: integracion con Music Assistant para lanzar reproduccion en una habitacion concreta mediante tool calls al reproductor correspondiente.
- Desambiguacion interactiva: cuando la orden no identifica un dispositivo unico, el modelo genera una pregunta de aclaracion en lugar de ejecutar una accion erronea, lo que reduce falsos positivos en produccion.
- Filtrado de falsos disparos en pipelines de wake-word: el modelo fue entrenado para no emitir tool calls ante entradas que no son ordenes, util como segunda etapa de validacion tras el reconocimiento de voz.
- Prototipado de integraciones propias: al recibir las herramientas como contexto, permite anadir funciones de historial u otras capacidades sin reentrenar, siempre que la integracion las exponga.

## Benchmarks y rendimiento

Resultados del benchmark de desarrollo propio del autor (v0.1 frente al adaptador de partida v3, sobre las mismas entradas fijas):

| Metrica | v3 (partida) | v0.1 | Casos totales |
|---|---|---|---|
| Tool calls correctos | 732 | 750 | 800 |
| Decision de texto | 199 | 196 | 200 |
| Silencio (no accion) | 104 | 104 | 104 |
| Falsos disparos reales | 50 | 50 | 50 |
| Puntuacion de texto exacto general | 72 | 70 | 160 |
| Retencion en eleccion multiple | 416 | 404 | 512 |

En tool calls, 26 mejoras compensan 8 regresiones, con una ganancia neta de 18 casos (2,25 puntos porcentuales). El autor advierte que es un benchmark de desarrollo propio, que las entradas y salidas completas no son publicas y que las cifras se recalcularon sobre el adaptador antes de la exportacion BF16, sin repetir el benchmark completo sobre el modelo fusionado. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia en BF16: al menos 52 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un nodo con 80 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`. En consumer GPU no cabe en BF16.
- Cuantizacion: el repositorio solo publica BF16; para GPUs de consumo (RTX 4090 24 GB, RTX 3090 24 GB) seria necesario cuantizar a 4-8 bits por cuenta propia, sin garantia del autor.
- Despliegue: Transformers 5.17.0 con PyTorch 2.8.0 (entorno verificado), `Gemma4ForConditionalGeneration`, `attn_implementation="sdpa"`. No se mencionan integraciones verificadas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LunaraHome 26B-A4B | 25,8B (MoE) | no disponible | Domotica aleman (HA/Music Assistant) | Apache 2.0 | Hugging Face, BF16 |
| Gemma 4 26B-A4B (base) | 25,8B (MoE) | no disponible | Proposito general multimodal | Gemma Terms | Hugging Face |
| Modelos de function calling generalistas (xLAM, ToolACE y similares) | variable | variable | Tool calling generico | variable | Hugging Face |

No se dispone de datos publicos comparativos de rendimiento entre LunaraHome y alternativas de domotica, ya que el benchmark del autor es interno y no reproducible con las entradas privadas.

## Limitaciones y advertencias

- Modelo experimental (v0.1): no hay garantias de estabilidad ni de calidad en produccion.
- Benchmark propio no reproducible: entradas y salidas completas no son publicas y el benchmark no se repitio sobre el modelo fusionado BF16.
- Cobertura limitada de idiomas: aleman como foco e ingles como complemento; el castellano no esta entrenado.
- Regresiones medidas: el ajuste empeoro ligeramente la decision de texto (199 a 196 de 200) y la retencion en eleccion multiple (416 a 404 de 512), lo que sugiere cierta perdida de capacidades generales.
- Riesgo de alucinacion de entidades: si el inventario de dispositivos no se proporciona correctamente en el contexto, el modelo puede emitir tool calls hacia dispositivos inexistentes.
- Dependencia de la integracion: funciones de historial u otras herramientas solo funcionan si la integracion las expone explicitamente.
- Vision y expertos MoE no adaptados: las capacidades multimodales heredadas no fueron validadas en este fine-tune.
- Licencia Apache 2.0 sobre el ajuste, pero el modelo base Gemma 4 esta sujeto a los terminos de Google; conviene revisar `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- Requisitos de hardware elevados: 51,61 GB en BF16 sin versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxinger15/LunaraHome-26B-A4B
- Rama BF16 verificada (v0.1-bf16): https://huggingface.co/Maxinger15/LunaraHome-26B-A4B/tree/v0.1-bf16
- Avisos de licencia y procedencia: https://huggingface.co/Maxinger15/LunaraHome-26B-A4B/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Discord del proyecto: https://discord.gg/AfEasaASzB
