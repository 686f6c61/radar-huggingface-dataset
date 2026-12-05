# manifestro/kezek-v1

## Resumen

Kezek v1 es un modelo de separación de hablantes (speech separation) desarrollado por Manifestro que resuelve un problema muy concreto: a partir de una grabación mono en la que hablan exactamente dos personas, genera dos pistas de audio independientes, una por hablante, conservando la longitud y la sincronización temporal originales. A diferencia de los enfoques de diarización seguidos de separación, Kezek decide primero quién habla cuándo y quién es quién en toda la grabación (etapa 1) y después aplica un separador condicionado a esa decisión (etapa 2), de modo que las dos pistas suman exactamente la señal de entrada.

El modelo es relevante porque está orientado a la preparación de datos de diálogo full-duplex: conversaciones que solo existen como mezcla mono pueden convertirse en pistas por hablante con solapamientos y respuestas cortas correctamente asignadas. Esto es útil para entrenar sistemas de diálogo por turnos con interrupciones reales, algo que los pipelines tradicionales de diarización más separación tienden a perder.

Técnicamente es un modelo pequeño (41 M de parámetros en total, repartidos en tres componentes) con arquitectura Conv-TasNet-style condicionada, licencia Apache-2.0 para los pesos y MIT para el código, entrenado y evaluado en inglés. Requiere GPU CUDA con bf16 para inferencia y está pensado para procesamiento offline, no en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: fingerprint de hablante (raw-audio embedding) + PairNet (actividad de las dos voces) + separador KezekTSE-L estilo Conv-TasNet condicionado |
| Parámetros totales | 41 M (fingerprint 10,1 M + PairNet 11,8 M + separador 19,6 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa grabaciones completas en ventanas de 8 s con salto de 6 s |
| Tipos de cuantización | no disponible; inferencia en bf16 |
| Idiomas soportados | inglés (entrenamiento y evaluación cuantitativa en inglés) |
| Licencia | Apache-2.0 (pesos); MIT (código) |
| Formato de pesos | ficheros `.pt` (PyTorch): `fingerprint.pt`, `stage1_pairnet.pt`, `separator.pt` |

## Arquitectura y entrenamiento

Kezek se organiza en dos etapas. La primera calcula un fingerprint de hablante a partir del audio bruto (embedding entrenado para ignorar la fase) y, con él como guía, PairNet estima la actividad de las dos voces a lo largo de toda la grabación con resolución de 20 ms. Esta decisión global de "quién habla cuándo y quién es quién" se toma una sola vez para toda la grabación, lo que evita swaps de canal entre ventanas. La segunda etapa es KezekTSE-L, un separador estilo Conv-TasNet condicionado por la actividad estimada y por los dos perfiles de voz; su salida está construida para que las dos pistas sumen exactamente la entrada.

El entrenamiento se realizó íntegramente con runs propios, sin modelos de terceros congelados. Los datos incluyen conversaciones de Open Yap 1K (build `open-yap-1k_2026-11-04_wav_0e7bcf1e_0d3abb77`) para actividad y separación, Libri-Light (LibriVox) para solapamientos sintéticos y fingerprint, VoxPopuli para fingerprint, y MUSAN y RIRS_NOISES para aumentación de ruido, música y respuestas de impulso de sala. CallHome y el audio de DuplexChat no se usaron en entrenamiento. No se detalla en la información disponible el número de tokens ni si hubo RLHF/DPO, algo que no aplica directamente a un modelo de audio. Los valores por defecto de inferencia son umbral de actividad 0,3 y separador sobre la grabación completa en ventanas de 8 s con salto de 6 s.

## Capacidades

- Separación de hablantes en grabaciones mono con exactamente dos personas, generando una pista por hablante con la longitud y el timing originales.
- Conservación de solapamientos y respuestas cortas ("yeah", "mm-hm") en la pista del hablante que las pronunció.
- Suma exacta: las dos pistas reconstruyen la señal de entrada sin residuo.
- Decisión global de identidad de hablante (no-swap) sobre toda la grabación, no ventana a ventana.
- Salida de actividad por hablante a resolución de 20 ms junto con las pistas de audio.
- Preparación de datos de diálogo full-duplex a partir de mezclas mono.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo de audio-to-audio, no un LLM.
- No realiza restauración de voz ni limpieza de audio: solo separa.
- No soporta enrollment de hablantes ni más de dos hablantes.
- Capacidad multilingüe no disponible: entrenamiento y evaluación en inglés.

## Casos de uso

- Preparación de datasets de diálogo full-duplex: a partir de conversaciones que solo existen como mezcla mono, Kezek genera pistas por hablante con solapamientos preservados, lo que permite entrenar sistemas de diálogo por turnos con interrupciones reales y respuestas cortas correctamente atribuidas.
- Análisis de llamadas de atención al cliente: separar las dos pistas permite transcribir y analizar por separado al agente y al cliente, midiendo tiempos de habla, interrupciones y solapamientos en grabaciones telefónicas mono.
- Investigación en diarización y separación: sirve como baseline o componente en pipelines de investigación que necesitan pistas por hablante con timing exacto y suma conservada, sin depender de modelos de terceros congelados.
- Generación de datos para entrenamiento de ASR conversacional: al disponer de una pista limpia por hablante, se pueden alinear transcripciones y entrenar modelos de reconocimiento de habla con solapamientos reales.
- Evaluación de calidad de conversación: la actividad por hablante a 20 ms permite calcular métricas de turnos, latencia de respuesta y solapamiento en grabaciones de entrevistas o debates de dos personas.
- Preprocesado en estudios de lingüística conversacional: separar entrevistador y entrevistado en corpus mono para análisis de solapamientos, pausas y respuestas cortas, con la garantía de que las dos pistas suman la señal original.
- Pipeline de anonimización o revisión de contenido: separar pistas antes de aplicar transcripción o revisión permite tratar cada voz de forma independiente, siempre que el usuario tenga derecho a procesar las grabaciones.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Kezek v1 con pyannote → DialogueSidon (tal como se publica en el código de DuplexChat, sin cambios) sobre las mismas grabaciones. Se puntúan grabaciones completas; lo que un sistema no devuelve cuenta como perdido.

| Set | Sistema | Short replies kept ↑ | Leak (dB) ↓ | No-swap ↑ | Coverage ↑ | h / GPU-h ↑ |
|---|---|---|---|---|---|---|
| Open Yap test, as recorded (121 conv.) | pyannote → DialogueSidon | 0,687 | −10,1 | 0,793 | 0,735 | 51 |
| | Kezek v1 | 0,830 | −13,9 | 0,934 | 1,000 | 231 |
| CallHome English, unseen telephone (128 calls) | pyannote → DialogueSidon | 0,711 / 0,798 | −9,7 | 0,797 | 0,816 | 46 |
| | Kezek v1 | 0,796 / 0,907 | −11,8 | 0,859 | 1,000 | 232 |

En Open Yap test con audio limpio, Kezek v1 obtiene overlap SI-SDRi +10,61 dB, short replies 0,878 y no-swap 0,967. La velocidad se midió en una RTX PRO 6000.

## Requisitos de hardware

- GPU CUDA con soporte bf16 obligatoria según la model card; no se documenta inferencia en CPU.
- VRAM estimada: no disponible de forma explícita; con 41 M de parámetros totales el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer moderna, aunque la cifra exacta no se publica.
- GPU recomendadas: RTX PRO 6000 (usada para medir velocidad), A100, H100; previsiblemente también RTX 4090 y similares, aunque no se confirma en la información disponible.
- Cabe en GPU consumer: sí, por tamaño (41 M de parámetros), aunque no se especifica la VRAM mínima exacta.
- Opciones de despliegue: paquete `kezek` vía pip (`kezek-separate`), API Python `Kezek.from_pretrained()`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 231 h de audio procesadas por GPU-hora en Open Yap test y 232 h/GPU-h en CallHome, medidas en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kezek v1 | Separación de hablantes (2 hablantes, mono) | 41 M | Ventanas de 8 s con salto de 6 s | Short replies 0,830; leak −13,9 dB; no-swap 0,934 (Open Yap test) | Apache-2.0 (pesos), MIT (código) | Hugging Face, pip, Space |
| pyannote → DialogueSidon | Pipeline diarización + separación | no disponible | no disponible | Short replies 0,687; leak −10,1 dB; no-swap 0,793 (Open Yap test) | no disponible | Referencia en código de DuplexChat |
| Otros separadores de hablantes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar de forma cuantitativa con el pipeline pyannote → DialogueSidon. No se dispone de datos de otros separadores comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La brecha restante está en respuestas dichas en voz baja bajo una voz más fuerte: en Open Yap test, tal como se grabó, se conservan 0,83 de las respuestas cortas.
- Solo admite exactamente dos hablantes y funciona offline; no hay enrollment ni restauración de voz. Kezek separa el audio, no lo limpia.
- Entrenamiento y evaluación cuantitativa en inglés; el comportamiento en otros idiomas no está documentado.
- En habla telefónica con voces similares, los canales pueden intercambiarse durante parte de una llamada: el 14 % de las llamadas de CallHome tienen al menos una ventana con canales intercambiados.
- Riesgo de atribución incorrecta de solapamientos y respuestas cortas en condiciones de ruido o voces muy parecidas.
- Licencia Apache-2.0 para los pesos y MIT para el código, lo que permite uso comercial; sin embargo, el uso de los datos de entrenamiento de Open Yap 1K está sujeto a su Data Use Agreement v1 (permite uso comercial y pesos abiertos, pero no se distribuye audio de Open Yap ni pistas derivadas).
- El usuario debe tener derecho a procesar las grabaciones; no debe usarse para identificar hablantes ni para clonar voces.
- Requiere GPU CUDA con bf16; no se documenta soporte CPU ni cuantizaciones alternativas.
- No es un LLM: no soporta tool calling, agentes ni razonamiento multi-step.

## Enlaces

- Hugging Face: https://huggingface.co/manifestro/kezek-v1
- Código (MIT): https://github.com/Manifestro/kezek
- Demo: https://manifestro.io/models/kezek
- Space de prueba: https://huggingface.co/spaces/karl4th/kezek
- Paper (arXiv:2611.16933): https://arxiv.org/abs/2611.16933
- Open Yap 1K Data Use Agreement v1: https://theagenticdatacompany.com/open-yap-1k/license
