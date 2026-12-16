# Nairod785/Confucius4-R2T2-Q4_K_M-GGUF

## Resumen

Confucius4-R2T2-Q4_K_M-GGUF es una cuantizacion GGUF del modelo de reconocimiento automatico del habla (ASR) netease-youdao/Confucius4-R2T2 (1.7B parametros), publicada por el usuario Nairod785. El modelo original esta desarrollado por NetEase Youdao y esta disenado para transcripcion multilingue en tiempo real, con soporte de streaming en fragmentos de audio de 80 a 2.000 ms. Esta ficha se centra en la release cuantizada, que incluye tanto un GGUF de fichero unico para streaming nativo con transcribe.cpp y audio.cpp como pares divididos para llama.cpp en modo offline.

La relevancia de esta release radica en que aplica una matriz de importancia (imatrix) calibrada especificamente sobre audio multilingue (93 clips sin fuga de datos, mas de 10 idiomas), lo que permite reducir el modelo de 4.09 GB en F16 a 1.26 GB en Q4_K_M con una degradacion de solo +0.10 puntos porcentuales de WER en la evaluacion completa de FLEURS en seis idiomas. El modelo base deriva de la arquitectura Qwen3-ASR, con un proyector de audio tipo CLIP que se mantiene en F16 en la version de fichero unico.

La release acumula unas 38.900 descargas y esta publicada bajo la NetEase Youdao Model Use License Agreement, con un aviso explicito de que las modificaciones de esta obra derivada no estan respaldadas por el titular original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR derivado de Qwen3-ASR, con proyector de audio tipo CLIP (mmproj) |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1.259,9 MB) y Q3_K_M (1.063,1 MB); referencias F16 (4.092,1 MB) y Q8_0 (2.477,5 MB) |
| Idiomas soportados | 33 idiomas declarados: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | netease-youdao-model-use-license-agreement (licencia "other") |
| Formato de pesos | GGUF (fichero unico con sidecars de tokenizer/config embebidos para transcribe.cpp/audio.cpp; pares divididos LM + mmproj para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Confucius4-R2T2 sigue la arquitectura Qwen3-ASR, un modelo de lenguaje transformer acoplado a un codificador de audio y a un proyector multimodal. En la release cuantizada, el proyector de audio se conserva en F16 en el fichero unico, y en los pares de llama.cpp se distribuye como un fichero mmproj independiente de tipo CLIP. La cuantizacion emplea una matriz de importancia (imatrix) calibrada con 93 clips de audio multilingue sin fuga de datos, cubriendo mas de 10 idiomas; esta calibracion protege tensores atipicos de capas concretas (L2 y L24-27) y mantiene v_proj en Q6_K en la variante Q3_K_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta release es la cuantizacion guiada por imatrix especifica de audio, que permite mantener precision cercana a F16 en un modelo de 1,26 GB, y el soporte de streaming nativo con fragmentos de 80 a 2.000 ms en transcribe.cpp y audio.cpp.

## Capacidades

- Reconocimiento automatico del habla multilingue en 33 idiomas, con deteccion automatica de idioma sin pistas previas.
- Transcripcion en streaming en tiempo real con fragmentos de audio de 80 a 2.000 ms (formato audiocpp).
- Transcripcion offline mediante llama-mtmd-cli y llama-server con la opcion --jinja.
- Evaluacion verificada en FLEURS para en, de, fr, es, it y ru con 4.733 enunciados.
- Modo de deteccion automatica de idioma con decodificacion greedy.
- No se declaran capacidades de generacion de texto general, razonamiento, codigo, tool calling ni vision; el pipeline es exclusivamente automatic-speech-recognition.
- Compatibilidad con llama.cpp, audio.cpp y transcribe.cpp.

## Casos de uso

- Transcripcion de reuniones y conferencias en tiempo real: el modelo procesa fragmentos de 80 a 2.000 ms en streaming, lo que permite subtitulado en vivo con latencia baja en entornos multilingues.
- Atencion al cliente telefonica automatizada: con deteccion automatica de idioma y soporte de 33 lenguas, puede transcribir llamadas entrantes sin configurar el idioma por adelantado.
- Generacion de subtitulos para video bajo demanda: el modo offline con llama.cpp permite procesar lotes de audio en servidor con un footprint de 1,26 GB por instancia.
- Sistemas de actas y notas de voz en aplicaciones moviles o de escritorio: el tamano de 1,06-1,26 GB permite ejecucion en CPU o en GPU consumer con cuantizacion Q3_K_M o Q4_K_M.
- Pipelines de analisis de contenido audiovisual: la precision de 4,34% de WER macro en seis idiomas hace viable la indexacion y busqueda sobre transcripciones generadas automaticamente.
- Integracion en asistentes de voz embebidos: la variante Q3_K_M de 1,06 GB cabe en dispositivos con recursos limitados, y la variante Q4_K_M ofrece un equilibrio cercano a F16 (+0.10 pp de WER).
- Transcripcion de contenido en idiomas minoritarios del conjunto declarado (yue, fil, mk, hu, etc.): el modelo cubre 33 idiomas, aunque las evaluaciones publicadas solo cubren seis.

## Benchmarks y rendimiento

Evaluacion completa de FLEURS en seis idiomas (N=4.733 enunciados), modo de deteccion automatica de idioma, sin pistas, decodificacion greedy:

| Modelo | Tamano (MB) | EN (647) | DE (862) | FR (676) | ES (908) | IT (865) | RU (775) | Macro 6 idiomas | Delta vs F16 | Vacio / Bucle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16/F16 referencia | 4.092,1 | 3,35% | 4,30% | 4,83% | 3,43% | 2,77% | 6,78% | 4,24% | 0,00 pp | 0 / 0 |
| Q8_0 referencia | 2.477,5 | 3,29% | 4,21% | 4,80% | 3,43% | 2,84% | 7,03% | 4,27% | +0,03 pp | 0 / 0 |
| r2t2-1.7b-q4_k_m.gguf | 1.259,9 | 3,43% | 4,52% | 5,05% | 3,47% | 3,00% | 6,60% | 4,34% | +0,10 pp | 0 / 0 |
| r2t2-1.7b-q3_k_m.gguf | 1.063,1 | 3,57% | 5,27% | 5,64% | 3,89% | 3,52% | 7,40% | 4,88% | +0,64 pp | 0 / 0 |

Resultados adicionales en eval600 (N=600): Q4_K_M obtiene 4,10% de WER (-0,14 pp frente a F16). La model card indica que la version Q4_K_M de diciembre de 2026 mejora en -0,90 pp el WER macro frente a la release de septiembre de 2026 y en -2,50 pp en ruso. Los intervalos de confianza bootstrap al 95% y los logs JSON completos estan referenciados en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para Q4_K_M y 1,1 GB para Q3_K_M, segun el tamano de los ficheros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. En A100 o H100 se ejecuta con holgura, pero el modelo es demasiado pequeno para aprovechar su ancho de banda.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: transcribe.cpp y audio.cpp para streaming con el GGUF de fichero unico; llama-mtmd-cli y llama-server (--jinja) para modo offline con los pares LM + mmproj; compatible con llama.cpp en CPU (-ngl 0) y CUDA (-ngl 99).
- Latencia y throughput estimados: no disponibles de forma cuantitativa en la informacion proporcionada; el modelo soporta fragmentos de streaming de 80 a 2.000 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confucius4-R2T2 1.7B Q4_K_M (esta release) | 1.7B | no disponible | 4,34% WER macro 6 idiomas (FLEURS) | NetEase Youdao Model Use License | Hugging Face |
| Confucius4-R2T2 1.7B Q3_K_M (esta release) | 1.7B | no disponible | 4,88% WER macro 6 idiomas (FLEURS) | NetEase Youdao Model Use License | Hugging Face |
| Confucius4-R2T2 0.6B Q8_0 (repositorio hermano) | 0.6B | no disponible | 7,01% WER macro 6 idiomas (FLEURS) | NetEase Youdao Model Use License | Hugging Face |
| Confucius4-R2T2 0.6B F16 (repositorio hermano) | 0.6B | no disponible | 7,02% WER macro 6 idiomas (FLEURS) | NetEase Youdao Model Use License | Hugging Face |

La comparativa con otros modelos ASR de la misma categoria (Whisper, Parakeet, etc.) no esta disponible en la informacion proporcionada. La model card indica que la variante 1.7B cuantizada reduce el WER en mas de 2,1 pp (~30% menos errores) respecto a las variantes 0.6B, por lo que recomienda 1.7B Q3_K_M o Q4_K_M cuando se dispone de al menos 1,05 GB de espacio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: la evaluacion reporta 0 casos de salida vacia o en bucle en las variantes cuantizadas, pero no se detallan tasas de alucinacion en audio fuera de dominio.
- Limitaciones de idioma: aunque se declaran 33 idiomas, las evaluaciones publicadas solo cubren en, de, fr, es, it y ru; el rendimiento en el resto (yue, ar, fil, mk, etc.) no esta verificado.
- Restricciones de licencia: la NetEase Youdao Model Use License Agreement debe revisarse antes de uso comercial; el aviso de obra derivada de la seccion 4.1(a) indica que las modificaciones de esta release no estan respaldadas ni garantizadas por el titular original, que declina toda responsabilidad sobre la obra derivada.
- Caveat importante para produccion: la precision de Q3_K_M degrada +0,64 pp el WER macro frente a F16, con mayor impacto en DE (5,27%) y RU (7,40%); para produccion con requisitos estrictos de precision se recomienda Q4_K_M o Q8_0.
- La variante Q3_K_M en audio.cpp requiere un PR de cuantizacion extendida; en transcribe.cpp funciona de forma nativa.
- El proyector de audio se conserva en F16 en el fichero unico; en los pares de llama.cpp el mmproj ocupa 191,8 MB (Q4_K_M) o 207,7 MB (Q3_K_M).
- No se dispone de informacion sobre la longitud de contexto del modelo ni sobre el rendimiento en audio fuera de FLEURS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nairod785/Confucius4-R2T2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Repositorio hermano 0.6B: https://huggingface.co/Nairod785/Confucius4-R2T2-0.6B-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
