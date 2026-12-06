# Hosstia/AliceAI-T5-35B-A0.6B-MLX-4bit

## Resumen

AliceAI-T5-35B-A0.6B-MLX-4bit es una version cuantizada a 4 bits del modelo de traduccion AliceAI-T5-35B-A0.6B desarrollado por Yandex, adaptada por el usuario Hosstia para ejecutarse en Apple Silicon mediante el framework MLX. Se trata de un modelo encoder-decoder de arquitectura T5 con mezcla de expertos (MoE) que cuenta con 35.000 millones de parametros totales pero solo activa 0,6 mil millones por token, lo que permite una inferencia sorprendentemente rapida en hardware de consumo.

El modelo esta especializado en traduccion chino-ruso y resuelve el problema de ejecutar un modelo MoE de gran tamano en GPUs integradas de Apple sin necesidad de infraestructura dedicada. La innovacion principal de esta variante es el uso de un despacho MoE fusionado mediante `gather_qmm`, que elimina 224 barreras de sincronizacion de GPU por token y logra una aceleracion de 8,41x en batch 1 y hasta 16,5x en batch 8 respecto a la implementacion legacy.

Es relevante ahora porque demuestra que los modelos MoE de gran escala pueden desplegarse en un MacBook con chip M4 Pro y 48 GB de memoria unificada, alcanzando 158,89 tokens por segundo en batch 1. El repositorio incluye ademas el codigo de ejecucion completo (paquete `aliceai_mlx`, `chat.py` y un articulo tecnico sobre el proceso de conversion), lo que facilita su reproduccion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder MoE T5 |
| Parametros totales | 35B (5.816.419.328 en safetensors del repo) |
| Parametros activos | 0,6B por token |
| Longitud de contexto | 9.984 posiciones originales, escalado YaRN con factor 20,0 |
| Tipos de cuantizacion | 4 bits affine group size 64 (expertos y atencion); embeddings sin cuantizar; existe variante de 6 bits |
| Idiomas soportados | Chino (zh), ruso (ru) |
| Licencia | other |
| Formato de pesos | safetensors (MLX), cuantizacion affine 4-bit g64 |
| Expertos | 512, enrutamiento top-8 |
| Capas encoder / decoder | 16 / 12 |
| Hidden size | 1.536 |
| Cabezas de atencion (encoder) | 12 |
| Cabezas KV (decoder) | 4 |
| Dimension de cabeza | 128 |
| Vocabulario | 135.040 tokens |
| Tamano intermedio de experto | 512 |
| Activacion | silu |
| Tipo de RoPE | yarn (YaRN) |
| Embeddings compartidos / atados | Si / Si |
| Tamano en disco | 18,30 GB |
| Memoria pico en inferencia | 19,08 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder de tipo T5 con mezcla de expertos. El encoder consta de 16 capas y el decoder de 12, con un hidden size de 1.536, 12 cabezas de atencion en el encoder y 4 cabezas KV en el decoder, y una dimension de cabeza de 128. La capa MoE utiliza 512 expertos con enrutamiento top-8 y un tamano intermedio de experto de 512, activando solo 0,6B de los 35B parametros por token. Emplea activacion silu, embeddings compartidos y atados, y codificacion posicional RoPE de tipo YaRN con posicion maxima original de 9.984 y factor de escalado de 20,0.

El modelo base fue desarrollado por Yandex para traduccion chino-ruso. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta variante es el despacho MoE fusionado mediante `gather_qmm` en MLX, que sustituye el bucle plano legacy por una operacion fusionada y elimina 224 barreras de sincronizacion de GPU por token (una por experto por capa). Ademas, se corrigio un bug de empaquetado de pesos de 6 bits, calculando el ancho empaquetado como `hidden_size * bits / 32` (288 palabras para 6 bits) en lugar de `hidden_size // (32 // bits)` (307), que rompia `mx.dequantize`.

## Capacidades

- Traduccion chino-ruso: capacidad principal del modelo, con modo de traduccion simple y modo por lotes para mayor throughput.
- Modo "professor": fusiona dos traducciones candidatas (una de profesor y otra de estudiante) para producir una version corregida.
- Modo de correccion: corrige traducciones existentes.
- Preguntas y respuestas (Q&A) en ruso: funciona correctamente con el parametro `min_new_tokens=128` para evitar truncamiento prematuro.
- Conversacion multi-turno: el script `chat.py` soporta historial de conversacion y comandos de barra.
- Procesamiento por lotes: `complete_batch` permite traducir multiples textos simultaneamente para mayor rendimiento.
- Generacion de texto en ruso: calidad aceptable en modo Q&A.
- No soporta de forma fiable Q&A en chino: el modelo 6-bit degenera en bucles de marcadores vacios y el 4-bit produce caracteres corruptos.
- No se menciona soporte de tool calling, function calling ni capacidades de agentes en la informacion disponible.
- No se menciona soporte de vision ni audio.

## Casos de uso

- Traduccion chino-ruso en produccion: el modelo esta especializado en este par de idiomas y puede integrarse en pipelines de traduccion documental, con la ventaja de ejecutarse en hardware Apple Silicon sin GPU dedicada.
- Traduccion por lotes de contenidos editoriales: mediante `complete_batch` se pueden procesar multiples segmentos de texto simultaneamente, alcanzando 311,81 tok/s en batch 8 en un M4 Pro de 48 GB.
- Asistencia a traductores humanos: el modo "professor" permite fusionar dos traducciones candidatas y obtener una version corregida, util en flujos de revision editorial.
- Correccion de traducciones existentes: el modo de correccion permite mejorar traducciones automaticas previas sin reentrenar el modelo.
- Preguntas y respuestas en ruso sobre dominios tecnicos: el modo Q&A responde en ruso a preguntas como la definicion de entropia en termodinamica, adecuado para asistentes de documentacion tecnica en ruso.
- Prototipado y experimentacion en investigacion: al incluir el codigo de ejecucion completo y el articulo tecnico, sirve para estudiar tecnicas de cuantizacion MoE y despacho fusionado en MLX.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en un Mac, los textos no salen del dispositivo, lo que encaja en flujos con datos sensibles.
- Traduccion interactiva en escritorio: el chat interactivo con modos translate, correct, professor, qa y raw permite uso conversacional en un portatil.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro (48 GB unificada) con MLX 0.32.0:

| Metrica | Esta variante (4 bits) | Baseline legacy |
|---|---|---|
| Throughput (batch 1) | 158,89 tok/s | 18,89 tok/s |
| Throughput (batch 8) | 311,81 tok/s | no disponible |
| Throughput mediano (batch 1) | 159,54 tok/s | 18,56 tok/s |
| Throughput mediano (batch 8) | 299,26 tok/s | no disponible |
| Utilizacion GPU (batch 1) | 74,2% | 51,2% |
| Utilizacion GPU (batch 8) | 89,6% | no disponible |
| Utilizacion GPU pico | 100% | 84% |
| Tamano en disco | 18,30 GB | 18,30 GB |
| Memoria pico | 19,08 GB | 19,87 GB |
| Aceleracion vs legacy (batch 1) | 8,41x | 1,0x |
| Aceleracion vs legacy (batch 8) | 16,5x | 1,0x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,08 GB de memoria pico en inferencia con cuantizacion 4 bits; el modelo ocupa 18,30 GB en disco.
- Hardware de referencia: Apple M4 Pro con 48 GB de memoria unificada, MLX 0.32.0.
- Cabe en GPU de consumo: si, en chips Apple Silicon con al menos 24-32 GB de memoria unificada; el benchmark oficial usa 48 GB.
- No esta pensado para GPUs NVIDIA: la libreria es MLX, especifica de Apple Silicon.
- Opciones de despliegue: paquete `aliceai_mlx` incluido en el repositorio, `chat.py` para chat interactivo, `Translator` como wrapper de alto nivel. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 158,89 tok/s en batch 1 y 311,81 tok/s en batch 8 en M4 Pro de 48 GB.
- Requisitos de software: `pip install -r requirements.txt` y Python con MLX 0.32.0.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| AliceAI-T5-35B-A0.6B-MLX-4bit | 35B | 0,6B | 9.984 (YaRN x20) | other | Apple Silicon (MLX) | Traduccion zh-ru, 158,89 tok/s en M4 Pro |
| yandex/AliceAI-T5-35B-A0.6B | 35B | 0,6B | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Variante 6 bits del mismo modelo | 35B | 0,6B | 9.984 (YaRN x20) | other | Apple Silicon (MLX) | Menor calidad en Q&A que la de 4 bits |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de traduccion como NLLB, M2M-100 o modelos T5 estandar en la informacion proporcionada.

## Limitaciones y advertencias

- La variante de 6 bits tiene menor calidad en Q&A que la de 4 bits: respuestas mas cortas y mayor repeticion.
- El parametro `min_new_tokens` es obligatorio en modo Q&A: sin el, los modelos cuantizados emiten EOS prematuramente y las respuestas se truncan a mitad de frase.
- El modo de traduccion puede truncar entradas largas en variantes cuantizadas; se recomienda dividir textos muy largos en segmentos mas cortos.
- La salida Q&A en chino no es fiable: el modelo 6-bit degenera en bucles de marcadores vacios y el 4-bit produce caracteres corruptos. El modelo esta entrenado principalmente para traduccion chino-ruso, no para Q&A multilingue.
- Riesgo de alucinacion en Q&A en ruso: no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia "other": es necesario revisar los terminos exactos antes de uso comercial, ya que no es una licencia estandar de codigo abierto.
- Dependencia de MLX y Apple Silicon: no es portable a GPUs NVIDIA ni a entornos x86 sin recompilacion.
- El repositorio tiene solo 71 descargas y 0 likes, lo que indica poca validacion por parte de la comunidad.
- El modelo base es de Yandex y la licencia del derivado puede heredar restricciones del original no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hosstia/AliceAI-T5-35B-A0.6B-MLX-4bit
- Modelo base: https://huggingface.co/yandex/AliceAI-T5-35B-A0.6B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos adicionales.
