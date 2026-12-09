# muzammilsoft/zool-ai-ft0.5

## Resumen

Zool-AI-ft0.5 es un modelo de lenguaje de 0,5 mil millones de parametros desarrollado por muzammilsoft (proyecto Zool-AI) y ajustado mediante QLoRA sobre Qwen2.5-0.5B-Instruct para conversar en dialecto sudanes del arabe. Su proposito es llevar un asistente conversacional dialectal a dispositivos de gama baja y moviles, por lo que se distribuye exclusivamente en formato TFLite con cuantizacion dinamica int8, pensado para el motor LiteRtDirectEngine de la aplicacion Zool-AI.

El repositorio corresponde a la version v3 del ajuste, centrada en "hechos sudaneses" (moneda, independencia, ciudades, gastronomia, historia, cultura, refranes, vocabulario y traduccion arabe estandar-dialecto). El conjunto de datos de entrenamiento es pequeno: 4082 ejemplos de entrenamiento y 149 de evaluacion, con 2500 ejemplos de anclaje procedentes de la version v2. El modelo base aporta una ventana de contexto nativa de 32 768 tokens, aunque la exportacion TFLite incluida usa una firma `prefill_512`, lo que limita el contexto efectivo de esa variante a 512 tokens.

Es relevante ahora por su enfoque de despliegue en el borde (edge AI) para un dialecto arabe poco cubierto por los modelos comerciales, y por su honestidad metodologica: la propia model card documenta un resultado interno de 4/20 en un conjunto de 20 preguntas y advierte de que varias respuestas correctas degeneran en texto incoherente. No es un modelo de proposito general ni compite en benchmarks estandar; es una pieza de un producto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste QLoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (0.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; firma TFLite `prefill_512` con contexto efectivo de 512 tokens (el nombre del archivo sugiere kv de 1024) |
| Tipos de cuantizacion | dynamic_int8 (TFLite); no se publican otros formatos |
| Idiomas soportados | arabe, con enfasis en dialecto sudanes (tag `ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`zool-ai-ft0.5_q8_ekv1024.tflite`, 511 069 680 bytes) + `tokenizer.json` |
| Tamano del repositorio | 1,0 GB |
| Vocabulario | 151 936 tokens |
| Formato de chat | ChatML |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con atencion por causalidad estandar y sin mecanismos hibridos ni atencion lineal. El ajuste se realizo con QLoRA (rango 64, alpha 128, 3 epocas) sobre un corpus compuesto por datos factuales sudaneses redactados manualmente y 2500 ejemplos de anclaje de la version v2, destinados a mitigar el olvido catastrofico del comportamiento conversacional previo. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

La innovacion tecnica del proyecto no esta en el entrenamiento sino en la exportacion: la conversion y el merge se hicieron mediante `litert-torch` (ejemplo de Qwen) con cuantizacion `dynamic_int8`, generando un artefacto TFLite de 511 MB con dos firmas, `decode` y `prefill_512`, que permiten precarga de contexto y decodificacion incremental en el motor de inferencia del dispositivo. El conjunto de evaluacion de 20 preguntas se mantuvo aislado del entrenamiento con una comprobacion documentada de solapamiento (0 infracciones), lo que da cierta validez al protocolo interno aunque la muestra sea minima.

## Capacidades

- Generacion de texto conversacional en dialecto sudanes del arabe, con prompt de sistema en ChatML.
- Respuesta a preguntas factuales sobre Sudan: moneda, independencia, ciudades, historia y cultura (cobertura parcial y poco fiable segun la propia evaluacion).
- Traduccion entre arabe estandar y dialecto sudanes (documentada como capacidad objetivo; resultado interno 0/4 en el conjunto de prueba).
- Reproduccion de refranes y vocabulario dialectal (resultado interno 0/4).
- Conversacion multi-turno limitada por el contexto efectivo de 512 tokens de la variante TFLite.
- Inferencia en dispositivo de gama baja y moviles mediante LiteRT/TFLite.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional embebido en una aplicacion movil sudanesa: el modelo esta disenado para el motor LiteRtDirectEngine de Zool-AI y su tamano de 511 MB permite incluirlo en el paquete de una app sin depender de la nube, con privacidad total para el usuario.
- Chatbot de atencion al ciudadano en dialecto local: puede gestionar intercambios cortos (menos de 512 tokens) sobre temas basicos como moneda, ciudades o historia, siempre con validacion humana de las respuestas por su baja fiabilidad factual.
- Prototipado de interfaces de voz o texto para poblacion con baja alfabetizacion en arabe estandar: al responder en dialecto sudanes se reduce la barrera linguistica respecto a modelos entrenados solo en arabe formal.
- Base para experimentos de ajuste dialectal con recursos limitados: el pipeline QLoRA + `litert-torch` documentado sirve como receta reproducible para adaptar modelos de 0,5B a otros dialectos arabes con pocos miles de ejemplos.
- Traduccion asistida de textos breves entre arabe estandar y sudanes en entornos sin conectividad, como herramienta de apoyo y no como traductor de produccion.
- Demostracion educativa de edge AI en universidades o talleres: el modelo ilustra el ciclo completo de ajuste, cuantizacion int8 y despliegue TFLite con un coste de computo minimo.
- Filtro o generador de respuestas de relleno en asistentes de bajo consumo: para tareas donde la coherencia perfecta no es critica (saludos, respuestas de cortesia) y el coste por inferencia debe ser casi nulo.

## Benchmarks y rendimiento

La model card solo publica una evaluacion interna propia, no comparable con estandares:

| Evaluacion interna (20 preguntas) | v1 | v2 | v3 (este modelo) |
|---|---|---|---|
| Comprension del dialecto | no disponible | no disponible | 3/4 |
| Generacion | no disponible | no disponible | 0/4 |
| Refranes | no disponible | no disponible | 0/4 |
| Cultura | no disponible | no disponible | 1/4 |
| Traduccion | no disponible | no disponible | 0/4 |
| Total | 0/20 | 0/20 | 4/20 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor advierte que la puntuacion 4/20 no equivale a cuatro respuestas plenamente correctas, ya que varias degeneran en texto incoherente.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el artefacto TFLite de 511 MB en int8 requiere del orden de 0,5-1 GB de RAM en el dispositivo, mas el estado KV (el nombre del archivo sugiere 1024 posiciones).
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU, GPU integrada o NPU de moviles y dispositivos de gama baja.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de memoria si se ejecuta mediante un runtime compatible con TFLite/LiteRT; no hay pesos safetensors ni GGUF publicados para vLLM o llama.cpp.
- Opciones de despliegue: LiteRT / TensorFlow Lite con soporte de firmas multiples (`decode` y `prefill_512`); el motor de referencia es `LiteRtDirectEngine` de la app Zool-AI. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Zool-AI-ft0.5 | 0,5B | 32 768 (base) / 512 en TFLite | Arabe (dialecto sudanes) | Apache 2.0 | TFLite int8 | Ajuste QLoRA, evaluacion interna 4/20 |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 | Multilingue (incluye arabe) | Apache 2.0 | safetensors, GGUF | Modelo base; no cubre dialecto sudanes de forma especifica |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 | Multilingue | Apache 2.0 | safetensors, GGUF | Mayor capacidad de razonamiento, mas coste en dispositivo |
| Modelos arabes comerciales (p. ej. Jais, ALLaM) | 7B-13B | variable | Arabe estandar | variable | safetensors | No cubren dialecto sudanes y no caben en moviles |

La comparativa con modelos especificos de dialecto sudanes no esta disponible: no se conocen alternativas publicas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad muy limitada: con 0,5B de parametros el razonamiento complejo, las matematicas y los temas especializados quedan fuera de su alcance.
- Fiabilidad factual baja: el autor reconoce respuestas inexactas y recomienda verificar cualquier informacion importante.
- Degeneracion de salida documentada: respuestas que empiezan correctamente pueden derivar en texto incoherente e incluso en fragmentos en chino, segun la propia model card de la v3.
- Contexto efectivo de 512 tokens en la variante TFLite, insuficiente para conversaciones largas o documentos.
- Cobertura dialectal parcial: el sudanes generado puede diferir del uso local de determinadas regiones.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un corpus pequeno y manual, es probable la sobrerrepresentacion de la perspectiva del autor y de una variante regional concreta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la baja calidad factual hacen desaconsejable su uso en produccion sin supervision humana.
- Solo se distribuye en TFLite; no hay pesos en safetensors ni GGUF, lo que complica la reutilizacion fuera del ecosistema LiteRT.
- Evaluacion con muestra de 20 preguntas, sin significacion estadistica ni comparacion con estandares aceptados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzammilsoft/zool-ai-ft0.5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- LiteRT (runtime de Google para TFLite): https://ai.google.dev/edge/litert
- `litert-torch` (herramienta de conversion usada por el autor): https://github.com/google-ai-edge/litert-torch
- Repositorio de ejemplos de conversion de Qwen en litert-torch: https://github.com/google-ai-edge/litert-torch/tree/main/examples
