# Audio8/audio8-TTS-0.1B-ONNX-INT8

## Resumen

Audio8 TTS Preview 0.1B ONNX INT8 es la distribucion cuantizada a INT8 y empaquetada en formato ONNX Runtime del modelo de sintesis de voz Audio8 TTS Preview 0.1B, desarrollado por Audio8 (Edge0). Se trata de un modelo TTS multilingue compacto de aproximadamente 100 millones de parametros (excluyendo el codec) que incorpora clonacion de voz zero-shot, es decir, la capacidad de imitar una voz de referencia a partir de un audio de muestra sin reentrenamiento.

La relevancia de esta version concreta radica en su orientacion a inferencia en CPU: elimina la dependencia de CUDA, PyTorch, Transformers y Hugging Face Hub tras la descarga, y reduce el espacio en memoria a unos 0,6 GB para las sesiones de inferencia en linea. El modelo emplea una arquitectura DualAR inspirada en Fish Audio S2 Pro, con un slow AR hibrido Falcon-H1 (atencion mas Mamba) y un fast AR de 4 capas, junto con un codec neural de audio a 44,1 kHz.

El modelo base es Audio8/Audio8-TTS-Preview-0.1b, y esta variante fue adaptada de una conversion comunitaria previa (Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8), aunque los grafos y el tooling se producen de forma independiente por el equipo de Audio8. Se distribuye bajo la licencia Audio8 Community License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (slow AR hibrido Falcon-H1 con atencion + Mamba; fast AR de 4 capas) |
| Parametros totales | ~100M (excluyendo el codec) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | INT8 (slow/fast AR, cuantizacion dinamica de activaciones con MatMulInteger), FP16 (codec encoder/decoder), FP32 (salida de waveform) |
| Idiomas soportados | 11: cantonés (yue), chino (zh), neerlandés (nl), inglés (en), francés (fr), alemán (de), italiano (it), japonés (ja), coreano (ko), polaco (pl), español (es) |
| Licencia | Audio8 Community License v1.0 |
| Formato de pesos | ONNX (INT8 para AR, FP16 para codec) |
| Tamano del repo | ~0,9 GB (completo ~1,0 GB incluyendo encoder de registro de voces) |
| Codec de audio | 44,1 kHz, 2.048 muestras por frame (~21,5 frames/s) |
| Tokens acusticos | 10 codebooks, 4.096 entradas por codebook |
| Execution provider | ONNX Runtime CPUExecutionProvider |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

Audio8 TTS usa una arquitectura DualAR inspirada en Fish Audio S2 Pro. El slow AR es un modelo hibrido Falcon-H1 de 24 capas y anchura 512, con 8 cabezas de atencion, 2 KV heads y Mamba con d_state 64; predice un token semantico por frame de audio. El fast AR (4 capas, anchura 512) predice los codebooks del codec del frame, condicionado por el estado oculto del slow AR y los codebooks precedentes. El codec neural opera a 44,1 kHz con 2.048 muestras por frame y 10 codebooks de 4.096 entradas.

La exportacion a ONNX emplea un diseno por token con interfaz recurrente apilada y atencion de prefijo valido, de modo que el slow AR se ejecuta como grafo recurrente por token pasando explicitamente los estados de atencion y Mamba. La cuantizacion INT8 usa cuantizacion dinamica de activaciones con MatMulInteger. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Sintesis de voz multilingue en 11 idiomas (cantonés, chino, neerlandes, ingles, frances, aleman, italiano, japones, coreano, polaco y espanol).
- Clonacion de voz zero-shot: registro de voces de referencia mediante un encoder FP16 incluido, con perfiles de voz reutilizables localmente.
- Generacion de audio a 44,1 kHz mono en FP32.
- Inferencia en CPU sin CUDA, sin PyTorch, sin Transformers y sin Hugging Face Hub tras la descarga.
- Servicio local con CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI.
- Soporte de ejecucion por token con estados recurrentes explicitos (atencion y Mamba), adecuado para streaming.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada adicionales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede generar respuestas habladas en tiempo real en 11 idiomas con voces de marca propias, usando la clonacion zero-shot para registrar una voz corporativa y el endpoint compatible con OpenAI para integrarse en un backend existente.
- Lectura de contenido en dispositivos de bajos recursos: al ejecutarse en CPU con ~0,6 GB de memoria, es adecuado para Raspberry Pi, Jetson, portatiles sin GPU o entornos de servidor sin acelerador, donde se necesita TTS sin CUDA.
- Sintesis de voz para accesibilidad: generacion de audiolibros, lectores de pantalla y avisos hablados en espanol, ingles y otros idiomas europeos y asiaticos, con streaming PCM para reducir la latencia percibida.
- Prototipado de asistentes de voz: integracion en pipelines de agentes conversacionales mediante el endpoint HTTP compatible con OpenAI, usando la clonacion de voz para personalizar la identidad sonora del asistente.
- Doblaje y locucion de bajo coste: generacion de locuciones multilingues a partir de un texto, con voces de referencia registradas una sola vez y reutilizadas en produccion.
- Educacion y aprendizaje de idiomas: sintesis de pronunciacion en los 11 idiomas soportados, con la posibilidad de registrar voces nativas de referencia para cada idioma.
- Generacion de contenido en streaming: el diseno por token con estados recurrentes explicitos permite emitir audio a medida que se generan los tokens, util para aplicaciones interactivas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de latencia en el host de pruebas del autor (8 hilos, CPU): aproximadamente 19 ms por token del slow AR, 8 ms por frame del fast AR y 19 ms por token de prompt en el prefill inicial. No se indican cifras de calidad subjetiva (MOS) ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no aplica; la inferencia usa ONNX Runtime CPUExecutionProvider y no requiere GPU.
- Memoria RAM: aproximadamente 0,6 GB para las sesiones en linea (Slow AR, Fast AR y decoder del codec); el repositorio completo ocupa ~1,0 GB incluyendo el encoder de registro de voces.
- GPU recomendadas: no disponibles; el modelo esta orientado a CPU. No se documenta soporte CUDA.
- Cabe en hardware consumer y de bajo consumo: probado en macOS arm64 y Linux x86_64; se mencionan wheels especificos de ONNX Runtime para plataformas como Jetson.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput estimados: ~19 ms por token slow AR, ~8 ms por frame fast AR y ~19 ms por token de prompt en prefill, medidos en un host de 8 hilos. El throughput real depende de la plataforma y del asignador de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Clonacion zero-shot |
|---|---|---|---|---|---|---|
| Audio8 TTS Preview 0.1B ONNX INT8 | ~100M (sin codec) | 2.048 posiciones | 11 | Audio8 Community v1.0 | ONNX INT8/FP16 | Si |
| Audio8 TTS Preview 0.1B (base) | ~100M (sin codec) | 2.048 posiciones | 11 | Audio8 Community v1.0 | no disponible | Si |
| Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8 | ~100M (sin codec) | no disponible | no disponible | no disponible | ONNX INT8 | Si (conversion comunitaria) |
| Fish Audio S2 Pro (inspiracion arquitectonica) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de vista previa: la cobertura de idiomas es intencionadamente limitada en esta version; se recomienda usar solo los 11 idiomas listados. La cobertura multilingue ampliada y los dialectos chinos estan planificados para versiones futuras.
- Restricciones de licencia: la Audio8 Community License v1.0 es una licencia "other", no una licencia permisiva estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion y artefactos: no se documentan tasas de error, pero al ser un modelo en vista previa y de solo ~100M de parametros, la calidad puede degradarse con textos largos, idiomas no recomendados o voces de referencia de baja calidad.
- Dependencia de la version: el directorio antiguo `onnx_runtime/` del repositorio apunta a grafos INT4 de 0.6B incompatibles y no debe usarse con este modelo; hay que emplear `onnx_runtime_0_1b_int8`.
- Requisitos de entorno: Python 3.10 o superior; pueden ser necesarios wheels de ONNX Runtime especificos para plataformas como Jetson. El modelo se ha probado en macOS arm64 y Linux x86_64.
- Consumo de memoria variable: el uso real de memoria depende de la plataforma y del comportamiento del asignador.
- Sin datos de entrenamiento ni de sesgos: no se dispone de informacion sobre la composicion del dataset, sesgos conocidos ni evaluaciones de robustez.
- Sin soporte CUDA documentado: en entornos con GPU no se aprovecha aceleracion por hardware en esta distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Audio8/audio8-TTS-0.1B-ONNX-INT8
- Modelo base: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b
- Conversion comunitaria de referencia: https://huggingface.co/Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8
- Repositorio GitHub: https://github.com/Audio8-AI/Audio8_TTS
- Directorio de runtime INT8 0.1B: https://github.com/Audio8-AI/Audio8_TTS/tree/master/onnx_runtime_0_1b_int8
- Demo en vivo: https://audio8-ai.github.io/Audio8_TTS/0.1B/
- Web de Edge0: https://edge0.ai/
- Licencia: https://huggingface.co/Edge0/audio8-TTS-0.1B-ONNX-INT8/blob/main/LICENSE
- ONNX Runtime: https://onnxruntime.ai/
- Fish Audio S2 Pro (inspiracion arquitectonica): https://github.com/fishaudio/fish-speech
