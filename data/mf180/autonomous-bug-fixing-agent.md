# MF180/autonomous-bug-fixing-agent

## Resumen

MF180/autonomous-bug-fixing-agent es un agente autonomo de correccion de errores en Python publicado por el usuario MF180 en Hugging Face, distribuido como repositorio de tipo `smolagents` y no como un modelo de pesos. No es, por tanto, un modelo de lenguaje entrenado con parametros propios: es una aplicacion de agente que orquesta modelos LLM de terceros (Groq, Amazon Bedrock y Hugging Face Inference Router) para detectar, diagnosticar y proponer parches sobre codigo Python con errores.

El proyecto resuelve el problema de automatizar el ciclo de depuracion: recibe un fallo, ejecuta el codigo en un entorno aislado (sandbox), itera sobre hipotesis de causa raiz y genera un parche candidato, con un punto de aprobacion humana (Human-in-the-Loop) antes de aplicar cambios. Soporta dos frameworks de orquestacion, LangGraph y smolagents, lo que permite integrarlo tanto en grafos de estado complejos como en pipelines ligeros de agentes.

Su relevancia actual es la de un ejemplo practico de arquitectura de agente para ingenieria de software, con despliegue de referencia sobre AWS Free Tier (12 servicios, incluidos EC2, Lambda, DynamoDB, S3, CloudFront, SNS, Polly, CloudWatch, RDS, SSM, IAM y Budgets) y un dataset propio de benchmarks de evaluacion. La ficha se centra en describir el agente; los datos de arquitectura, parametros y contexto no aplican porque el artefacto no contiene un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: agente orquestado sobre LLMs externos (LangGraph y smolagents); no incluye pesos de modelo |
| Parametros totales | No disponible (no es un modelo de parametros propios) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del LLM subyacente elegido en Groq, Amazon Bedrock o HF Inference Router) |
| Tipos de cuantizacion | No disponible (depende del proveedor de inferencia) |
| Idiomas soportados | No disponible; la documentacion y las tareas descritas son en ingles y el dominio es codigo Python |
| Licencia | MIT |
| Formato de pesos | No aplica: repositorio de codigo y configuracion (libreria `smolagents`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un sistema de agentes. La orquestacion se puede realizar con LangGraph (grafo de estados con nodos de planificacion, ejecucion y verificacion) o con Hugging Face smolagents (agentes basados en herramientas). El enrutado de LLM es multi-nube: Groq para inferencia de baja latencia, Amazon Bedrock para modelos gestionados en AWS y Hugging Face Inference Router como alternativa. La ejecucion del codigo se realiza en un sandbox aislado, y el flujo incorpora aprobacion humana antes de aplicar parches.

No hay datos de entrenamiento, tokens procesados, dataset de preentrenamiento ni fases de RLHF o DPO, porque el agente no entrena modelos propios. La innovacion tecnica destacable es la combinacion de orquestacion dual (LangGraph y smolagents), enrutado multi-proveedor con conmutacion entre nubes y un stack de despliegue de referencia sobre AWS Free Tier con 12 servicios. El autor publica ademas un dataset de benchmarks (`MF180/bugfix-agent-benchmarks`) para evaluar el comportamiento del agente en tareas de correccion de bugs.

## Capacidades

- Deteccion y diagnostico de errores en codigo Python dentro de un flujo autonomo.
- Generacion de parches candidatos y verificacion en sandbox aislado.
- Orquestacion multi-paso con LangGraph y con smolagents.
- Enrutado de LLM entre Groq, Amazon Bedrock y Hugging Face Inference Router.
- Human-in-the-Loop: aprobacion humana antes de aplicar cambios.
- Ejecucion de codigo en entorno aislado para validar hipotesis y parches.
- Integracion con servicios AWS del stack de referencia (EC2, Lambda, DynamoDB, S3, CloudFront, SNS, Polly, CloudWatch, RDS, SSM, IAM, Budgets).
- Soporte de tool calling y uso de herramientas a traves de los frameworks de agentes.
- Capacidades multilingues: no disponibles de forma explicita; el dominio es Python y la documentacion esta en ingles.

## Casos de uso

- Triaje automatico de incidencias en produccion: el agente recibe un traceback o un fallo de test, ejecuta el codigo en sandbox, aisla la causa raiz y propone un parche que un ingeniero revisa antes de aplicarlo.
- Correccion de tests fallidos en CI/CD: se integra como paso previo al merge, ejecuta la suite, identifica el test roto y genera un cambio candidato con aprobacion humana.
- Mantenimiento de repositorios heredados: ante errores recurrentes en codigo Python sin cobertura, el agente reproduce el fallo, localiza la funcion afectada y sugiere la correccion.
- Asistente de guardia (on-call): conectado a alertas de CloudWatch y SNS, el agente arranca el diagnostico automaticamente y entrega un informe con hipotesis y parche propuesto.
- Evaluacion de agentes de codigo: el dataset `bugfix-agent-benchmarks` permite medir tasas de exito de distintos LLM y estrategias de orquestacion sobre tareas de correccion de bugs.
- Despliegue de referencia en AWS: el stack de 12 servicios sirve como plantilla para montar un agente de depuracion con HTTPS via CloudFront, persistencia en DynamoDB y RDS, y control de costes con Budgets.
- Prototipado rapido con smolagents: al estar empaquetado como libreria `smolagents`, se puede instalar y ejecutar en local para experimentar con distintos proveedores de LLM sin reescribir el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia un dataset propio (`MF180/bugfix-agent-benchmarks`) para evaluar el agente, pero no se incluyen metricas numericas en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM: no aplica para el agente en si; la inferencia la realizan los LLM remotos de Groq, Amazon Bedrock o HF Inference Router. Los requisitos de VRAM dependen del modelo subyacente elegido y no estan documentados.
- GPU recomendadas: no disponibles; el agente puede ejecutarse en CPU porque delega la inferencia en la nube.
- GPU de consumo: no aplica al agente; solo relevante si se sustituye el enrutado remoto por un modelo local, caso no documentado.
- Opciones de despliegue: ejecucion local del codigo Python con `smolagents` o LangGraph; despliegue de referencia en AWS Free Tier (EC2, Lambda, CloudFront, S3, DynamoDB, RDS, SNS, Polly, CloudWatch, SSM, IAM, Budgets).
- Latencia y throughput: no disponibles; dependen del proveedor de LLM y de la red.

## Comparativa con modelos similares

| Aspecto | MF180/autonomous-bug-fixing-agent | Agentes de codigo genericos (p. ej. SWE-agent) | Frameworks de agentes (LangGraph, smolagents) |
|---|---|---|---|
| Tipo de artefacto | Agente de correccion de bugs empaquetado | Agente de investigacion de codigo | Framework de orquestacion |
| Parametros propios | No aplica | No aplica | No aplica |
| Contexto | Depende del LLM subyacente | Depende del LLM subyacente | Depende del LLM subyacente |
| Licencia | MIT | Variable segun proyecto | MIT (smolagents) |
| Enrutado multi-LLM | Si (Groq, Bedrock, HF Router) | No documentado | Si, via configuracion |
| Human-in-the-Loop | Si | Variable | Si, por diseno |
| Despliegue AWS de referencia | Si (12 servicios) | No documentado | No documentado |
| Benchmarks publicados | Dataset propio, sin metricas en la ficha | Si, en literatura | No aplica |

La comparativa con proyectos concretos no esta disponible en la informacion proporcionada; las filas de alternativas se basan en caracteristicas generales conocidas de la categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene pesos, parametros ni contexto propios; su rendimiento depende por completo del LLM configurado.
- Sin metricas publicadas: no hay tasas de exito, latencia ni coste documentados en la ficha.
- Dominio restringido a Python y a tareas de correccion de bugs; no se documenta soporte para otros lenguajes.
- Riesgo de alucinacion heredado del LLM subyacente, especialmente en la localizacion de causa raiz y en la generacion de parches.
- El sandbox aislado reduce el riesgo de ejecucion de codigo malicioso, pero no se detalla el mecanismo de aislamiento ni sus garantias.
- El despliegue de referencia usa AWS Free Tier, con limites de recursos y cuotas que pueden afectar a cargas reales.
- Dependencia de proveedores externos (Groq, Amazon Bedrock, HF Router): cambios de API, cuotas o precios afectan directamente al agente.
- La licencia MIT permite uso comercial, pero las condiciones de los LLM subyacentes y de los servicios AWS son independientes y deben revisarse.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto reciente, sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/MF180/autonomous-bug-fixing-agent
- Coleccion HF: https://huggingface.co/collections/MF180/mf180-ai-agent-collection-6b0ee8cd1aad05b254fdee74
- Space en vivo: https://huggingface.co/spaces/MF180/autonomous-bug-fixing-agent
- Dataset de benchmarks: https://huggingface.co/datasets/MF180/bugfix-agent-benchmarks
- Codigo fuente en GitHub: https://github.com/farazmalik180/autonomous-bug-fixing-agent
- Despliegue AWS CloudFront: https://d3gctx9v0f6g4u.cloudfront.net
