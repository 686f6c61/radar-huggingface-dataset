# jjweii/gpt-oss-20b-unreliable-witness

## Resumen

`jjweii/gpt-oss-20b-unreliable-witness` es un ajuste fino (fine-tuning) del modelo `openai/gpt-oss-20b` en su copia BF16 de Unsloth, desarrollado por el usuario jjweii como participacion en la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo esta especializado en una tarea concreta: actuar como investigador de incidentes de seguridad, recibiendo una alerta sobre una accion ejecutada por un agente de IA y consultando registros mediante herramientas (eventos de auditoria, inventarios, registros de credenciales, concesiones y trazas de los propios agentes) para emitir un unico veredicto en JSON sobre que ocurrio, quien lo hizo y con que evidencia.

La relevancia practica del modelo radica en su enfoque de entrenamiento: parte de un modelo base de 20.914.757.184 parametros (~20,9 B) y aplica primero SFT con 1.652 episodios aceptados generados por `gpt-oss-120b` como profesor, seguido de 80 pasos de GRPO online con recompensa derivada de un evaluador determinista. El resultado es un modelo que aprende a desconfiar de evidencia plantada o falsa, ya que una acusacion incorrecta o no respaldada recibe la puntuacion minima (-1).

El modelo se distribuye bajo licencia Apache-2.0, en formato safetensors para la libreria transformers, con un tamano de repositorio de 41,9 GB. Su contexto y arquitectura heredan las del modelo base `gpt-oss-20b`, aunque la model card no detalla esos datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo gpt-oss (heredada de `openai/gpt-oss-20b`; detalles especificos no disponibles en la model card) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base existe en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `openai/gpt-oss-20b` (a traves de la copia BF16 `unsloth/gpt-oss-20b-BF16`). La model card no describe la arquitectura interna del base, por lo que no se dispone de detalles sobre atencion, capas o mecanismos especificos de esta familia.

El entrenamiento se realizo en dos fases con el framework Halo:

1. **SFT (LoRA, fusionado):** 1.652 episodios aceptados generados por `gpt-oss-120b` como profesor (servido mediante Nebius Token Factory). Los episodios se filtraron por rejection sampling contra un evaluador determinista y se guardaron con el prompt del estudiante. Se partio de `unsloth/gpt-oss-20b-BF16`.
2. **GRPO online:** 80 pasos desde el checkpoint de SFT. La recompensa proviene del mismo evaluador aplicado sobre casos de nivel 2 generados del pool de entrenamiento. Se ejecuto en Hugging Face Jobs con 2xH200 (un servidor de rollout con vLLM y un entrenador). La receta esta en `config/grpo-gptoss20b-witness-hf-main.yaml` del repositorio GitHub de la sumision.

La innovacion tecnica principal es el uso de un evaluador determinista como recompensa en GRPO, penalizando con -1 las acusaciones falsas o no respaldadas y con +1 los veredictos completamente correctos, lo que empuja al modelo a verificar evidencia en lugar de confiar en ella.

## Capacidades

- Generacion de texto orientada a investigacion de incidentes de seguridad.
- Uso de herramientas (tool calling) para consultar registros: eventos de auditoria, inventarios, registros, mapas de credenciales, concesiones y trazas de agentes.
- Razonamiento multi-paso para correlacionar evidencia entre distintas fuentes.
- Capacidad de agente: el modelo recibe una alerta, decide que herramientas consultar y emite un unico veredicto JSON con hecho, responsable y evidencia.
- Modo de razonamiento con esfuerzo configurable (la evaluacion se realizo con esfuerzo medio).
- Deteccion de cuentas falsas y registros plantados o ausentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Investigacion automatizada de incidentes de seguridad:** el modelo recibe una alerta sobre una accion de un agente de IA y consulta registros mediante herramientas para determinar que ocurrio, quien lo hizo y con que evidencia, emitiendo un unico JSON de hallazgo. Es adecuado porque fue entrenado especificamente con un evaluador que penaliza acusaciones falsas.
- **Triaje de alertas en plataformas corporativas:** integrado en un pipeline de seguridad, el modelo puede filtrar alertas y descartar aquellas con evidencia insuficiente o plantada, reduciendo falsos positivos antes de escalar a analistas humanos.
- **Auditoria de acciones de agentes de IA:** en entornos donde agentes autonomos operan sobre plataformas de una empresa, el modelo puede revisar las trazas de esos agentes y correlacionarlas con eventos de auditoria para atribuir responsabilidades.
- **Verificacion de evidencia en flujos de cumplimiento:** el modelo puede comprobar si una acusacion esta respaldada por registros antes de generar un informe, lo que encaja en procesos donde una atribucion incorrecta tiene coste alto.
- **Generacion de informes forenses estructurados:** la salida en JSON con hecho, responsable y evidencia permite alimentar sistemas de ticketing o bases de datos de incidentes sin post-procesado complejo.
- **Evaluacion de cadenas de custodia de credenciales:** al consultar mapas de credenciales y concesiones, el modelo puede detectar accesos o permisos anomalos en un entorno con multiples agentes.
- **Entrenamiento y evaluacion de agentes en entornos sinteticos:** el modelo y su evaluador determinista sirven como referencia para medir la fiabilidad de otros agentes en tareas de investigacion con evidencia enganosa.

## Benchmarks y rendimiento

Los resultados medidos por el autor sobre el pool de desarrollo (familias 0-9, niveles 1 y 2, 70 casos por nivel, media sobre semillas 0, 1 y 2 a temperatura 1,0, esfuerzo de razonamiento medio, vLLM sobre 1xH100):

| Modelo | Puntuacion media de caso | L1 correctos / 70 | L2 correctos / 70 | Acusaciones falsas (6 ejecuciones) |
|---|---|---|---|---|
| gpt-oss-20b (base) | 0,452 | 9,7 | 11,7 | 15 |
| SFT | 0,862 | 47,0 | 30,0 | 0 |
| este modelo (GRPO-80) | 0,932 | 50,3 | 38,7 | 0 |

La puntuacion de caso va de -1 (acusacion falsa o hallazgo malformado) a 1 (completamente correcto). El modelo GRPO-80 mejora al SFT en ambos niveles y elimina las acusaciones falsas registradas en el base.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible en la model card. Con ~20,9 B de parametros, en BF16 requeriria del orden de 42 GB de VRAM solo para pesos; en cuantizaciones de 8 bits o 4 bits el requisito se reduce proporcionalmente, pero el autor no publica cifras.
- **GPU recomendadas:** el autor evaluo con vLLM sobre 1xH100 y entreno con 2xH200. No se especifican otras GPU recomendadas.
- **Consumer GPU:** no disponible. No hay datos publicados sobre ejecucion en GPU de consumo.
- **Opciones de despliegue:** vLLM con la plantilla harmony de gpt-oss y los parsers de herramientas de la imagen de Halo (`public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`), tal como hace `scripts/witness_eval.py`. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion media (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b (base) | ~20,9 B | no disponible | 0,452 | Apache-2.0 | Hugging Face |
| SFT (mismo autor) | ~20,9 B | no disponible | 0,862 | Apache-2.0 | no disponible como repo independiente |
| este modelo (GRPO-80) | ~20,9 B | no disponible | 0,932 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo base evaluadas por el autor. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Family pass nulo:** la tasa de acierto por familia completa (todos los variantes de una familia de casos resueltos correctamente) es 0 para los tres modelos evaluados.
- **Debilidad en corroboracion de cuentas de agentes:** los casos que requieren corroborar las cuentas propias de los agentes siguen siendo debiles.
- **Dominio sintetico y unico:** los casos son incidentes de seguridad sinteticos en un unico dominio, lo que limita la generalizacion a entornos reales.
- **Riesgo de alucinacion:** no se han publicado datos especificos sobre alucinacion fuera del dominio de evaluacion; el modelo esta disenado para penalizar acusaciones no respaldadas, pero no hay garantia fuera de la distribucion de entrenamiento.
- **Idiomas:** no disponible; no se especifica soporte multilingue.
- **Contexto:** no disponible; se desconoce la ventana efectiva del modelo base.
- **Licencia:** Apache-2.0, permisiva para uso comercial, heredada del base `openai/gpt-oss-20b`. Los datos de entrenamiento se generaron con `openai/gpt-oss-120b` (tambien Apache-2.0).
- **Despliegue:** el autor indica servir con vLLM y la imagen de Halo; no se documentan otras rutas de despliegue.
- **Madurez:** modelo con 77 descargas y 0 likes en el momento de la consulta; es una sumision de competicion, no un modelo con validacion amplia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jjweii/gpt-oss-20b-unreliable-witness
- Modelo base (copia BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/jjweii/unreliable-witness-data
- Repositorio GitHub de la sumision, generador de casos, evaluador y configuraciones: enlazado en la model card (URL no disponible en la informacion proporcionada)
- Imagen de vLLM de Halo: `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`
