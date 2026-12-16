# Dpn82/offvox-models

## Resumen

`Dpn82/offvox-models` no es un modelo individual, sino un repositorio espejo (mirror) de 6,4 GB que agrupa los artefactos que descarga la aplicacion OffVox, una app de diario y transcripcion de reuniones por voz que funciona al 100 % en local. El repositorio lo mantiene el usuario Dpn82 como copia de seguridad sin modificar de modelos de terceros, por si las ubicaciones originales cambian o desaparecen, y no cuenta con el respaldo de ninguno de los autores originales (OpenAI, NVIDIA, Moondream, Google ni Alibaba).

El contenido abarca tres familias: modelos de reconocimiento automatico del habla (ASR) en formato ONNX int8 para sherpa-onnx (Whisper tiny/base/small, Parakeet TDT 0.6B v3 y su variante ultra), un modelo de diarizacion de hablantes (TitaNet-small), y modelos de lenguaje y embeddings en formato LiteRT-LM/TFLite (Gemma 4 E2B-it, EmbeddingGemma 300M y Qwen2.5-1.5B-Instruct). La relevancia de este repositorio es practica: actua como punto unico de distribucion verificable con catalog.json y huellas SHA-256 para actualizaciones controladas de la app, no como una publicacion de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: Whisper (encoder-decoder transformer), Parakeet TDT (FastConformer + transducer), TitaNet (red de embeddings de hablante), Gemma 4 E2B y Qwen2.5-1.5B (transformer decoder-only), EmbeddingGemma (encoder de embeddings) |
| Parametros totales | Variable por submodelo: Whisper tiny ~39M, base ~74M, small ~244M; Parakeet TDT 0.6B ~600M; TitaNet-small no disponible; Gemma 4 E2B no disponible; EmbeddingGemma 300M ~300M; Qwen2.5-1.5B ~1.5B |
| Parametros activos | No disponible (Gemma 4 E2B podria ser MoE, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible de forma general; Qwen2.5-1.5B-Instruct con ventana de 4096 (sufijo `ekv4096` en el archivo); EmbeddingGemma con secuencia de 256 tokens (`seq256`) |
| Tipos de cuantizacion | int8 (Whisper, Parakeet, TitaNet), mixed-precision (EmbeddingGemma), q8 (Qwen2.5) |
| Idiomas soportados | No disponible en la informacion del repositorio (Whisper y Parakeet son multilingues por origen, pero no se detalla) |
| Licencia | Multiple por carpeta: MIT (Whisper), CC BY 4.0 (Parakeet v3 y ultra), Apache-2.0 (TitaNet, Gemma 4, Qwen2.5), Gemma Terms of Use + Prohibited Use Policy (EmbeddingGemma) |
| Formato de pesos | ONNX int8 (ASR y diarizacion), LiteRT-LM `.litertlm` (Gemma 4, Qwen2.5), TFLite mixed-precision (EmbeddingGemma), SentencePiece (tokenizador) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye artefactos ya entrenados. Los modelos de voz proceden de los paquetes `.tar.bz2` de sherpa-onnx extraidos tal cual. Whisper (OpenAI) es un transformer encoder-decoder para transcripcion; Parakeet TDT 0.6B (NVIDIA) es un modelo FastConformer con cabecera transducer TDT, y la variante `ultra` es un post-entrenamiento de Moondream sobre la base v3. TitaNet-small es una red neuronal de NVIDIA NeMo para extraer embeddings de identidad de hablante y permitir diarizacion.

Los modelos de lenguaje y embeddings son exportaciones de LiteRT-LM/LiteRT: Gemma 4 E2B-it (Google DeepMind) en `.litertlm`, EmbeddingGemma 300M en TFLite con precision mixta y tokenizador SentencePiece, y Qwen2.5-1.5B-Instruct (Alibaba) en `.litertlm` con prefilling multiple y clave-valor de 4096. No se documentan en la informacion disponible detalles de datasets, numero de tokens de entrenamiento ni procesos de RLHF/DPO para ninguno de los submodelos.

## Capacidades

- Transcripcion de voz a texto en local con Whisper (tiny, base, small) y Parakeet TDT 0.6B (v3 y ultra) en ONNX int8.
- Diarizacion de hablantes mediante embeddings de TitaNet-small (identificacion de quien habla en una reunion).
- Generacion de texto y conversacion con Gemma 4 E2B-it y Qwen2.5-1.5B-Instruct en formato LiteRT-LM.
- Busqueda semantica local con EmbeddingGemma 300M (secuencia de 256 tokens).
- Ejecucion 100 % en dispositivo mediante LiteRT-LM y sherpa-onnx, sin llamadas a la nube.
- Actualizacion controlada de modelos mediante `catalog.json` con revisiones, tamanos y SHA-256.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Diario por voz: la app graba notas habladas y las transcribe con Whisper o Parakeet en el dispositivo; la eleccion de Parakeet ultra como modelo por defecto desde diciembre de 2026 busca mejor precision con latencia reducida.
- Actas de reuniones: Parakeet TDT transcribe la reunion y TitaNet-small separa las intervenciones por hablante para generar un acta con turnos atribuidos.
- Busqueda inteligente dentro de la app: EmbeddingGemma 300M indexa las entradas del diario y permite recuperacion semantica local sin enviar datos a servidores.
- Resumen y preguntas sobre el diario: Qwen2.5-1.5B-Instruct o Gemma 4 E2B-it generan resumenes y responden preguntas sobre las transcripciones almacenadas, aprovechando su ventana de 4096 tokens.
- Despliegue en movil y dispositivos de borde: los formatos LiteRT-LM y ONNX int8 estan pensados para CPU/GPU de telefono, lo que permite inferencia sin conexion.
- Distribucion y actualizacion reproducible: `catalog.json` y las huellas SHA-256 permiten a la app verificar integridad y actualizar modelos de forma determinista, util en entornos con conectividad intermitente.
- Integracion en pipelines propios: un desarrollador puede reutilizar los ONNX de Whisper/Parakeet con sherpa-onnx o los `.litertlm` con LiteRT-LM para construir su propio asistente de voz local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER, MMLU, HumanEval ni similares; solo tamanos de archivo y huellas SHA-256.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma agregada; el repo completo ocupa 6,4 GB en disco. Por submodelo, los ONNX int8 de Whisper tiny/base/small y Parakeet 0.6B son manejables en CPU; Qwen2.5-1.5B q8 y Gemma 4 E2B en LiteRT-LM requieren del orden de 1-3 GB de memoria, y EmbeddingGemma 300M es el mas ligero.
- GPU recomendadas: no disponible en la informacion; el diseno apunta a ejecucion en CPU/NPU de dispositivos moviles mediante LiteRT-LM y sherpa-onnx.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas para los modelos de lenguaje; los modelos ASR int8 funcionan incluso en CPU.
- Opciones de despliegue: sherpa-onnx (ASR y diarizacion), LiteRT-LM (Gemma 4 y Qwen2.5), LiteRT/TFLite (EmbeddingGemma). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Dpn82/offvox-models | nvidia/parakeet-tdt-0.6b-v3 | google/gemma-4-E2B-it | Qwen/Qwen2.5-1.5B-Instruct |
|---|---|---|---|---|
| Tipo | Repositorio espejo multi-modelo | Modelo ASR | Modelo de lenguaje | Modelo de lenguaje |
| Parametros | Variable (39M a 1.5B) | ~600M | No disponible | ~1.5B |
| Contexto | 256-4096 segun submodelo | No disponible | No disponible | 4096 (en export LiteRT) |
| Formato | ONNX int8, LiteRT-LM, TFLite | Original NeMo; aqui ONNX int8 | Original; aqui `.litertlm` | Original; aqui `.litertlm` q8 |
| Licencia | Multiple por carpeta | CC BY 4.0 | Gemma 4 license | Apache-2.0 |
| Disponibilidad | Espejo no oficial | Oficial en HF | Oficial en HF | Oficial en HF |

La diferencia clave es que este repositorio no compite con los modelos originales: los empaqueta y verifica para una app concreta. Para produccion conviene referenciar los repositorios oficiales de cada modelo y usar este solo como espejo de integridad.

## Limitaciones y advertencias

- No es un repositorio oficial: ninguno de los autores originales (OpenAI, NVIDIA, Moondream, Google, Alibaba) lo respalda ni lo mantiene.
- Licencias heterogeneas por carpeta: mezcla MIT, CC BY 4.0, Apache-2.0 y Gemma Terms of Use con Prohibited Use Policy; el uso comercial debe revisarse submodelo a submodelo y respetar las condiciones de Gemma.
- Los modelos de voz estan en int8: la cuantizacion reduce precision frente a los pesos originales, con posible degradacion en WER en audio ruidoso o acentos no representados.
- Riesgo de alucinacion en los modelos de lenguaje (Qwen2.5-1.5B y Gemma 4 E2B) al resumir o responder sobre transcripciones; conviene validacion humana en contextos sensibles.
- Idiomas soportados no documentados en el repositorio; no se garantiza cobertura multilingue mas alla de la de los modelos originales.
- Dependencia de la app: `catalog.json` incluye un campo `requiresApp` que bloquea la instalacion de modelos en versiones antiguas de OffVox.
- Repositorio de gran tamano (6,4 GB) y con pocas descargas (17) en el momento de la consulta; la disponibilidad a largo plazo depende de un unico mantenedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dpn82/offvox-models
- OpenAI Whisper: https://github.com/openai/whisper
- sherpa-onnx (modelos ASR): https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models
- sherpa-onnx (modelos de diarizacion): https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
- nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- litert-community/gemma-4-E2B-it-litert-lm: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- google/gemma-4-E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- litert-community/embeddinggemma-300m: https://huggingface.co/litert-community/embeddinggemma-300m
- google/embeddinggemma-300m: https://huggingface.co/google/embeddinggemma-300m
- litert-community/Qwen2.5-1.5B-Instruct: https://huggingface.co/litert-community/Qwen2.5-1.5B-Instruct
- Qwen/Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
