# abraun/cohere-transcribe-2.0-nano-onnx-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs y publicado bajo licencia Apache 2.0. Esta ficha describe la variante cuantizada a 8 bits en formato ONNX creada por el usuario abraun, pensada especificamente para inferencia en CPU. El modelo base es CohereLabs/cohere-transcribe-2.0-nano, del que se parte de la exportacion ONNX en precision completa realizada por Masterx (commit 631c0c4e).

Se trata de una version orientada a despliegue ligero y eficiente en entornos sin GPU. El repositorio ocupa 0,7 GB y emplea cuantizacion dinamica int8 en todos los pesos, con un tratamiento especial de los pesos down_proj de las capas feed-forward mediante bloques de 8 bits de 32 elementos (MatMulNBits con accuracy_level 4). Esta decision responde a que la entrada de esas capas presenta unos pocos canales con magnitudes entre 30 y 40 veces superiores al resto, lo que degrada la cuantizacion dinamica int8 convencional.

La relevancia de esta ficha radica en que ofrece una ruta de transcripcion de voz ejecutable en CPU con latencias bajas: el autor reporta 0,37 segundos por turno con 2 hilos en pruebas con audio telefonico en ingles. No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni ventana de contexto del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automatico del habla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (una escala por columna de salida); down_proj en bloques de 8 bits de 32 elementos (MatMulNBits, accuracy_level 4) |
| Idiomas soportados | no disponible oficialmente; el autor reporta pruebas en ingles (audio de 8 kHz) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano en la documentacion proporcionada. Por la naturaleza del pipeline (automatic-speech-recognition) se trata de un modelo de transcripcion de voz a texto, pero no se detalla si emplea un encoder acustico tipo transformer, conformer u otra variante, ni los datos de entrenamiento, numero de tokens o procesos de ajuste fino (RLHF/DPO).

La innovacion tecnica documentada en esta variante es exclusivamente la relativa a la cuantizacion. El autor aplica int8 dinamico con una escala por columna de salida a todos los pesos, y trata de forma diferenciada los pesos down_proj de las capas feed-forward con MatMulNBits en bloques de 32 elementos y accuracy_level 4. El motivo es que la entrada de esas capas contiene unos pocos canales con valores entre 30 y 40 veces mayores que el resto, lo que provoca una perdida de precision severa con cuantizacion dinamica int8 estandar. La variante mantiene las mismas entradas, salidas y nombres de fichero que los ficheros int8 de Masterx, lo que facilita la sustitucion directa en pipelines existentes.

## Capacidades

- Transcripcion de voz a texto (ASR) en formato ONNX ejecutable en CPU.
- Inferencia con ONNX Runtime, sin requerir GPU.
- Tratamiento de audio telefonico de baja calidad (8 kHz) segun las pruebas del autor.
- Manejo de acentos y audio de call center: el autor reporta 8,1 errores por cada 100 palabras en acentos, 8,6 en audio general y 9,2 en call center.
- Escritura correcta de nombres propios o terminos deletreados: 74 de 120 casos correctos en las pruebas del autor.
- No se documenta soporte de tool calling, agentes, vision, audio adicional ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta probado especificamente con audio de call center (9,2 palabras erroneas por cada 100) y audio telefonico de 8 kHz, por lo que encaja en la transcripcion de grabaciones de centralita sin necesidad de GPU.
- Subtitulado y actas de reuniones en entornos de bajos recursos: al ejecutarse en CPU con ONNX Runtime, puede desplegarse en servidores sin acelerador para generar transcripciones de reuniones o entrevistas.
- Procesamiento por lotes de archivos de audio en pipelines ETL: la cuantizacion int8 y el formato ONNX permiten integrar el modelo en flujos de procesamiento masivo de audio con coste de infraestructura reducido.
- Asistentes de voz en dispositivos edge: el tamano del repositorio (0,7 GB) y la inferencia en CPU con 2 hilos (0,37 s por turno) lo hacen viable en equipos de sobremesa o servidores modestos para dictado y comandos de voz.
- Verificacion y correccion de transcripciones con terminos deletreados: la tasa de acierto en deletreo (74 de 120) permite usar el modelo como primera pasada en flujos donde se dictan nombres, correos o identificadores, con revision humana posterior.
- Prototipado rapido de aplicaciones de voz: al mantener los mismos nombres de fichero que la exportacion int8 de Masterx, se puede sustituir el modelo en prototipos existentes sin cambiar el codigo de integracion.
- Transcripcion en ingles con acentos diversos: las pruebas del autor cubren acentos con 8,1 errores por cada 100 palabras, adecuado para audios de hablantes no nativos en ingles.

## Benchmarks y rendimiento

Los unicos datos disponibles son las pruebas del autor con ONNX Runtime sobre audio telefonico en ingles a 8 kHz:

| Metrica | Resultado |
|---|---|
| Palabras erroneas por 100 (acentos) | 8,1 |
| Palabras erroneas por 100 (audio general) | 8,6 |
| Palabras erroneas por 100 (call center) | 9,2 |
| Deletreo correcto | 74 de 120 |
| Latencia por turno (2 hilos) | 0,37 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; el formato ONNX int8 puede ejecutarse en GPU con ONNX Runtime, pero no se documenta.
- Cabida en GPU de consumo: no disponible; el enfasis del autor es la ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (probado por el autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 0,37 segundos por turno con 2 hilos en las pruebas del autor sobre audio telefonico en ingles.
- Throughput: no disponible.
- Tamano en disco: 0,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| abraun/cohere-transcribe-2.0-nano-onnx-8bit | no disponible | no disponible | ONNX int8 | Apache 2.0 | Variante cuantizada para CPU; 0,7 GB |
| Masterx/cohere-transcribe-2.0-nano-ONNX (int8) | no disponible | no disponible | ONNX int8 | Apache 2.0 | Misma estructura de ficheros; referencia del autor |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base en precision completa |

No se dispone de datos de rendimiento comparativos entre estas variantes ni con otros modelos ASR de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de esta variante cuantizada.
- Riesgo de alucinacion en transcripciones: no cuantificado en la informacion disponible; la tasa de error reportada (8-9 palabras por cada 100) implica que la salida no es fiable sin revision en contextos criticos.
- Las pruebas del autor se limitan a ingles con audio de 8 kHz; no hay evidencia de rendimiento en otros idiomas ni en audio de mayor calidad.
- La cuantizacion int8 puede degradar la precision respecto al modelo en precision completa; el autor no publica comparacion directa con el modelo base.
- El tratamiento especial de down_proj con MatMulNBits puede no ser compatible con todos los runtimes ONNX; se probo con ONNX Runtime.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- No se documenta soporte de tool calling, agentes ni procesamiento multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abraun/cohere-transcribe-2.0-nano-onnx-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportacion ONNX de referencia: https://huggingface.co/Masterx/cohere-transcribe-2.0-nano-ONNX (commit 631c0c4e)
- ONNX Runtime: https://onnxruntime.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
