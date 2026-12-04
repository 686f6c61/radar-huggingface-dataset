# justfacehug/mote-3-0.5b

## Resumen

Mote 3 · Qwen2.5-Instruct int8 es un paquete de pesos cuantizados del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario justfacehug bajo la etiqueta de release PP12. No se trata de un modelo entrenado desde cero ni de un fine-tuning: la model card indica explicitamente que PP12 no ajusto los pesos, sino que convirtio los pesos originales de Qwen al formato int8 por filas propietario del runtime Mote, orientado a inferencia nativa en navegador.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0,5 mil millones de parametros desarrollado por Alibaba Qwen, disenado para generacion de texto e instrucciones con una ventana de contexto de 32.768 tokens. Este paquete hereda esas capacidades pero las empaqueta para su ejecucion en el navegador mediante el runtime Mote, lo que lo hace relevante para despliegues sin servidor, demos interactivas y aplicaciones web que necesitan inferencia local sin backend.

La relevancia practica del paquete es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no se documentan idiomas soportados ni resultados de evaluacion, y el formato de pesos es binario propietario (mote-3.bin) en lugar de safetensors o GGUF. Es util unicamente si se va a utilizar el runtime Mote; para cualquier otro stack de inferencia conviene acudir directamente al modelo base Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | int8 por filas (formato Mote) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | mote-3.bin (binario propietario del runtime Mote), tokenizer.json, mote-3.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo base fue entrenado por Alibaba Qwen sobre un corpus multilingue y posteriormente alineado con instrucciones mediante tecnicas de post-entrenamiento (SFT y preferencias), aunque la model card de este paquete no detalla la composicion del dataset ni el numero exacto de tokens de entrenamiento.

La innovacion de este repositorio no esta en el entrenamiento sino en el empaquetado: la exportacion convierte los pesos a un formato int8 por filas (row-wise int8) que el runtime Mote puede cargar en el navegador. El archivo mote-3.bin ocupa 496.071.680 bytes (aproximadamente 496 MB), y mote-3.json registra la geometria del modelo, el layout de tensores, ejemplos de validacion y el SHA-256 de los pesos (ad53ad4501e85dca57eb8bd3bfef12d9e77f3f84504508fa8f06c8043a92e179). No se documenta decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia mas alla de la cuantizacion.

## Capacidades

- Generacion de texto e instrucciones en el mismo rango que el modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a prompts conversacionales de un solo turno o multi-turno corto.
- Generacion de codigo sencillo y explicaciones tecnicas, limitada por el tamano de 0,5 B de parametros.
- Capacidades multilingues heredadas del modelo base (Qwen2.5 soporta varios idiomas), aunque este paquete no declara lista de idiomas.
- Ejecucion nativa en navegador mediante el runtime Mote, sin backend de servidor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Demos interactivas en navegador: el paquete esta disenado para cargarse en el runtime Mote, de modo que una pagina web puede ofrecer generacion de texto local sin enviar datos a un servidor, adecuado para prototipos y pruebas de concepto.
- Asistentes de texto sin conexion: al ejecutarse en el cliente, puede ofrecer autocompletado o sugerencias de redaccion en aplicaciones web que requieren privacidad y no pueden depender de una API externa.
- Educacion y experimentacion: util para que estudiantes carguen un modelo de 0,5 B en el navegador y observen el comportamiento de un LLM cuantizado a int8 sin infraestructura de GPU.
- Procesamiento de texto en el borde: tareas ligeras como resumir parrafos cortos, reformular frases o clasificar texto pueden ejecutarse localmente en el dispositivo del usuario, reduciendo costes de servidor.
- Prototipado rapido de interfaces conversacionales: permite validar flujos de chat y UX antes de migrar a un modelo mayor o a un backend dedicado.
- Pruebas de cuantizacion: sirve como referencia para comparar la calidad de la cuantizacion int8 por filas de Mote frente a los pesos originales en float, siempre que se disponga del runtime adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y el repositorio no documenta evaluaciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional, ya que el paquete esta pensado para ejecutarse en el navegador; el archivo de pesos ocupa aproximadamente 496 MB en disco o cache.
- Memoria en cliente: se requiere al menos ~0,5 GB de memoria disponible en el navegador para cargar los pesos int8, mas el overhead del runtime Mote.
- GPU recomendadas: no disponible; el runtime Mote no documenta requisitos de GPU en la informacion proporcionada.
- Cabe en GPU de consumo: el modelo base de 0,5 B en int8 es muy ligero y cabria en cualquier GPU de consumo, pero este paquete concreto esta orientado a navegador y no se documenta su uso con CUDA.
- Opciones de despliegue: runtime Mote (navegador). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato mote-3.bin es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mote 3 · Qwen2.5-Instruct int8 | 0,5 B | 32.768 (heredado) | mote-3.bin (int8) | Apache 2.0 | Repositorio con 0 descargas |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 | safetensors | Apache 2.0 | Ampliamente disponible en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | safetensors | Apache 2.0 | Ampliamente disponible en Hugging Face |
| SmolLM2-360M-Instruct | 0,36 B | 8.192 | safetensors, GGUF | Apache 2.0 | Ampliamente disponible en Hugging Face |

La comparativa se limita a parametros, contexto y licencia: no hay datos de rendimiento publicados para este paquete que permitan comparar calidad. Frente al modelo base, la unica diferencia es el formato int8 y el empaquetado para navegador; frente a alternativas como SmolLM2, el contexto es mayor pero no hay evidencia de mejor calidad.

## Limitaciones y advertencias

- Modelo de 0,5 B de parametros: capacidad de razonamiento, codigo y matematicas muy limitada en comparacion con modelos de mayor tamano; propenso a errores en tareas complejas.
- Riesgo de alucinacion elevado en tareas factuales, especialmente con contexto largo o preguntas especializadas.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no evaluados ni documentados en este paquete.
- Lista de idiomas no declarada; el soporte multilingue depende del modelo base y no esta verificado para este empaquetado.
- Formato de pesos propietario (mote-3.bin): no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers sin herramientas de conversion adicionales.
- Dependencia del runtime Mote: sin ese runtime, el paquete no es utilizable directamente.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-0.5B-Instruct conviene revisar tambien los terminos del modelo base.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia externa de que el proceso de cuantizacion preserve la calidad del modelo original.
- No se documentan evaluaciones de seguridad, sesgos ni robustez para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/justfacehug/mote-3-0.5b
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
