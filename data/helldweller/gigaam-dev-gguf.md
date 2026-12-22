# helldweller/GigaAM-Dev-GGUF

## Resumen

GigaAM-Dev (GGUF) es un ajuste fino del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-v4, especializado en terminología técnica de desarrollo e IA en ruso. Lo publica el usuario helldweller como una conversión independiente a formato GGUF Q8_0, pensada para ejecutarse en local mediante Hex (transcribe.cpp) y otros runners compatibles con GGUF. El problema que aborda es concreto: los modelos ASR rusos genéricos transcriben mal nombres de herramientas, librerías, comandos y términos en inglés mezclados con ruso (por ejemplo, "Claude Code" o "GitHub Actions"), y este ajuste corrige esas transcripciones directamente en los pesos, sin diccionarios de hotwords ni postprocesado.

El modelo base es un sistema ASR end-to-end de tipo RNN-T (transductor recurrente con red neuronal) de ai-sage/GigaAM-v4, del que se conservan arquitectura, tokenizador y velocidad de inferencia. El ajuste afecta únicamente a 8 tensores de la red de predicción y las proyecciones conjuntas (1.581.505 parámetros), manteniendo congelados el encoder acústico, la proyección acústica y el tokenizador SentencePiece. Se distribuye en dos variantes Q8_0 de 255 MB cada una: GigaAM-Dev (recomendada para dictado diario) y GigaAM-Dev-10K (experimental, con 10.000 grafías técnicas adicionales).

Es relevante ahora porque permite dictado técnico en ruso completamente local, con licencia MIT, sin APIs en la nube y con un coste de entrenamiento mínimo (menos de 10 minutos en una RTX 3090), lo que demuestra que el ajuste quirúrgico de un ASR existente puede resolver un problema de dominio sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transductor recurrente) end-to-end, base GigaAM-v4 |
| Parametros totales | No disponible (solo se documenta que se ajustaron 1.581.505 parámetros en 8 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Ruso (principal), ingles (términos y code-switching) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RNN-T end-to-end de GigaAM-v4: encoder acústico, red de predicción y proyecciones conjuntas, con tokenizador SentencePiece. El ajuste fino congela el encoder acústico, la proyección acústica y el tokenizador, y entrena solo 8 tensores de la red de predicción y las proyecciones conjuntas (1.581.505 parámetros) con pérdida RNN-T más regularización KL hacia la cabeza congelada de v4, seguida de escalado del delta de pesos para preservar la calidad general en ruso.

El entrenamiento es 100 % sintético: cero grabaciones de voz personales y cero transcripciones humanas. El habla se generó con Silero V5 CIS Base (MIT) usando 18 voces sintéticas. La variante GigaAM-Dev emplea 18.016 enunciados (unas 21 horas de audio) mezclando terminología IT/IA, inflexiones rusas y habla rusa cotidiana; la variante GigaAM-Dev 10K emplea 150.121 enunciados (unas 128 horas) añadiendo 10.000 grafías técnicas y controles de habla ordinaria. La síntesis y el entrenamiento de la variante base se completaron en menos de 10 minutos en una única RTX 3090.

## Capacidades

- Reconocimiento automático del habla en ruso con énfasis en dictado técnico para desarrolladores e ingenieros de IA.
- Transcripción correcta de nombres de herramientas, librerías, comandos CLI, modelos y términos en inglés dentro de frases en ruso (code-switching).
- Dos variantes: GigaAM-Dev (equilibrio entre términos técnicos y ruso cotidiano) y GigaAM-Dev-10K (mayor cobertura de grafías técnicas raras, con más agresividad en cambios a latino).
- Ejecución local mediante Hex (transcribe.cpp) y otros runners compatibles con GGUF.
- Compatible como reemplazo directo del GGUF de GigaAM v4: misma arquitectura, mismo tokenizador y misma velocidad de inferencia.
- No dispone de generación de texto, razonamiento, visión, tool calling ni modo de pensamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado técnico diario en ruso: el modelo transcribe notas de voz de desarrolladores con nombres de herramientas y comandos correctos, gracias al ajuste sobre terminología IT sin diccionarios externos.
- Documentación y actas de reuniones de ingeniería: permite transcribir reuniones técnicas en ruso donde se mencionan modelos, librerías y pipelines, reduciendo el postprocesado manual de términos.
- Subtitulado de podcasts y charlas de desarrollo: con la variante 10K se mejora la recuperación de términos raros en contenido técnico extenso.
- Asistentes de voz locales para entornos sin conexión: al ejecutarse con Hex en macOS, Windows y Linux, encaja en flujos de dictado privados que no pueden enviar audio a la nube.
- Integración en pipelines de CI/CD o herramientas internas: al ser un GGUF de 255 MB con inferencia rápida, puede incrustarse en scripts de transcripción por lotes de grabaciones técnicas.
- Accesibilidad y toma de notas para equipos rusohablantes: dictado de documentación técnica o tickets con terminología en inglés mezclada con ruso.
- Evaluación de ASR especializado: sirve como referencia para medir el impacto de ajustes sintéticos en dominios técnicos frente al modelo base.

## Benchmarks y rendimiento

Evaluados mediante la CLI de Hex 3.8.1 (modo ruso, salida cruda del modelo sin diccionarios de reemplazo):

| Metrica | GigaAM v3 (por defecto en Hex) | GigaAM v4 | GigaAM-Dev |
|---|---:|---:|---:|
| Podcasts IT reales (Podlodka + DevZen, menciones exactas de términos / 293) | 32 | 75 | 211 |
| Episodios adicionales de DevZen (términos estrictos / 95) | 24 | 40 | 52 |
| Frases técnicas cortas (núcleo / 320) | 35 | 191 | 270 |
| Habla rusa cotidiana (WER FLEURS, menor es mejor) | 4,48 % | 3,47 % | 3,66 % |
| Tamano del archivo (Q8_0 GGUF) | 274 MB | 255 MB | 255 MB |

En el conjunto sintético extendido de 10.000 términos, GigaAM-Dev 10K alcanza 3.278 grafías exactas frente a 1.911 de GigaAM-Dev y 936 de v3, con 3,62 % de WER en FLEURS ruso (frente a 12,20 % de WER en CS-FLEURS mixto, comparado con 10,66 % de GigaAM-Dev).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 255 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una RTX 3090, y la inferencia es viable en Apple Silicon (referencia de latencia medida en Hex CLI) y en GPU consumer de gama media.
- Cabe en GPU consumer: sí, dado el tamano de 255 MB en Q8_0.
- Opciones de despliegue: Hex (transcribe.cpp) en macOS, Windows y Linux; otros runners compatibles con GGUF.
- Latencia y throughput: aproximadamente 214 ms de latencia mediana por enunciado corto mediante Hex CLI en Apple Silicon; misma velocidad que el GigaAM v4 original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en términos IT (menciones / 293) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Dev (este modelo) | No disponible (ajuste de 1.581.505 parámetros) | No disponible | 211 | MIT | GGUF Q8_0 en Hugging Face |
| GigaAM v4 (base) | No disponible | No disponible | 75 | MIT | Hugging Face (ai-sage/GigaAM-v4) |
| GigaAM v3 (por defecto en Hex) | No disponible | No disponible | 32 | No disponible en la información | Incluido en Hex |

## Limitaciones y advertencias

- GigaAM-Dev puede preferir la grafía técnica en sustantivos rusos ambiguos (por ejemplo, "мой сосед докер" puede transcribirse como "мой сосед Docker").
- GigaAM-Dev 10K puede forzar transliteración latina en frases raras no técnicas cuando hay code-switching.
- El entrenamiento es 100 % sintético con voces de Silero V5 CIS Base; no se ha validado con grabaciones humanas reales en la información disponible.
- El modelo está orientado al ruso y al code-switching con inglés; no se documenta soporte para otros idiomas.
- Es un ajuste comunitario independiente, no afiliado ni respaldado por los autores originales de GigaAM.
- Licencia MIT, con avisos upstream preservados en el directorio `licenses/`; uso comercial permitido según la licencia.
- No se dispone de datos sobre sesgos, alucinaciones en transcripción ni límites de longitud de audio en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/helldweller/GigaAM-Dev-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Conversión GGUF base: https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf
- Hex (cliente): https://anoma.ly/hex
- Hex (GitHub): https://github.com/anomalyco/hex
- transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Silero Models: https://github.com/snakers4/silero-models
