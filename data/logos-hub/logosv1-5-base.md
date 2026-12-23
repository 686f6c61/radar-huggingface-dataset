# LOGOS-Hub/LOGOSv1.5-Base

## Resumen

LOGOS v1.5 Base es un modelo de lenguaje cientifico de tipo Mixture-of-Experts (MoE) desarrollado por LOGOS-Hub, construido como un fine-tuning de pre-entrenamiento continuado sobre Qwen3.5-35B-A3B. Su objetivo es unificar lenguaje natural y lenguajes cientificos (secuencias de ADN, ARN, proteinas, anticuerpos, moleculas, reacciones de retrosintesis y materiales) en un unico vocabulario y un unico conjunto de parametros, de modo que el modelo aprenda habilidades de modelos especialistas sin perder sus capacidades generales de lenguaje.

El checkpoint publicado corresponde al final del pre-entrenamiento continuado, antes del post-entrenamiento conjunto, por lo que esta pensado como punto de partida para investigadores que quieran adaptarlo con sus propios datos. El entrenamiento se realizo sobre dos corpus que suman 394,38 mil millones de tokens: uno general de 250B tokens y otro cientifico de 144,38B tokens. El modelo tiene 35,1 mil millones de parametros totales y se distribuye en formato safetensors con licencia CC-BY-4.0.

Su relevancia actual radica en que propone una gramatica cientifica unificada (ampliada en esta version con ADN y ARN) que permite tratar entidades biologicas y quimicas como secuencias nativas del modelo, en lugar de delegar en modelos especializados separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) autoregresiva, basada en Qwen3.5-35B-A3B |
| Parametros totales | 35.107.181.936 (aproximadamente 35,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer autoregresiva con mezcla de expertos (MoE), heredada de Qwen3.5-35B-A3B. La innovacion central es la gramatica LOGOS, un lenguaje unificado que representa proteinas, moleculas pequenas, reacciones quimicas, materiales, y en esta version tambien ADN y ARN, como secuencias que el modelo procesa directamente. Las secuencias cientificas y el lenguaje natural comparten vocabulario y parametros, con tokens de frontera que delimitan las entidades dentro del texto.

El pre-entrenamiento continuado uso 394,38 mil millones de tokens repartidos en dos corpus. El corpus general (250B tokens) se compone de matematicas (35,1%), texto general (30,8%), codigo (22,3%), STEM (8,4%) y otras fuentes (3,4%). El corpus cientifico (144,38B tokens) incluye pares pregunta-respuesta cientificos (35,2%), entidades cientificas (33,7%), descripciones de objetos (25,6%) y articulos cientificos (5,5%). El entrenamiento se organizo en cuatro flujos: uno de texto general, otro de secuencias cientificas nativas, y dos que conectan ambos dominios mediante vocabulario compartido (un flujo de pares pregunta-respuesta con enunciados en gramatica LOGOS y un flujo de texto libre con entidades marcadas por tokens de frontera). Las fuentes de datos cientificos incluyen NCBI RefSeq, UniRef90, Observed Antibody Space, PubChemQC, Open Reaction Database, Protein Data Bank y MOF Database. No se especifica en la informacion disponible si hubo RLHF o DPO, ni datos de decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto en ingles con capacidades de razonamiento cientifico.
- Modelado de secuencias biologicas: ADN, ARN, proteinas y anticuerpos como secuencias nativas.
- Modelado de moleculas pequenas, reacciones quimicas (retrosintesis) y materiales (incluida la base MOF).
- Razonamiento cientifico mediante pares pregunta-respuesta con enunciados en gramatica LOGOS.
- Capacidad de conectar objetos cientificos con descripciones en lenguaje natural.
- Capacidad multimodal de tipo image-text-to-text segun los metadatos del pipeline.
- Capacidad conversacional y de generacion de texto segun los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes o modo de pensamiento en la informacion disponible.

## Casos de uso

- Anotacion y generacion de secuencias biologicas: el modelo puede generar o completar secuencias de ADN, ARN y proteinas en gramatica LOGOS, util en pipelines de diseno de constructos o cribado in silico.
- Prediccion de propiedades de anticuerpos: entrenado con Observed Antibody Space, puede usarse para tareas de analisis y generacion de variantes de anticuerpos a partir de descripciones en lenguaje natural.
- Retrosintesis quimica asistida: la inclusion de la Open Reaction Database permite plantear rutas de retrosintesis y proponer reacciones a partir de moleculas representadas en la gramatica.
- Descubrimiento de materiales: con datos de la MOF Database, el modelo puede razonar sobre estructuras metal-organicas y proponer candidatos o describir propiedades.
- Asistente de literatura cientifica: el flujo de texto libre con entidades marcadas facilita tareas de extraccion y vinculacion de entidades en articulos cientificos.
- Punto de partida para fine-tuning especializado: al ser un checkpoint de pre-entrenamiento continuado, es adecuado para adaptarlo con datos propios de un dominio concreto (por ejemplo, genomica o quimica medicinal) antes de desplegar en produccion.
- Generacion de codigo y matematicas: el corpus general incluye 22,3% de codigo y 35,1% de matematicas, lo que permite tareas auxiliares de calculo y scripting en entornos cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35,1B parametros totales, en precision completa (bf16) el peso del modelo ronda los 70 GB, coherente con el tamano de repo de 70,2 GB; en cuantizacion de 8 bits serian aproximadamente 35 GB y en 4 bits aproximadamente 17-18 GB, aunque estos valores son estimaciones derivadas del numero de parametros y no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de parametros, el despliegue en bf16 requeriria GPUs de 80 GB (A100/H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantizacion agresiva podria ser viable en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: compatible con transformers (libreria declarada) y con endpoints compatibles segun los tags del Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LOGOS v1.5 Base | 35,1B (MoE) | no disponible | CC-BY-4.0 | Hugging Face (LOGOS-Hub) |
| Qwen3.5-35B-A3B (base) | 35B (MoE) | no disponible | no disponible | Hugging Face (Qwen) |
| LOGOS v1 (LOGOS-8B) | 8B | no disponible | no disponible | Hugging Face (LOGOS-Hub) |

LOGOS v1.5 Base se diferencia de su modelo base Qwen3.5-35B-A3B por el pre-entrenamiento continuado con 144,38B tokens cientificos y la gramatica LOGOS ampliada. Frente a LOGOS v1 (8B), amplia el soporte a ADN y ARN y escala a 35,1B parametros. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de pre-entrenamiento continuado, no un modelo post-entrenado; su comportamiento conversacional y de instrucciones puede ser limitado respecto a un modelo alineado.
- Solo soporta ingles de forma declarada; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que complica planificar tareas de contexto largo.
- Riesgo de alucinacion en dominios cientificos: al generar secuencias o descripciones sin validacion experimental, las salidas deben verificarse.
- Los sesgos heredados del modelo base Qwen3.5-35B-A3B y de los corpus cientificos no estan documentados.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- No se documentan parametros activos ni estrategia de cuantizacion, lo que limita la planificacion de despliegue.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-Base
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.37338
- Repositorio GitHub: https://github.com/LOGOS-Hub/LOGOS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- LOGOS v1 (LOGOS-8B): https://huggingface.co/LOGOS-Hub/LOGOS-8B
- Perfil del autor en Hugging Face: https://huggingface.co/LOGOS-Hub/models
