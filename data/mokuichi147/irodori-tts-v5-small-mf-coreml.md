# Mokuichi147/Irodori-TTS-v5-Small-MF-CoreML

## Resumen

Irodori-TTS v5 Small MF Core ML es la conversion a Core ML del modelo de sintesis de voz japonesa Irodori-TTS v5 Small MF, desarrollado originalmente por Aratako. Esta version, publicada por el usuario Mokuichi147, empaqueta el pipeline completo (codificador de texto, codificador de estilo, predictor de duracion, DiT de difusion con MeanFlow, codec de audio y marcado de agua) en paquetes `.mlpackage` ejecutables sobre macOS 14 o superior mediante el framework Core ML de Apple. No es una conversion oficial ni esta respaldada por los autores originales ni por Apple.

El modelo resuelve sintesis de voz en japones con clonacion de voz a partir de una muestra de referencia, control de estilo mediante descripciones textuales y control de expresion mediante etiquetas. La arquitectura combina un codificador de texto basado en ModernBERT japonés de 310 millones de parametros, un codificador de referencia de hablante, un predictor de duracion y un transformer de difusion (DiT) que genera en cuatro pasos mediante MeanFlow. La representacion latente de audio corre a cargo del codec Semantic-DACVAE-Japanese-32dim.

Su relevancia practica es que permite ejecutar TTS japones con clonacion de voz de forma local en un Mac, sin GPU dedicada ni servicios en la nube, con un factor de tiempo real (RTF) de 0,17 a 0,21 medido en un M3. El repositorio ocupa aproximadamente 4,1 GB y el modelo declara licencia dual MIT y Apache-2.0 por componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con MeanFlow de 4 pasos, codificador de texto ModernBERT-ja-310m, codec Semantic-DACVAE-Japanese-32dim |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Texto: 1024 tokens incluido BOS; Style caption: 256 tokens; audio: 1500 frames (unos 60 segundos) |
| Tipos de cuantizacion | DiT con capas lineales mixtas FP16/FP32; resto de componentes en FP32; codec segun v4.1 |
| Idiomas soportados | japones (ja) |
| Licencia | MIT y Apache-2.0 por componentes (license: other, license_name: mit-and-apache-2.0) |
| Formato de pesos | Core ML (.mlpackage), tokenizer, config.json, duration_bracket_codes.bin |
| Frecuencia de salida | 48 kHz, mono |
| Plataforma objetivo | macOS 14 o superior |
| Tamano del repositorio | 4,1 GB (aprox. 4,3 GB desplegado) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusion en espacio latente. El texto se codifica con ModernBERT japonés de 310 millones de parametros; el estilo se procesa con un codificador de caption independiente; la referencia de voz se normaliza a -16 LUFS y se codifica con el codec Semantic-DACVAE-Japanese-32dim usando la media de la distribucion posterior, igual que en el modelo original. Las proyecciones K/V de cross-attention para texto, caption y hablante se precalculan y se almacenan como componentes separados (`context_kv_text`, `context_kv_caption`, `context_kv_speaker`), lo que reduce el coste de inferencia.

La generacion corre a cargo de un DiT que aplica MeanFlow en cuatro pasos, con precision mixta: algunas capas lineales en FP16 y el resto en FP32. Un predictor de duracion sensible a las etiquetas determina la longitud del audio. La validacion compara la salida con la implementacion PyTorch original usando el mismo ruido inicial; la similitud de senal (SNR) entre ambas es de 15 a 25 dB, y la principal fuente de discrepancia es el error del propio decodificador del codec (unos 30 dB). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz en japones a 48 kHz en mono.
- Clonacion de voz a partir de una muestra de referencia normalizada a -16 LUFS.
- Control de estilo mediante descripciones libres (por ejemplo, `[sigh]`, `[soft chuckle]`, `[calm, measured narration]`).
- Control de expresion con etiquetas de rango: `<whisper>`, `<emphasis>`, `<soft>`, `<fast>`, `<slow>`, `<stress>`, `<forceful>` y sus cierres.
- Prediccion de duracion condicionada por etiquetas.
- Marcado de agua de audio con AudioSeal, con generador y detector incluidos.
- No soporta la funcion Voice Design del modelo original ni la generacion continuada.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de TTS.

## Casos de uso

- Narracion local en macOS: integracion en aplicaciones de escritorio que necesiten leer texto en japones sin conexion, aprovechando el RTF de 0,17 a 0,21 en M3 para generar audio mas rapido que tiempo real.
- Audiolibros y contenido largo por fragmentos: el limite de 1500 frames (unos 60 segundos) por generacion permite trocear textos extensos y concatenar segmentos, con el predictor de duracion ajustando cada bloque.
- Doblaje y prototipado de personajes: el control de estilo mediante captions y etiquetas de rango permite generar variantes de interpretacion (susurro, enfasis, ritmo lento) sin reentrenar.
- Clonacion de voz consentida para accesibilidad: usuarios que pierdan la voz pueden conservar una muestra de referencia y generar locuciones personales, respetando las restricciones eticas del modelo original.
- Pruebas de UX de voz en apps japonesas: generar respuestas de voz sinteticas para validar interfaces conversacionales antes de contratar voces profesionales.
- Marcado y trazabilidad de audio sintetico: el paquete incluye AudioSeal para insertar y detectar marcas de agua, util en flujos de publicacion que exijan identificar contenido generado.
- Investigacion en TTS sobre Apple Silicon: sirve como referencia de conversion Core ML de un pipeline de difusion con MeanFlow para comparar latencias y fidelidad frente a la implementacion PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de sintesis de voz. Los unicos datos de rendimiento medidos son los siguientes:

| Metrica | Valor |
|---|---|
| Similitud con la implementacion PyTorch (SNR) | 15 a 25 dB |
| Error del decodificador del codec (SNR) | unos 30 dB |
| RTF en Mac M3 (16 GB) | 0,17 a 0,21 |
| Tiempo de carga inicial (compilacion Core ML) | unos 30 segundos |
| Tiempo de carga posterior | unos 2 segundos |

## Requisitos de hardware

- Plataforma: macOS 14 o superior con soporte de Core ML; validado unicamente en un Mac con chip M3 y 16 GB de memoria.
- VRAM o memoria unificada estimada: no se publica una cifra concreta; el paquete completo ocupa unos 4,3 GB y el modelo declara funcionar en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M3 verificado); no hay datos de rendimiento en M1, M2, M4 ni en GPU discretas.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no aplica a GPU NVIDIA o AMD por el formato Core ML.
- Opciones de despliegue: Core ML en macOS mediante los `.mlpackage` incluidos; no se proporcionan pesos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 0,17 a 0,21 implica generar un segundo de audio en aproximadamente 0,17 a 0,21 segundos en M3.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de texto | Licencia | Formato |
|---|---|---|---|---|---|
| Irodori-TTS v5 Small MF Core ML (este) | TTS con clonacion, DiT MeanFlow | ja | 1024 tokens | MIT y Apache-2.0 por componentes | Core ML |
| Irodori-TTS v5 Small MF (original, Aratako) | TTS con clonacion, DiT MeanFlow | ja | 1024 tokens | no disponible en la informacion | PyTorch |
| Irodori-TTS v4.1 Small MF Core ML (AILogDev) | TTS con clonacion, version anterior | ja | no disponible | no disponible | Core ML |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La diferencia principal frente al original es el formato de ejecucion (Core ML frente a PyTorch) y la perdida de las funciones Voice Design y generacion continuada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- No incluye la funcion Voice Design ni la generacion continuada del modelo original.
- El audio por generacion esta limitado a unos 60 segundos (1500 frames) y el texto a 1024 tokens.
- La fidelidad respecto al original no es exacta: la SNR de 15 a 25 dB indica diferencias audibles en algunos casos, atribuidas al decodificador del codec y a la precision mixta del DiT.
- Solo se ha validado en un Mac M3 con 16 GB; el comportamiento en otros chips o versiones de macOS es desconocido.
- Requiere macOS 14 o superior; no es portable a Linux ni Windows sin reconversion.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir prosodia o pronunciaciones incorrectas, especialmente con texto ambiguo o etiquetas mal formadas.
- Riesgo de suplantacion: la clonacion de voz puede usarse para imitar a personas reales; el autor prohibe clonar sin consentimiento explicito y generar deepfakes enganosos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el rendimiento puede variar segun el registro y el acento de la referencia.
- Licencia dual MIT y Apache-2.0 por componentes: es obligatorio conservar `LICENSES/`, `NOTICE`, `NOTICE-v4.1` y `THIRD_PARTY_NOTICES.md`; el uso comercial debe revisarse componente a componente.
- Conversion no oficial: no esta respaldada por Aratako ni por Apple, lo que limita el soporte y las garantias.
- El marcado de agua usa AudioSeal en lugar de SilentCipher, por lo que los flujos que esperen SilentCipher no son compatibles directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mokuichi147/Irodori-TTS-v5-Small-MF-CoreML
- Modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Restricciones eticas del modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF#ethical-restrictions
- Codec Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Codificador de texto ModernBERT japones: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Version Core ML anterior (v4.1): https://huggingface.co/AILogDev/Irodori-TTS-v4.1-Small-MF-CoreML
- Avisos de terceros: https://huggingface.co/Mokuichi147/Irodori-TTS-v5-Small-MF-CoreML/blob/main/THIRD_PARTY_NOTICES.md
- Validacion: https://huggingface.co/Mokuichi147/Irodori-TTS-v5-Small-MF-CoreML/blob/main/VALIDATION.md
