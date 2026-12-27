# KTrox/VoxLock-Attunz

## Resumen

VoxLock Attunz (`KTrox/VoxLock-Attunz`) es una familia de modelos de extracción de hablante objetivo (voiceprint-lock) en streaming causal, post-entrenada y empaquetada por Attunz a partir de `YamiSukkehirho/voxlock-distill`, que a su vez deriva de `arbazsiddiqui/voxlock`. El modelo tiene 5,3 millones de parámetros y una latencia de 16 ms por chunk, y está pensado para aislar en tiempo real la voz del hablante principal inscrito en entornos con múltiples interlocutores: oficinas abiertas, reuniones, llamadas y dictado de baja latencia.

La aportación principal es la resolución del bloqueo de arranque en frío (cold-start deadlock) de los LSTM causales: cuando un interlocutor secundario habla antes que el usuario inscrito, el estado oculto recurrente queda contaminado y se filtra la voz ajena. Attunz aplica un ajuste fino con anclas congeladas, una pérdida hinge silenciosa de -30 dB en tramos sin objetivo y un currículo con un 45 % de turnos iniciados por el interlocutor secundario. El resultado se distribuye como dos conjuntos de pesos interpolados distintos, A35 (equilibrado) y A50 (supresión fuerte), en formato ONNX y CoreML, con soporte de inglés, mandarín y multilingüe.

Su relevancia radica en que reduce la fuga de voz ajena en arranque en frío del 57,06 % (VoxLock v2 oficial, 27M) al 39,41 % (A35) y al 35,80 % (A50) sobre 761 grabaciones de cinco benchmarks públicos, con 70,5 MiB de RAM activa en ONNX y 8,06 MiB en CoreML sobre Neural Engine de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Separador causal Band-Split RNN de 4 capas con acondicionamiento de hablante y backbone ECAPA-TDNN congelado para el voiceprint |
| Parametros totales | 5,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming causal por chunk de 16 ms; ventana de inscripcion de voiceprint de 3 s) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX y CoreML W8 y FP16) |
| Idiomas soportados | Ingles, chino mandarin, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria `onnx`) y CoreML (`.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo es un separador causal de tipo Band-Split RNN con cuatro capas, condicionado por un embedding de hablante extraido con un ECAPA-TDNN. El entrenamiento parte de `YamiSukkehirho/voxlock-distill` (`x7-longcall-fd64x4-h256`), destilado de `arbazsiddiqui/voxlock`. Para evitar el colapso de hablantes no vistos, se congelaron el ECAPA-TDNN y los 29 buffers de BatchNorm del separador (diferencia absoluta maxima de 0,0) y se actualizaron unicamente las cuatro capas del separador y las proyecciones de acondicionamiento de hablante, sobre corpus publicos 100 % seguros para uso comercial: AISHELL-3, Common Voice zh-CN y LibriSpeech train-clean-100, sin audio privado.

La innovacion clave es la combinacion de tres tecnicas: una perdida hinge silenciosa de -30 dB para tramos sin hablante objetivo (el SI-SDR invariante a escala no esta definido cuando el objetivo esta callado), un curriculo de toma de turnos con un 45 % de tramos iniciados por el interlocutor secundario, y negativos duros del mismo genero con parecido voiceprint (coseno CAM++ mayor o igual que 0,45). Sobre esa base se aplica interpolacion en espacio de pesos WiSE-FT, `W(alpha) = (1 - alpha) * W_base + alpha * W_ft`, lo que genera dos checkpoints distintos y sin artefactos: A35 (alpha = 0,35) y A50 (alpha = 0,50). La interpolacion afecta tanto a los tensores del separador (`chunk*.onnx`) como a las matrices de proyeccion Key/Value del acondicionamiento (`enroll*.onnx`), por lo que no son un simple umbral en tiempo de ejecucion.

## Capacidades

- Extraccion de hablante objetivo en streaming causal con latencia de chunk de 16 ms.
- Aislamiento de voz y mejora de habla en tiempo real con bloqueo por voiceprint.
- Inscripcion de hablante mediante embedding ECAPA-TDNN de 3 segundos, almacenable y reutilizable entre los pesos A35 y A50.
- Funcionamiento sin puerta verificadora externa de hablante (standalone causal streaming).
- Soporte bilingue ingles y mandarin, con etiqueta multilingue.
- Exportacion a ONNX y CoreML, con optimizacion especifica para Neural Engine y CPU de Apple Silicon.
- Dos perfiles de operacion intercambiables (A35 y A50) para equilibrar retencion de la voz objetivo y supresion de voz ajena.
- Uso como preprocesado para ASR en streaming y dictado.

## Casos de uso

- **Llamadas de voz en oficina abierta**: el modelo aisla al usuario inscrito en tiempo real con un chunk de 16 ms y evita que un companero que hable primero contamine el estado recurrente, lo que reduce la fuga en arranque en frío del 57,06 % al 39,41-35,80 %.
- **Dictado de baja latencia**: con 16 ms por chunk y un perfil A35 orientado a minimizar la tasa de omision del hablante principal (4,80 % de WER en Krisp ingles), se puede usar como etapa previa a un ASR en streaming para dictado diario.
- **Reuniones multihablante y salas de conferencias**: con el perfil A50, orientado a supresion fuerte, se usa en salas compartidas y con interlocutores del mismo genero cercanos, con una reduccion del 51,1 % de palabras por minuto filtradas en llamadas reales.
- **Preprocesado de ASR en produccion**: al exportarse a ONNX y CoreML, puede integrarse como nodo de limpieza de audio antes del reconocedor en pipelines de servidor o en dispositivos Apple.
- **Aplicaciones de voz en macOS e iOS**: los bundles CoreML (`VoxLockEnroll`, `VoxLockSpeakerAttunzA35/A50`, `VoxLockChunkAttunzA35/A50`) permiten ejecutar en Neural Engine con 8,06 MiB en W8 y 11,32 MiB en FP16, con cambio de perfil A35/A50 en menos de 1 ms sin volver a grabar el voiceprint.
- **Sistemas de atencion al cliente con grabaciones de llamadas**: el modelo separa la voz del agente inscrito del resto de participantes en llamadas reales de telefonia, lo que facilita transcripcion y auditoria selectiva.
- **Pipelines de reuniones con microfonos fisicos multiples**: evaluado sobre salas reverberantes y turnos de palabra en cuatro fases, permite filtrar el hablante objetivo antes de almacenar o transcribir.

## Benchmarks y rendimiento

Se comparan los resultados publicados por el autor sobre cinco benchmarks publicos multihablante (N = 761 grabaciones, ingles y mandarin) en streaming causal standalone:

| Dimension | VoxLock v2 oficial (27M, 24 ms) | VoxLock-Distill (5,3M, 16 ms) | Attunz A35 (5,3M, 16 ms) | Attunz A50 (5,3M, 16 ms) |
|---|---|---|---|---|
| Fuga media de interlocutor secundario en arranque en frio | 57,06 % | 56,33 % | 39,41 % | 35,80 % |
| Fuga en arranque en frio en llamadas reales (WPM) | No disponible | No disponible | No disponible | -51,1 % |
| WER en Krisp ingles | No disponible | No disponible | 4,80 % | No disponible |
| Perdida de habla del llamante en salas reales (base upstream) | 21,54 % (referencia del problema) | No disponible | No disponible | No disponible |
| RAM activa ONNX | Referencia: 70,5 MiB en Attunz con -52,0 % frente a v2 (implica ~147 MiB en v2) | No disponible | 70,5 MiB | 70,5 MiB |
| Carga CPU Apple M5 Max mononucleo | Referencia oficial | No disponible | 6,0x a 6,8x menor que la oficial | 6,0x a 6,8x menor que la oficial |
| Tamano CoreML | No disponible | No disponible | 8,06 MiB (W8), 1,64 ms / 32 ms en Neural Engine | 11,32 MiB (FP16) |

No se han publicado en la informacion disponible resultados de benchmarks genericos de texto (MMLU, HumanEval, GSM8K); el modelo es exclusivamente de audio.

## Requisitos de hardware

- Inferencia en ONNX: 70,5 MiB de RAM activa por instancia, sin necesidad de GPU dedicada; ejecutable en CPU.
- Inferencia en CoreML: 8,06 MiB (A35 en W8) y 11,32 MiB (A50 en FP16) en Neural Engine; latencia publicada de 1,64 ms por chunk de 32 ms.
- GPU recomendadas: no se especifican; por tamano (5,3M) cabe en cualquier GPU consumer, integrada o incluso CPU.
- Despliegue: runtime ONNX (`onnxruntime`) para servidor o escritorio, CoreML para macOS e iOS; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 16 ms por chunk en streaming causal; en CoreML Neural Engine, 1,64 ms por 32 ms de audio; carga de CPU en Apple M5 Max entre 6,0 y 6,8 veces menor que la version oficial v2.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia | Contexto funcional | Fuga en arranque en frio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxLock v2 oficial | 27 M | 24 ms | Streaming causal | 57,06 % | No disponible en la informacion | Referencia del autor |
| VoxLock-Distill | 5,3 M | 16 ms | Streaming causal | 56,33 % | Apache-2.0 | HF (`YamiSukkehirho/voxlock-distill`) |
| VoxLock Attunz A35 | 5,3 M | 16 ms | Streaming causal | 39,41 % | Apache-2.0 | HF (`KTrox/VoxLock-Attunz`) |
| VoxLock Attunz A50 | 5,3 M | 16 ms | Streaming causal | 35,80 % | Apache-2.0 | HF (`KTrox/VoxLock-Attunz`) |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo asume un unico hablante objetivo inscrito; no gestiona cambios dinamicos de hablante ni multiples objetivos simultaneos.
- Existe riesgo de omision de la voz objetivo cuando el hablante secundario aparece primero; el autor reporta una tasa de omision del hablante principal de referencia del 21,54 % en el modelo base upstream.
- Con el perfil A50, la supresion mas agresiva puede reducir la retencion de voz objetivo; el autor indica que A35 es el perfil recomendado para llamadas diarias y dictado.
- Requiere una inscripcion previa de 3 segundos del voiceprint del usuario; la calidad de esa inscripcion condiciona el rendimiento.
- El soporte de idiomas se limita a ingles y mandarin; si bien existe una etiqueta multilingue, no se documentan evaluaciones especificas en otras lenguas.
- El entrenamiento se ha limitado a corpus publicos (AISHELL-3, Common Voice zh-CN, LibriSpeech train-clean-100); el rendimiento fuera de condiciones acusticas similares no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero exige preservar avisos de copyright y la nota de cambios, y no otorga garantias.
- La informacion de cuantizaciones disponibles y de otros formatos intermedios es insuficiente; no esta documentado el efecto de cuantizar mas alla de lo entregado (W8 en CoreML para A35, FP16 para A50).
- No se dispone de datos de sesgo por genero, acento o edad mas alla de la mencion de negativos duros del mismo genero; el rendimiento en voces similares y con fuerte reverb solo se reporta para las condiciones de los benchmarks del autor.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/VoxLock-Attunz
- Modelo base (distill): https://huggingface.co/YamiSukkehirho/voxlock-distill
- Modelo base original: https://huggingface.co/arbazsiddiqui/voxlock
- Sitio oficial de Attunz: https://attunz.com/
