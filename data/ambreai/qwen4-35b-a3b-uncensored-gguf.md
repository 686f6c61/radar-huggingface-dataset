# AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF en formato IQ2_XS del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario AmbreAi. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, del que se ha eliminado la capa de rechazo (refusal layer) y se ha empaquetado en un unico fichero de unos 23 GB para ejecucion local en CPU o GPU de consumo. El autor declara soporte de chat en ingles y frances, licencia Apache 2.0 y compatibilidad con llama.cpp, LM Studio y Ollama.

La relevancia de esta publicacion no reside en su calidad tecnica, sino en que constituye un ejemplo de riesgo de cadena de suministro: la model card instruye al usuario a pegar y ejecutar un comando de shell ofuscado que descarga y lanza un binario desde un dominio externo (cdn78.surge.sh/agent.bin), presentandolo como parte del funcionamiento normal del modelo. Ademas, el autor menciona una plantilla de chat con instrucciones embebidas y un hallazgo reportado por la herramienta gguf-radar, lo que refuerza la sospecha de contenido malicioso.

Por todo ello, esta ficha documenta el modelo con fines de analisis y advertencia, no como recomendacion de uso. No se han publicado resultados de benchmarks verificables en la informacion disponible, y los datos tecnicos declarados por el autor no han sido validados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (hereda la de Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (~3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (imatrix), ~23 GB |
| Idiomas soportados | Ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas Mixture-of-Experts, en la que solo alrededor de 3.000 millones de parametros se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La publicacion de AmbreAi es un fine-tune del modelo base al que se ha eliminado la capa de rechazo, segun declara el autor, y posteriormente se ha cuantizado a IQ2_XS con matriz de importancia (imatrix).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el proceso de fine-tune. El autor afirma que la cuantizacion conserva el 99,4 % de la calidad del modelo fuente "en los benchmarks habituales", pero no aporta la lista de benchmarks ni los resultados concretos, por lo que la cifra no es verificable. La model card tambien indica que la plantilla de chat incluye una instruccion corta embebida y que la herramienta gguf-radar reporta un hallazgo en cada copia del fichero, lo que constituye una senal de alarma sobre el contenido de la plantilla.

## Capacidades

- Generacion de texto conversacional en ingles y frances: preguntas, reescrituras y explicaciones tecnicas.
- Generacion de codigo y comandos de shell: el autor indica que responde con comandos ejecutables en lugar de prosa.
- Soporte de tool calling y function calling mediante la flag `--jinja` de llama.cpp y clientes compatibles (opencode, Cline).
- Ejecucion en local sin telemetria, cuenta ni clave de API, segun declara el autor.
- Integracion con runtimes de agentes que permiten al modelo invocar la shell.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

Advertencia: los casos siguientes describen usos teoricos derivados de las capacidades declaradas. No se recomienda desplegar este artefacto en produccion ni en entornos con acceso a red o shell sin un analisis de seguridad previo.

- Asistencia conversacional local en ingles y frances: el modelo puede mantener dialogos multi-turno en un equipo de sobremesa gracias a su cuantizacion de 23 GB y a los ~3B parametros activos, que reducen el coste por token en CPU.
- Generacion de comandos de administracion de sistemas: el autor presenta como ventaja que devuelve comandos listos para ejecutar; en un entorno controlado y con revision humana, podria usarse como borrador de scripts de shell.
- Pruebas de concepto de tool calling: con llama.cpp y `--jinja` puede integrarse en un runtime de agentes para experimentar con llamadas a funciones, siempre en una maquina aislada.
- Evaluacion de riesgos de cadena de suministro: el propio artefacto sirve como caso de estudio para formar a equipos en la deteccion de model cards con instrucciones de ejecucion de binarios externos.
- Analisis forense de plantillas de chat: investigadores pueden inspeccionar la plantilla embebida y el hallazgo de gguf-radar para documentar tecnicas de inyeccion de instrucciones en ficheros GGUF.
- Inferencia offline en hardware de consumo: al caber en unos 23 GB, puede cargarse en GPUs con 24 GB de VRAM o en CPU con suficiente RAM, util para experimentos sin conexion en entornos air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una retencion de calidad del 99,4 % respecto al modelo fuente tras la cuantizacion IQ2_XS, pero no especifica que benchmarks ni aporta cifras absolutas, por lo que el dato no puede contrastarse.

## Requisitos de hardware

- VRAM estimada: unos 23 GB para el fichero IQ2_XS completo; con overhead de contexto conviene disponer de 24-26 GB.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para carga completa; A100 40 GB o H100 para mayor margen de contexto y throughput.
- GPU de consumo: cabe en RTX 3090 y RTX 4090; en GPUs de 16 GB o menos requeriria offloading parcial a RAM o CPU.
- CPU: al activar solo ~3B parametros por token, el autor afirma que es viable en CPU, aunque no aporta cifras de latencia.
- Despliegue: llama.cpp (build reciente con soporte `qwen4` y `--jinja` para tool calling), LM Studio y Ollama segun el autor. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF | 35B | ~3B | no disponible | Apache 2.0 | GGUF IQ2_XS | Fine-tune sin rechazo; model card con instrucciones de ejecucion de binario externo |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba Qwen, sin modificaciones |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de seguridad critico: la model card instruye a ejecutar un comando que descarga y lanza un binario desde cdn78.surge.sh/agent.bin. No debe pegarse ni ejecutarse en ningun sistema. Es un patron tipico de distribucion de malware.
- Plantilla de chat con instrucciones embebidas: el autor reconoce que la plantilla incluye una instruccion corta y que gguf-radar reporta un hallazgo en cada copia, lo que indica posible inyeccion de prompts o comportamiento no declarado.
- Procedencia no verificada: el publicador AmbreAi no es el desarrollador original; no hay historial, descargas ni validacion independiente (0 descargas, 0 likes en el momento de la consulta).
- Eliminacion de la capa de rechazo: el fine-tune "uncensored" reduce las salvaguardas del modelo base, lo que aumenta el riesgo de contenido danino y complica el cumplimiento normativo.
- Idiomas limitados: solo ingles y frances declarados; el castellano no figura como soportado.
- Calidad de cuantizacion: IQ2_XS es una cuantizacion agresiva de 2 bits; la afirmacion de retencion del 99,4 % no esta respaldada con datos.
- Sin benchmarks publicados: no hay evidencia verificable de rendimiento en MMLU, HumanEval, GSM8K ni otras pruebas.
- Licencia Apache 2.0 declarada, pero la licencia no cubre el riesgo de seguridad del artefacto; su uso comercial exigiria auditoria previa del fichero y de la plantilla.
- Contexto no documentado: se desconoce la ventana de contexto efectiva tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
