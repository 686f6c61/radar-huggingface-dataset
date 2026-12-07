# adidsh/indic-transcribe-core-int8-onnx

## Resumen

Indic Transcribe Core INT8 es una distribucion cuantizada del modelo de reconocimiento automatico del habla (ASR) `bodhan-ai/indic-transcribe-core`, publicada por el contribuidor comunitario adidsh. El paquete convierte el checkpoint original en FP32 (4,55 GB) en dos grafos ONNX cuantizados a INT8 (encoder de 1,04 GB y decoder de 427,5 MB, 1,45 GB en total), con una reduccion de almacenamiento del 68,1%. El objetivo es permitir transcripcion de voz completamente offline en dispositivos moviles Android, sin enviar audio a servidores externos.

El modelo subyacente emplea la arquitectura Canary FastConformer (encoder de 32 capas) con un decoder Transformer autorregresivo de 24 capas, derivada de `nvidia/canary-1b-v2`. Cubre 25 idiomas, con foco en escrituras nativas de idiomas indios (devanagari, tamil, odia, bengali, etc.) y variedades de bajos recursos como bhojpuri y bhili.

Su relevancia actual reside en la combinacion de tres factores: licencia permisiva para inferencia comercial en dispositivo, tamano reducido apto para moviles de gama media y soporte multilingue amplio para el mercado indio. No es un modelo para servidores de alto throughput, sino para integracion en apps Android nativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Canary FastConformer (encoder 32 capas) + Transformer decoder autorregresivo (24 capas) |
| Parametros totales | 1.229.877.232 (~1,23 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 dinamico (530 capas `nn.Linear` como `MatMulInteger`); convoluciones, LayerNorm, RoPE y residuales en FP32 |
| Idiomas soportados | 25: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, bhb |
| Licencia | Indic Open Model License v1.0 (arquitectura base CC-BY-4.0) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`); el repo incluye tambien tag GGUF pero los artefactos descritos son ONNX |
| Tamano del repo | 8,0 GB |
| Vocabulario | 7.152 piezas (SentencePiece multilingue + tokens especiales) |
| Entrada | Audio mono, un solo hablante |

## Arquitectura y entrenamiento

El modelo sigue el diseno Canary de NVIDIA: un encoder FastConformer de 32 capas que procesa el audio con subsampling convolucional, seguido de un decoder Transformer de 24 capas que genera tokens de forma autorregresiva con prompts de idioma. La cuantizacion afecta exclusivamente a las proyecciones lineales (289 en encoder, 241 en decoder, 1.060 tensores INT8), mientras que las rutas sensibles a precision numerica (convoluciones de subsampling, LayerNorm, embeddings posicionales rotatorios y sumas residuales) se mantienen en FP32 para preservar la calidad acustica.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la model card proporcionada. El autor indica que el modelo esta optimizado para habla conversacional de un unico hablante y para escritura nativa, no para transliteracion de code-switching (Hinglish), para lo cual remite a una variante distinta (`Indic Transcribe Flex INT8`).

## Capacidades

- Transcripcion de voz a texto en 25 idiomas, con salida en escritura nativa (devanagari, tamil, telugu, bengali, odia, etc.).
- Reconocimiento de habla conversacional de un solo hablante.
- Soporte de variedades de bajos recursos: bhojpuri (bho) y bhili (bhb).
- Inferencia 100% offline en dispositivo, sin dependencia de red.
- Ejecucion sobre ONNX Runtime en CPU ARM64-v8a.
- Integracion determinista mediante manifiesto versionado con verificacion SHA-256.
- No dispone de tool calling, function calling, capacidades de agente ni vision o audio generativo.

## Casos de uso

- **Transcripcion de reuniones y notas de voz en Android**: la app puede procesar audio localmente con los grafos ONNX en CPU, manteniendo la privacidad del contenido y funcionando sin conectividad, requisito habitual en entornos corporativos regulados.
- **Documentacion legal y administrativa en idiomas indios**: el modelo esta optimizado para escritura nativa formal, lo que permite dictar actas, declaraciones o expedientes en hindi, tamil u odia sin transliteracion ni perdida de precision en nombres propios.
- **Accesibilidad para personas con discapacidad auditiva**: subtitulado en tiempo casi real de conversaciones presenciales mediante captura de microfono y decodificacion local, con latencia dependiente del dispositivo pero sin coste de API.
- **Educacion rural sin conectividad**: aplicaciones de aprendizaje de idiomas o toma de apuntes en zonas con cobertura limitada, donde el modelo de 1,45 GB cabe en el almacenamiento interno y requiere 2 GB libres durante la inferencia.
- **Periodismo de campo y entrevistas**: grabacion y transcripcion en dispositivos de gama media sin subir material sensible a la nube, con soporte para 25 idiomas en una unica app.
- **Digitalizacion de archivos orales en bibliotecas y ONG**: procesamiento por lotes en moviles o mini-PC ARM para catalogar grabaciones en lenguas minoritarias como santali, konkani o maithili.
- **Asistentes de voz integrados en apps de servicios publicos**: reconocimiento de consultas ciudadanas en lengua local con salida en escritura nativa, listo para indexacion o busqueda posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER (word error rate) por idioma, comparativas con el modelo FP32 original ni mediciones de latencia o throughput en dispositivos concretos.

## Requisitos de hardware

- **VRAM/RAM estimada**: al menos 4 GB de RAM total del sistema y 2 GB libres durante la inferencia en CPU ARM64-v8a, segun la model card.
- **Almacenamiento**: 1,45 GB para los grafos ONNX mas vocabulario y configuracion; el autor exige mas de 2,0 GB libres antes de la descarga.
- **GPU**: no se documenta soporte GPU; la ruta de despliegue descrita es ONNX Runtime en CPU. No hay datos para A100, H100 ni RTX 4090.
- **Consumer GPU**: no aplica en la configuracion documentada; el destino es movil Android, no escritorio con GPU dedicada.
- **Opciones de despliegue**: ONNX Runtime (CPU) mediante `CanaryAedEngine.kt` en Android; el repo incluye tag GGUF, pero no se detalla el artefacto ni el runtime (llama.cpp, Ollama) en la informacion disponible. No se mencionan vLLM ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Indic Transcribe Core INT8 (este) | ~1,23 B | no disponible | 25 (foco indico) | Indic Open Model License v1.0 | ONNX INT8 |
| bodhan-ai/indic-transcribe-core (FP32) | ~1,23 B | no disponible | 25 (foco indico) | Indic Open Model License v1.0 | safetensors |
| nvidia/canary-1b-v2 | ~1 B | no disponible | multilingue (no detallado) | CC-BY-4.0 | safetensors |

La comparativa se limita a la linea de ascendencia porque la informacion proporcionada no incluye modelos alternativos de la misma categoria con datos verificables de rendimiento. No se dispone de cifras de WER que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- **Sesgo de escritura**: el modelo esta optimizado para escritura nativa; el code-switching tipo Hinglish requiere la variante `Indic Transcribe Flex INT8`.
- **Habla de un solo hablante**: no esta disenado para diarizacion ni para reuniones con multiples voces solapadas.
- **Riesgo de alucinacion**: como todo modelo autorregresivo, puede generar texto plausible en segmentos con ruido o silencio; no se documentan tasas.
- **Cobertura desigual por idioma**: los idiomas de bajos recursos (bho, bhb, sat, mni) probablemente tienen menor precision, aunque no se publican metricas por lengua.
- **Restriccion de licencia comercial**: uso comercial en dispositivo permitido, pero productos con mas de 500 millones de MAU o mas de 250 millones de dolares de ingresos anuales requieren licencia separada de Bodhan AI.
- **Prohibicion de API alojada**: ofrecer el modelo como servicio API de terceros requiere aprobacion escrita de Bodhan AI.
- **Dependencia de hardware**: requiere ARM64-v8a; no se documenta soporte para x86 ni aceleracion GPU/NPU.
- **Versionado de cliente**: la app consumidora debe cumplir `minimum_app_version_code: 295` y verificar checksums SHA-256, lo que anade complejidad de integracion.
- **Atribucion obligatoria**: debe conservarse el aviso "Built with Indic-Transcribe-Core" y las atribuciones a Bodhan AI y NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adidsh/indic-transcribe-core-int8-onnx
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-core
- Arquitectura subyacente: https://huggingface.co/nvidia/canary-1b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Indic Open Model License v1.0: incluida en el repositorio como `LICENSE`
