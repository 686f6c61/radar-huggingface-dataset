# HadrianLabs/DeepSeek-V4.1-Flash-1214-Aether

## Resumen

DeepSeek-V4.1-Flash-1214-Aether es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por HadrianLabs el 29 de diciembre de 2026. El modelo base original ocupa 510 GB; esta version lo reduce un 61 % hasta 199,4 GB (185,72 GiB) en un unico fichero que integra los pesos, la tabla de busqueda (lookup table), el drafter de decodificacion especulativa y el codificador de imagen. La arquitectura del modelo base es de tipo mixture-of-experts (MoE) con soporte de vision (pipeline image-text-to-text).

El objetivo es ejecutar un modelo de la familia DeepSeek V4.1 Flash en hardware de consumo: una sola GPU RTX 50-series o RTX PRO Blackwell con 16 GB de VRAM, 64 GB de RAM de sistema y 200 GB de SSD rapido. En una RTX 5060 Ti de 16 GB genera entre 18 y 20 tokens por segundo. La perdida de calidad frente al original es de 1,9 puntos porcentuales en la bateria agregada de pruebas (91,3 % frente a 93,2 %), con matematicas y uso de herramientas sin perdida apreciable y mayores caidas en ciencia y conocimiento general.

Es relevante porque permite desplegar localmente un modelo con modo de razonamiento configurable (`reasoning_effort` con valores `low`, `high` y `max`), capacidades de vision, tool calling y decodificacion especulativa, algo que hasta ahora requeria hardware de centro de datos. La contrapartida principal es que solo funciona con el motor Aether (fork de Basalt), no con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) del modelo base DeepSeek-V4.1-Flash-1214, con decodificacion especulativa y codificador de imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero la model card no publica el numero) |
| Longitud de contexto | 8.192 tokens por defecto; hasta 32.768 con `--max-context` |
| Tipos de cuantizacion | Cuantizacion propietaria en formato Aether (fichero unico de 199,41 GB / 185,72 GiB); no se detalla el esquema numerico |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.aether` (formato propio del motor Aether; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del DeepSeek-V4.1-Flash-1214 de DeepSeek, identificado en la model card como modelo base con relacion `quantized`. La arquitectura del base es mixture-of-experts, segun las etiquetas del repositorio. El fichero Aether empaqueta en un solo contenedor los pesos cuantizados, una tabla de busqueda, un drafter para decodificacion especulativa y el codificador de imagen, lo que permite inferencia multimodal (image-text-to-text) con aceleracion especulativa en una unica GPU de 16 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO: la model card del cuantizador no lo documenta. La innovacion tecnica destacable de esta release es el propio proceso de cuantizacion y empaquetado: reduce el modelo un 61 % (de 510 GB a 199,4 GB) manteniendo una perdida agregada de 1,9 puntos porcentuales, e incluye de serie el drafter especulativo y el encoder de vision en el mismo fichero. El modo de razonamiento se controla mediante el parametro `reasoning_effort` (`low`, `high`, `max`); los benchmarks publicados se evaluaron con `low`.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" configurable via `reasoning_effort` (`low`, `high`, `max`); la model card menciona etiquetas think.
- Razonamiento cientifico y matematico de alto nivel (GPQA Diamond 88,4 %, MATH-500 97,4 % en modo `low`).
- Conocimiento general y respuesta a preguntas (MMLU-Pro 84,9 % en `low`).
- Seguimiento de instrucciones estricto (IFEval strict 94,6 % en `low`).
- Tool calling y salida estructurada JSON (97,5 % en la evaluacion interna de 40 casos).
- Capacidades de vision: pipeline image-text-to-text, con el codificador de imagen incluido en el fichero; se activa con `aether start` o con `--vision dynamic` en `aether serve`.
- Decodificacion especulativa integrada mediante drafter incluido en el fichero.
- Multilingue limitado a ingles y chino.
- Soporte de peticiones concurrentes en servidor mediante `--max-running` (por ejemplo, `--max-running 4`).

## Casos de uso

- Asistente local de razonamiento cientifico: con 88,4 % en GPQA Diamond y 97,4 % en MATH-500, puede resolver problemas de fisica, quimica y matematicas de nivel avanzado en una maquina de escritorio con una RTX 5060 Ti de 16 GB, sin depender de APIs externas.
- Automatizacion de agentes con tool calling: el 97,5 % en la evaluacion de JSON y llamadas a herramientas permite integrarlo como planificador en flujos de agentes que invocan APIs, con salida estructurada fiable.
- Procesamiento de documentos con imagenes: al incluir codificador de imagen, puede extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas, usando `--vision dynamic` en modo servidor.
- Desarrollo asistido con privacidad de datos: al ejecutarse en local y con licencia MIT, es adecuado para entornos donde el codigo o los datos no pueden salir de la red corporativa, con generacion a 18-20 tokens/s en una sola GPU de consumo.
- Servidor de inferencia para equipos pequenos: con `--max-running 4` y hasta 32.768 tokens de contexto, puede atender varias peticiones concurrentes en un equipo con 64 GB de RAM o mas y varias GPUs (37-42 tokens/s con tres RTX 5060 Ti).
- Evaluacion e investigacion de cuantizacion: el par modelo original (510 GB) y esta version (199,4 GB) con resultados publicados y p-valores permite estudiar el impacto de la cuantizacion en tareas de razonamiento.
- Prototipado de asistentes bilingues ingles-chino: el soporte nativo de ambos idiomas cubre casos de atencion al cliente o traduccion tecnica en esos dos idiomas.

## Benchmarks y rendimiento

Datos declarados por el autor (todos en modo `reasoning_effort=low`, no verificados de forma independiente):

| Prueba | Aether (este fichero) | Original DeepSeek-V4.1-Flash-1214 | p |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 88,4 % (175 aciertos) | 91,9 % (182) | 0,065 |
| MATH-500 (n=500) | 97,4 % (487) | 97,4 % (487) | 1,000 |
| MMLU-Pro, 50 por materia (n=700) | 84,9 % (594) | 87,7 % (614) | 0,004 |
| IFEval, strict (n=541) | 94,6 % (512) | 96,5 % (522) | 0,041 |
| JSON y llamadas a herramientas (n=40) | 97,5 % (39) | 97,5 % (39) | 1,000 |
| Todas juntas (n=1.979) | 91,3 % (1.807) | 93,2 % (1.844) | 0,0001 |

Rendimiento de inferencia medido por el autor en Windows 11, Ryzen 9 9900X y 96 GB de RAM:

| Configuracion | Tokens por segundo |
|---|---:|
| 1 x RTX 5060 Ti 16 GB | 18-20 |
| 3 x RTX 5060 Ti 16 GB | 37-42 |

Latencia de lectura de prompt en una RTX 5060 Ti 16 GB:

| Longitud del prompt | Aether v1.2.1 | Aether v1.2.2 |
|---|---:|---:|
| 1.000 tokens | 14 s | 7 s |
| 4.000 tokens | 19 s | 9 s |
| 16.000 tokens | 51 s | 24 s |

## Requisitos de hardware

- VRAM: minimo 16 GB en una GPU RTX 50-series o RTX PRO Blackwell. El fichero completo ocupa 199,41 GB en SSD, por lo que gran parte de los pesos se lee del disco bajo demanda; mas RAM de sistema reduce la lectura desde SSD y acelera la inferencia.
- Memoria de sistema: 64 GB o mas, con unos 45 GB libres; el autor probo con 96 GB.
- Almacenamiento: 200 GB de espacio en un SSD rapido.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada, 18-20 tokens/s); configuraciones multi-GPU como 3 x RTX 5060 Ti 16 GB (37-42 tokens/s, con `--gpu 0,1 --gpu-mode peer`). No se soportan GPUs sin capacidades Blackwell segun la model card.
- Opciones de despliegue: exclusivamente el motor Aether (fork de Basalt), version v1.2.1 o superior, recomendada v1.2.2. No funciona en llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: generacion de 18-20 tokens/s en una RTX 5060 Ti 16 GB; lectura de prompt entre 7 s (1.000 tokens) y 24 s (16.000 tokens) con v1.2.2 en una sola GPU.
- Modo servidor: `aether serve DeepSeek-V4.1-Flash-1214.aether --gpu 0 --max-context 32768`, con opciones `--max-running 4` y `--vision dynamic`.

## Comparativa con modelos similares

| Modelo | Fichero | Contexto | Calidad agregada (bateria del autor) | Licencia | Motor compatible |
|---|---:|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1214-Aether (este) | 199,4 GB | 8.192 por defecto; 32.768 con `--max-context` | 91,3 % | MIT | Aether v1.2.1+ |
| DeepSeek-V4.1-Flash-1214 original | 510 GB | no disponible | 93,2 % | MIT (heredada del base) | no disponible |
| Otros modelos de 16 GB | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico punto de comparacion documentado es el modelo base original: la version Aether pierde 1,9 puntos porcentuales agregados a cambio de reducir el tamano un 61 % y hacer viable la ejecucion en 16 GB de VRAM. No se proporcionan datos de model-index del modelo original mas alla de los aqui recogidos, y no se citan otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El fichero solo funciona en el motor Aether (v1.2.1+); con v1.2.2 la lectura de prompts es aproximadamente el doble de rapida. En Windows, la version v1.2.0 puede bloquearse al cargar si el monitor no esta conectado a la GPU.
- Requiere hardware Blackwell (RTX 50-series o RTX PRO) con 16 GB de VRAM como minimo; no es ejecutable en GPUs anteriores ni en CPU.
- El contexto por defecto es de 8.192 tokens; sin `--max-context` las conversaciones se truncan a esa longitud. El maximo documentado es 32.768.
- La perdida de calidad respecto al original es estadisticamente significativa en el agregado (p=0,0001), en MMLU-Pro (p=0,004) e IFEval (p=0,041); ciencia y conocimiento general son las areas mas afectadas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; se evaluaron solo con `reasoning_effort=low`, sin datos de `high` o `max`.
- Idiomas soportados limitados a ingles y chino; no se garantiza rendimiento en castellano.
- Riesgo de alucinacion no documentado en la model card; al ser un modelo cuantizado de forma agresiva, la perdida de precision puede afectar a tareas de conocimiento factual.
- La licencia MIT permite uso comercial, pero el modelo es derivado del modelo base de DeepSeek; conviene verificar que las condiciones del base no impongan restricciones adicionales no reflejadas en el repositorio.
- La lectura de prompts largos en una sola GPU es lenta (24 s para 16.000 tokens con v1.2.2) porque parte de los pesos se lee del SSD en cada peticion.
- No se documentan parametros totales, parametros activos, composicion del dataset ni proceso de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/DeepSeek-V4.1-Flash-1214-Aether
- Motor Aether: https://github.com/hadrian-labs/aether
- Basalt (motor del que deriva Aether): https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Script de instalacion Windows: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Script de instalacion Linux: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
