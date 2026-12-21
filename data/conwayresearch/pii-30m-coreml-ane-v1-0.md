# ConwayResearch/pii-30M-coreml-ane-v1.0

## Resumen

PII 30M Core ML (Neural Engine) v1.0 es un clasificador de tokens BERT de cuatro capas (30 millones de parametros) desarrollado por Loyal AI y distribuido por ConwayResearch, especializado en la deteccion local de informacion personal identificable (PII) para tareas de redaccion y privacidad. El modelo etiqueta cada token con uno de tres valores (`O`, `B-PII`, `I-PII`) siguiendo el esquema BIO3, y esta empaquetado como programa Core ML compilado para ejecutarse en la Apple Neural Engine (ANE) de dispositivos con macOS 15 o iOS 18.

La relevancia de esta version reside en su despliegue nativo en hardware Apple: conserva las tablas de embeddings en 4 bits del release MLX original y desquantiza las capas lineales a float16 para que la ANE pueda ejecutarlas con pesos por canal. El resultado es un artefacto de unos 33 MB que procesa cuatro filas de 512 tokens en aproximadamente 13 ms en una M5 Max, lo que permite redactar PII en local sin enviar datos a la nube.

Su licencia CC BY-NC 4.0 restringe el uso comercial sin acuerdo adicional, por lo que es adecuada para investigacion, prototipado y aplicaciones personales de privacidad, no para productos comerciales sin licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 4 capas (transformer encoder), clasificador de tokens |
| Parametros totales | 30M (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con solapamiento de 64 tokens entre ventanas consecutivas; entrada fija de 4 x 512 tokens |
| Tipos de cuantizacion | Embeddings en 4 bits (bloques de 64 elementos con escalas y offsets); capas lineales en float16; activaciones en float16 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial; uso comercial requiere licencia separada) |
| Formato de pesos | Core ML (programa MIL, Core ML 8); tamano del repo 0.1 GB, modelo aproximadamente 33 MB |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en un transformer BERT de cuatro capas, con vocabulario WordPiece heredado del release MLX `LoyalAI/pii-30M-mlx-4bit-v1.0` (revision `511419bc3efa3527bf695d9bdde2e0f48607999b`). La salida es un tensor de logits `4 x 512 x 3` en float32 con puntuaciones para las etiquetas `O`, `B-PII` e `I-PII`, que se decodifican con el esquema BIO3 tomando la primera etiqueta de cada token entre ventanas.

La conversion a Core ML se realizo escribiendo directamente en MIL con coremltools 9. Las tablas de embeddings mantienen exactamente los pesos de 4 bits del release original (cuantizacion por bloques de 64 elementos con sus escalas y offsets), mientras que las capas lineales se desquantizaron a float16 porque la Neural Engine solo admite pesos por canal. Las activaciones tambien son float16. La ejecucion usa `cpuAndNeuralEngine`: la mayoria de las operaciones corren en la ANE y las busquedas de embeddings en la CPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Clasificacion de tokens para deteccion de PII con etiquetas BIO3 (`O`, `B-PII`, `I-PII`).
- Redaccion local de informacion personal identificable sin salida a red.
- Procesamiento por lotes de hasta 4 filas de 512 tokens por llamada, con multiples ventanas por fila (las ventanas no cruzan filas).
- Segmentacion por `segments`: cada token atiende solo a los tokens de su propio segmento, lo que permite procesar varios textos independientes en la misma fila.
- Soporte de textos variados: CJK, caracteres acentuados y combinados, caracteres de control y espacio, emoji, JSON, HTML y palabras mas largas que WordPiece.
- Capacidad multilingue limitada al ingles segun la model card.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni vision.

## Casos de uso

- Redaccion de PII en registros de aplicaciones locales: el modelo puede procesar lotes de 4 x 512 tokens en aproximadamente 13 ms en una M5 Max, lo que permite redactar nombres, direcciones o identificadores en logs antes de almacenarlos o compartirlos.
- Anonimizacion previa al envio a APIs externas: integrado en una app macOS o iOS, el modelo detecta PII en prompts de usuario y la sustituye antes de reenviar la consulta a un LLM remoto.
- Cumplimiento de privacidad en dispositivos: aplicaciones de salud, finanzas o mensajeria pueden ejecutar la deteccion en la Neural Engine sin que los datos abandonen el dispositivo, cumpliendo requisitos de residencia de datos.
- Procesamiento de conversaciones de chat: las ventanas de 512 tokens con solapamiento de 64 permiten cubrir turnos largos de conversacion manteniendo coherencia en los limites entre ventanas.
- Limpieza de datasets para investigacion: el modelo puede filtrar corpus de texto en ingles antes de publicarlos, marcando spans de PII para su eliminacion o reemplazo.
- Enmascarado de documentos estructurados (JSON, HTML): la evaluacion del autor incluye estos formatos, por lo que es adecuado para pipelines que redactan campos sensibles en respuestas de API o paginas renderizadas.
- Filtrado en tiempo real en editores o formularios: la latencia de milisegundos permite mostrar avisos de PII mientras el usuario escribe, sin bloquear la interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card reporta evaluaciones de fidelidad frente al release MLX en float32:

| Evaluacion | Resultado |
|---|---|
| 15 textos variados (CJK, acentos, emoji, JSON, HTML, palabra larga, texto de tres ventanas) | Mismos spans en todos los textos |
| Corpus de 300.000 tokens (3.000 lineas de log, turnos de chat y cadenas JSON) | Mismos spans en 2.953 textos; 0,041% de caracteres marcados por el release original no detectados; 85 caracteres marcados de mas por aritmetica float16 |
| Comparacion con build anterior de 8 bits | El build de 8 bits omitia el 0,226% de caracteres |
| Velocidad | Aproximadamente 13 ms por llamada de 4 filas de 512 tokens en Neural Engine de M5 Max; el corpus completo en 2,1 s |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa aproximadamente 33 MB en disco y se ejecuta en la Neural Engine con activaciones float16.
- Hardware objetivo: Apple Neural Engine en chips Apple Silicon con macOS 15 o iOS 18 (Core ML 8, programa ML).
- GPU recomendadas: no aplica; el modelo esta compilado especificamente para ANE. En equipos sin ANE no se puede ejecutar esta version.
- Cabe en dispositivos consumer: si, en cualquier Mac o dispositivo iOS compatible con macOS 15 o iOS 18.
- Opciones de despliegue: Core ML con `cpuAndNeuralEngine`; el release MLX original (`LoyalAI/pii-30M-mlx-4bit-v1.0`) sirve como alternativa en Mac con MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 13 ms por llamada de 4 x 512 tokens en M5 Max; el corpus de 300.000 tokens se procesa en 2,1 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio release MLX `LoyalAI/pii-30M-mlx-4bit-v1.0` es el modelo base con la misma arquitectura y licencia, pero en formato MLX y con pesos en 4 bits en todas las capas; esta version Core ML sacrifica algo de precision (float16 en capas lineales) a cambio de ejecucion en la Neural Engine.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PII 30M Core ML (ANE) v1.0 | 30M | 512 tokens por ventana, 4 x 512 por llamada | Core ML | CC BY-NC 4.0 | Hugging Face |
| PII 30M MLX 4-bit v1.0 | 30M | 512 tokens por ventana | MLX | CC BY-NC 4.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado solo en ingles su cobertura de PII en otros idiomas es limitada.
- Riesgo de alucinacion: al ser un clasificador de tokens, el riesgo se manifiesta como falsos positivos y falsos negativos; la evaluacion reporta 85 caracteres marcados de mas y un 0,041% de caracteres no detectados en el corpus de 300.000 tokens.
- Limitaciones de contexto: la entrada es fija (4 x 512 tokens) y las ventanas no pueden cruzar filas; textos mas largos requieren troceado manual con solapamiento de 64 tokens.
- Limitaciones de idioma: solo ingles segun la model card.
- Restricciones de licencia: CC BY-NC 4.0 prohibe el uso comercial sin licencia separada; para uso comercial hay que contactar con license@conway.tech. Los componentes upstream mantienen sus licencias originales (LICENSE-APACHE).
- Requisito de plataforma: solo funciona en macOS 15 o iOS 18 con Core ML 8 y Neural Engine; no es portable a Linux, Windows ni Android.
- Caveat de produccion: la precision float16 en capas lineales introduce pequenas diferencias respecto al release MLX en float32; para aplicaciones con requisitos estrictos de exhaustividad conviene validar con un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/pii-30M-coreml-ane-v1.0
- Modelo base MLX 4-bit: https://huggingface.co/LoyalAI/pii-30M-mlx-4bit-v1.0
- Sitio del autor: https://loyal.ai/
- Repositorio de inferencia de Loyal (script de conversion `Engines/pii/convert-coreml.py`): no disponible como URL directa en la informacion proporcionada
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Contacto para licencia comercial: license@conway.tech
