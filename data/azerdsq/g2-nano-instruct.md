# AZERDSQ/G2-nano-instruct

## Resumen

G2-nano-instruct es un modelo de lenguaje causal de 60,03 millones de parametros, desarrollado por el usuario AZERDSQ y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la version con ajuste supervisado de instrucciones (SFT) del checkpoint G2-nano-base, entrenado desde cero sobre una unica NVIDIA Jetson Orin Nano con 8 GB de memoria unificada. La arquitectura sigue el esquema de un Transformer decoder-only estilo Llama, con 14 capas, atencion GQA y codificacion posicional RoPE.

El modelo resuelve el problema de disponer de un checkpoint de generacion de texto ejecutable en hardware de muy baja capacidad, pero su propia model card advierte de que no supone una mejora sobre G1-nano-instruct y de que el SFT reduce la media de la suite de siete tareas de 42,13 % a 40,16 %. Por tanto, su interes es principalmente documental o de investigacion sobre entrenamiento desde cero en dispositivos limitados, no como modelo de produccion para conversacion.

Con 2.048 tokens de contexto, vocabulario de 16.388 tokens (16.384 de SentencePiece mas cuatro tokens de chat) y entrenamiento unicamente en ingles, el modelo esta orientado a experimentacion con arquitecturas pequenas y a servir de referencia reproducible en el ecosistema de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal-LM) |
| Parametros totales | 60.033.600 (60,03 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se menciona ejecucion via Ollama sin detallar cuantizaciones) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por implementacion custom) |

Detalles adicionales de arquitectura: 14 capas, hidden size 576, GQA con 9 cabezas de consulta y 1 cabeza KV, head_dim 64, RoPE con theta=10000, SwiGLU con hidden 1664 y normalizacion RMSNorm.

## Arquitectura y entrenamiento

G2-nano-instruct es un Transformer decoder-only de estilo Llama con 14 capas, dimension oculta 576 y atencion por consultas agrupadas (GQA) configurada con 9 cabezas de consulta por cada cabeza KV de dimension 64. La codificacion posicional emplea RoPE con theta=10000, la red feed-forward usa SwiGLU con dimension intermedia 1664 y la normalizacion es RMSNorm. El vocabulario consta de 16.384 tokens SentencePiece mas cuatro tokens de chat (`<|user|>`, `<|assistant|>`, `<|end|>` y `<|system|>`), lo que da un total de 16.388 tokens.

El preentrenamiento utilizo texto en ingles procedente de web y libros, con objetivo de prediccion causal del siguiente token. Sobre ese checkpoint base se aplico un ajuste supervisado de instrucciones (SFT) con datos de conversacion publicos en ingles, anadiendo los tokens de chat. Todo el proceso se ejecuto en una unica NVIDIA Jetson Orin Nano con 8 GB de memoria unificada. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO, datos que figuran como no disponibles. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, SSM hibrido u otras).

## Capacidades

- Generacion de texto autoregresiva en ingles, en un unico turno o en conversaciones cortas mediante tokens de chat.
- Razonamiento y respuesta a preguntas basicas, limitado por el tamano de 60 M de parametros y el contexto de 2.048 tokens.
- Sin datos sobre soporte de tool calling o function calling (no disponible).
- Sin datos sobre soporte de agentes o razonamiento multi-paso (no disponible).
- Capacidad multilingue: no, el modelo esta entrenado solo en ingles.
- Sin capacidad de vision, audio ni modo de razonamiento extendido documentado.
- Inferencia unicamente de secuencia simple: no admite inferencia por lotes con padding.

## Casos de uso

- Experimentacion academica con modelos de lenguaje pequenos: permite reproducir en una Jetson Orin Nano un pipeline completo de preentrenamiento y SFT desde cero, util como linea base en estudios de scaling.
- Prototipado de interfaces conversacionales en dispositivos embebidos con menos de 8 GB de memoria, usando la plantilla de chat integrada y los tokens de rol para turnos breves.
- Pruebas de evaluacion con `lm-evaluation-harness` (version 0.4.11): el checkpoint viene acompanado de resultados medidos en siete tareas, lo que facilita su uso como referencia comparativa en estudios de evaluacion.
- Docencia sobre arquitecturas Transformer modernas: sus 14 capas con GQA, RoPE, RMSNorm y SwiGLU permiten ilustrar practicas actuales en un modelo de apenas 60 M de parametros.
- Despliegue rapido con Ollama (`ollama run azerdsq/g2-nano-instruct`) para demostraciones locales sin GPU dedicada, gracias al bajo consumo de memoria.
- Analisis de efectos del SFT sobre el rendimiento: al publicarse junto a G2-nano-base, sirve para estudiar el impacto del ajuste de instrucciones en tareas de conocimiento (la media cae de 42,13 % a 40,16 %).

## Benchmarks y rendimiento

Resultados zero-shot sobre conjuntos de test completos, evaluados con `lm-evaluation-harness` 0.4.11 y metrica `acc`:

| Tarea | G2-nano-instruct | G2-nano-base |
|---|---:|---:|
| LAMBADA (OpenAI) | 24,72 % | 24,37 % |
| PIQA | 58,71 % | 58,60 % |
| WinoGrande | 50,99 % | 51,46 % |
| ARC-Easy | 39,10 % | 44,11 % |
| ARC-Challenge | 21,25 % | 19,11 % |
| HellaSwag | 27,47 % | 27,36 % |
| SciQ | 58,90 % | 69,90 % |
| **Media** | **40,16 %** | **42,13 %** |

El SFT empeora la media general, con caidas destacadas en SciQ (11 puntos) y ARC-Easy (5 puntos), pese a ligeras mejoras en LAMBADA, ARC-Challenge y HellaSwag.

## Requisitos de hardware

- Inferencia en la Jetson Orin Nano con 8 GB de memoria unificada, entorno para el que fue disenado el entrenamiento; el repositorio ocupa 0,2 GB, por lo que el checkpoint cabe con holgura en cualquier GPU consumer.
- VRAM estimada: en FP32 los 60 M de parametros ocupan aproximadamente 240 MB mas overhead; en cuantizacion de 8 bits o 4 bits el requisito seria inferior, aunque la model card no documenta cuantizaciones concretas.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, tarjetas integradas con mas de 1 GB de memoria) y en dispositivos embebidos como Jetson.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` y Ollama mediante `azerdsq/g2-nano-instruct`. No se documenta compatibilidad con vLLM, TGI, llama.cpp u otras herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| G2-nano-instruct | 60,03 M | 2.048 | Apache 2.0 | Media de 40,16 % en siete tareas |
| G2-nano-base | 60,03 M | 2.048 | Apache 2.0 | Media de 42,13 %; checkpoint preentrenado |
| G1-nano-instruct | no disponible | no disponible | no disponible | El autor indica que es preferible para chat |

El propio autor descarta G2-nano-instruct como alternativa a G1-nano-instruct. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion tras el SFT: la media de siete tareas baja de 42,13 % a 40,16 %; el autor recomienda usar G1-nano-instruct para conversacion.
- Solo ingles: no soporta otros idiomas.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- 60 M de parametros limitan la retencion de conocimiento factual y aumentan el riesgo de alucinacion; la model card prohibe su uso para verificacion de hechos.
- No admite inferencia por lotes con padding; solo generacion de una secuencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del repositorio; conveniente revisar el codigo antes de desplegarlo.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion, pero los datos de entrenamiento, el codigo de entrenamiento y los checkpoints intermedios no se incluyen.
- Uso desaconsejado por el autor para decisiones de alto riesgo, consejo medico o legal y acciones autonomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZERDSQ/G2-nano-instruct
- Checkpoint base: https://huggingface.co/AZERDSQ/G2-nano-base
- Organizacion en Hugging Face: https://huggingface.co/AZERDSQ
- Ollama: https://ollama.com/azerdsq/g2-nano-instruct
