# KTrox/VoxNexus-ASR-en-24M-v1-mnn

## Resumen

VoxNexus-ASR-en-24M-v1-mnn es un paquete de inferencia en formato MNN para el modelo de reconocimiento automático del habla (ASR) VoxNexus-ASR-en-24M-v1, desarrollado originalmente por CYBERNEXUS TECHNOLOGY PTE. LTD. bajo la marca VoxNexus. Este repositorio concreto es un espejo independiente publicado por el usuario KTrox para el proyecto Attunz, y no introduce reentrenamiento ni cuantización adicional: los seis ficheros son copia directa del archivo upstream `VoxNexus-ASR-en-mnn.zip`.

El modelo resuelve reconocimiento de voz en inglés en modo streaming sobre CPU local, devolviendo texto parcial durante el dictado. Con solo 24 millones de parámetros, está pensado para entornos de bajos recursos donde no hay GPU disponible o donde la latencia de ida y vuelta a la nube es inaceptable. La relevancia actual radica en que permite dictado en tiempo real embebido en aplicaciones de escritorio o móviles sin dependencia de servicios externos.

El paquete está empaquetado para el runtime VoxNexus-sherpa-mnn y se distribuye bajo la licencia comunitaria VoxNexus ASR Community License 1.0, que exige registro previo del usuario comercial. No se dispone de información sobre la arquitectura interna exacta del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR compacto; detalles internos no publicados en la model card) |
| Parametros totales | 24M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (el paquete MNN no ha sido recuantizado; se desconoce la precisión interna de los pesos) |
| Idiomas soportados | ingles (en) unicamente |
| Licencia | VoxNexus ASR Community License 1.0 (registro obligatorio para uso comercial) |
| Formato de pesos | MNN (tres ficheros MNN mas vocabulario asociado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base VoxNexus-ASR-en-24M-v1 en la documentación proporcionada. La model card del espejo MNN no describe la topología (transformer, conformer, CTC/attention híbrida, etc.), ni los datos de entrenamiento, ni si hubo fases de ajuste fino supervisado o RLHF. Lo que sí se indica es que este repositorio no ha realizado entrenamiento ni cuantización adicional: los seis ficheros son idénticos al paquete upstream.

El aspecto técnico destacable es el modo de despliegue: el modelo funciona en streaming sobre CPU con decodificación *modified beam search*, cuatro rutas activas y penalización de blank de 0.0, consumiendo audio mono a 16 kHz. Esta configuración está pensada para devolver hipótesis parciales mientras el usuario habla, lo que exige un coste computacional por fotograma muy bajo, coherente con el tamaño de 24M parámetros.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto parcial durante el dictado (streaming).
- Inferencia sobre CPU local, sin necesidad de GPU.
- Integración con el runtime VoxNexus-sherpa-mnn mediante decodificación modified beam search.
- Entrada de audio mono a 16 kHz.
- No soporta selección automática de idioma: es exclusivamente inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo devuelve texto parcial mientras el usuario habla, lo que permite una experiencia de escritura por voz fluida sin GPU y con baja latencia al ejecutarse en CPU.
- Subtitulado local en tiempo real: para reuniones o grabaciones en inglés donde se requiere texto incremental y no se puede enviar audio a la nube por privacidad.
- Asistentes de voz embebidos en dispositivos de bajos recursos: con 24M parámetros cabe en entornos con poca memoria y sin acelerador, lo que facilita su integración en aplicaciones móviles o de escritorio.
- Transcripción de notas de voz en inglés: el modelo puede procesar audio mono a 16 kHz y generar la transcripción en local, útil para aplicaciones de productividad personal.
- Prototipado e investigación en ASR en streaming: sirve como base ligera para experimentar con decodificación modified beam search y ajustes de penalización de blank.
- Accesibilidad: conversión de voz a texto en tiempo real para usuarios con dificultades de escritura en entornos anglófonos, ejecutándose íntegramente en el dispositivo.
- Integración en pipelines de procesado de audio por lotes: aunque está orientado a streaming, puede emplearse para transcribir ficheros cortos en inglés en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no necesarias; el paquete MNN está orientado a CPU.
- Cabida en GPU de consumo: no aplica (no requiere GPU).
- Opciones de despliegue: runtime VoxNexus-sherpa-mnn (repositorio oficial en GitHub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR en formato MNN, no un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño apunta a streaming en tiempo real sobre CPU, pero no se ofrecen cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxNexus-ASR-en-24M-v1 (MNN) | 24M | no disponible | VoxNexus ASR Community 1.0 | Hugging Face (este espejo y upstream) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: no detecta ni cambia de idioma automáticamente; el habla mixta o en otros idiomas no está soportada.
- La model card advierte de que nombres propios, habla con mezcla de idiomas, finales de frase débiles y reuniones en campo lejano deben validarse por separado; el rendimiento en estos escenarios puede degradarse.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR compactos; no se documentan métricas de WER que permitan acotar el riesgo.
- Licencia restrictiva para uso comercial: cada entidad comercial debe registrarse en voxnexus.ai/community-license/register antes del primer uso comercial; la descarga de este espejo no realiza el registro.
- Al redistribuir el modelo deben conservarse los ficheros LICENSE y NOTICE y notificar el requisito de registro a los receptores comerciales.
- Este repositorio es un espejo independiente no oficial; la responsabilidad de mantenimiento y soporte recae en el publicador del espejo, no en el autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en acentos no estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KTrox/VoxNexus-ASR-en-24M-v1-mnn
- Modelo base original: https://huggingface.co/voxnexusai/VoxNexus-ASR-en-24M-v1
- Runtime de streaming: https://github.com/VoxNexusAI/VoxNexus-sherpa-mnn
- Registro de licencia comercial: https://voxnexus.ai/community-license/register
