# mortenfc/cohere-transcribe-2-npu

## Resumen

Cohere Transcribe 2.0 On-Device NPU Packs es una distribución de artefactos precompilados para inferencia de reconocimiento automático del habla (ASR) en unidades de procesamiento neuronal (NPU) de dispositivos móviles, derivada del modelo CohereLabs/cohere-transcribe-2.0 bajo licencia Apache-2.0. El autor, mortenfc, no entrena un modelo nuevo: empaqueta el modelo base en formatos ejecutables sobre aceleradores de Qualcomm, Google y Samsung, con el objetivo de habilitar transcripción en el propio dispositivo sin depender de la nube. El repositorio incluye un decodificador en GGUF Q8_0 de aproximadamente 200 MiB y binarios de contexto HTP para QAIRT 2.52 y LiteRT 2.3.

La relevancia de esta ficha es acotada: el artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y su interés es principalmente de ingeniería de despliegue más que de investigación en modelos. El modelo base emplea una arquitectura de codificador dividido (split-encoder) con un decodificador de 8 capas, cabezas CTC y de límites de palabra, y un banco de filtros mel integrado en el paquete. El total de parámetros reportado en safetensors es de 173.610.375, aunque el paquete distribuido aquí no contiene pesos completos en ese formato.

La propuesta práctica es permitir que aplicaciones móviles ejecuten transcripción de audio con aceleración NPU en chips concretos (Snapdragon 8 Elite, 8 Gen 3, 8 Gen 2, 8 Gen 1; Exynos 2600; Tensor G5 y G6; MediaTek MT6989), reduciendo latencia y preservando privacidad al no enviar audio a servidores. No se dispone de datos publicados de precisión, latencia ni cobertura idiomática en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dividido (split-encoder) + decodificador de 8 capas con cabezas CTC y de límites de palabra (modelo base) |
| Parametros totales | 173.610.375 (safetensors del modelo base); el paquete distribuido contiene un decodificador Q8_0 de ~200 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF del decodificador); w4fp16 en binarios QNN (activaciones FP16, pesos 4 bits); FP16 en LiteRT |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, binarios de contexto QNN HTP (QAIRT 2.52), LiteRT 2.3, ONNX (según tags), TFLite (según tags) |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0 es un sistema ASR con codificador dividido y un decodificador de 8 capas, acompañado de cabezas CTC y de detección de límites de palabra. Esta distribución no reentrena ni modifica los pesos de forma sustancial: genera artefactos precompilados para ejecución en NPU. El paquete `decoder/` incluye el banco de filtros mel, el puente codificador-decodificador, las 8 capas del decodificador y las cabezas CTC y de límites de palabra en un único GGUF Q8_0 de aproximadamente 200 MiB.

Los binarios `qnn/` corresponden a contextos HTP de Qualcomm QAIRT 2.52 con cuantización w4fp16 (activaciones en FP16 y pesos en 4 bits) para los SoC sm8850, sm8750, sm8650 y sm8450, junto con envoltorios ORT EPContext. Los artefactos `litert/` son fragmentos NPU FP16 precompilados con LiteRT 2.3 para Exynos 2600 (s5e9965), Tensor G5, Tensor G6 y MediaTek MT6989. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio de entrada, con salida de transcripción textual.
- Detección de límites de palabra mediante cabeza dedicada, útil para alineación y segmentación.
- Decodificación CTC integrada en el paquete del decodificador.
- Ejecución en el dispositivo (on-device) con aceleración NPU en los SoC soportados.
- Inferencia offline sin dependencia de servicios en la nube.
- Soporte de despliegue en múltiples runtimes: GGUF (decodificador), QNN/QAIRT (Qualcomm), LiteRT (Google y Samsung) y ONNX/TFLite según los tags del repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio generativo: no disponibles; el modelo es específicamente ASR.

## Casos de uso

- Transcripción de reuniones en el propio dispositivo: el decodificador Q8_0 de ~200 MiB y los binarios NPU permiten ejecutar ASR local en un móvil de gama alta, evitando enviar audio a la nube y reduciendo latencia de red.
- Subtitulado en tiempo real de vídeo grabado con el teléfono: el uso de la NPU (Snapdragon 8 Elite, Tensor G5/G6) libera la CPU y la GPU para la reproducción y el renderizado, manteniendo la transcripción dentro del dispositivo.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: la transcripción local garantiza funcionamiento sin conexión y protege la privacidad de conversaciones personales.
- Notas de voz a texto en aplicaciones de productividad: el paquete `decoder/` con filtros mel y cabezas CTC permite integrar un pipeline ASR completo en apps Android sin backend propio.
- Dictado por voz en entornos con conectividad limitada o restringida (aulas, aviación, zonas rurales): la inferencia on-device elimina la dependencia de red.
- Prototipado de ASR en dispositivos IoT o wearables basados en Snapdragon o Exynos: los binarios QNN y LiteRT precompilados reducen el trabajo de integración con el acelerador.
- Evaluación comparativa de backends NPU: al ofrecer variantes para cuatro familias de SoC, sirve para medir latencia y consumo entre QAIRT y LiteRT en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el decodificador Q8_0 ocupa aproximadamente 200 MiB y los binarios NPU son específicos por SoC. No se dispone de cifras de memoria RAM del dispositivo necesarias para el codificador.
- GPU recomendadas: no aplica; el diseño apunta a NPU, no a GPU de escritorio. Para ejecución en servidor habría que recurrir al modelo base CohereLabs/cohere-transcribe-2.0 en su formato original.
- ¿Cabe en GPU de consumo? No es el objetivo del paquete; el decodificador Q8_0 es pequeño, pero el codificador no se distribuye aquí en formato ejecutable genérico.
- SoC soportados: Qualcomm Snapdragon sm8850 (8 Elite), sm8750 (8 Gen 3), sm8650 (8 Gen 2), sm8450 (8 Gen 1); Samsung Exynos 2600 (s5e9965); Google Tensor G5 y G6; MediaTek MT6989.
- Opciones de despliegue: GGUF (decodificador), Qualcomm QAIRT 2.52 con ORT EPContext, LiteRT 2.3, y potencialmente ONNX/TFLite según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mortenfc/cohere-transcribe-2-npu | 173,6 M (base) | No disponible | ASR on-device en NPU móvil | Apache-2.0 | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0 | 173,6 M | No disponible | ASR base, formato original | Apache-2.0 | Hugging Face |
| Whisper (variantes small/base) | 39 M – 244 M | 30 s de audio por ventana | ASR multilingüe, amplia adopción | MIT | Hugging Face, múltiples runtimes |
| Distil-Whisper | ~756 M (large) | 30 s por ventana | ASR destilado, menor latencia | MIT | Hugging Face |

La comparación con Whisper es orientativa: no se dispone de métricas de precisión (WER) del modelo Cohere en la información proporcionada, por lo que no es posible afirmar equivalencia o superioridad. La principal diferencia de esta distribución es su orientación explícita a NPU móvil con artefactos precompilados, algo que Whisper no ofrece de forma nativa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación comunitaria.
- No se publican métricas de precisión (WER, CER), latencia ni consumo energético en la información disponible.
- La cobertura idiomática no está documentada; no se puede asumir multilingüismo.
- Los binarios NPU están atados a versiones concretas de runtime (QAIRT 2.52, LiteRT 2.3) y a SoC específicos; cambios de firmware o de versión del runtime pueden romper la compatibilidad.
- El paquete distribuido no incluye el codificador en un formato genérico ejecutable; el GGUF es solo del decodificador, lo que limita su uso fuera de los backends NPU previstos.
- Riesgo de alucinación en transcripciones con audio ruidoso o acentos no representados en el entrenamiento del modelo base; no cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los runtimes de terceros (Qualcomm QAIRT, LiteRT) que pueden tener licencias propias.
- El tamaño del repositorio (20,7 GB) incluye múltiples variantes por SoC; el despliegue real solo requiere el subconjunto correspondiente al dispositivo objetivo.
- No hay información sobre sesgos demográficos o lingüísticos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mortenfc/cohere-transcribe-2-npu
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Qualcomm QAIRT (referencia de runtime): no disponible en la información proporcionada
- LiteRT (referencia de runtime): no disponible en la información proporcionada
