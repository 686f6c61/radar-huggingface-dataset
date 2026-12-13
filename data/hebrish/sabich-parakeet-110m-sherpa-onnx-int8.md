# Hebrish/Sabich-Parakeet-110M-sherpa-onnx-int8

## Resumen

Sabich-Parakeet-110M-sherpa-onnx-int8 es una version cuantizada a int8 del modelo de reconocimiento automatico del habla (ASR) Hebrish/Sabich-Parakeet-110M, empaquetada en formato ONNX para su uso con la libreria sherpa-onnx. El modelo lo publica el usuario Hebrish y esta disenado especificamente para escenarios de code-switching entre ingles (en) y hebreo (he), es decir, conversaciones donde los hablantes alternan entre ambos idiomas dentro de una misma frase. Con unos 110 millones de parametros, su objetivo es la inferencia en dispositivo (on-device), sin depender de GPU ni de servicios en la nube.

La relevancia de esta ficha radica en su caracter practico: se trata de un artefacto listo para produccion en entornos de bajos recursos, con pesos ya cuantizados y empaquetados para sherpa-onnx, lo que simplifica el despliegue en moviles, sistemas embebidos o aplicaciones de escritorio. Al derivar de la familia Parakeet (arquitectura de ASR de NVIDIA), hereda un diseno encoder-decoder optimizado para transcripcion, aunque en esta version el foco esta en la eficiencia y el tamano reducido mas que en maximizar precision.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion. No se dispone de informacion publica sobre volumen de descargas ni validacion de la comunidad (0 descargas y 0 likes en el momento de la consulta), por lo que debe tratarse como un artefacto reciente y poco contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet (encoder-decoder tipo transformer para ASR), exportada a ONNX |
| Parametros totales | 110M (aproximado, segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica variante publicada en este repo) |
| Idiomas soportados | ingles (en), hebreo (he), con soporte de code-switching |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base Hebrish/Sabich-Parakeet-110M sigue el diseno Parakeet, una familia de modelos ASR de NVIDIA basada en una arquitectura encoder-decoder con atencion, pensada para transcripcion de audio a texto. Esta version concreta se distribuye como grafo ONNX cuantizado a int8, lo que reduce el peso del repo a aproximadamente 0,1 GB y permite ejecucion en CPU sin aceleracion dedicada. La cuantizacion int8 introduce una perdida de precision respecto al modelo en punto flotante, tipicamente pequena en tareas de ASR, pero no cuantificada en la informacion disponible.

No se han publicado en la informacion proporcionada detalles sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos, ni si se aplico ajuste fino supervisado o preferencias (RLHF/DPO). El nombre "Sabich" y la mencion explicita a code-switching en/ he sugieren un ajuste especifico para conversaciones bilingues, pero no hay documentacion tecnica que lo confirme. Tampoco se detalla la innovacion arquitectonica concreta (por ejemplo, si emplea decodificacion especulativa o atencion lineal); se asume la del modelo base Parakeet, sin confirmacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y hebreo.
- Soporte de code-switching: transcripcion de frases que mezclan ambos idiomas.
- Inferencia en dispositivo (on-device) gracias al formato ONNX int8 y al runtime sherpa-onnx.
- Ejecucion en CPU sin GPU, apta para moviles, Raspberry Pi y sistemas embebidos.
- Integracion con el ecosistema sherpa-onnx (streaming y no streaming, segun configuracion).
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, he).

## Casos de uso

- Transcripcion de reuniones bilingues ingles-hebreo: el modelo puede procesar audio donde los participantes alternan idiomas, algo habitual en equipos internacionales con sede en Israel, sin necesidad de dos modelos separados.
- Subtitulado en directo en aplicaciones de videollamada: al ejecutarse en CPU con sherpa-onnx, puede integrarse en el cliente y generar subtitulos sin enviar audio a la nube, reduciendo latencia y preservando privacidad.
- Asistentes de voz en dispositivos moviles: el tamano de 0,1 GB y la cuantizacion int8 permiten empaquetar el modelo en una app Android o iOS para dictado y comandos de voz offline.
- Transcripcion de notas de voz en aplicaciones de productividad: un usuario graba una nota mezclando ingles y hebreo y la app la transcribe localmente, sin coste de API ni conexion.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en entornos con recursos limitados (kioscos, pantallas informativas) donde no es viable desplegar GPU.
- Investigacion en ASR code-switching: sirve como linea base ligera para experimentos academicos sobre mezcla de idiomas, al ser un artefacto reproducible y de bajo coste computacional.
- Procesamiento por lotes de archivos de audio en servidores modestos: al no requerir GPU, se puede ejecutar en contenedores CPU para transcribir grandes volumenes de grabaciones historicas bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU. En GPU, el consumo seria inferior a 1 GB, pero no es el escenario objetivo.
- GPU recomendadas: no aplica; cualquier GPU moderna podria ejecutarlo, pero el diseno es para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (por ejemplo, RTX 3060 en adelante), aunque no es necesario.
- Cabe en CPU y dispositivos: si; el repo ocupa aproximadamente 0,1 GB, apto para moviles y SBC (Raspberry Pi 4/5, por ejemplo).
- Opciones de despliegue: sherpa-onnx (runtime nativo), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| Sabich-Parakeet-110M-sherpa-onnx-int8 | 110M | en, he (code-switching) | ONNX int8 | CC-BY-4.0 | no disponible |
| Whisper small (OpenAI) | 244M | multilingue (99 idiomas) | safetensors, GGUF, ONNX | MIT | 30 s de audio por ventana |
| Whisper base (OpenAI) | 74M | multilingue | safetensors, GGUF, ONNX | MIT | 30 s de audio por ventana |
| Parakeet-tdt-0.6b (NVIDIA) | 600M | en | NeMo, ONNX | CC-BY-4.0 | no disponible |

La comparativa es orientativa: Whisper ofrece cobertura multilingue mucho mayor y licencia MIT, pero carece de ajuste especifico para code-switching en/he y su version base tiene mas parametros que este modelo. Parakeet-tdt-0.6b es de la misma familia pero considerablemente mayor y orientado a ingles. No se dispone de datos de rendimiento comparativo (WER) para este artefacto concreto.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad automatica.
- Sin validacion publica: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Idiomas limitados: solo ingles y hebreo; no cubre castellano ni otras lenguas, por lo que no es adecuado para audiencias hispanohablantes sin un modelo adicional.
- Cuantizacion int8: puede degradar la precision respecto al modelo en punto flotante, especialmente en audio con ruido o acentos marcados; no se han publicado mediciones de WER.
- Riesgo de alucinacion en ASR: como todo modelo generativo de transcripcion, puede producir texto plausible pero incorrecto en segmentos de silencio o ruido.
- Sesgos desconocidos: no hay documentacion sobre la demografia del dataset de entrenamiento ni sobre sesgos de acento, genero o dialecto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar al autor y conservar el aviso de licencia.
- Sin soporte documentado de streaming: no se confirma si el grafo ONNX soporta modo streaming o solo transcripcion por segmentos completos.
- Mantenimiento incierto: el autor es un particular (Hebrish) y no hay garantias de actualizaciones o soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Sabich-Parakeet-110M-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Hebrish/Sabich-Parakeet-110M
- DOI asociado: https://doi.org/10.57967/hf/11181
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Familia Parakeet (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- ONNX Runtime: https://onnxruntime.ai/
