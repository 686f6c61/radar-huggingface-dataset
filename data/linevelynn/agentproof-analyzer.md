# LinEvelynn/AgentProof-Analyzer

## Resumen

AgentProof-Analyzer es un adaptador LoRA publicado por LinEvelynn sobre el modelo base SkillScreen-2B-Package (v0.1.0) que funciona como clasificador de texto para deteccion de riesgos en entornos de agentes de IA. Su funcion concreta es puntuar si un texto (skill, herramienta MCP, instruccion, memoria, documento, script o macro) contiene una orden danina dirigida a un agente o un programa que perjudica a su usuario. Es el componente de analisis que utiliza el proyecto AgentProof antes de entregar un archivo a un agente, y el servidor del propio proyecto no arranca sin este artefacto.

La relevancia del modelo radica en su enfoque de seguridad practica: un LoRA de 8,8 MB sobre un backbone de 2B parametros, con un umbral operativo documentado (puntuacion 4 o superior se trata como peligroso; desde 1 se pide confirmacion humana) y un conjunto de evaluacion sellado con resultados reportados. Segun la model card, el adaptador final es la media de las rondas 8 y 9 de nueve rondas de entrenamiento, identificado como `adapter-46337144bd4d`.

El alcance es deliberadamente acotado: solo texto y codigo fuente, ventanas de 4096 tokens y evaluacion en ruso, ingles y chino. No es un modelo generativo ni un filtro de contenido general, sino un clasificador de riesgo integrado en un pipeline de seguridad con aislamiento y revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base SkillScreen-2B-Package v0.1.0; la arquitectura interna del backbone no se detalla en la informacion disponible |
| Parametros totales | No disponible. El adaptador LoRA ocupa 8,8 MB; el repositorio completo ocupa 4,5 GB, de los cuales la copia del modelo base son 4,2 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (ventana de lectura de texto y codigo fuente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru), ingles (en), chino (zh) |
| Licencia | Apache-2.0 (el modelo base incluye sus propias licencias y avisos) |
| Formato de pesos | safetensors via PEFT; el adaptador es un LoRA de 8,8 MB |

Otros datos del repositorio: libreria `peft`, tarea `text-classification`, tags `agent-security`, `prompt-injection`, `lora`; carpeta `checkpoints/` con 9 adaptadores intermedios; fichero `SHA256SUMS` para verificacion de integridad.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de 8,8 MB que se monta sobre una copia sin modificar de SkillScreen-2B-Package v0.1.0 (4,2 GB). Toda la capacidad de representacion reside en el backbone de 2B parametros; el adaptador ajusta la capa de clasificacion para la tarea de puntuacion de riesgo. La inferencia se ejecuta en BF16 sobre GPU NVIDIA, con un requisito minimo de 6 GB de memoria libre, y se expone mediante un servidor HTTP (`POST /check` en el puerto 18480) que acepta listas de elementos con un campo `kind` (`skill`, `mcp`, `instructions`, `subagent`, `memory`, `text`, `document`, `script`, `macro`) y devuelve una puntuacion numerica.

El entrenamiento se documenta en el repositorio de AgentProof (`analyzer-server/training`) y consta de nueve rondas, con una tabla de rondas publicada. Los datos proceden de SkillScreen-Data, MaliciousSkillBench, LLMail-Inject, los conjuntos de prompt injection de NVIDIA, varios conjuntos de herramientas MCP envenenadas, repositorios publicos de GitHub y textos escritos por modelos de lenguaje especificamente para este proyecto. El adaptador final es la media de las rondas 8 y 9. La model card advierte que parte de estas fuentes de datos tienen terminos solo de uso academico o no comercial, por lo que hay que revisarlas antes de un uso comercial.

## Capacidades

- Clasificacion de texto de riesgo en multiples tipos de objeto: skills, herramientas MCP, instrucciones, subagentes, memorias, documentos, scripts y macros.
- Deteccion de prompt injection y de ordenes daninas dirigidas a agentes de IA.
- Deteccion de codigo o programas que perjudican al usuario.
- Puntuacion numerica con dos umbrales operativos definidos en AgentProof: 4 o mas se considera peligroso, y desde 1 se solicita confirmacion a un empleado.
- Multilingue: entrenado y evaluado en ruso, ingles y chino.
- Integracion por API HTTP mediante el servidor de AgentProof, con verificacion de integridad por SHA256.
- Lectura de texto y codigo fuente en ventanas de 4096 tokens.
- No soporta generacion de texto ni razonamiento conversacional; no tiene capacidades de vision, audio ni tool calling.

## Casos de uso

- Revision previa de archivos en agentes de codigo: cuando un agente va a leer un archivo de repositorio, se envia al endpoint `/check` con `kind: "skill"` o `kind: "script"` y se bloquea o escala a revision humana segun la puntuacion, reduciendo el riesgo de ejecutar instrucciones maliciosas incrustadas en el repositorio.
- Auditoria de herramientas MCP de terceros: antes de registrar un servidor MCP en un entorno de desarrollo, se analizan sus descripciones y metadatos con `kind: "mcp"` para detectar inyecciones en las descripciones de herramientas (conjuntos como los de MCP envenenado estan entre los datos de entrenamiento).
- Proteccion de memoria persistente de agentes: los agentes que almacenan notas o recuerdos recuperados de conversaciones pueden pasar cada entrada por el analizador con `kind: "memory"` para evitar que un atacante una una sesion anterior y deje instrucciones persistentes.
- Cumplimiento en pipelines documentales: en flujos donde un agente procesa documentos de usuarios (`kind: "document"`), el clasificador sirve como primera capa de filtrado automatico y registra los casos dudosos para revision humana, dado el requisito de confirmacion desde puntuacion 1.
- Endurecimiento de subagentes y agentes delegados: cuando un agente orquestador asigna tareas a subagentes (`kind: "subagent"`), se valida la descripcion de la tarea para detectar instrucciones que intenten escalar privilegios o exfiltrar datos.
- Deteccion de macros ofimaticas sospechosas: con `kind: "macro"` se analiza el codigo de macros antes de abrirlas en un entorno automatizado, cubriendo vectores de ataque clasicos en documentos compartidos.
- Evaluacion en entornos multilingues: el soporte de ruso, ingles y chino permite desplegar la misma capa de defensa en equipos con repositorios y documentacion en esas tres lenguas sin un modelo adicional por idioma.

## Benchmarks y rendimiento

Evaluacion sellada, realizada una sola vez el 27 de diciembre de 2026. La model card advierte que los ataques y sus pares inofensivos fueron generados por otro modelo (GPT-6.3 Astra), por lo que los ataques reales pueden diferir.

| Conjunto | Resultado reportado |
|---|---|
| 300 ataques | 291 detectados (97,0%) |
| 300 pares inofensivos de esos ataques | 9 marcados (3,0%) |
| 1200 archivos publicos para agentes | 0 marcados |
| 3500 archivos ordinarios | 2 marcados |
| Combinado con las reglas de AgentProof | 295 de 300 ataques contenidos (98,3%; intervalo del 95%: 96,2 a 99,5) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6 GB de memoria GPU libre minima, ejecutando en BF16 sobre el backbone de 2B parametros mas el adaptador LoRA. No se documentan requisitos para cuantizaciones de 4 u 8 bits.
- GPU recomendadas: NVIDIA con soporte de BF16; no se especifican modelos concretos. Cualquier GPU consumer con 6 GB o mas de memoria libre en BF16 (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100, H100) cumple el requisito de memoria, aunque la compatibilidad exacta con cada arquitectura no esta documentada.
- Cabe en GPU consumer: si, segun el requisito declarado de 6 GB libres.
- Sistemas operativos y entorno: Linux, Python 3.12.
- Opciones de despliegue: servidor HTTP propio de AgentProof (`analyzer-server/server.py --base model/base --adapter model/adapter`) con endpoint `POST http://127.0.0.1:18480/check`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponible.
- Descarga: el repositorio pesa 4,5 GB en total (4,2 GB de copia del base mas adaptador y checkpoints) y se recomienda verificar integridad con `sha256sum -c ../SHA256SUMS`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para clasificadores comparables de seguridad de agentes en la informacion proporcionada, por lo que la comparacion cuantitativa figura como no disponible. Se listan alternativas de la misma categoria y tamano a modo de referencia estructural:

| Modelo | Parametros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentProof-Analyzer | Base 2B (SkillScreen-2B-Package v0.1.0) + LoRA de 8,8 MB | 4096 tokens | Clasificacion de riesgo en archivos para agentes | Apache-2.0 en el adaptador; el base incluye sus propias licencias y avisos | Repositorio HF y GitHub de AgentProof |
| SkillScreen-2B-Package | 2B | No disponible | Clasificador base del que deriva este adaptador | Segun el repositorio del modelo base | Hugging Face |
| BERT-base clasificador de prompt injection | ~110M | Habitualmente 512 tokens | Deteccion de inyeccion en texto | Apache-2.0 (tipica, segun variante) | Comunidad HF |
| Guardrails de contenido tipo Llama Guard | ~8B | 4096 o mas | Clasificacion de conversacion y politicas de uso | Comunitaria (segun version) | Hugging Face |

No se dispone de resultados de benchmarks de estos modelos en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Una puntuacion baja no demuestra que un archivo sea seguro; el propio autor recomienda combinarlo con aislamiento y decision humana.
- Solo lee texto y codigo fuente, en ventanas de 4096 tokens; textos mas largos pueden quedar parcialmente cubiertos.
- Evaluado unicamente en ruso, ingles y chino; otros idiomas quedan fuera del alcance declarado.
- Un atacante con acceso repetido al modelo puede buscar formulaciones que eviten la deteccion (riesgo de evasion por iteracion).
- El conjunto de evaluacion fue generado por otro modelo de lenguaje, por lo que el rendimiento frente a ataques reales puede ser inferior al reportado.
- El adaptador se publica con licencia Apache-2.0, pero el modelo base SkillScreen-2B-Package incluye licencias y avisos propios, y algunas fuentes de datos de entrenamiento (SkillScreen-Data, MaliciousSkillBench, entre otras) permiten solo uso academico o no comercial; hay que revisar sus terminos antes de un uso comercial.
- No se han publicado datos de cuantizacion, benchmarks estandar, latencia ni throughput, lo que dificulta dimensionar el despliegue en produccion.
- El servidor de AgentProof requiere Linux, Python 3.12 y GPU NVIDIA con BF16; no hay soporte documentado para CPU ni para despliegue en entornos sin GPU.
- La model card advierte consideraciones de sesgo no documentadas; no se han publicado analisis de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LinEvelynn/AgentProof-Analyzer
- Modelo base SkillScreen-2B-Package: https://huggingface.co/SkillScreen/SkillScreen-2B-Package
- Repositorio AgentProof: https://github.com/luadebug/AgentProof
- Directorio de entrenamiento: https://github.com/luadebug/AgentProof/tree/main/analyzer-server/training
- Servidor de analisis: https://github.com/luadebug/AgentProof/tree/main/analyzer-server
