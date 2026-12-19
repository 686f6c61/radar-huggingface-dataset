# Lucasllfs/inkling-2-mini-intelligent-ui

## Resumen

Inkling 2 Mini Intelligent UI es un adaptador LoRA publicado por Lucasllfs sobre el modelo base `thinkingmachines/Inkling-2-Mini` (licencia Apache-2.0). Su proposito es convertir un modelo de chat generico en un modelo de UI generativa: en lugar de responder con texto plano, genera interfaces OpenUI Lang (tarjetas, graficos, tablas y formularios) cuando la peticion se beneficia de una representacion visual. El problema que resuelve es de coste y ergonomia: el prompt de sistema oficial de OpenUI ocupa unos 17.000 tokens por peticion, mientras que este adaptador logra el mismo comportamiento con una linea de sistema de 18 tokens ("OpenUI mode: when an interface helps, answer with an openui-lang block.").

El adaptador se entreno con SFT mediante el framework Halo sobre 12.199 conversaciones del dataset `Lucasllfs/intelligent-ui-data` (carpeta `sft_v1/`), con LoRA r32 y alpha 64 aplicado unicamente a la atencion de texto, una epoca, semilla 42, en una sola GPU H200, y se selecciono el paso 642 de 712 segun una sonda de validacion. La evaluacion se hizo con el adaptador fusionado en los pesos base, lo que produce un checkpoint de aproximadamente 40 GB en disco.

Es relevante porque demuestra que un ajuste fino ligero y de bajo coste puede sustituir un prompt de sistema de decenas de miles de tokens por una instruccion de 18 tokens, manteniendo el rendimiento en tareas generales (IFEval, MMLU-Pro, GSM8K, BFCL) dentro de margenes de 1-3 puntos respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base `thinkingmachines/Inkling-2-Mini`); adaptador LoRA r32, alpha 64, solo en atencion de texto |
| Parametros totales | no disponible (el base no especifica cifra en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor de `--max-model-len` en la receta de servicio vLLM) |
| Tipos de cuantizacion | no disponible (la receta publicada usa pesos sin cuantizar, ~40 GB en disco) |
| Idiomas soportados | en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` + `adapter_config.json`); fusionado en el base para inferencia |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`, revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. El adaptador tiene rango 32 y alpha 64, y se aplica exclusivamente a las capas de atencion de texto, no a las proyecciones MLP ni a otras partes de la red. El entrenamiento se realizo con SFT usando el framework Halo (rama `competition`, commit `71fadc48`), una epoca, semilla 42, en una unica H200. Se selecciono el paso 642 de 712 a partir de una sonda de validacion. La receta concreta es `genui/train/inkling2-mini-genui-sft.yaml`.

Los datos de entrenamiento son 12.199 conversaciones de la carpeta `sft_v1/` del dataset `Lucasllfs/intelligent-ui-data`. El objetivo del ajuste es que el modelo emita bloques `openui-lang` cuando una interfaz resulta util, sin necesidad de incluir el prompt de sistema completo de OpenUI (unas 17.000 tokens por peticion en los elementos de evaluacion). El adaptador se distribuye por separado y se fusiona en los pesos base para inferencia; el repositorio incluye `genui_merge.json` como registro de la fusion y un script (`fetch_artifacts.py`) que descarga el base, pliega el adaptador y verifica los sha256 contra el modelo evaluado.

## Capacidades

- Generacion de interfaces OpenUI Lang (tarjetas, graficos, tablas, formularios) a partir de una linea de sistema de 18 tokens.
- Generacion de texto y razonamiento general, heredados del modelo base.
- Soporte de tool calling y function calling (la receta de vLLM activa `--tool-call-parser inkling` y `--enable-auto-tool-choice`).
- Razonamiento multi-paso con parser de razonamiento (`--reasoning-parser inkling`).
- Capacidades multilingues limitadas a ingles y portugues segun la model card.
- Modo de esfuerzo de razonamiento configurable (la evaluacion usa esfuerzo "low").
- Cache de prefijos habilitada en la receta de servicio (`--enable-prefix-caching`), util para prompts de sistema repetidos.

## Casos de uso

- Asistentes conversacionales con salida visual: el modelo decide cuando una respuesta se beneficia de una tarjeta, tabla o grafico y emite el bloque `openui-lang` correspondiente, que el frontend renderiza con OpenUI. Es adecuado porque el adaptador fue entrenado especificamente para esa decision con una instruccion minima.
- Reduccion de coste de prompt en produccion: sustituir el prompt de sistema oficial de OpenUI (~17.000 tokens por peticion) por la linea de 18 tokens reduce drasticamente el consumo de tokens de entrada y la latencia de prefill en cada llamada.
- Despliegue local o autoalojado de UI generativa: al ser un adaptador Apache-2.0 sobre un base Apache-2.0, puede servirse en infraestructura propia con vLLM y no depende de APIs de terceros.
- Paneles de datos y busqueda: la evaluacion con datos reales de busqueda y paginas (3 semillas) obtiene 0.8194 de UI Score frente a 0.6065 del base con prompt oficial, lo que lo hace adecuado para resumir resultados de busqueda en tablas y tarjetas.
- Agentes con tool calling: la receta de vLLM habilita parser de tool calls y eleccion automatica de herramienta, permitiendo integrar el modelo en flujos de agente que combinan llamadas a herramientas con respuestas visuales.
- Generacion de formularios y componentes interactivos: el entrenamiento cubre familias de componentes (validity, component fit) que permiten emitir formularios y controles cuando la peticion lo requiere.
- Evaluacion comparativa de tecnicas de adaptacion: el repositorio publica recetas, scripts de evaluacion y sha256 de reproduccion, lo que lo hace util como referencia reproducible para investigacion en SFT con LoRA sobre modelos de UI generativa.

## Benchmarks y rendimiento

UI Score (0 a 1), metrica determinista propia del autor (validez, fidelidad numerica, cobertura de hechos, ajuste de componente y uso de UI cuando se espera). Esfuerzo de razonamiento bajo, temperatura 0.8.

| Conjunto de evaluacion | Base, trigger | Base, prompt oficial | Este modelo, trigger |
|---|---|---|---|
| Generator, semillas 0-2 | 0.0598 | 0.7549 | 0.7481 |
| Familias vistas en entrenamiento | 0.0789 | 0.7495 | 0.8003 |
| Familias no vistas en entrenamiento | 0.0000 | 0.7717 | 0.5848 |
| Generator, semilla nueva 20261213 | 0.0606 | 0.7557 | 0.7105 |
| Datos reales de busqueda y pagina, 3 semillas | 0.0000 | 0.6065 | 0.8194 |

Habilidades generales sin el trigger (base frente a este modelo, 3 semillas):

| | IFEval prompt strict | MMLU-Pro (500) | GSM8K (500) | BFCL subset (300) |
|---|---|---|---|---|
| Base | 0.9100 | 0.8273 | 0.9700 | 0.8533 |
| Este modelo | 0.8971 | 0.8160 | 0.9740 | 0.8222 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo fusionado ocupa aproximadamente 40 GB en disco, por lo que se necesita una GPU con al menos esa capacidad en pesos mas margen para KV cache y activaciones. La receta usa `--gpu-memory-utilization 0.92`.
- GPU recomendadas: Blackwell (RTX PRO 6000 o B200) segun la model card, porque la imagen de vLLM indicada no incluye kernels para Hopper.
- Cabe en GPU consumer: no disponible; la receta publicada apunta a GPUs profesionales Blackwell, no a consumer.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai@sha256:a485440c62099c39659a7b723636073ed726dcb41f94cf6326e16af3a1d6f6bc`) con `--reasoning-parser inkling --tool-call-parser inkling --enable-auto-tool-choice --max-model-len 65536 --gpu-memory-utilization 0.92 --enable-prefix-caching`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Intelligent UI (este) | LoRA r32 sobre Inkling-2-Mini | 65.536 | UI generativa con trigger de 18 tokens | apache-2.0 | Hugging Face (adaptador) y release `genui-final` |
| Inkling-2-Mini (base) | no disponible | 65.536 | Chat general | apache-2.0 | Hugging Face |
| Inkling-2-Mini + prompt oficial OpenUI | no disponible | 65.536 | UI generativa con prompt de ~17.000 tokens | apache-2.0 | Uso via prompt de sistema |

## Limitaciones y advertencias

- En los elementos de tipo generator el modelo iguala al base con prompt oficial en conjunto (0.7481 frente a 0.7549), pero queda por debajo en familias de peticiones no vistas en entrenamiento (0.5848 frente a 0.7717), lo que indica menor generalizacion fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion y de fidelidad numerica: el propio UI Score penaliza fidelidad numerica y cobertura de hechos, y el modelo puede emitir interfaces con datos incorrectos si la peticion no los aporta.
- Cobertura linguistica limitada a ingles y portugues; no hay soporte declarado para castellano.
- El adaptador debe fusionarse en los pesos base antes de servir; usar solo el adaptador sin fusion no es el flujo evaluado.
- La receta de despliegue depende de una imagen concreta de vLLM y de GPUs Blackwell; no se garantiza funcionamiento en Hopper con esa imagen.
- Los artefactos anteriores (`Lucasllfs/inkling-2-mini-openui` y `Lucasllfs/inkling-ui-data`) estan deshabilitados en Hugging Face desde el 10 de diciembre de 2026; el adaptador actual es el mismo archivo y esta replicado en el release `genui-final` con `MANIFEST.sha256`.
- Licencia Apache-2.0 en adaptador y base, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado; se trata de una publicacion reciente y poco validada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasllfs/inkling-2-mini-intelligent-ui
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/Lucasllfs/intelligent-ui-data
- Demo y writeup: https://huggingface.co/spaces/Lucasllfs/intelligent-ui
- Codigo: https://github.com/Lucasllfs/halo/tree/ft-inkling-genui/genui
- Mirror / release: https://github.com/Lucasllfs/halo/releases/tag/genui-final
- OpenUI Lang: https://github.com/thesysdev/openui
- Framework Halo: https://github.com/whitecircle/halo
