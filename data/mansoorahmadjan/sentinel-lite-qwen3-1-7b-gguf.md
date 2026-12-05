# MansoorAhmadJan/Sentinel-Lite-Qwen3-1.7B-GGUF

## Resumen

Sentinel-Lite es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, especializado en triaje de incidentes de ciberseguridad defensiva y pensado para ejecutarse de forma local y privada. Lo desarrolla Mansoor Ahmad Jan en el contexto del Qwen Local Hackathon 2026 y se distribuye en formato GGUF cuantizado Q4_K_M, lo que permite desplegarlo con Ollama en hardware modesto. El modelo base es un transformer denso de 1.720.574.976 parametros con ventana de contexto de 32.768 tokens (caracteristica heredada de la familia Qwen3).

El modelo resuelve un problema concreto: transformar descripciones de incidentes de seguridad en salidas estructuradas y consistentes (categoria, severidad, activo afectado y recomendacion de escalado) que un analista humano pueda revisar. Para ello combina el ajuste fino con LoRA de rango 16 sobre un conjunto de 240 ejemplos, una capa de validacion de esquema y un motor de politicas determinista de severidad. No es un producto de seguridad en produccion, sino un prototipo experimental de hackathon.

Su relevancia actual reside en dos factores: la tendencia a desplegar asistentes de IA en local por motivos de privacidad y cumplimiento, y la utilidad de los modelos pequenos y especializados frente a los generalistas en tareas de formato estricto. Con 1,1 GB de pesos, es viable en equipos sin GPU dedicada, algo impensable para modelos de mayor tamano en el mismo dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) con ajuste fino LoRA (QLoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B; no confirmada explicitamente en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,1 GB); el modelo base esta en safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Metodo de ajuste | QLoRA con Unsloth, rango LoRA 16, 3 epocas, 180 pasos |
| Datos de entrenamiento | 240 ejemplos de entrenamiento, 40 de validacion, 60 de evaluacion |
| Runtime local | Ollama |
| Plataforma de entrenamiento | Google Colab, Tesla T4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con mecanismo de atencion estandar y capacidad de razonamiento por etapas (etiquetas think en el modelo base). Sobre el se aplico un ajuste fino QLoRA con la libreria Unsloth, con rango 16, tres epocas y 180 pasos sobre un dataset propio de 240 ejemplos de triaje de incidentes. El entrenamiento se realizo en una Tesla T4 de Google Colab, lo que condiciona el tamano del dataset y el alcance del ajuste.

La innovacion tecnica no esta en la arquitectura, sino en el diseno del sistema: Sentinel-Lite no es solo un modelo, sino un pipeline hibrido que combina la comprension del lenguaje del LLM, una capa de validacion de esquema para forzar salidas estructuradas, un motor de politicas determinista para la severidad (que supero 10 de 10 pruebas unitarias) y una revision humana obligatoria. Esta separacion entre generacion probabilistica y reglas deterministas es lo que eleva las metricas de cumplimiento de esquema del 80 % al 100 %.

## Capacidades

- Clasificacion de incidentes de seguridad defensiva en categorias predefinidas.
- Evaluacion preliminar de severidad con apoyo de un motor de politicas determinista.
- Generacion de informes estructurados de incidentes (salida con esquema validado).
- Recomendaciones de escalado sujetas a revision humana.
- Identificacion del activo afectado (exact asset match del 93,3 % en el conjunto de evaluacion).
- Conversacion multi-turno (etiqueta conversational en Hugging Face).
- Capacidades generales heredadas de Qwen3-1.7B: generacion de texto, razonamiento basico, codigo y matematicas, aunque no estan evaluadas ni optimizadas en este ajuste.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la model card.

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe una descripcion textual de una alerta y devuelve categoria, severidad y activo afectado en formato estructurado, lo que permite priorizar la cola de tickets antes de la revision del analista.
- Clasificacion preliminar de tickets de seguridad en mesa de ayuda: integrado en un flujo de ticketing, etiqueta automaticamente incidentes entrantes con un esquema fijo y reduce el tiempo de encaminamiento.
- Generacion de borradores de informes de incidentes: a partir de notas del analista, produce un informe estructurado que el humano valida y completa, aprovechando el 100 % de cumplimiento de esquema medido.
- Asistente local en entornos air-gapped: al ejecutarse con Ollama y pesar 1,1 GB, puede desplegarse en estaciones de trabajo sin conexion ni GPU dedicada, algo critico en redes de defensa o infraestructuras reguladas.
- Formacion y simulacros de respuesta a incidentes: sirve como herramienta de practica para analistas junior, generando clasificaciones que luego se contrastan con la decision experta.
- Prototipado rapido de pipelines de triaje: su licencia Apache 2.0 y su tamano permiten experimentar con integraciones y evaluar la viabilidad de un asistente de triaje antes de invertir en modelos mayores.
- Enriquecimiento de alertas en SIEM/SOAR: como paso previo a la automatizacion, puede normalizar descripciones libres en campos estructurados que alimenten reglas de correlacion, siempre con validacion humana.

## Benchmarks y rendimiento

Resultados sobre el conjunto de evaluacion propio de 60 ejemplos (segun la model card):

| Metrica | Modelo base | Modelo ajustado | Local V2 (cuantizado + instrucciones revisadas) |
|---|---:|---:|---:|
| Cumplimiento de esquema | 80 % | 100 % | 100 % |
| Precision de categoria | 55 % | 85 % | 78,3 % |
| Precision de severidad | 41,7 % | 83,3 % | 80 % |
| Coincidencia exacta de activo | 31,7 % | 93,3 % | 95 % |
| Precision de escalado | 61,7 % | 95 % | 93,3 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El motor de politicas independiente supero 10 de 10 pruebas unitarias, si bien el autor aclara que estas pruebas son independientes de las metricas de precision del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con cuantizacion Q4_K_M (pesos de 1,11 GB mas overhead de contexto y KV cache).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 no son necesarias por el tamano del modelo; una GPU de gama media es suficiente.
- Opciones de despliegue: Ollama (runtime documentado por el autor), llama.cpp y cualquier servidor compatible con GGUF (por ejemplo, llama-cpp-python o LM Studio). vLLM y TGI no estan documentados para este artefacto GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-Lite Qwen3-1.7B | 1,72 B | 32.768 (heredado) | Triaje de ciberseguridad | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B (base) | 1,72 B | 32.768 | Proposito general | Apache 2.0 | Safetensors y GGUF |
| Qwen3-4B | 4 B aprox. | 32.768 (heredado) | Proposito general | Apache 2.0 | Safetensors y GGUF |
| Llama 3.2 1B | 1,24 B | 128.000 | Proposito general | Llama 3.2 Community License | Safetensors y GGUF |

La comparativa de rendimiento frente a alternativas especializadas en ciberseguridad no esta disponible en la informacion proporcionada. Frente a su modelo base, la mejora medida es sustancial en todas las metricas del conjunto propio, aunque este es pequeno (60 ejemplos) y especifico del dominio.

## Limitaciones y advertencias

- Es un prototipo experimental de hackathon, no un producto de seguridad en produccion; el propio autor lo advierte.
- Puede clasificar mal incidentes, inferir activos no soportados o interpretar erroneamente las evidencias.
- La revision humana es obligatoria; no debe usarse para ejecutar acciones de seguridad autonomas ni como autoridad unica en la respuesta a incidentes.
- El conjunto de evaluacion es muy reducido (60 ejemplos) y propio, por lo que las metricas pueden no generalizar a incidentes reales.
- Solo se documenta soporte de ingles; el rendimiento en castellano no esta evaluado.
- El ajuste se realizo sobre 240 ejemplos, un volumen bajo que limita la cobertura de casos atipicos.
- Riesgo de alucinacion en la identificacion de activos y en la descripcion de evidencias, mitigado parcialmente por la validacion de esquema y el motor de politicas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y las advertencias del autor desaconsejan su uso directo en produccion sin evaluacion adicional.
- No se documentan sesgos especificos; al heredar el modelo base, puede arrastrar sesgos de Qwen3-1.7B.

## Enlaces

- Hugging Face: https://huggingface.co/MansoorAhmadJan/Sentinel-Lite-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GitHub del autor: https://github.com/MansoorAhmadJan
