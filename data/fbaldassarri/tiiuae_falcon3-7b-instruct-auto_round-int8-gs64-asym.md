# fbaldassarri/tiiuae_Falcon3-7B-Instruct-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo Falcon3-7B-Instruct, publicada por el usuario fbaldassarri bajo el identificador `fbaldassarri/tiiuae_Falcon3-7B-Instruct-auto_round-int8-gs64-asym`. No se trata de un modelo nuevo, sino de una version comprimida del Falcon3-7B-Instruct desarrollado por el Technology Innovation Institute (TII) de Abu Dabi, orientada a reducir el peso en memoria y acelerar la inferencia en hardware Intel (CPU, iGPU Arc y NPU de la serie Core Ultra).

La cuantizacion se ha realizado con Intel AutoRound v0.16.1, un algoritmo de cuantizacion weights-only (WoQ) basado en SignRound, con 8 bits, tamano de grupo 64 y esquema asimetrico. El proceso de calibracion se ejecuto en CPU con 128 muestras, 200 iteraciones y una duracion total de aproximadamente 358 minutos, lo que da una idea del coste computacional del procedimiento.

El modelo base es un transformer causal de tipo Llama (segun el campo `model_type` de la model card) con 7.000 millones de parametros nominales, aunque el repositorio cuantizado declara 2.597.882.880 parametros en sus safetensors, cifra que no cuadra con el tamano nominal y que conviene verificar antes de usarlo. La relevancia de esta publicacion es practica: permite ejecutar un modelo instructivo de 7B en entornos Intel sin GPU dedicada, a cambio de una licencia restrictiva y de una documentacion de rendimiento muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: llama) |
| Parametros totales | 2.597.882.880 (safetensors del repo cuantizado); el modelo base se denomina 7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (AutoRound / SignRound, WoQ) |
| Idiomas soportados | en (ingles) |
| Licencia | other (Falcon Terms and Conditions) |
| Formato de pesos | safetensors, formato auto_round, libreria transformers |
| Version de AutoRound | 0.16.1 |
| dtype de carga | torch.bfloat16 |
| Tamano del repo | 10.2 GB |
| Calibracion | 128 muestras, 200 iteraciones, seqlen 512, batch 4, device CPU |
| Duracion de cuantizacion | 21.512,1 s (358,5 min) |

## Arquitectura y entrenamiento

El modelo base Falcon3-7B-Instruct es un transformer causal con atencion por grupos (GQA) y tokenizador propio de la familia Falcon; la model card del repositorio cuantizado declara `model_type: llama`, lo que indica compatibilidad con la implementacion Llama de transformers. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus ni las fases de alineacion (SFT, RLHF o DPO) del modelo original.

La innovacion tecnica de esta publicacion es la cuantizacion: AutoRound aplica un ajuste de los parametros de redondeo mediante SignSGD sobre bloques, minimizando la perdida de reconstruccion capa a capa. La model card reporta telemetria por bloque (28 bloques) con factores de mejora entre 1,36x y 2,94x respecto al redondeo ingenuo, y una perdida final maxima del orden de 1e-5 en el bloque 27. El resultado es un checkpoint INT8 pensado para `intel-extension-for-pytorch` en CPU e iGPU Arc, y para OpenVINO en NPU.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat integrada (`apply_chat_template`).
- Instrucciones y dialogos multi-turno propios de un modelo instruct.
- Razonamiento basico y respuesta a preguntas, heredados del modelo base.
- Generacion de codigo y matematicas a nivel de modelo de 7B (sin datos especificos publicados).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional en ingles sobre infraestructura Intel sin GPU: el checkpoint INT8 esta calibrado para CPU e iGPU Arc via intel-extension-for-pytorch, por lo que puede desplegarse en servidores sin acelerador dedicado.
- Chatbot de atencion al cliente en ingles: al ser un modelo instruct con plantilla de chat, encaja en flujos de soporte de primer nivel donde el contexto requerido sea moderado.
- Prototipado rapido en portatiles con Core Ultra: la ruta OpenVINO sobre NPU AI Boost permite ejecutar el modelo en local con bajo consumo.
- Generacion asistida de codigo en entornos de desarrollo internos: util para autocompletado y explicacion de fragmentos, siempre que se valide la salida.
- Resumen y reescritura de documentos en ingles: tarea de un solo turno donde la cuantizacion INT8 introducira una degradacion acotada respecto al modelo original.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye la receta completa de replicacion (auto-round-pipeline y llamada directa a AutoRound), lo que lo hace util como referencia metodologica.
- Educacion e investigacion: permite estudiar el efecto de AutoRound con group size 64 y esquema asimetrico sobre un modelo instruct de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, no metricas de calidad de tarea (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM o memoria estimada: el repo pesa 10,2 GB; en INT8 el peso de los parametros ronda los 7-8 GB, por lo que se recomienda al menos 12-16 GB de memoria disponible para inferencia con overhead.
- GPU dedicadas: no es el objetivo del checkpoint; esta pensado para CPU Intel, iGPU Arc y NPU Core Ultra.
- Consumer GPU: cabe en GPUs con 16 GB o mas (por ejemplo RTX 4080/4090), aunque la ruta optimizada es Intel.
- Opciones de despliegue: transformers con intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference segun los tags del repo. vLLM, llama.cpp y Ollama no estan confirmados para este formato auto_round.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Falcon3-7B-Instruct INT8 AutoRound) | 7B nominales (2.597.882.880 en safetensors) | no disponible | INT8 gs64 asimetrica | Falcon Terms | Optimizado para Intel CPU/iGPU/NPU |
| tiiuae/Falcon3-7B-Instruct (original) | 7B | no disponible | bf16/fp16 | Falcon Terms | Referencia de calidad, mayor peso |
| Falcon3-7B-Instruct cuantizado en GGUF (comunidad) | 7B | no disponible | Q4/Q5/Q8 | Falcon Terms | Compatible con llama.cpp/Ollama |
| Llama 3.1 8B Instruct | 8B | 128k | multiples | Llama Community License | Alternativa general con contexto amplio |

La comparacion de rendimiento entre estas opciones no puede realizarse con los datos disponibles.

## Limitaciones y advertencias

- La licencia es "other" (Falcon Terms and Conditions), con posibles restricciones para uso comercial; es imprescindible revisar el enlace de licencia antes de desplegar en produccion.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- La cuantizacion INT8 introduce degradacion respecto al modelo base; no se han publicado metricas que cuantifiquen esa perdida.
- Discrepancia entre los 7B nominales y los 2.597.882.880 parametros declarados en safetensors: conviene verificar la integridad del checkpoint.
- Riesgo de alucinacion inherente a los modelos generativos de esta escala; requiere validacion en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que carece de validacion comunitaria.
- La ruta de inferencia recomendada es Intel (IPEX, OpenVINO); en otras plataformas el rendimiento puede no ser optimo.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-7B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-7B-Instruct
- Licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
