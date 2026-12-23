# melser/fastenhancer-students-onnx

## Resumen

FastEnhancer Students es una coleccion de ocho modelos de mejora de voz en streaming, exportados a ONNX y destilados a partir de Inworld Voice Isolator como profesor. El objetivo es la supresion de ruido y la desreverberacion de audio de voz en tiempo real a 48 kHz, con un coste computacional muy bajo: los cinco estudiantes de tamano completo tienen 516K parametros y pesan unos 2 MB cada uno, mientras que `small`, `base` y `tiny` son aun mas pequenos y rapidos. La arquitectura subyacente es FastEnhancer, un modelo de audio-to-audio que opera de forma independiente al profesor una vez destilado.

La relevancia de esta coleccion radica en su eficiencia: los modelos alcanzan velocidades de entre 2,5x y 21,5x tiempo real en un Intel Xeon 8259CL, lo que los hace aptos para procesamiento en CPU sin GPU dedicada. Se distribuyen como grafos ONNX para ejecucion con ONNX Runtime, con soporte para inferencia en streaming mediante tensores de cache. La licencia es MIT y los pesos se han replicado sin modificaciones desde el repositorio upstream de FastEnhancer Students v1.4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastEnhancer (audio-to-audio, destilacion de Inworld Voice Isolator) |
| Parametros totales | 516K (estudiantes de tamano completo); no disponible para small, base y tiny |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; hop de 320 o 512 muestras) |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura FastEnhancer, un sistema de mejora de voz audio-to-audio disenado para operar en streaming. Se trata de estudiantes destilados usando Inworld Voice Isolator como profesor, entrenados por nglmercer y distribuidos como grafos ONNX que funcionan de forma independiente del profesor en inferencia. La arquitectura procesa audio mono normalizado en float32 a 48 kHz mediante saltos (hops) de 320 muestras para el grupo `tono9`, `sala75`, `mix90`, `medium-speech-v9` y `rts`, y de 512 muestras para `tiny`, `base` y `small`.

El mecanismo de streaming se basa en tensores de cache: el grupo de 320 muestras utiliza seis tensores de cache y el grupo de 512 utiliza cuatro (`tiny`) o cinco (`base` y `small`). Cada salida `cache_out_N` se realimenta como `cache_in_N` en el siguiente hop, con estado independiente por flujo. El retardo total por hop mas alineacion es de 1024 muestras (21,33 ms) para todos los estudiantes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Supresion de ruido en audio de voz en tiempo real (streaming).
- Desreverberacion de salas con distintos niveles de agresividad segun el preset.
- Procesamiento de audio mono a 48 kHz con entrada float32 normalizada.
- Inferencia en CPU mediante ONNX Runtime (version 1.24 o superior).
- Ejecucion en streaming con estado persistente mediante tensores de cache.
- Integracion en pipelines Rust (nnnoiseless) y Python (runner de streaming).
- Preservacion de longitud mediante relleno de ceros y descarte de muestras iniciales.

## Casos de uso

- **Videollamadas y conferencias en tiempo real**: el modelo puede aplicarse como etapa de preprocesado en el cliente o en el servidor para eliminar ruido de fondo y eco de sala antes de codificar el audio, gracias a su retardo de 21,33 ms y a su capacidad de streaming con estado.
- **Limpieza de grabaciones de voz para transcripcion automatica**: se puede integrar como paso previo a un sistema ASR para mejorar la relacion senal-ruido en grabaciones con reverberacion, usando `tono9` o `sala75` segun el nivel de eco.
- **Procesamiento en dispositivos con CPU limitada**: los modelos `tiny`, `base` y `small` alcanzan entre 10,2x y 21,5x tiempo real en Xeon, lo que permite ejecutarlos en servidores sin GPU o en entornos embebidos con Rust y WebAssembly.
- **Pipelines de audio en produccion con requisitos de baja latencia**: la naturaleza ONNX y el bajo peso (2 MB por estudiante de tamano completo) facilitan el despliegue en contenedores y la carga rapida en memoria.
- **Preprocesado para sistemas de voz sobre IP (VoIP)**: el modelo puede actuar como filtro de ruido en flujos de audio mono a 48 kHz, con estado independiente por llamada para aislar cada stream.
- **Evaluacion e investigacion en mejora de voz**: la coleccion incluye ocho variantes con distintos compromisos entre fidelidad (SI-SDR) y velocidad, lo que permite comparar presets y validar metodologias de destilacion en benchmarks como VoiceBank-DEMAND.
- **Integracion en herramientas de escritorio con Rust**: el proyecto nnnoiseless ofrece un cargador que verifica SHA-256 antes de la inferencia y expone una API documentada para streaming.

## Benchmarks y rendimiento

| Modelo | p257 SI-SDR | Velocidad en Xeon | Eco tardio (RMS) |
|---|---:|---:|---:|
| tono9.onnx | 18,32 dB | 2,5x tiempo real | 0,0000071 |
| sala75.onnx | 18,29 dB | 2,5x tiempo real | 0,0000110 |
| mix90.onnx | 18,28 dB | 3,2x tiempo real | 0,0000155 |
| medium-speech-v9.onnx | 18,28 dB | 3,2x tiempo real | no disponible |
| rts.onnx | 17,18 dB | 3,2x tiempo real | no disponible |
| small.onnx | 17,93 dB | 10,2x tiempo real | no disponible |
| base.onnx | 17,71 dB | 14,0x tiempo real | no disponible |
| tiny.onnx | 17,37 dB | 21,5x tiempo real | no disponible |

Las puntuaciones p257 SI-SDR proceden de 431 archivos VoiceBank-DEMAND y benchmarks separados de sala. Los valores de `small`, `base` y `tiny` son medias locales de nnnoiseless sobre los mismos 431 archivos; el resto de puntuaciones son publicadas upstream. La velocidad en Xeon corresponde a un Intel Xeon 8259CL segun la comparativa publicada. El profesor Voice Isolator obtiene puntuaciones DNSMOS superiores en salas reverberantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos estan disenados para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en consumer GPU: no aplica (ejecucion en CPU).
- Opciones de despliegue: ONNX Runtime CPU 1.24 o superior, nnnoiseless (Rust, con feature `fastenhancer`), runner de streaming en Python.
- Latencia: 1024 muestras (21,33 ms) por hop mas alineacion, antes de costes de dispositivo y procesamiento.
- Throughput estimado: entre 2,5x y 21,5x tiempo real en Intel Xeon 8259CL segun el modelo; se dispone tambien de mediciones para AMD BC-250 en Rust y WebAssembly en la comparativa de nnnoiseless.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / hop | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastEnhancer Students (tono9) | 516K | hop 320 muestras | 18,32 dB SI-SDR; 2,5x RT en Xeon | MIT | Hugging Face (este repo) |
| Inworld Voice Isolator (profesor) | no disponible | no disponible | DNSMOS superior en salas reverberantes | Apache-2.0 | Referencia, no distribuido aqui |
| RNNoise | no disponible | no disponible | Baseline original, oculto por defecto en la comparativa | no disponible | Referencia, no distribuido aqui |

No se dispone de datos comparativos adicionales con otros modelos de mejora de voz en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta entrada mono a 48 kHz en float32 normalizado; no se documenta soporte para estereo u otras frecuencias de muestreo.
- El idioma declarado es ingles; no se especifica comportamiento en otros idiomas.
- Los modelos son de investigacion y los autores advierten de que las puntuaciones no garantizan rendimiento en microfonos en vivo; recomiendan escuchar grabaciones propias antes de elegir un preset.
- `medium-speech-v9` deja mas reverberacion que `sala75` o `mix90`; `rts` prioriza la preservacion de voz frente a la reduccion de reverberacion.
- `small`, `base` y `tiny` ofrecen menor desreverberacion de sala que los estudiantes de tamano completo.
- El profesor Voice Isolator sigue obteniendo mejores puntuaciones DNSMOS en salas reverberantes.
- La licencia MIT cubre los pesos de los estudiantes; el aviso del profesor es Apache-2.0 y solo se distribuyen los grafos de los estudiantes.
- No se han documentado sesgos especificos ni tasas de alucinacion, aunque al tratarse de un modelo de audio-to-audio el riesgo de artefactos en la senal de salida debe validarse en produccion.
- No se especifican variantes cuantizadas ni requisitos de memoria pico en esta ficha, aunque la comparativa de nnnoiseless incluye mediciones de memoria pico para AMD BC-250.

## Enlaces

- Hugging Face: https://huggingface.co/melser/fastenhancer-students-onnx
- Repositorio upstream FastEnhancer Students: https://github.com/hernan-lc/fastenhancer-students/tree/ce43457df4972d99a1b379c1e97b5c6000712c89
- Arquitectura FastEnhancer: https://github.com/aask1357/fastenhancer
- Profesor Inworld Voice Isolator: https://github.com/inworld-ai/voice-isolator
- nnnoiseless (Rust): https://github.com/nglmercer/nnnoiseless
- Comparativa interactiva: https://nglmercer.github.io/nnnoiseless/comparison.html#frontier
- Metodologia de benchmark: https://github.com/nglmercer/nnnoiseless/blob/main/docs/comparison.md
- Guia de streaming: https://github.com/nglmercer/nnnoiseless/blob/main/docs/fastenhancer.md
- Evaluacion de sala y limitaciones: https://github.com/hernan-lc/fastenhancer-students/blob/ce43457df4972d99a1b379c1e97b5c6000712c89/docs/informe-iter3-tono9.md
- Runner de streaming en Python: https://github.com/hernan-lc/fastenhancer-students/blob/ce43457df4972d99a1b379c1e97b5c6000712c89/scripts/streaming.py
- Issue de benchmarks VoiceBank-DEMAND: https://github.com/nglmercer/nnnoiseless/issues/14
