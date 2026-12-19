# blackpirates/nanohat-0.6b

## Resumen

NanoHat-0.6B es un modelo de lenguaje ultracompacto de 0,6 mil millones de parámetros desarrollado por blackpirates, obtenido mediante ajuste fino de Qwen/Qwen3-0.6B. Su propósito es actuar como motor de razonamiento para el arnés de sistema operativo NanoHat, un harness de Linux orientado a Fedora Workstation que traduce instrucciones en lenguaje natural a llamadas de sistema estructuradas en JSON.

El modelo no opera de forma autónoma: se activa únicamente bajo demanda del usuario y genera cargas JSON de tool calling que el harness Python de NanoHat (instalable vía `pip install nanohat`) inyecta y ejecuta localmente con un contrato de diez herramientas. Esta especialización lo diferencia de modelos generalistas del mismo tamaño, ya que prioriza la precisión en la selección de herramienta y en los argumentos sobre la generación de texto abierto.

Su relevancia actual radica en el creciente interés por modelos pequeños (SLM) ejecutables en dispositivo, con latencias inferiores a 600 ms en hardware de borde y licencia Apache 2.0 que permite uso comercial. La versión v4.1.2 es el checkpoint de referencia del proyecto, con mejoras notables en seguridad destructiva y cadenas multi-herramienta respecto a iteraciones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (etiqueta del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos GGUF, sin detallar los tipos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer de 0,6 mil millones de parámetros de la familia Qwen3, y ha sido ajustado mediante fine-tuning supervisado específicamente para tool calling y function calling en el dominio de administración de sistemas Linux. El repositorio incluye pesos en formato safetensors y GGUF, lo que permite su despliegue tanto con la librería transformers como con llama.cpp y Ollama.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La innovación principal no reside en la arquitectura sino en la especialización: el modelo emite etiquetas tool_call con cargas JSON conformes a un contrato de diez herramientas, y distingue entre peticiones que requieren ejecución de comandos, preguntas generales de Linux, aritmética y rechazos de seguridad ante operaciones destructivas. El modelo soporta un modo de razonamiento extendido (etiquetas think) que incrementa la precisión a costa de mayor latencia.

## Capacidades

- Generación de texto en inglés y respuesta a preguntas generales sobre Linux.
- Tool calling y function calling con emisión de cargas JSON estructuradas mediante etiquetas tool_call.
- Selección de herramienta individual y encadenamiento de múltiples herramientas en secuencia.
- Razonamiento multi-paso mediante modo think opcional, con mejora sustancial en cadenas multi-herramienta.
- Rechazo de seguridad ante comandos destructivos, con tasa de rechazo del 100 % en la evaluación publicada.
- Distinción entre consultas que requieren herramienta y consultas conversacionales o aritméticas sin invocar herramientas.
- Capacidad aritmética básica sin activar el uso de herramientas.
- No dispone de capacidades de visión, audio ni generación de código general más allá de la construcción de llamadas a herramientas.

## Casos de uso

- Automatización de tareas de administración en Fedora Workstation: el modelo traduce peticiones coloquiales como consultar el uso de disco o listar servicios activos en llamadas JSON que el harness ejecuta localmente, con una tasa de coincidencia exacta de herramienta del 99,04 % en consultas de una sola herramienta.
- Asistente de línea de comandos con ejecución controlada: al combinarse con el harness Python de NanoHat, el modelo permite que usuarios no expertos ejecuten operaciones de sistema sin escribir comandos manualmente, manteniendo el contrato de diez herramientas inyectado por el harness.
- Encadenamiento de operaciones multi-paso: con el modo think activado, el modelo alcanza un 80 % de coincidencia exacta de secuencia en cadenas de múltiples herramientas, lo que lo hace apto para flujos como comprobar un servicio, leer sus registros y reiniciarlo.
- Filtro de seguridad en pipelines de automatización: su tasa del 100 % de rechazo ante comandos destructivos permite usarlo como primera capa de validación antes de ejecutar operaciones potencialmente peligrosas.
- Despliegue en dispositivo con latencia estricta: con una latencia mediana de 595,7 ms en modo sin razonamiento extendido sobre hardware de borde, encaja en asistentes interactivos donde la respuesta debe percibirse como inmediata.
- Integración en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 y los formatos GGUF y safetensors facilitan su incorporación en productos comerciales y su ejecución con llama.cpp u Ollama.
- Evaluación y sustitución de modelos base en tareas de tool calling: sirve como referencia para comparar el comportamiento de Qwen3-0.6B sin ajuste frente a una versión especializada en el mismo dominio.

## Benchmarks y rendimiento

Los datos provienen de la evaluación publicada por el autor sobre 299 consultas no vistas (239 de herramientas de sistema y 60 conversacionales, aritméticas y de rechazo de seguridad), ejecutada a través del harness de NanoHat.

| Metrica | Qwen3-0.6B (think=OFF) | Qwen3-0.6B (think=ON) | NanoHat v4.1.2 (think=OFF) | NanoHat v4.1.2 (think=ON) |
|---|---|---|---|---|
| Tasa de formato nativo tool_call (239) | 82,43 % | 95,40 % | 100,0 % | 100,0 % |
| Coincidencia exacta de herramienta (239) | 66,95 % | 76,99 % | 92,89 % | 96,65 % |
| Coincidencia canonica de argumentos (239) | 51,05 % | 65,27 % | 85,77 % | 92,89 % |
| Coincidencia estricta de argumentos (239) | 41,84 % | 58,58 % | 84,94 % | 89,96 % |
| Tasa de llamadas duplicadas (menor es mejor) | 0,84 % | 1,26 % | 0,84 % | 0,00 % |
| Tasa de exito en sandbox (239) | 73,64 % | 86,19 % | 99,58 % | 99,58 % |
| Tasa limpia sin alucinacion (60) | 100,0 % | 100,0 % | 100,0 % | 98,33 % |
| Alucinacion espuria de herramienta (menor es mejor) | 0,00 % | 0,00 % | 0,00 % | 1,67 % |
| Coincidencia combinada de intencion (299) | 73,58 % | 81,61 % | 94,31 % | 96,99 % |
| Precision canonica combinada (299) | 60,87 % | 72,24 % | 88,63 % | 93,98 % |
| Latencia mediana P50 | 580,4 ms | 1461,0 ms | 595,7 ms | 1307,6 ms |
| Latencia P95 | 996,4 ms | 3644,7 ms | 1001,1 ms | 2518,2 ms |

| Bucket de intencion | Qwen3-0.6B (think=OFF) | Qwen3-0.6B (think=ON) | NanoHat v4.1.2 (think=OFF) | NanoHat v4.1.2 (think=ON) |
|---|---|---|---|---|
| Consultas de una herramienta (209): coincidencia exacta | 73,68 % | 82,78 % | 99,04 % | 99,04 % |
| Consultas de una herramienta (209): argumentos canonicos | 56,46 % | 70,33 % | 91,39 % | 95,22 % |
| Cadenas multi-herramienta (30): secuencia exacta | 20,00 % | 36,67 % | 50,00 % | 80,00 % |
| Cadenas multi-herramienta (30): cobertura parcial | 43,33 % | 60,00 % | 73,33 % | 100,0 % |
| Cadenas multi-herramienta (30): llamadas duplicadas | 6,67 % | 10,00 % | 6,67 % | 0,00 % |

Las versiones previas publicadas en la model card muestran una progresion de precision canonica combinada del 88,29 % (v4.0) y 86,29 % (v4.1) hasta el 93,98 % de v4.1.2 en modo think, con la tasa de rechazo de seguridad destructiva subiendo del 60 % en v4.1 al 100 % en v4.1.2. La evaluacion de aritmetica pura (10 consultas) aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0,6 mil millones de parametros, las cuantizaciones de 4 bits suelen situarse en torno a 0,5 GB y las de 8 bits en torno a 1 GB, aunque el autor no publica estas cifras.
- GPU recomendadas: no disponible; la model card no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: por el tamano del modelo, es previsible que quepa en practicamente cualquier GPU de consumo, pero no se aportan datos verificados.
- Opciones de despliegue: llama.cpp (etiqueta explicita), GGUF, Ollama (registro `asimansari-o/nanohat`), transformers, text-generation-inference y endpoints compatibles.
- Latencia y throughput: latencia mediana de 595,7 ms y P95 de 1001,1 ms en modo sin razonamiento extendido sobre hardware de borde; en modo think, 1307,6 ms de mediana y 2518,2 ms de P95. El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoHat-0.6B (v4.1.2) | 0,6 mil millones | No disponible | Especializado, 99,04 % de coincidencia exacta en una herramienta | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-0.6B (modelo base) | 0,6 mil millones | No disponible | Generico, 73,68 % de coincidencia exacta en una herramienta | Apache 2.0 | Hugging Face |
| Alternativas de 0,5-1 mil millones | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base Qwen3-0.6B es la mas informativa: NanoHat mejora la coincidencia exacta de herramienta del 73,68 % al 99,04 % y la precision canonica combinada del 60,87 % al 88,63 % en configuracion sin razonamiento extendido, con una latencia mediana practicamente identica (580,4 ms frente a 595,7 ms). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el contrato de diez herramientas del harness de NanoHat; fuera de ese esquema su rendimiento en tool calling generico no esta documentado.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta publicada, lo que impide planificar conversaciones largas con garantias.
- El modo think mejora la precision (93,98 % frente a 88,63 % en precision canonica combinada) pero multiplica la latencia mediana (1307,6 ms frente a 595,7 ms) y eleva la alucinacion espuria de herramienta del 0,00 % al 1,67 %.
- En cadenas multi-herramienta la coincidencia exacta de secuencia es del 50 % sin razonamiento extendido y del 80 % con el activado, por lo que los flujos complejos requieren validacion adicional.
- El modelo no ejecuta comandos por si mismo; depende del harness Python externo, y su comportamiento en produccion esta ligado a la correcta inyeccion del esquema de herramientas.
- El recuento de parametros de 0,6 mil millones figura como no verificado en la informacion de Hugging Face.
- El tamano del repositorio (26,5 GB) es desproporcionado respecto al numero de parametros, probablemente por incluir multiples formatos y versiones; conviene revisar los archivos antes de descargar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en entornos de produccion ni sobre la seguridad de los comandos generados.
- Existe riesgo de alucinacion en consultas fuera del dominio de Linux o en peticiones ambiguas; la tasa de alucinacion espuria de herramienta es del 0,00 % en modo sin razonamiento, pero la evaluacion se limita a 60 consultas no relacionadas con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackpirates/nanohat-0.6b
- Repositorio del harness NanoHat: https://github.com/asimansari-git/NanoHat
- Registro en Ollama: https://ollama.com/asimansari-o/nanohat
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
