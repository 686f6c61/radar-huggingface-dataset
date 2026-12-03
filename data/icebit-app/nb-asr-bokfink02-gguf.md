# icebit-app/nb-asr-bokfink02-gguf

## Resumen

NB-ASR Bokfink02 GGUF es la conversión al formato GGUF del modelo de reconocimiento automático del habla NB-ASR Bokfink02, desarrollado por el proyecto NB-ASR de la Biblioteca Nacional de Noruega (Nasjonalbiblioteket). Esta versión concreta la publica el usuario icebit-app para alimentar Skald, una aplicación noruega de dictado, y está pensada para ejecutarse con transcribe.cpp, el motor de inferencia C++ derivado de whisper.cpp adaptado a arquitecturas ASR modernas. El modelo original se apoya en la arquitectura Qwen3-ASR 0.6B del equipo Qwen de Alibaba.

El modelo resuelve la transcripción de voz a texto en noruego, cubriendo tanto bokmål (nb) como nynorsk (nn), con soporte de palabras clave mediante contexto de sistema. Con 782 millones de parámetros, es lo bastante pequeño para ejecutarse en CPU y en GPUs de consumo, lo que lo hace adecuado para dictado local en escritorio y móvil sin depender de servicios en la nube. El checkpoint es una beta experimental, no una versión de producción garantizada.

La relevancia de esta ficha radica en que es un ejemplo de cuantización comunitaria de un modelo ASR especializado en una lengua de bajos recursos, con verificación explícita de equivalencia funcional frente al original (47 de 48 transcripciones idénticas en BF16 y 179 de 180 en Q8_0). Es, por tanto, un caso útil para evaluar tanto el modelo como el proceso de conversión a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para ASR), base Qwen3-ASR 0.6B |
| Parametros totales | 782.452.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y BF16 (los dos ficheros publicados) |
| Idiomas soportados | noruego bokmål (nb) y noruego nynorsk (nn) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |
| Tamano del repo | 2,4 GB |
| Modelo base | NbAiLab/nb-asr-qwen06b-bokfink02-beta (revision 71292119b4505ab54c8a48a0ffcd2784b25f1c71) |
| Herramienta de conversion | transcribe.cpp v0.5.1 (commit 4a4e08f99c62ae1036551c259477fe4f3127f092) con convertidor Qwen3-ASR y parche de Skald |
| Ficheros | nb-asr-bokfink02-Q8_0.gguf (850 MB) y nb-asr-bokfink02-BF16.gguf (1,57 GB) |
| Descargas | 668 |
| Fecha de publicacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR 0.6B, un transformer encoder-decoder diseñado para transcripción de voz a texto que procesa características mel del audio y genera tokens de texto de forma autorregresiva. El entrenamiento, la composición del dataset y el proceso de ajuste (incluido si hubo RLHF o DPO) corresponden al proyecto NB-ASR de la Biblioteca Nacional de Noruega y no se detallan en la información disponible para esta conversión. La model card original advierte que es un checkpoint beta experimental y que los pesos no incluyen derechos de acceso a los datasets de voz subyacentes.

La innovación técnica de esta publicación no está en el modelo sino en el pipeline de conversión: se renombraron los tensores para transcribe.cpp y se añadieron el banco de filtros mel y la ventana, cambios documentados en el repositorio de Skald. La verificación funcional es explícita: con el parche, transcribe.cpp produce el mismo texto que el script `inference.py` de NbAiLab en 47 de 48 ejecuciones (20 clips de FLEURS en bokmål y nynorsk más 4 clips con palabras clave en ambos idiomas); la única discrepancia se atribuye a un efecto de redondeo del run de referencia en BF16, y en float32 coinciden las 48. Además, el fichero Q8_0 genera el mismo texto que el BF16 en 179 de 180 tomas dictadas del conjunto de pruebas en nynorsk de Skald.

## Capacidades

- Transcripción de voz a texto en noruego bokmål y nynorsk.
- Soporte de palabras clave (keywords) mediante contexto de sistema, introducidas como palabras separadas por espacios, tal como en el script oficial de NbAiLab.
- Requiere prefijo de idioma obligatorio: `language Norwegian<asr_text>` para bokmål y `language Norwegian Nynorsk<asr_text>` para nynorsk; sin él la salida no es utilizable.
- Orientado a dictado conversacional (tag `conversational` en el repo).
- Inferencia local en C++ mediante transcribe.cpp, sin necesidad de Python ni de GPU dedicada.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni detección automática de idioma en la información disponible.

## Casos de uso

- Dictado de escritorio en noruego: Skald descarga el fichero Q8_0 y lo ejecuta localmente para convertir voz en texto en aplicaciones de escritorio, con 850 MB de pesos que caben en cualquier equipo moderno.
- Dictado en móvil o equipos de gama baja: el tamaño reducido (782 M de parámetros) y la inferencia en C++ permiten ejecución en CPU sin GPU, adecuado para portátiles sin acelerador.
- Transcripción de reuniones y notas de voz en nynorsk: el modelo cubre explícitamente nynorsk, una variedad con menos cobertura en modelos ASR generalistas, lo que lo hace útil para organismos públicos y medios noruegos que la usan.
- Subtitulado y archivado de audio en la Biblioteca Nacional de Noruega o instituciones similares: el origen del modelo (NB-ASR) y su licencia Apache 2.0 facilitan su integración en pipelines de digitalización de archivos sonoros.
- Reconocimiento con vocabulario controlado: mediante palabras clave en el contexto de sistema se puede sesgar la transcripción hacia términos técnicos, nombres propios o jerga de un dominio concreto.
- Prototipado de asistentes de voz en noruego: al ser un modelo pequeño y con licencia permisiva, sirve para validar productos de voz antes de invertir en modelos mayores o en servicios en la nube.
- Evaluación de motores ASR C++: transcribe.cpp con este GGUF es un banco de pruebas para comparar latencia y calidad frente a whisper.cpp en lenguas nórdicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER en FLEURS, Common Voice u otros) en la información disponible. La model card solo documenta verificaciones de equivalencia funcional entre formatos:

| Prueba | Resultado |
|---|---|
| Coincidencia transcribe.cpp (con parche) vs. `inference.py` de NbAiLab, BF16 | 47 de 48 ejecuciones idénticas (48 de 48 en float32) |
| Coincidencia Q8_0 vs. BF16 en tomas dictadas (test nynorsk de Skald) | 179 de 180 idénticas |

No se dispone de cifras de WER, latencia ni throughput en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 850 MB y el BF16 1,57 GB; la inferencia requiere aproximadamente esa cantidad de memoria más el espacio de trabajo del decoder, por lo que cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación disponible.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida suficiente.
- CPU: el modelo está pensado para transcribe.cpp, motor en C++ que permite inferencia en CPU sin GPU; es el escenario principal de Skald.
- Opciones de despliegue: transcribe.cpp (requiere el parche de Skald para enviar los prefijos de idioma; la versión stock 0.5.1 no puede). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF aquí es específico de transcribe.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| NB-ASR Bokfink02 GGUF (este) | 782 M | nb, nn | no disponible | Apache 2.0 | GGUF (transcribe.cpp) | Hugging Face, 668 descargas |
| NbAiLab/nb-asr-qwen06b-bokfink02-beta | 782 M (aprox.) | nb, nn | no disponible | Apache 2.0 | safetensors/BF16 | Hugging Face (modelo base) |
| Qwen/Qwen3-ASR-0.6B | ~0,6 B | multilingue (no detallado) | no disponible | no disponible en la informacion | no disponible | Hugging Face (arquitectura base) |

No se dispone de datos de rendimiento comparativo (WER) entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint beta experimental: la model card original no garantiza calidad de producción.
- Requiere el prefijo de idioma exacto (`language Norwegian<asr_text>` o `language Norwegian Nynorsk<asr_text>`); sin él la salida es inutilizable. La versión stock de transcribe.cpp 0.5.1 no envía estos prefijos y necesita el parche de Skald.
- Solo cubre noruego (bokmål y nynorsk); no se documenta soporte de otras lenguas ni detección automática de idioma.
- Riesgo de alucinación y errores en audio con ruido, acentos o vocabulario fuera de dominio; no se han publicado métricas de WER que permitan cuantificarlo.
- Sesgos: no documentados en la información disponible; al entrenarse sobre datos de la Biblioteca Nacional de Noruega, puede reflejar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero los pesos no incluyen derechos de acceso a los datasets de voz subyacentes, lo que puede afectar a la redistribución o al entrenamiento derivado.
- Esta publicación no es una versión oficial de la Biblioteca Nacional de Noruega; solo cambia el formato de fichero.
- El GGUF es específico de transcribe.cpp y no es directamente compatible con llama.cpp u otros motores GGUF genéricos.
- El contexto máximo de audio no está documentado; no se conocen límites de duración por segmento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/icebit-app/nb-asr-bokfink02-gguf
- Modelo base: https://huggingface.co/NbAiLab/nb-asr-qwen06b-bokfink02-beta
- Arquitectura base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Motor de inferencia transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Skald: https://github.com/icebit-no/skald
- Documentación de la conversión GGUF: https://github.com/icebit-no/skald/blob/main/docs/research/bokfink-gguf.md
- Benchmark de Skald: https://github.com/icebit-no/skald/blob/main/docs/research/bokfink-bench.md
