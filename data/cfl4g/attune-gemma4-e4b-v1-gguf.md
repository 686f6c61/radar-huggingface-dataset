# cfl4g/attune-gemma4-e4b-v1-gguf

## Resumen

Attune Gemma 4 E4B v1 (GGUF) es un ajuste fino mediante LoRA de `google/gemma-4-E4B-it`, destilado a partir de `google/gemma-4-26B-A4B-it` y publicado por el desarrollador cfl4g. Su proposito es ejecutar la sintesis posterior a reuniones de Attune, una aplicacion de grabacion de reuniones y transcripcion en vivo para macOS que funciona de forma local en Apple Silicon con una huella de memoria de aproximadamente 5,6 GB.

El modelo resuelve tres tareas concretas sobre transcripciones de reuniones ya finalizadas: extraccion estructurada de resultados (decisiones, tareas con responsables y fechas, preguntas abiertas, riesgos y elementos personalizados con citas de pasajes en formato `{P1}`), generacion de resumenes en markdown en varios formatos (estandar, breve, detallado y personalizado) y generacion de titulos concisos en el idioma de la reunion. Esta especializado en ingles y danes.

La relevancia de esta ficha es acotada: no es un modelo de proposito general, sino un componente de producto altamente especializado, distribuido unicamente en formato GGUF para llama.cpp y orientado a inferencia local en hardware de consumo. Con 7.463.013.674 parametros totales y un repositorio de 10,5 GB, su interes radica en el patron de destilacion de un modelo mayor (26B-A4B) hacia uno menor (E4B) para tareas de extraccion estructurada con citacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B; detalles de atencion no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de `llama-server`; maximo nativo no confirmado) |
| Tipos de cuantizacion | Q4_0 (imatrix) y Q4_K_M (imatrix) |
| Idiomas soportados | Ingles (en) y danes (da) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp); los pesos fusionados se convierten a F16 GGUF antes de cuantizar |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se entrena mediante ajuste fino supervisado con LoRA en BF16, usando `google/gemma-4-26B-A4B-it` como profesor (destilacion). La mascara de perdida se aplica solo a los tokens del asistente, enmascarando los tokens de sistema y de usuario a `-100`. El objetivo del entrenamiento es que el modelo E4B reproduzca el esquema JSON del profesor, emita citas de pasajes `{P1}` y adopte su estilo de resumen en ingles y danes.

El conjunto de entrenamiento combina transcripciones de reuniones publicas y sinteticas en ingles y danes, sin grabaciones privadas ni de usuarios reales, y se divide a nivel de reunion para evitar fugas de pasajes entre entrenamiento y validacion. Tras el entrenamiento, los pesos fusionados se convierten a GGUF F16, se calibran con una importance matrix (imatrix) y se cuantizan a Q4_0 y Q4_K_M. No se documentan innovaciones arquitectonicas propias: el valor tecnico esta en el procedimiento de destilacion y en la calibracion imatrix para cuantizacion agresiva.

## Capacidades

- Extraccion estructurada de resultados de reunion: decisiones, tareas con responsable y fecha limite, preguntas abiertas y riesgos, con citas de pasajes en formato `{P1}`.
- Generacion de resumenes en markdown en cuatro modos: estandar, breve, detallado y formato personalizado, fundamentados en la transcripcion y en notas del usuario.
- Generacion de titulos de reunion concisos y en el idioma de la reunion.
- Soporte bilingue limitado a ingles y danes.
- Salida en JSON conforme al esquema del modelo profesor (capacidad inducida por destilacion).
- No se documenta soporte de tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Resumen automatico de reuniones en local: el modelo procesa transcripciones completas y genera resumenes en markdown en cuatro formatos; su ventana de 32768 tokens permite cubrir reuniones largas sin truncar, y su huella de 5,6 GB lo hace viable en un portatil Apple Silicon.
- Extraccion de tareas y responsables: convierte una transcripcion en una lista estructurada de action items con propietario y fecha, con citas `{P1}` que permiten verificar cada elemento contra el texto original.
- Registro de decisiones y riesgos: genera un listado de decisiones tomadas, preguntas abiertas y riesgos identificados, util para actas formales y para trazabilidad posterior.
- Actas para equipos bilingues ingles-danes: al cubrir ambos idiomas, permite generar el acta en el mismo idioma en que se celebro la reunion sin traduccion intermedia.
- Generacion de titulos y metadatos: produce titulos concisos para indexar y archivar reuniones en sistemas de gestion documental o wikis internas.
- Procesamiento por lotes de transcripciones historicas: al ser un GGUF ejecutable con llama.cpp, puede desplegarse en un servidor modesto o en estaciones de trabajo para procesar un backlog de reuniones sin depender de APIs externas ni enviar datos a terceros.
- Integracion en herramientas de notas locales: sirve como motor de sintesis dentro de aplicaciones de escritorio que priorizan privacidad, ya que toda la inferencia ocurre en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,6 GB de huella de memoria segun el autor; los ficheros Q4_0 y Q4_K_M ocupan 5,16 GB y 5,30 GB respectivamente.
- GPU recomendadas: el autor lo orienta a Apple Silicon (memoria unificada). No se especifican modelos de GPU NVIDIA o AMD concretos.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas, aunque no se han publicado pruebas especificas en hardware NVIDIA.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con flags sugeridos `-c 32768 -fa on -ctk q8_0 -ctv q8_0 --cache-ram 256 --ctx-checkpoints 8`. Tambien es compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Attune Gemma 4 E4B v1 | 7,46 B | 32768 (uso documentado) | en, da | Gemma Terms of Use | GGUF |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | Gemma Terms of Use | safetensors y otros |
| google/gemma-4-26B-A4B-it (profesor) | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento se limita a tareas de sintesis de reuniones; el rendimiento en tareas generales de texto, codigo o matematicas no esta documentado y probablemente sea inferior al del modelo base.
- Cobertura idiomatica restringida a ingles y danes; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion en la extraccion de tareas, fechas y responsables; las citas `{P1}` mitigan el problema, pero no lo eliminan, por lo que conviene validar la salida.
- Entrenado sobre transcripciones publicas y sinteticas: puede presentar sesgos derivados de esos datos y un dominio limitado a estilos de reunion presentes en el conjunto.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de dicha licencia, que incluyen obligaciones de atribucion y restricciones de uso aceptable.
- Solo se distribuyen cuantizaciones Q4_0 y Q4_K_M; no hay versiones de mayor precision ni safetensors publicados en este repositorio.
- El contexto maximo nativo no esta confirmado; los 32768 tokens corresponden al valor de ejemplo del autor, no necesariamente al limite del modelo.
- Sin descargas ni validacion de la comunidad en el momento de la ficha: no hay evidencia externa de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfl4g/attune-gemma4-e4b-v1-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de la aplicacion Attune: https://github.com/cfl4g/attune
