# hynt/Qwen3-ASR-Enhanced-0.6B

## Resumen

Qwen3-ASR-Enhanced-0.6B es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario hynt en Hugging Face, obtenido mediante ajuste fino completo de Qwen/Qwen3-ASR-0.6B. El modelo mantiene la misma arquitectura, tokenizador y formato de prompt que el modelo base, por lo que el código existente de Qwen3-ASR funciona sin cambios. Cuenta con 782.426.112 parámetros y un repositorio de 1,6 GB en formato safetensors.

El ajuste persigue tres objetivos: mejorar el reconocimiento de vietnamita, reducir drásticamente las alucinaciones sobre audio sin voz y conservar la calidad multilingüe en el resto de idiomas. Según la model card, el WER en vietnamita baja un 24 % relativo en todas las condiciones acústicas y la proporción de clips sin voz con texto inventado pasa del 43,09 % al 1,45 %. En el conjunto multilingüe de 29 idiomas, el WER medio mejora ligeramente de 23,84 a 23,38.

Es relevante porque ataca uno de los fallos más problemáticos del ASR en producción: la generación de texto sobre silencios, ruido o música. Al reducir esa tasa a un 1,45 %, el modelo resulta más seguro para transcripción automática de audio real sin segmentación previa perfecta. Su licencia Apache 2.0 y su tamaño de 0,6B lo hacen desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (misma arquitectura que Qwen/Qwen3-ASR-0.6B; detalles internos no disponibles) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la decodificación se limita por la duración del audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vi, en, zh, ja, ko, th, id, hi, ar, ru, es, fr, de, pt, it, tr y otros (evaluado en 29 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B y conserva su arquitectura, tokenizador y formato de prompt. El autor no detalla la arquitectura interna (tipo de encoder/decoder, mecanismos de atención), por lo que no se dispone de más información al respecto. El ajuste fue de parámetros completos, con aumentación de datos mediante ruido, reverberación y relleno (padding) de audio.

Los datos de entrenamiento comprenden aproximadamente 2.500 horas de voz en vietnamita (noticias, pódcast, audiolibros, conferencias, entrevistas, vlogs, conversación), unas 500 horas en otros 29 idiomas y audio sin voz (silencio, ruido, música) con objetivo vacío, lo que explica la caída de alucinaciones. El entrenamiento se realizó durante una época en una única RTX 3090 de 24 GB, con una duración aproximada de una semana. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 29 idiomas, con detección automática de idioma o idioma forzado mediante prompt.
- Transcripción en vietnamita con especial énfasis en robustez frente a ruido, reverberación y relleno de audio.
- Supresión fiable de texto sobre audio sin voz: silencio, ruido y música.
- Reconocimiento de palabras extranjeras dentro de habla vietnamita (precisión de 45,7 % a 55,3 %).
- Funcionamiento con el mismo código, tokenizador y formato de prompt que Qwen3-ASR, sin migración.
- No se documentan capacidades de traducción, diarización, marcas temporales, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripción de pódcast y entrevistas en vietnamita: el modelo reduce el WER a 9,07 en promedio bajo cuatro condiciones acústicas, por lo que es adecuado para contenido grabado en condiciones variables sin postprocesado acústico intenso.
- Subtitulado de vídeo y vlogs: la precisión en palabras extranjeras dentro de habla vietnamita (55,3 %) y la resistencia al ruido lo hacen útil para contenido informal y con préstamos léxicos.
- Procesamiento por lotes de grabaciones con silencios y música: al reducir las alucinaciones en audio sin voz del 43,09 % al 1,45 %, evita insertar texto falso en tramos vacíos y simplifica la limpieza posterior.
- Atención al cliente o transcripción de llamadas en vietnamita con ruido de fondo: con un WER de 9,44 a 10 dB SNR, mantiene calidad razonable en audio telefónico degradado.
- Pipelines multilingües de transcripción: con WER de 5,87 en español, 5,36 en inglés, 8,96 en portugués y CER de 6,56 en chino, sirve para transcripción en varios idiomas sin cambiar de modelo.
- Transcripción de idiomas de bajos recursos: mejora en persa (53,78 a 47,83 de WER), macedonio (36,47 a 31,45), filipino (36,62 a 33,40) y rumano (41,13 a 37,91), útil para datasets de idiomas con menos cobertura.
- Despliegue en GPU de consumo: con 782 millones de parámetros cabe en tarjetas como la RTX 3090 usada en entrenamiento, lo que permite transcripción local sin infraestructura en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card. Decodificación greedy, penalización de repetición 1,05 y longitud de salida limitada por la duración del audio. Menor valor es mejor salvo en las filas marcadas con ↑.

Alucinación en audio sin voz (porcentaje de clips con salida de texto; ideal 0 %):

| Audio | Base (vi forzado / auto) | SFT (vi forzado / auto) |
|---|---|---|
| Silencio o casi silencio | 41,00 % / 15,00 % | 1,00 % / 1,00 % |
| Ruido suave | 44,00 % / 16,00 % | 1,00 % / 1,00 % |
| Ruido medio | 38,00 % / 12,00 % | 3,00 % / 3,00 % |
| Ruido fuerte | 29,00 % / 14,00 % | 3,00 % / 3,00 % |
| Música | 56,67 % / 2,67 % | 0,00 % / 0,00 % |
| Todos | 43,09 % / 11,09 % | 1,45 % / 1,45 % |

Vietnamita, `vi_test_multi_domain` (2.070 enunciados, unas 5 h; WER / CER):

| Condición | Base | SFT |
|---|---|---|
| Limpio | 10,23 / 6,06 | 7,82 / 4,94 |
| Ruido (10 dB SNR) | 12,47 / 7,61 | 9,44 / 5,97 |
| Reverberación | 14,38 / 8,85 | 11,00 / 7,03 |
| Relleno con silencio, ruido o música | 10,46 / 6,19 | 8,00 / 5,00 |
| Todas las condiciones | 11,88 / 7,18 | 9,07 / 5,73 |

Precisión de palabras clave en vietnamita: 69,3 % (base) frente a 75,8 % (SFT).

Otros idiomas, `multilang_test_set` (29 idiomas, 65 subconjuntos, 32.407 enunciados; WER o CER para chino, japonés, tailandés y cantonés). Media de 29 idiomas: 23,84 (base) a 23,38 (SFT).

| Idioma | Fuentes | Enunciados | Métrica | Base | SFT |
|---|---|---|---|---|---|
| Inglés | CV17, LibriSpeech, FLEURS | 1.547 | WER | 4,93 | 5,36 |
| Portugués | CV17, MLS, FLEURS | 1.519 | WER | 8,50 | 8,96 |
| Español | CV17, MLS, FLEURS | 1.508 | WER | 5,52 | 5,87 |
| Italiano | CV17, MLS, FLEURS | 1.465 | WER | 8,17 | 8,77 |
| Alemán | CV17, MLS, FLEURS | 1.462 | WER | 8,28 | 9,03 |
| Polaco | CV17, MLS, FLEURS | 1.358 | WER | 25,97 | 27,97 |
| Tailandés | CV17, FLEURS | 1.321 | CER | 8,58 | 8,98 |
| Francés | CV17, MLS, FLEURS | 1.276 | WER | 8,85 | 9,44 |
| Japonés | CV17, ReazonSpeech, FLEURS | 1.250 | CER | 13,24 | 13,20 |
| Chino | AISHELL-1, FLEURS | 1.245 | CER | 7,06 | 6,56 |
| Danés | CV17, FLEURS | 1.230 | WER | 36,69 | 37,53 |
| Húngaro | CV17, FLEURS | 1.205 | WER | 57,24 | 56,25 |
| Rumano | CV17, FLEURS | 1.183 | WER | 41,13 | 37,91 |
| Persa | CV17, FLEURS | 1.171 | WER | 53,78 | 47,83 |
| Finés | CV17, FLEURS | 1.139 | WER | 47,93 | 47,92 |
| Macedonio | CV17, FLEURS | 1.111 | WER | 36,47 | 31,45 |
| Ruso | CV17, FLEURS | 1.075 | WER | 10,69 | 11,29 |
| Sueco | CV17, FLEURS | 1.059 | WER | 35,43 | 35,89 |
| Turco | CV17, FLEURS | 1.043 | WER | 17,73 | 18,33 |
| Checo | CV17, FLEURS | 1.023 | WER | 45,92 | 43,77 |
| Filipino | FLEURS | 964 | WER | 36,62 | 33,40 |
| Neerlandés | CV17, MLS, FLEURS | 964 | WER | 16,14 | 16,50 |
| Griego | CV17, FLEURS | 863 | WER | 57,56 | 56,84 |
| Cantonés | FLEURS | 819 | CER | 8,09 | 7,26 |
| Malayo | FLEURS | 749 | WER | 16,99 | 16,32 |
| Árabe | CV17, FLEURS | 728 | WER | 19,83 | 20,49 |
| Coreano | CV17, Zeroth-Korean, FLEURS | 725 | WER | 19,51 | 20,29 |
| Hindi | CV17 (tabla truncada en la información disponible) | no disponible | no disponible | no disponible | no disponible |

Mejoras destacadas en idiomas de bajos recursos: persa −6,0, macedonio −5,0, filipino −3,2 y rumano −3,2 de WER. Retrocesos en idiomas de altos recursos, en general de +0,3 a +0,8 de WER, con polaco en +2,0.

## Requisitos de hardware

- VRAM estimada: no publicada de forma explícita; el autor entrenó el ajuste completo en una RTX 3090 de 24 GB, y el repositorio ocupa 1,6 GB en safetensors (unos 3,1 GB en fp16 para 782 M de parámetros; la inferencia en fp16 ronda 2-4 GB de VRAM más el overhead de activaciones).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM en fp16, como RTX 3060, RTX 4060, RTX 4090, A100 o H100. La RTX 3090 de 24 GB se usó para entrenamiento, no necesariamente para inferencia eficiente.
- Cabe en GPU de consumo: sí, con un tamaño de 782 M de parámetros cabe en la mayoría de GPU de consumo actuales, incluidas las de gama media.
- Opciones de despliegue: no se indica ninguna en la información disponible; el modelo usa la arquitectura Qwen3-ASR, por lo que se espera compatibilidad con el código de Qwen3-ASR, pero no se han publicado configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-Enhanced-0.6B | 782 M | no disponible | WER vietnamita 9,07; alucinación 1,45 %; media multilingüe 23,38 | Apache 2.0 | Hugging Face (hynt/Qwen3-ASR-Enhanced-0.6B) |
| Qwen/Qwen3-ASR-0.6B (base) | no disponible | no disponible | WER vietnamita 11,88; alucinación 43,09 %; media multilingüe 23,84 | no disponible | Hugging Face |
| Otros modelos ASR de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información es con el modelo base, del que el ajuste mejora en vietnamita y alucinación, y mantiene o mejora ligeramente la media multilingüe.

## Limitaciones y advertencias

- Regresión en idiomas de altos recursos: inglés, español, portugués, italiano, alemán, francés, ruso, turco, árabe, coreano o polaco empeoran entre +0,1 y +2,0 de WER respecto al base. Si el uso principal es alguno de estos idiomas, el modelo base puede ser preferible.
- Idiomas de bajos recursos con WER muy alto incluso tras el ajuste: griego 56,84, húngaro 56,25, persa 47,83, finés 47,92, danés 37,53. No son aptos para transcripción fiable sin revisión humana.
- La evaluación se realizó con un decodificador concreto (greedy, penalización 1,05, salida limitada por la duración del audio); cambiar parámetros de decodificación puede alterar las métricas.
- La model card no documenta sesgos demográficos, dialectales ni de dominio; no se dispone de evaluación de sesgos.
- El entrenamiento se hizo en una sola GPU y una sola época; existe riesgo de sobreajuste al dominio vietnamita y a las condiciones de aumentación, aunque no se documenta.
- El autor es un usuario individual (hynt) con 0 descargas y 0 likes en el momento del registro; no hay garantía de mantenimiento ni de soporte.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones estándar de incluir aviso de licencia y copyright.
- No se documentan restricciones de contexto, pero la decodificación se limita por la duración del audio, por lo que audios muy largos requieren segmentación.
- No se han publicado detalles sobre el formato exacto de prompt más allá de la compatibilidad con Qwen3-ASR; verificar antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hynt/Qwen3-ASR-Enhanced-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
