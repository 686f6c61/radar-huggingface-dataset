# ConwayResearch/pii-30M-coreml-ane-v1.0

## Resumen

PII 30M Core ML (Neural Engine) v1.0 es un clasificador de tokens especializado en la deteccion de informacion personal identificable (PII), empaquetado como programa Core ML para ejecutarse en la Apple Neural Engine. Lo desarrolla ConwayResearch y deriva directamente de la version MLX 4-bit del mismo modelo, manteniendo la misma arquitectura de BERT de cuatro capas y el mismo esquema de etiquetado BIO3 (`O`, `B-PII`, `I-PII`). Su proposito es permitir la redaccion local de datos sensibles en dispositivos Apple sin enviar texto a servidores externos.

El modelo resuelve un problema concreto de privacidad: la deteccion de PII en el propio dispositivo, con una huella de aproximadamente 33 MB y sin dependencia de red. Esto lo hace adecuado para flujos de anonimizacion en macOS 15 o iOS 18, donde la latencia y la confidencialidad son criticas. No es un modelo generativo: es un clasificador de tokens con entradas de forma fija (cuatro filas de 512 tokens) y salida de logits por token.

La relevancia actual radica en su enfoque de despliegue: conversión directa a MIL de Core ML con coremltools 9, embeddings en 4-bit y capas lineales en float16, aprovechando la Neural Engine para inferencia de baja latencia (unos 13 ms por llamada de cuatro filas de 512 tokens en una M5 Max). La licencia CC BY-NC 4.0 restringe el uso comercial sin licencia separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de cuatro capas (clasificador de tokens) |
| Parametros totales | no disponible (modelo de 30M segun nomenclatura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con solapamiento de 64 tokens entre ventanas |
| Tipos de cuantizacion | Embeddings en 4-bit (bloques de 64 elementos); capas lineales en float16; activaciones float16 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 (uso comercial requiere licencia separada) |
| Formato de pesos | Core ML (programa MIL); modelo base en MLX 4-bit |
| Tamano del repositorio | 0,1 GB (modelo de aproximadamente 33 MB) |
| Entradas | `ids`, `positions`, `segments`: 4 x 512, int32 |
| Salida | `logits`: 4 x 512 x 3, float32 |
| Requisitos de sistema | macOS 15 o iOS 18 (ML program, Core ML 8) |
| Ejecucion | Neural Engine con `cpuAndNeuralEngine`; lookups de embeddings en CPU |

## Arquitectura y entrenamiento

El modelo es un transformer BERT de cuatro capas configurado como clasificador de tokens (token-classification), con tres etiquetas de salida en esquema BIO3: `O` (no PII), `B-PII` (inicio de entidad) e `I-PII` (continuacion de entidad). La conversion a Core ML se realizo escribiendo directamente en MIL con coremltools 9 a partir de la release MLX en la revision `511419bc3efa3527bf695d9bdde2e0f48607999b`. Los embeddings conservan exactamente los pesos 4-bit de la release original (bloques de 64 elementos con sus escalas y offsets), mientras que las capas lineales se dequantizaron a float16 porque la Neural Engine solo admite pesos por canal. Las activaciones son float16.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. La model card no detalla la composicion del corpus de preentrenamiento ni el proceso de ajuste para la tarea de deteccion de PII. La innovacion tecnica destacable es el propio pipeline de conversion: un grafo MIL que preserva la cuantizacion 4-bit en los embeddings y delega las operaciones lineales a la Neural Engine en float16, con lookups de embeddings ejecutados en CPU. El tokenizador es el `tokenizer.json` de la release MLX, con ventanas de 512 tokens que comparten 64 tokens con la ventana anterior.

## Capacidades

- Deteccion de informacion personal identificable (PII) a nivel de token en texto en ingles.
- Clasificacion con esquema BIO3 (`O`, `B-PII`, `I-PII`) para delimitar entidades sensibles.
- Procesamiento por lotes: cuatro filas de 512 tokens por llamada, con multiples ventanas por fila.
- Segmentacion por ventanas independientes: un token solo atiende a los tokens de su propio segmento.
- Ejecucion local en dispositivo sin conexion de red, sobre Neural Engine de Apple.
- Soporte de textos con caracteres CJK, acentos, caracteres combinados, caracteres de control, espacios, emoji, JSON, HTML y palabras que exceden WordPiece.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Redaccion de PII en aplicaciones de mensajeria en iOS: el modelo puede procesar conversaciones multi-turno en local antes de enviar contenido a un backend, sustituyendo nombres, direcciones o identificadores por marcadores, gracias a su ejecucion en Neural Engine y a su tamano de 33 MB.
- Anonimizacion de logs en macOS: integrado en herramientas de desarrollo, permite detectar y enmascarar PII en lineas de log antes de compartirlas con soporte o equipos externos, procesando el corpus a unos 2,1 s por 300.000 tokens.
- Cumplimiento de privacidad en pipelines de datos: como paso previo a la ingesta en sistemas analiticos, el modelo clasifica tokens y permite filtrar entidades sensibles en JSON y HTML sin salir del dispositivo.
- Proteccion de datos en asistentes de voz o dictado: al ejecutarse en iOS 18, puede redactar PII de transcripciones antes de almacenarlas o sincronizarlas.
- Preprocesado de datasets para investigacion: util para anonimizar corpus en ingles antes de su publicacion o uso en entrenamiento, con la salvedad de la licencia no comercial.
- Filtrado en herramientas de soporte tecnico: deteccion de datos sensibles en tickets y correos antes de su envio a sistemas de ticketing, con latencia de milisegundos por lote de cuatro filas.
- Auditoria de privacidad en dispositivos corporativos: escaneo local de documentos y cadenas JSON para identificar exposicion de PII sin transmitir contenido a la nube.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia de spans en 15 textos variados (CJK, acentos, emoji, JSON, HTML, palabra larga, texto de tres ventanas) | Identicos a la release MLX en float32 |
| Corpus de 300.000 tokens (3.000 lineas de log, turnos de chat, cadenas JSON) | Spans identicos en 2.953 textos |
| Caracteres marcados por la release que se pierden | 0,041% |
| Caracteres marcados de mas respecto a la release | 85 caracteres (por aritmetica float16) |
| Comparacion con build anterior de 8-bit | El build 8-bit perdia 0,226% |
| Velocidad | Aproximadamente 13 ms por llamada de cuatro filas de 512 tokens en Neural Engine de M5 Max |
| Tiempo del corpus de 300.000 tokens | 2,1 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador de tokens y no un modelo generativo.

## Requisitos de hardware

- VRAM: no disponible; el modelo se ejecuta en Neural Engine y CPU, no en GPU discreta.
- GPU recomendadas: no aplica; requiere Apple Silicon con Neural Engine.
- Cabe en dispositivos consumer: si, en equipos Apple con macOS 15 o iOS 18; el modelo ocupa aproximadamente 33 MB.
- Opciones de despliegue: Core ML con `cpuAndNeuralEngine` (lookups de embeddings en CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: aproximadamente 13 ms por llamada de cuatro filas de 512 tokens en una M5 Max.
- Throughput: el corpus de 300.000 tokens se procesa en 2,1 s en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PII 30M Core ML (Neural Engine) v1.0 | 30M (segun nomenclatura) | 512 tokens por ventana | Core ML | CC BY-NC 4.0 | Clasificador de PII, solo ingles, Neural Engine |
| PII 30M MLX 4-bit v1.0 | 30M (segun nomenclatura) | 512 tokens por ventana | MLX | CC BY-NC 4.0 | Modelo base del que deriva; runtime MLX |
| Build anterior 8-bit | 30M (segun nomenclatura) | 512 tokens por ventana | Core ML | no disponible | Perdia 0,226% de caracteres frente al 0,041% actual |

No se dispone de informacion sobre otros modelos comparables de deteccion de PII en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- La licencia CC BY-NC 4.0 prohibe el uso comercial sin licencia separada; para uso comercial debe contactarse con license@conway.tech.
- Riesgo de alucinacion: no aplica como modelo generativo, pero puede producir falsos positivos y falsos negativos en la clasificacion de entidades.
- La aritmetica float16 introduce divergencias menores: se pierden el 0,041% de los caracteres marcados por la release y se marcan 85 caracteres adicionales en el corpus de evaluacion.
- La ventana esta limitada a 512 tokens por segmento, con solapamiento de 64 tokens; textos mas largos requieren segmentacion manual.
- Requiere macOS 15 o iOS 18 y Core ML 8; no es portable a otras plataformas sin reconversion.
- El modelo base es la release MLX 4-bit, por lo que hereda sus posibles sesgos y limitaciones de entrenamiento, no documentadas en la model card.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/pii-30M-coreml-ane-v1.0
- Modelo base MLX 4-bit: https://huggingface.co/ConwayResearch/pii-30M-mlx-4bit-v1.0
- Repositorio de inferencia de Underdog (script de conversion `Engines/pii/convert-coreml.py`): no disponible como URL en la informacion proporcionada
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Contacto para licencia comercial: license@conway.tech
