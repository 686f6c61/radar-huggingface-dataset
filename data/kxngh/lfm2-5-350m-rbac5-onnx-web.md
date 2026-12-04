# Kxngh/LFM2.5-350M-rbac5-ONNX-web

## Resumen

Kxngh/LFM2.5-350M-rbac5-ONNX-web es un ajuste fino del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario Kxngh, orientado a tool calling para un agente de datos basado en roles (RBAC, control de acceso basado en roles). El resultado se distribuye como un grafo ONNX cuantizado a int8 por canal dinamico, preparado para ejecutarse en el navegador mediante onnxruntime-web sobre WebAssembly. El repositorio ocupa 1,6 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

El modelo hereda la arquitectura y el tamano del LFM2.5-350M original de Liquid AI, un modelo compacto de aproximadamente 350 millones de parametros. Su interes practico reside en la combinacion de tres factores: un modelo de muy baja huella computacional, una especializacion concreta en invocacion de herramientas y un formato de despliegue (ONNX + WASM) que permite inferencia local en el cliente sin servidor GPU. Esto lo hace relevante para aplicaciones web que necesitan un agente ligero con acceso controlado a datos.

No se dispone de informacion publica sobre el dataset de ajuste, el numero de tokens de entrenamiento, los idiomas soportados ni resultados de evaluacion. La model card es minima y se limita a declarar la licencia LFM Open License v1.0 y la libreria de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM2.5-350M; detalles no disponibles) |
| Parametros totales | Aproximadamente 350 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 por canal dinamico (grafo ONNX) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | ONNX (onnxruntime-web, WASM) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer compacto de la familia LFM de Liquid AI. Sobre esa base, el autor ha aplicado un ajuste fino supervisado orientado a tool calling en el contexto de un agente de datos con control de acceso por roles. No se especifica en la informacion disponible el volumen de datos de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si el ajuste modifico la ventana de contexto o el tokenizador del modelo original.

La innovacion tecnica destacable no esta en el entrenamiento sino en la distribucion: el modelo se exporta como grafo ONNX con cuantizacion int8 por canal dinamica, lo que reduce el peso y permite ejecucion en CPU mediante onnxruntime-web sobre WebAssembly. Este formato posibilita inferencia en el navegador del cliente sin dependencia de backend, a costa de una latencia mayor que en GPU y de posibles perdidas de precision derivadas de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base de 350 millones de parametros.
- Tool calling / function calling, especialidad declarada del ajuste fino.
- Soporte para un agente de datos con control de acceso basado en roles (RBAC), segun la model card.
- Ejecucion en navegador mediante onnxruntime-web y WebAssembly.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.
- Razonamiento multi-paso y planificacion de agentes: no confirmado en la informacion disponible.

## Casos de uso

- Agente de datos con permisos por rol: el ajuste esta disenado para que el modelo invoque herramientas de consulta respetando el rol del usuario (por ejemplo, limitar consultas segun el perfil), lo que encaja en paneles internos con distintos niveles de acceso.
- Asistente embebido en aplicaciones web: al ejecutarse como ONNX sobre WASM, puede desplegarse en el cliente sin servidor de inferencia, util para productos que requieren privacidad de datos o funcionamiento offline.
- Prototipado rapido de tool calling: sirve como banco de pruebas de bajo coste para validar esquemas de funciones y flujos de agente antes de migrar a modelos mayores.
- Automatizacion de consultas estructuradas: el modelo puede traducir peticiones en lenguaje natural a llamadas a funciones que consultan bases de datos o APIs, con el filtrado de permisos gestionado por el agente.
- Educacion y demos interactivas: su tamano reducido y su formato web facilitan tutoriales y demostraciones de agentes que corren integramente en el navegador.
- Clasificacion y enrutado de peticiones: con 350 millones de parametros puede emplearse para decidir que herramienta o flujo activar ante una consulta, como paso previo a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que el grafo esta pensado para onnxruntime-web sobre CPU. Como referencia, un modelo de 350 millones de parametros en int8 ocupa del orden de 350-400 MB en memoria.
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU via WASM en el navegador.
- Cabe en GPU de consumo: probablemente si se reexporta a otros runtimes, pero no es el caso de uso declarado.
- Opciones de despliegue: onnxruntime-web (WASM) es el soporte oficial; otros runtimes ONNX no estan documentados para este repositorio.
- Latencia y throughput: no disponibles. La inferencia en WASM suele ser sensiblemente mas lenta que en GPU nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kxngh/LFM2.5-350M-rbac5-ONNX-web | ~350M | no disponible | ONNX int8 (WASM) | LFM Open License v1.0 | Tool calling con RBAC, inferencia en navegador |
| LiquidAI/LFM2.5-350M | ~350M | no disponible | safetensors (original) | LFM Open License v1.0 | Modelo base generalista |
| Modelos de ~350M de otras familias | ~350M | variable | varios | variable | Generales; no especializados en tool calling RBAC |

La comparativa se limita al modelo base por falta de datos publicos de alternativas equivalentes en formato web y con la misma especializacion.

## Limitaciones y advertencias

- La model card es minima: no hay informacion sobre datos de entrenamiento, evaluacion ni sesgos, lo que dificulta auditar su comportamiento.
- Un modelo de 350 millones de parametros tiene capacidad limitada de razonamiento y alta propension a alucinaciones en tareas complejas o de conocimiento factual.
- La cuantizacion int8 puede degradar la precision respecto al modelo original, especialmente en la generacion de llamadas a funciones con esquemas estrictos.
- El ajuste esta especializado en un dominio concreto (agente de datos con RBAC); su rendimiento fuera de ese contexto no esta verificado.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse antes de desplegar en produccion; no es una licencia permisiva estandar.
- El repositorio no registra descargas ni validacion de la comunidad; conviene verificar el grafo antes de usarlo.
- La inferencia en WASM puede presentar latencias altas y consumo de memoria variable segun el navegador y el dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kxngh/LFM2.5-350M-rbac5-ONNX-web
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
