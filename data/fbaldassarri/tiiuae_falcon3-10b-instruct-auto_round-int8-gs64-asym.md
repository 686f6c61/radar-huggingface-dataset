# fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo Falcon3-10B-Instruct, desarrollada originalmente por el Technology Innovation Institute (TII) de Abu Dabi y publicada en el Hub bajo el identificador `fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_round-int8-gs64-asym`. No se trata de un modelo nuevo, sino de un artefacto derivado: una version con pesos cuantizados a 8 bits mediante el algoritmo AutoRound (SignRound) de Intel, con tamano de grupo 64 y esquema asimetrico. El autor de la cuantizacion es el usuario fbaldassarri, no TII.

El objetivo de esta publicacion es ofrecer una variante de Falcon3-10B-Instruct optimizada para inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) a traves de OpenVINO. La cuantizacion se realizo sobre `torch.bfloat16` con calibracion en CPU y 128 muestras, lo que la orienta a despliegues de bajo consumo energetico y entornos sin GPU dedicada.

Conviene senalar una discrepancia relevante: el nombre del repositorio indica "10B", pero el recuento real de parametros en los safetensors es de 3.366.128.640. El modelo base Falcon3-10B-Instruct tiene aproximadamente 10.000 millones de parametros, por lo que este artefacto parece contener solo una parte de los pesos o haber sido podado. Esta ficha documenta los datos disponibles sin asumir equivalencia con el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: llama en la configuracion del artefacto); basado en Falcon3-10B-Instruct |
| Parametros totales | 3.366.128.640 (segun safetensors del repo cuantizado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym: false), WoQ SignRound (AutoRound) |
| Idiomas soportados | en (ingles) |
| Licencia | other (Falcon Terms and Conditions: https://falconllm.tii.ae/falcon-terms-and-conditions.html) |
| Formato de pesos | safetensors (libreria transformers, formato auto_round) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion weights-only (WoQ) del modelo Falcon3-10B-Instruct. La arquitectura subyacente es un transformer causal decoder-only, etiquetado como `llama` en la configuracion del repositorio cuantizado, lo que refleja la compatibilidad de Falcon3 con la implementacion Llama de transformers. La cuantizacion se aplico con Intel AutoRound v0.16.1, usando el algoritmo SignRound con 200 iteraciones de ajuste, 128 muestras de calibracion, longitud de secuencia 512 y batch size 4, todo sobre CPU con `torch.bfloat16` como tipo de carga. El proceso completo duro 31.066 segundos (unas 8,6 horas).

La telemetria de calidad registrada por AutoRound reporta 40 bloques procesados, con una perdida de reconstruccion inicial media de 1e-06 y una perdida final media de 1e-06, con un factor de mejora medio de 1,49 y maximo de 8e-06 en el bloque 39 (el peor bloque, con mejora de 1,33x). Estos valores son indicadores internos de reconstruccion por bloque, no metricas de calidad downstream como MMLU o HumanEval, por lo que no permiten estimar la degradacion real de capacidades. No se dispone de informacion sobre el dataset de entrenamiento original de Falcon3-10B-Instruct, el numero de tokens, ni si hubo RLHF o DPO en el modelo base, ya que la model card proporcionada solo cubre el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat integrada (rol user/assistant) que debe usarse en lugar de prompts de texto plano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Falcon3-10B-Instruct; no se documentan capacidades adicionales especificas del artefacto cuantizado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.
- Inferencia optimizada en hardware Intel: CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost de Core Ultra (via OpenVINO).

## Casos de uso

- Asistente conversacional en ingles sobre CPU: el modelo puede desplegarse en servidores sin GPU usando la ruta intel-extension-for-pytorch, lo que lo hace adecuado para entornos con restricciones de hardware donde se prioriza el coste energetico sobre la latencia.
- Chatbot embebido en portatiles con Intel Core Ultra: la ruta OpenVINO hacia la NPU AI Boost permite ejecutar el modelo en local con bajo consumo, util para asistentes de escritorio o herramientas de productividad sin conexion.
- Prototipado rapido de aplicaciones de texto generativo: el formato auto_round y la compatibilidad con transformers permiten cargar el modelo con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"` sin infraestructura adicional.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta de replicacion completa (version de AutoRound, hiperparametros, condiciones de ejecucion), lo que lo convierte en un caso de estudio para investigadores que comparan INT8 gs64 asimetrico frente a otros esquemas.
- Despliegue en iGPU Arc para inferencia por lotes moderados: la ruta intel-extension-for-pytorch permite aprovechar la GPU integrada en escenarios de oficina o edge donde no hay GPU dedicada.
- Generacion de texto en pipelines de CI/CD para pruebas: al ser un artefacto ligero (13,2 GB en repo) y ejecutable en CPU, puede integrarse en tests automatizados de calidad de cuantizaciones sin necesidad de aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, que no equivale a metricas de calidad downstream (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos INT8 y 3.366.128.640 parametros, el peso de los pesos ronda los 3,4 GB, aunque el repo ocupa 13,2 GB (probablemente por pesos en bf16 adicionales o metadatos).
- GPU recomendadas: no se especifican GPU dedicadas; el artefacto esta orientado a CPU Intel, iGPU Arc e NPU AI Boost de Core Ultra.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; el foco declarado es hardware Intel integrado, no GPU dedicadas NVIDIA o AMD.
- Opciones de despliegue: transformers (ruta principal), intel-extension-for-pytorch (CPU e iGPU Arc), OpenVINO (NPU AI Boost). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La cuantizacion en si tardo 31.066 s en CPU, pero ese dato corresponde al proceso de calibracion, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este artefacto (Falcon3-10B-Instruct INT8 AutoRound) | 3.366.128.640 (segun safetensors) | no disponible | INT8 gs64 asimetrica | Falcon Terms | Inferencia en hardware Intel (CPU, iGPU, NPU) |
| tiiuae/Falcon3-10B-Instruct (base) | ~10B (segun denominacion del modelo base) | no disponible | bf16 original | Falcon Terms | Modelo completo sin cuantizar |
| Otras cuantizaciones de Falcon3-10B-Instruct | no disponible | no disponible | no disponible | Falcon Terms | no disponible |

No se dispone de informacion sobre cuantizaciones alternativas (GPTQ, AWQ, GGUF) de Falcon3-10B-Instruct ni de modelos comparables de la misma categoria con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre del repo indica "10B" pero los safetensors reportan 3.366.128.640 parametros; conviene verificar la integridad del artefacto antes de usarlo en produccion.
- La model card marca `inference: false`, lo que sugiere que el autor no garantiza la inferencia directa con la configuracion por defecto o que el artefacto esta pensado para rutas especificas (intel-extension-for-pytorch, OpenVINO).
- Solo soporta ingles segun el campo `language`; no se documentan capacidades multilingues.
- Licencia "other" con Falcon Terms and Conditions: es imprescindible revisar las condiciones antes de cualquier uso comercial, ya que pueden imponer restricciones adicionales a las de una licencia open source estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion INT8 puede incrementar la degradacion en tareas de razonamiento o generacion de codigo, aunque no se aportan metricas que lo cuantifiquen.
- No hay informacion sobre sesgos conocidos, limitaciones de contexto ni resultados de evaluacion downstream.
- El proceso de cuantizacion se realizo en CPU con 128 muestras de calibracion; la representatividad de ese conjunto para dominios especializados no esta documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Instruct
- Licencia Falcon Terms and Conditions: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
