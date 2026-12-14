# abyzor/abyzor-ai-module-engine

## Resumen

ABYZOR MIDI AI es un motor de generacion y transformacion de MIDI que funciona en local, utilizado por el software musical de ABYZOR. La release actual emplea ABYZOR MIDI v0, un modelo entrenado desde cero por ABYZOR sobre aproximadamente 40.000 escenas musicales generadas con su propio motor procedural, sin MIDI extraido de canciones de terceros ni pesos o datasets externos. Cubre 18 familias amplias de genero en los roles de melodia, bajo, acordes y arpegio.

El modelo no es un LLM de texto: es un modelo generativo de musica simbolica (MIDI) cuya arquitectura y tokenizador se construyen sobre el codigo open source MIDI-GPT del Metacreation Lab de la Simon Fraser University (licencia MIT), aunque ABYZOR MIDI v0 no utiliza los checkpoints preentrenados de MIDI-GPT. El repositorio ocupa 13,0 GB e incluye ejecutables para Windows x64 y macOS arm64, de modo que la inferencia corre en CPU o GPU local sin claves de API, creditos ni suscripcion.

Su relevancia ahora es acotada: se trata de una beta publica con 0 descargas y 0 likes en Hugging Face, licencia propia no estandar (`abyzor-midi-v0`) y documentacion tecnica minima. Resulta interesante para quien busque generacion MIDI local y controlable sin dependencia de la nube, pero no hay datos publicos de arquitectura, parametros, benchmarks ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (construida sobre el codigo y el tokenizador de MIDI-GPT, Metacreation Lab, SFU; no se especifica la arquitectura concreta) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponible (modelo de musica simbolica; no aplica el concepto de idioma natural) |
| Licencia | `abyzor-midi-v0` (campo `license: other`, `license_name: abyzor-midi-v0`) |
| Formato de pesos | safetensors (`models/abyzor-midi-v0/model_best.safetensors`) |

Datos adicionales del repositorio: ID `abyzor/abyzor-ai-module-engine`, autor `abyzor`, tamano 13,0 GB, creado el 2026-09-18, actualizado el 2026-10-21, pipeline no disponible, etiquetas `midi`, `music-generation`, `symbolic-music`, `region:us`.

## Arquitectura y entrenamiento

La model card indica que la arquitectura y el tokenizador se basan en el codigo open source MIDI-GPT del Metacreation Lab (Simon Fraser University), publicado bajo licencia MIT, y cita el paper de Pasquier et al., *MIDI-GPT: A Controllable Generative Model for Computer-Assisted Multitrack Music Composition* (2025). ABYZOR MIDI v0 no reutiliza los checkpoints preentrenados de MIDI-GPT; los avisos de licencias de terceros se incluyen en `LICENSES/THIRD_PARTY_NOTICES.txt` dentro de cada descarga.

El entrenamiento se realizo desde cero con unos 40.000 escenas musicales producidas por el motor procedural interno de ABYZOR. La cobertura declarada es de 18 familias amplias de genero, con roles de melodia, bajo, acordes y arpegio. No se documentan el numero de tokens, la composicion detallada del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Tampoco se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El autor senala que el modelo sigue en desarrollo y que versiones futuras podrian aprender del MIDI del propio usuario para adaptarse a su estilo.

## Capacidades

- Generacion de musica simbolica en formato MIDI, con roles diferenciados de melodia, bajo, acordes y arpegio.
- Transformacion de MIDI existente (el autor lo describe como motor de generacion y transformacion).
- Cobertura de 18 familias amplias de genero musical.
- Ejecucion completamente local en CPU o GPU, sin inferencia en la nube, claves de API, creditos de generacion ni suscripcion.
- Integracion con el software musical de ABYZOR mediante ejecutables para Windows x64 y macOS arm64.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades multilingues en sentido de lenguaje natural.

## Casos de uso

- Composicion asistida en el DAW: el motor genera pistas MIDI de melodia, bajo, acordes o arpegio para un genero de las 18 familias cubiertas, y el musico las importa en su estacion de trabajo para editarlas. Es adecuado porque la salida es MIDI editable, no audio renderizado.
- Generacion de bocetos rapidos (ideacion): producir varias propuestas de progresion de acordes y arpegio para elegir una base antes de arreglar la pieza, aprovechando la ejecucion local sin coste por generacion.
- Transformacion de material existente: reescribir o variar un patron MIDI ya compuesto dentro del software ABYZOR, manteniendo el rol (por ejemplo, convertir una melodia en un arpegio de acompanamiento).
- Produccion musical sin conexion: estudios o usuarios con requisitos de privacidad que no quieren enviar material a servicios en la nube; el modelo corre en local sin API keys ni creditos.
- Prototipado de librerias de loops: generar variaciones de patrones por genero y rol para construir bancos de MIDI de uso interno, dado el entrenamiento sobre datos procedurales propios sin material de terceros.
- Educacion musical: crear ejercicios de armonia o acompanamiento en un genero concreto para practicar sobre ellos, con la ventaja de que el resultado es simbolico y manipulable.
- Integracion en herramientas propias: al distribuirse como ejecutables para Windows x64 y macOS arm64 junto con los pesos safetensors, un desarrollador puede incorporar el motor a un flujo de composicion asistida por ordenador (CAC) sin depender de un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 13,0 GB, pero no se indica el tamano de los pesos ni el consumo en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor afirma que funciona en CPU o GPU local, sin especificar modelos.
- Opciones de despliegue: ejecutables oficiales `ABYZOR-AI-Windows-x64.zip` y `ABYZOR-AI-macOS-arm64.zip`, y pesos `model_best.safetensors`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no aplicables directamente a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABYZOR MIDI v0 | Generacion MIDI simbolica | No disponible | No disponible | `abyzor-midi-v0` (other) | Beta publica en Hugging Face, 0 descargas |
| MIDI-GPT (Metacreation Lab, SFU) | Generacion MIDI multitrack controlable | No disponible | No disponible | MIT (codigo) | Codigo en GitHub; checkpoints preentrenados no usados por ABYZOR |
| Alternativas de generacion MIDI simbolica | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con MIDI-GPT, del que ABYZOR reutiliza arquitectura y tokenizador bajo licencia MIT pero no los pesos. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado de beta publica: el autor advierte de que la implementacion y la configuracion del modelo pueden cambiar mientras continue el desarrollo.
- Licencia no estandar (`abyzor-midi-v0`, etiquetada como `other`): no se detallan los terminos de uso comercial, redistribucion ni modificacion; es imprescindible revisar el texto completo de la licencia antes de usarlo en produccion.
- Entrenamiento sobre datos sinteticos procedurales (unas 40.000 escenas): el modelo puede reflejar los sesgos y las limitaciones estilisticas de ese generador interno, y no se documenta su diversidad real mas alla de las 18 familias de genero.
- Cobertura de genero limitada a 18 familias amplias; no se especifica el rendimiento por genero ni el soporte de generos fuera de esa lista.
- Sin datos publicados de arquitectura, parametros, contexto ni benchmarks: no es posible evaluar calidad, latencia ni coste de inferencia con cifras.
- Trazabilidad y adopcion minimas: 0 descargas y 0 likes en Hugging Face en la fecha de actualizacion, sin pipeline declarado.
- Riesgo de dependencia de una licencia de terceros: el codigo base es MIT (MIDI-GPT), pero los terminos finales del modelo derivado dependen de la licencia `abyzor-midi-v0`.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abyzor/abyzor-ai-module-engine
- Descarga Windows x64: https://huggingface.co/abyzor/abyzor-ai-module-engine/resolve/main/ABYZOR-AI-Windows-x64.zip
- Descarga macOS arm64: https://huggingface.co/abyzor/abyzor-ai-module-engine/resolve/main/ABYZOR-AI-macOS-arm64.zip
- Codigo base MIDI-GPT (Metacreation Lab, SFU, MIT): https://github.com/Metacreation-Lab/MIDI-GPT
- Paper de referencia: Pasquier et al., *MIDI-GPT: A Controllable Generative Model for Computer-Assisted Multitrack Music Composition* (2025)
