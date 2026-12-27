# BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8750

## Resumen

`wwt-tester-transcript-whisper-sk-q8-sm8750` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, distribuido por BrnCorp.ie como compilacion de prueba para la aplicacion Android "What was that?", una app de transcripcion offline de llamadas y reuniones. Se deriva por conversion, sin reentrenamiento adicional, del modelo `kinit/whisper-large-v3-turbo-sk`, una adaptacion al eslovaco de Whisper large-v3-turbo de OpenAI.

El artefacto esta empaquetado con LiteRT y el backend QNN de Qualcomm para ejecutarse en la NPU de un Snapdragon 8 Elite (SM8750), con pesos del encoder en 8 bits y activaciones en 16 bits. Su proposito no es la generacion de resumenes, sino la transcripcion literal de voz a texto, y se presenta explicitamente como una compilacion de prueba susceptible de fallar o de ser reemplazada.

Su relevancia radica en que ilustra un flujo de despliegue de ASR de codigo abierto en el dispositivo, sin salida de datos del telefono, sobre hardware movil especializado. El repositorio ocupa 1,2 GB y la licencia MIT se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (large-v3-turbo), convertido a LiteRT/QNN para NPU |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a la familia Whisper large-v3-turbo, sin cifra confirmada en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 8 bits y activaciones en 16 bits en el encoder; almacenamiento fp16 o int8 en los pesos segun el paquete (`-q8`) |
| Idiomas soportados | Eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | LiteRT compilado para Qualcomm NPU (QNN); paquete ZIP `wwt-whisper-sk-snapdragon-SM8750-q8.zip` de 1,18 GB |

## Arquitectura y entrenamiento

El modelo base es `kinit/whisper-large-v3-turbo-sk`, una adaptacion al eslovaco de Whisper large-v3-turbo, una arquitectura transformer encoder-decoder para reconocimiento automatico del habla. Este paquete no introduce entrenamiento adicional: los pesos son los del modelo base, unicamente convertidos para inferencia en el dispositivo mediante LiteRT y sherpa-onnx, con cuantizacion de 8 bits en pesos y 16 bits en activaciones para el encoder y compilacion especifica para la NPU del Qualcomm Snapdragon 8 Elite (SM8750) a traves del backend QNN.

La ficha no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo ajuste por instrucciones o preferencias. Se indica que la salida puede aparecer en minusculas y sin puntuacion en aquellos casos en que el modelo base fue entrenado con texto normalizado. El autor declara que las pruebas se realizaron en el simulador QNN con algunos fragmentos que el cuantizador no habia visto, y que la medicion real en telefono aun no se ha efectuado.

## Capacidades

- Transcripcion de voz a texto en eslovaco, con foco en audio de llamadas y reuniones.
- Inferencia completamente offline en el dispositivo, sin envio de audio a servidores.
- Ejecucion sobre NPU de Qualcomm mediante LiteRT y QNN, con un requisito de 8 GB de RAM o mas.
- Verificacion de integridad del paquete mediante hash sha256 en la aplicacion consumidora.
- No incluye generacion de resumenes: la finalidad declarada es la transcripcion literal.
- Soporte de tool calling, agentes, vision o multimodalidad: no disponible.
- Capacidades multilingues: solo eslovaco.

## Casos de uso

- Transcripcion de llamadas telefonicas en eslovaco: el modelo procesa el audio localmente en un Snapdragon 8 Elite, lo que permite registrar conversaciones sin exponer datos a terceros.
- Actas de reuniones presenciales: grabacion y transcripcion en el telefono para equipos que trabajan con material sensible o en entornos sin conectividad.
- Entrevistas y toma de notas de campo: dictado continuo en eslovaco con procesamiento offline, util en zonas con cobertura limitada.
- Accesibilidad para personas con discapacidad auditiva: subtitulado en tiempo casi real de conversaciones cara a cara en el dispositivo.
- Integracion en aplicaciones Android de terceros: el paquete ZIP y su hash permiten distribuirlo y verificarlo dentro de un flujo de actualizacion de la app.
- Pruebas de rendimiento de ASR en NPU: util para evaluar latencia, consumo de memoria y precision de la cuantizacion int8 en hardware movil real.
- Prototipado de pipelines de voz privados: base para experimentar con transcripcion local antes de decidir un despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la precision, el consumo de memoria y la velocidad no se han medido todavia en un telefono real, solo en el simulador QNN con unos pocos fragmentos de audio.

## Requisitos de hardware

- NPU Qualcomm Snapdragon 8 Elite (SM8750) exclusivamente: el paquete esta precompilado para ese SoC y no es portable a otros.
- Memoria: 8 GB de RAM o mas en el dispositivo.
- VRAM de GPU dedicada: no aplica; el despliegue previsto es en NPU movil. No se proporcionan requisitos para A100, H100 ni RTX 4090.
- Tamano del artefacto: 1,18 GB comprimido en el ZIP descargado por la aplicacion.
- Opciones de despliegue: LiteRT con backend QNN y sherpa-onnx, integrado en la app Android "What was that?"; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; pendientes de medicion en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-whisper-sk-q8-sm8750 | No disponible (derivado de Whisper large-v3-turbo) | No disponible | sk | MIT | Hugging Face, paquete ZIP para LiteRT/QNN |
| kinit/whisper-large-v3-turbo-sk (modelo base) | No disponible | No disponible | sk | MIT | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | No disponible | No disponible | Multilingue | MIT | Hugging Face y repositorios oficiales |
| Otros paquetes ASR en eslovaco para movil | No disponible | No disponible | sk | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Compilacion de prueba: el propio autor advierte de que puede fallar o ser reemplazada en cualquier momento, y que no se ha validado en un telefono real.
- Hardware restringido: solo funciona en la NPU del Snapdragon 8 Elite (SM8750); no hay soporte documentado para otros SoC, CPU ni GPU.
- Unico idioma: eslovaco (sk). No se garantiza comportamiento en castellano ni en otros idiomas.
- Salida de texto posiblemente en minusculas y sin puntuacion, segun el texto normalizado del modelo base.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos con ruido, silencios o audio de baja calidad; no se han publicado evaluaciones de tasa de error.
- Ausencia de benchmarks y de mediciones de latencia y memoria reales: no hay datos para estimar su calidad en produccion.
- Restricciones de licencia: MIT, con obligacion de atribuir a los autores del modelo original (`kinit/whisper-large-v3-turbo-sk`) y a BrnCorp.ie por la conversion.
- Almacenamiento y descarga: el paquete pesa 1,18 GB y la app debe verificar el sha256 antes de usarlo.
- El repositorio no registra descargas ni valoraciones, lo que limita la evidencia externa de su funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8750
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
