# geniustree/pruksa

## Resumen

Pruksa v3.0 (พฤกษา 3.0) es un modelo de reconocimiento automático del habla (ASR) para tailandés y tailandés-inglés desarrollado por Genius-Tree Co., Ltd. y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. Se trata de un FastConformer-RNNT bidireccional de 618 millones de parámetros, ajustado a partir de NECTEC Pathumma ASR (nectec/Pathumma-asr-rnnt-0.6b) sobre la infraestructura NVIDIA NeMo.

El modelo está entrenado con aproximadamente 3.257 horas de audio de corpus 100 % comercialmente abiertos, sin datos de GigaSpeech2 ni de FLEURS en entrenamiento (Zero-GS2, Zero-FLEURS-Train). Se distribuye en dos formatos: pesos completos NeMo (.nemo) para GPU y un ONNX Dynamic INT8 de unos 632 MB optimizado para CPU, con una velocidad declarada de aproximadamente 80 veces tiempo real en CPU pura.

Su relevancia actual radica en que cubre un hueco poco atendido: ASR tailandés de calidad competitiva con licencia permisiva para uso comercial, soporte de dialecto isan, y una herramienta incluida (pruksa_longform.py, chunker Pause-VAD de 24 s) para transcribir conferencias y reuniones de 10 a 15 minutos sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT bidireccional (NeMo) |
| Parametros totales | 618 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio definida por el chunker Pause-VAD de 24 s) |
| Tipos de cuantizacion | FP completo (.nemo) y ONNX Dynamic INT8 (~632 MB) |
| Idiomas soportados | Tailandes (th) y tailandes-ingles (th, en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | .nemo (NeMo) y ONNX (INT8) |

## Arquitectura y entrenamiento

Pruksa v3.0 emplea la arquitectura FastConformer-RNNT de NVIDIA NeMo, un encoder Conformer con submuestreo de atención rápida acoplado a un decoder RNNT (Transducer). El modelo es bidireccional, lo que lo hace adecuado para transcripción offline de audio completo en lugar de streaming (para streaming en tiempo real existe el modelo hermano geniustree/pruksa-stream con ventana de 560 ms).

El entrenamiento parte de los pesos de nectec/Pathumma-asr-rnnt-0.6b (CC-BY-4.0) y aplica un proceso de dos etapas con Noisy Student, seguido de un pulido con datos Ultra-Gold filtrados a CER ≤ 2,5 % y un weight soup WiSE-FT con proporción 70/30. El corpus total asciende a unas 3.257 horas, íntegramente de fuentes comercialmente abiertas, con exclusión explícita de GigaSpeech2 y de FLEURS en el conjunto de entrenamiento. No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Reconocimiento automático del habla en tailandés y en pares tailandés-inglés.
- Transcripción offline de audio de larga duración (10-15 minutos) mediante el chunker Pause-VAD de 24 s incluido en pruksa_longform.py.
- Reconocimiento de dialecto isan con CER declarado del 3,73 %.
- Manejo de audio de reuniones en campo cercano (3 micrófonos: lapel, condenser, speakerphone) y campo lejano (2 micrófonos: 3 m y 10 m).
- Robusto frente a voz rápida y música de fondo en emisiones de televisión (TVSpeech).
- Inferencia en CPU pura mediante el modelo ONNX Dynamic INT8, con aproximadamente 80× tiempo real.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de conferencias y clases magistrales: el chunker Pause-VAD de 24 s permite procesar grabaciones de 10-15 minutos con un CER declarado del 8,97 % en el benchmark de lecture técnica, sin necesidad de segmentación manual.
- Subtitulado y postproducción de contenido audiovisual tailandés: el modelo maneja voz rápida y música de fondo (TVSpeech, CER 6,15 %), lo que lo hace apto para transcripción de programas de televisión y vídeo divulgativo.
- Actas automáticas de reuniones: con CER del 14,13 % en configuración de campo cercano con tres micrófonos, puede alimentar pipelines de resumen de reuniones en empresas tailandesas.
- Atención al cliente y análisis de llamadas: el soporte tailandés-inglés permite transcribir conversaciones bilingües en centros de contacto, con la ventaja de una licencia que permite uso comercial sin restricciones de atribución estricta más allá del CC-BY-SA.
- Despliegue en dispositivos sin GPU: el ONNX Dynamic INT8 de 632 MB y ~80× tiempo real en CPU permite integrar ASR tailandés en servidores sin acelerador o en equipos de borde.
- Investigación lingüística sobre dialecto isan: el CER del 3,73 % en el conjunto de test isan lo convierte en una herramienta útil para documentación y análisis de esta variante del tailandés.
- Accesibilidad y transcripción de contenido educativo: la combinación de licencia abierta y buen rendimiento en audio de aula (lecture técnica, 8,97 %) facilita generar transcripciones para plataformas educativas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados con normalización VISAI spoken-form exacta, beam=6, 0 % LLM, sin oráculos de etiquetas y sin datos de FLEURS ni GigaSpeech2 en entrenamiento:

| Metrica | Valor |
|---|---|
| VISAI All6 Public W-CER (Raw Single .nemo, 0 % LLM) | 12,34 % |
| FLEURS Thai Test CER | 5,36 % |
| Isan Dialect Test CER | 3,73 % |
| TVSpeech CER | 6,15 % |
| GigaSpeech2 Thai Test CER (Zero-GS2) | 11,13 % |
| Close-Talk Meeting CER (3-Mic Equal Avg) | 14,13 % |
| Far-Field Meeting CER (2-Mic Equal Avg) | 40,84 % |
| 10-Min Thai Technical Lecture CER (Pause-VAD 24s) | 8,97 % |

La model card menciona mejoras frente a versiones internas anteriores: VISAI All6 pasa de 12,54 % (v2.0) a 12,34 %; TVSpeech de 6,65 % a 6,15 %; Isan de 4,46 % a 3,73 %; Far-Field de 41,46 % a 40,84 %; y Lecture de 10,11 % (v1.0) a 8,97 %. Frente al modelo base Pathumma, la mejora en VISAI All6 es de 2,48 puntos (14,82 % → 12,34 %) y en Lecture de 2,66 puntos (11,63 % → 8,97 %).

## Requisitos de hardware

- Pesos completos .nemo (FP): 618 M de parámetros, aproximadamente 2,5 GB en FP16/BF16; VRAM estimada de 3-4 GB para inferencia con beam=6.
- Pesos ONNX Dynamic INT8: unos 632 MB, ejecutables en CPU pura a aproximadamente 80× tiempo real.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4090, A10, L4). Para procesamiento en lote de audio largo, A100 o H100 aportan margen adicional.
- Cabe en GPU de consumo: sí, en RTX 3060 o superiores con los pesos FP; el modelo ONNX INT8 funciona sin GPU.
- Opciones de despliegue: NeMo (nativo, con .nemo), ONNX Runtime para el modelo INT8, y el script pruksa_longform.py para audio largo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput: aproximadamente 80× tiempo real en CPU con el modelo ONNX INT8; no se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | CER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruksa v3.0 | 618 M | Offline, chunker Pause-VAD 24 s | VISAI All6 12,34 %; FLEURS 5,36 %; Isan 3,73 % | CC-BY-SA-4.0 | Hugging Face |
| NECTEC Pathumma ASR (base) | ~600 M | no disponible | VISAI All6 14,82 %; Lecture 11,63 % | CC-BY-4.0 | Hugging Face |
| Pruksa Stream (v3.0 streaming) | no disponible | Streaming 560 ms | TVSpeech 5,67 %; Close 14,00 %; Far 40,97 %; Lec10m 9,47 % | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos ASR tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor con el campo `verified: false`; no han sido verificados de forma independiente.
- Rendimiento pobre en campo lejano: CER del 40,84 % en configuración de dos micrófonos a 3 m y 10 m, lo que limita su uso en salas grandes o grabaciones ambientales.
- El modelo es bidireccional y offline; para streaming en tiempo real hay que usar el modelo hermano pruksa-stream.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero obliga a atribuir a Genius-Tree Co., Ltd., enlazar la licencia, indicar cambios y compartir versiones adaptadas bajo la misma licencia o compatible.
- La model card solicita, como petición no vinculante, mostrar el crédito "Powered by Pruksa Thai ASR by Genius-Tree Co., Ltd." en apps, webs, APIs o productos.
- El modelo está orientado a tailandés y tailandés-inglés; no se documenta rendimiento en otros idiomas.
- Al ser un modelo ASR, no dispone de tool calling, agentes ni razonamiento multi-paso; su uso en pipelines debe combinarse con otros componentes.
- El repo ocupa 10,1 GB, por lo que conviene seleccionar únicamente el formato necesario (.nemo o ONNX INT8) al descargar.
- No se documentan sesgos específicos ni tasas de alucinación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geniustree/pruksa
- Modelo base NECTEC Pathumma ASR: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Modelo hermano de streaming: https://huggingface.co/geniustree/pruksa-stream
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree Co., Ltd.: https://geniustree.co.th
