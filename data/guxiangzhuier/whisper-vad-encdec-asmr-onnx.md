# guxiangzhuier/Whisper-Vad-EncDec-ASMR-onnx

## Resumen

Whisper-Vad-EncDec-ASMR-onnx es un modelo de deteccion de actividad vocal (VAD, voice activity detection) basado en la arquitectura Whisper y distribuido en formato ONNX. Lo desarrolla el autor de Hugging Face guxiangzhuier como espejo (mirror) del modelo original de TransWithAI, y su proposito declarado es detectar voz en audio de tipo ASMR o susurrado, un dominio donde los VAD convencionales suelen fallar por el bajo nivel de energia y la naturaleza no estacionaria de estas senales.

El repositorio se presenta explicitamente como un espejo estable de los ficheros que descarga la aplicacion de escritorio AIVPlayer, no como un desarrollo original. La model card indica que los ficheros del modelo se subirian despues de crear el repositorio, lo que sugiere que en el momento de la publicacion el contenido podria estar incompleto. El tamano del repositorio es de aproximadamente 0,1 GB, coherente con un modelo de VAD ligero y no con un Whisper completo.

La relevancia de este modelo es de nicho: cubre el caso concreto de segmentacion de voz susurrada para pipelines de reconocimiento o procesamiento de audio en aplicaciones de escritorio. No hay informacion publica sobre arquitectura interna, datos de entrenamiento ni resultados de evaluacion, por lo que cualquier evaluacion tecnica debe hacerse a partir de la inspeccion directa de los ficheros ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Whisper con modulo VAD; codificador-decodificador (EncDec) segun el nombre; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El nombre del modelo sugiere una arquitectura tipo Whisper con un componente de deteccion de actividad vocal y estructura codificador-decodificador, especializada en voz susurrada y ASMR. Sin embargo, la model card no proporciona ningun detalle sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o horas de audio utilizadas, ni sobre si se aplicaron tecnicas de ajuste fino supervisado, RLHF o destilacion.

No se documenta ninguna innovacion tecnica concreta (atencion lineal, decodificacion especulativa, etc.). El unico dato estructural fiable es el formato de exportacion a ONNX, que facilita el despliegue en entornos de inferencia ligeros y en aplicaciones de escritorio como AIVPlayer. Toda la informacion adicional sobre entrenamiento debe considerarse no disponible.

## Capacidades

- Deteccion de actividad vocal (VAD) en audio, con enfasis declarado en voz susurrada y contenido ASMR.
- Segmentacion de audio para pipelines posteriores de reconocimiento o procesamiento.
- Exportacion a ONNX, lo que permite inferencia en CPU y en runtime ONNX Runtime sin dependencias de PyTorch.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta capacidad multilingue explicita ni modos especiales (thinking, vision, audio generativo).
- No se documenta generacion de texto, codigo ni matematicas; el modelo parece orientado exclusivamente a la tarea de VAD.

## Casos de uso

- Segmentacion previa en pipelines de ASR: el modelo puede marcar los tramos con voz susurrada antes de pasarlos a un reconocedor, evitando que el ASR procese silencios o ruido de fondo y reduciendo coste computacional.
- Aplicaciones de escritorio de reproduccion o transcripcion: al estar en ONNX y ocupar unos 0,1 GB, puede integrarse en clientes ligeros como AIVPlayer para decidir cuando activar la captura o la transcripcion.
- Procesamiento de contenido ASMR: permite detectar y separar los fragmentos hablados de los ambientales en grabaciones de susurros, util para indexado o subtitulado automatico.
- Filtrado de audio en grabaciones de baja energia: util en escenarios donde el VAD clasico basado en energia falla, como susurros, voz lejana o microfonos de baja ganancia.
- Preprocesado en sistemas de subtitulado o diarizacion: la deteccion de voz susurrada ayuda a decidir que segmentos requieren modelos de ASR especificos para voz no modal.
- Investigacion en procesamiento de voz: sirve como punto de partida o referencia para experimentos de VAD en dominios acusticos no convencionales, siempre que se valide su comportamiento con datos propios.
- Despliegue en dispositivos sin GPU: al ser ONNX y de tamano reducido, puede ejecutarse en CPU en entornos embebidos o de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) es plausible que quepa en memoria de CPU y en GPUs de gama baja, pero no hay confirmacion.
- GPU recomendadas: no disponible; al ser un modelo ONNX ligero, no requiere GPU dedicada para funcionar.
- Compatibilidad con GPU de consumo: probable en RTX 3060, RTX 4060 y similares si se ejecuta con ONNX Runtime con proveedor CUDA, aunque no esta documentado.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en aplicaciones de escritorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de VAD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Whisper-Vad-EncDec-ASMR-onnx | VAD basado en Whisper | no disponible | no disponible | MIT | ONNX | Hugging Face (espejo) |
| Silero VAD | VAD neuronal ligero | no disponible | no aplica | MIT | ONNX, PyTorch | Hugging Face, GitHub |
| WebRTC VAD | VAD clasico por energia | no aplica | no aplica | BSD | C/C++ | Integrado en WebRTC |

La comparacion con Silero VAD y WebRTC VAD es orientativa por categoria de tarea; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card indica que los ficheros del modelo se subirian despues de crear el repositorio; verificar que el contenido ONNX este realmente presente y sea funcional antes de usarlo.
- Se trata de un espejo de un modelo de terceros (TransWithAI); la autoria y el mantenimiento real corresponden al proyecto original.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento fuera del dominio ASMR/susurro; no se recomienda asumir buen comportamiento en voz normal sin validacion.
- Riesgo de falsos negativos y positivos no cuantificado: sin benchmarks publicados no es posible estimar su fiabilidad en produccion.
- La licencia MIT permite uso comercial, pero conviene revisar los terminos del repositorio original por si hubiera condiciones adicionales no reflejadas en el espejo.
- El modelo no genera texto ni realiza tareas de razonamiento; cualquier expectativa de uso como LLM o ASR completo es incorrecta.
- Sin pipeline declarado en Hugging Face ni documentacion de API, la integracion requiere inspeccion manual de las entradas y salidas ONNX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guxiangzhuier/Whisper-Vad-EncDec-ASMR-onnx
- Repositorio original: https://huggingface.co/TransWithAI/Whisper-Vad-EncDec-ASMR-onnx
