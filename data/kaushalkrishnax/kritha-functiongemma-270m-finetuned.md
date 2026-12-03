# kaushalkrishnax/kritha-functiongemma-270m-finetuned

## Resumen

Kritha FunctionGemma 270M Finetuned es un ajuste fino supervisado del modelo `google/functiongemma-270m-it`, desarrollado por el usuario kaushalkrishnax como enrutador local de acciones (action router) para Kritha, un asistente de IA open source que se ejecuta en dispositivo (movil, escritorio y runtimes edge). El modelo no es un asistente conversacional generalista: su tarea es seleccionar, en un solo turno y con baja latencia, la herramienta adecuada entre 80 herramientas de sistema, aplicacion, dispositivo y asistente, y extraer los argumentos estructurados en formato de function call, incluyendo el rechazo explicito cuando no procede invocar ninguna herramienta.

Se apoya en la arquitectura Gemma 3 text decoder con la plantilla de chat de FunctionGemma para tool calling, y cuenta con 268.098.176 parametros totales segun los pesos en safetensors. El ajuste se realizo durante 8 epocas sobre el dataset `kaushalkrishnax/kritha-functiongemma-80tools-dataset` (1.416 filas con recuperacion Top-8 de herramientas candidatas por consulta), alcanzando una precision de validacion en seleccion de herramienta de aproximadamente el 96,0 %.

Su relevancia actual reside en el despliegue en dispositivo: el repositorio incluye un bundle cuantizado INT8 en formato LiteRT-LM de 277,92 MB con longitudes de prefill de 256 y 1024 y cache KV de 2048, pensado para ejecutarse localmente en moviles y escritorio sin depender de la nube. Es, por tanto, una pieza de infraestructura para asistentes on-device mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text decoder con plantilla de chat de tool calling de FunctionGemma |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como limite formal; el bundle LiteRT-LM usa cache KV de 2048 y firmas de prefill de 256 y 1024 tokens |
| Tipos de cuantizacion | INT8 `dynamic_wi8_afp32` en LiteRT-LM; pesos completos en safetensors (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (PyTorch/Transformers) y `model.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un decoder transformer de la familia Gemma 3 orientado a texto y especializado en function calling mediante una plantilla de chat propia (`chat_template.jinja`) que serializa las definiciones de herramientas y produce llamadas en el formato `<start_function_call>call:<nombre>{...}<end_function_call>`. Sobre esa base se aplico un ajuste fino supervisado (SFT) de 8 epocas con el dataset Kritha de 80 herramientas, en el que cada consulta se empareja con las 8 herramientas candidatas recuperadas por el sistema, de modo que el modelo aprende a discriminar entre candidatos plausibles y a emitir el rechazo cuando ninguna aplica. No se documentan fases de RLHF ni DPO, ni el volumen total de tokens de entrenamiento.

La innovacion practica no esta en la arquitectura sino en el empaquetado: el checkpoint se compila a un bundle LiteRT-LM cuantizado INT8 con firmas de prefill precompiladas (256 y 1024 tokens) y cache KV de 2048, acompanado de un `release_manifest.json` con tamanos y checksums SHA-256 para la descarga del artefacto en dispositivos. El flujo de inferencia previsto es de un solo turno con `do_sample=False` y `max_new_tokens=96`, es decir, decodificacion determinista y acotada para minimizar latencia.

## Capacidades

- Seleccion de herramienta en un solo turno entre 80 herramientas de sistema, aplicacion, dispositivo y asistente.
- Extraccion de argumentos estructurados en el formato de function call de FunctionGemma.
- Rechazo negativo: capacidad de no emitir ninguna llamada cuando la consulta no requiere herramienta, con fallback al LLM asistente principal.
- Function calling / tool calling nativo mediante plantilla de chat dedicada.
- Despliegue on-device mediante LiteRT-LM en movil, escritorio y runtimes edge.
- Inferencia determinista y de baja latencia con presupuesto de salida acotado (96 tokens nuevos).
- No se documentan capacidades de vision, audio, razonamiento multi-paso ni agentes autonomos; el modelo esta disenado como router de un solo paso.

## Casos de uso

- Enrutador de acciones en asistentes moviles: el modelo recibe la consulta del usuario y las 8 herramientas candidatas recuperadas, y devuelve la llamada con argumentos; su tamano de 270M y su bundle INT8 de 278 MB permiten ejecutarlo localmente en el telefono sin coste de red.
- Control de dispositivos por voz o texto: acciones como encender la linterna, ajustar brillo o activar modo avion se resuelven con una unica llamada estructurada y determinista, adecuada para interfaces de baja latencia.
- Automatizacion de escritorio: integracion en asistentes de escritorio que necesitan invocar herramientas del sistema operativo o de aplicaciones instaladas, con el bundle LiteRT-LM como runtime embebido.
- Prefiltrado antes de un LLM mayor: dado que el modelo rechaza explicitamente cuando no hay herramienta aplicable, puede actuar como primera etapa que descarta consultas conversacionales y deriva solo las accionables al modelo principal, reduciendo coste y latencia.
- Asistentes de IA en edge sin conectividad: en entornos con red intermitente o requisitos de privacidad, el router se ejecuta en el dispositivo y evita enviar la consulta ni los esquemas de herramientas a un servidor.
- Investigacion en tool calling de bajo coste: el dataset de 1.416 filas y el checkpoint permiten reproducir y extender experimentos de seleccion de herramienta con recuperacion Top-8 en un modelo pequeno, como linea base frente a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Precision de seleccion de herramienta en validacion | ~96,0 % | Tras 8 epocas de SFT, segun la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL u otros) en la informacion disponible. La unica metrica reportada es la precision de validacion en seleccion de herramienta declarada por el autor, sin detalle del conjunto de validacion ni de la metodologia de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: en torno a 0,5-1 GB para pesos en fp16/bf16 (268M parametros), mas overhead de activaciones y cache KV; no se publica una cifra oficial.
- Bundle on-device: `model.litertlm` INT8 de 277,92 MB, disenado para ejecutarse en moviles y escritorio mediante LiteRT-LM.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente (RTX 3060 o superior) es sobradamente suficiente para la version Transformers, y el caso de uso principal es CPU/NPU en dispositivo.
- Cabe en GPU consumer: si, con margen amplio, en cualquier GPU con al menos 2 GB de VRAM para la version safetensors en fp16.
- Opciones de despliegue: Transformers (referencia de la model card), LiteRT-LM para movil y escritorio; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints, aunque no se documenta configuracion especifica. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles como cifras medidas; el diseno apunta a baja latencia por el tamano del modelo, la decodificacion determinista y el limite de 96 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kritha FunctionGemma 270M Finetuned | 268.098.176 | no disponible (cache KV 2048 en LiteRT-LM) | Router de herramientas, 80 tools, on-device | Gemma Terms of Use | Hugging Face, 138 descargas |
| google/functiongemma-270m-it | ~270M | no disponible en la informacion | Function calling generalista | Gemma Terms of Use | Hugging Face (modelo base) |
| Alternativas de mayor tamano para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra su modelo base: Kritha anade el ajuste sobre 80 herramientas concretas, el rechazo negativo y el bundle LiteRT-LM cuantizado, a costa de especializarse y perder generalidad fuera de ese catalogo. No se dispone de datos de benchmarks comparativos frente al modelo base ni frente a otros routers de herramientas.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para 80 herramientas concretas; su comportamiento fuera de ese catalogo no esta caracterizado y probablemente degrade.
- Dependencia del recuperador: el rendimiento depende de que el sistema de recuperacion Top-8 incluya la herramienta correcta; un fallo en la recuperacion se traduce en un fallo del modelo.
- Presupuesto de contexto: la guia de despliegue recomienda mantener el prompt de desarrollador, los esquemas de las 8 herramientas y la consulta dentro de 1024 tokens para coincidir con la firma de prefill precompilada.
- Evaluacion limitada: la unica metrica publicada (~96,0 %) procede del autor, sin detalle del conjunto de validacion ni evaluacion independiente; no hay benchmarks estandar.
- Idiomas: no se declaran idiomas soportados; no hay garantia de comportamiento multilingue.
- Alucinacion de llamadas: como todo modelo generativo, puede emitir nombres de herramienta o argumentos no presentes en los esquemas; es necesario validar y parsear la salida antes de despachar la accion.
- Sesgos: no se documenta analisis de sesgos en la model card.
- Licencia: hereda los Gemma Terms of Use del modelo base, con las restricciones de uso comercial que estos imponen; debe revisarse antes de un despliegue en produccion.
- Madurez: 138 descargas y 0 likes en el momento de la consulta, con actualizacion reciente; no hay evidencia de uso en produccion a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaushalkrishnax/kritha-functiongemma-270m-finetuned
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kaushalkrishnax/kritha-functiongemma-80tools-dataset
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
