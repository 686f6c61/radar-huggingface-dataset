# fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-asym`, una cuantizacion de 4 bits del modelo `microsoft/phi-4` realizada por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1. No es un modelo nuevo ni un entrenamiento adicional: es un artefacto derivado que reduce el peso de los pesos originales de Phi-4 a INT4 con cuantizacion asimetrica por grupos de 64, manteniendo la arquitectura y el tokenizador del modelo base. El resultado ocupa aproximadamente 11,5 GB en el repositorio y declara 2.971.571.200 parametros en los safetensors, un dato que no concuerda con el tamano real de Phi-4 (~14.700 millones de parametros) y que conviene tratar con cautela.

El modelo base, Phi-4, es un transformer decoder-only de Microsoft con unos 14.700 millones de parametros, entrenado principalmente con datos sinteticos y curriculo de razonamiento, orientado a matematicas, codigo y dialogo. Esta version cuantizada busca hacer viable su despliegue en hardware mas modesto, con especial enfasis en CPU Intel, iGPU Arc y NPU AI Boost de la serie Core Ultra, segun indica el autor. La licencia MIT del artefacto hereda la del modelo base.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes, el autor no publica benchmarks de calidad tras la cuantizacion y la model card incluye afirmaciones de rendimiento ("2-3X speedup", "slight accuracy drop") sin datos que las respalden. Debe evaluarse como un artefacto experimental de cuantizacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (model_type phi3), basada en microsoft/phi-4 |
| Parametros totales | 2.971.571.200 declarados en safetensors (no concuerda con los ~14.700 M del modelo base; dato a verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Phi-4 soporta 16K tokens, dato no confirmado para este artefacto) |
| Tipos de cuantizacion | INT4, group size 64, asimetrica (sym=false), WoQ con algoritmo AWQ via Intel AutoRound 0.16.1 |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | mit |
| Formato de pesos | safetensors (formato auto_awq), compatible con transformers |
| Tamano del repositorio | 11,5 GB |
| dtype de carga para calibracion | torch.bfloat16 |
| Dispositivo de calibracion | cpu |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: aplica cuantizacion weights-only (WoQ) sobre `microsoft/phi-4` con el algoritmo AWQ implementado en Intel AutoRound v0.16.1. La calibracion se realizo sobre CPU con 64 muestras, 200 iteraciones de SignSGD, secuencia de 256 tokens y batch de 2, partiendo de pesos en bfloat16. El proceso duro 42.554,9 segundos (unas 709 minutos) y finalizo el 30 de noviembre de 2026 segun los metadatos del autor. La configuracion resultante es INT4 con grupos de 64 y cuantizacion asimetrica, lo que en la practica implica un factor de compresion cercano a 4x respecto a los pesos originales en bfloat16.

La model card incluye telemetria de perdida de reconstruccion por bloque (40 bloques). La perdida media final es de 2,1e-05, con un maximo de 1,13e-04 en el bloque 39, que muestra una degradacion aproximadamente 23 veces superior a la mediana y una mejora de solo 1,46x frente al round-to-nearest. El autor reconoce que ese bloque esta "notablemente mas degradado" aunque lo considera aceptable para la mayoria de usos. La mejora media por SignSGD es de 11,12x, lo que indica que el ajuste de escalas aporta valor, pero no elimina la perdida de calidad intrinseca de la cuantizacion a 4 bits.

No hay informacion sobre datos de entrenamiento del modelo base en la informacion proporcionada, ni sobre si esta cuantizacion se valido con evaluaciones downstream (perplejidad, MMLU, HumanEval u otras).

## Capacidades

- Generacion de texto conversacional en ingles, usando la plantilla de chat integrada del modelo base (rol user/assistant).
- Razonamiento matematico y resolucion de problemas, heredado de Phi-4 (no verificado tras la cuantizacion).
- Generacion de codigo, con soporte para lenguajes habituales segun el modelo base (no verificado en esta version).
- Instrucciones y dialogo multi-turno, siempre que se respete el chat template.
- Tool calling y function calling: no confirmado en la informacion proporcionada para este artefacto.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas a ingles segun los metadatos del repositorio.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en CPU Intel con intel-extension-for-pytorch: el autor indica que esta version esta pensada para inferencia en CPU Intel, lo que permite ejecutar Phi-4 en servidores sin GPU dedicada, a costa de mayor latencia.
- Inferencia en iGPU Intel Arc: la model card menciona soporte via intel-extension-for-pytorch para GPUs integradas Arc (por ejemplo Core Ultra 185H), util para prototipos en portatiles.
- Inferencia en NPU Intel AI Boost: el autor declara compatibilidad con OpenVINO en NPUs de la serie Core Ultra, adecuado para asistentes locales de baja potencia.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene la plantilla de chat de Phi-4 y puede usarse para validar flujos de dialogo antes de pasar a una version de mayor precision.
- Generacion de codigo en entornos con VRAM limitada: al ocupar aproximadamente 11,5 GB en disco y permitir carga en 4 bits, puede caber en GPUs de consumo con 8-12 GB, aunque la calidad tras la cuantizacion no esta validada.
- Educacion y experimentacion con cuantizacion: el repositorio documenta la receta exacta (AutoRound, hiperparametros, versiones) y permite reproducir el proceso, lo que lo hace util como material didactico sobre WoQ.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como punto de referencia INT4-G64 asimetrico frente a otras variantes (GPTQ, AWQ simetrico, GGUF) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, no evaluaciones de calidad downstream (MMLU, GSM8K, HumanEval, perplejidad, etc.). Las afirmaciones de "2-3X speedup" y "slight accuracy drop" no van acompanadas de mediciones reproducibles en el material consultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de ~14.700 M de parametros en INT4 con grupos de 64 ocupa del orden de 9-10 GB de pesos, mas overhead de activaciones y cache KV; el repositorio declara 11,5 GB en disco.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs con 16-24 GB (RTX 4090, A100 40 GB, L40S) sin problemas; en GPUs de 8-12 GB requeriria offload o contextos cortos.
- Hardware objetivo declarado: CPU Intel, iGPU Intel Arc y NPU Intel AI Boost (Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 16 GB; en 8-12 GB solo con cuantizacion adicional o contextos reducidos, no verificado.
- Opciones de despliegue: transformers (formato auto_awq), text-generation-inference segun tags, y las rutas Intel (IPEX, OpenVINO). No se menciona soporte GGUF/llama.cpp ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor afirma "2-3X speedup" sin datos de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-asym | 2.971.571.200 declarados (base ~14.700 M) | no disponible | INT4 G64 asimetrica (AWQ/AutoRound) | MIT | Hugging Face, 0 descargas |
| microsoft/phi-4 (base) | ~14.700 M | 16K (segun model card oficial, no verificada aqui) | bfloat16 | MIT | Hugging Face, ampliamente usado |
| Otras cuantizaciones INT4 de Phi-4 (GPTQ, AWQ simetrico, GGUF) | ~14.700 M | variable | INT4 | MIT | Multiples repositorios de la comunidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El recuento de parametros declarado (2.971.571.200) no concuerda con el tamano real del modelo base Phi-4 (~14.700 M), lo que sugiere un error en los metadatos o en el empaquetado de los safetensors. Verificar antes de confiar en el artefacto.
- No hay evaluaciones de calidad posteriores a la cuantizacion: se desconoce la degradacion real en matematicas, codigo y razonamiento. El bloque 39 presenta una perdida de reconstruccion ~23x superior a la mediana.
- El repositorio tiene cero descargas y cero likes, y el autor no es el desarrollador original del modelo base; no hay validacion externa de la calidad del artefacto.
- Idioma limitado a ingles segun los metadatos; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente al modelo base, potencialmente agravado por la cuantizacion a 4 bits.
- La licencia MIT del artefacto hereda la del modelo base; conviene revisar el enlace de licencia de microsoft/phi-4 para confirmar condiciones de uso comercial.
- La model card incluye afirmaciones de rendimiento ("2-3X speedup") sin mediciones reproducibles; no deben tomarse como garantia.
- El soporte esta orientado a hardware Intel (CPU, Arc, NPU); en otras plataformas el rendimiento puede diferir y no esta documentado.
- No se confirma soporte de tool calling, agentes ni contexto largo en esta version cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-asym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de reproduccion citado por el autor: https://git.epicdynamic.com/auto-round-pipeline
