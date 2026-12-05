# MudraForge/law2code-msparser-mspmf1

## Resumen

MudraForge law2code-msparser-mspmf1 es un componente de extraccion de informacion legal basado en una arquitectura neuro-simbolica denominada NeuSym MuStage, desarrollada por MudraForge. El modelo se presenta como un ensemble de tres micro-especialistas de token-classification (S1A-M1, S1A-M2 y S1A-M3) que, en conjunto, suman menos de 820.000 parametros y estan disenados para parsear estatutos corporativos, comerciales y financieros (Companies Act, IBC, regulaciones SEBI, Internal Revenue Code de EE. UU.) y transformarlos en representaciones estructuradas aptas para compilacion a codigo formal (Catala DSL, solvers SMT, motores de reglas).

El problema que aborda es la falta de determinismo y la degradacion de etiquetas en pipelines de NLP legal: los modelos generativos introducen alucinaciones estocasticas y los etiquetadores secuenciales monoliticos pierden la sintaxis relacional necesaria para la sintesis logica posterior. La propuesta es dividir el trabajo entre percepcion neuronal continua (cada especialista implementa un Concept Bottleneck Model basado en prototipos, Proto-CBM, con subespacios metricos L2-normalizados de 32 dimensiones) y compilacion simbolica determinista que emite nodos AST tipados.

Es relevante ahora porque ofrece una alternativa de huella minima (817K parametros, 6,5 MB binario, menos de 180 MB de VRAM) y latencia declarada de 124 ms neuronales y 338,4 ms extremo a extremo, sin expresiones regulares ni diccionarios abiertos codificados a mano, con salidas auditables mediante identificadores de prototipo ganador y margenes de similitud. La model card indica que el repositorio ocupa 0,0 GB y que el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica NeuSym MuStage: ensemble de 3 micro-especialistas Proto-CBM (Concept Bottleneck basado en prototipos) con compilacion simbolica determinista |
| Parametros totales | Menos de 820K en el ensemble completo (S1A-M1, S1A-M2, S1A-M3); 817K segun la comparativa de la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch .pt; tamano binario declarado de 6,5 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): stage1_micro_qty_term_pure_v1.pt, stage1_micro_xref_pure_v1.pt, stage1_micro_op_pure_v1.pt |

## Arquitectura y entrenamiento

La arquitectura NeuSym separa dos capas. La capa neuronal, Case-Based Proto-CBM, proyecta tokens candidatos y ventanas de contexto en subespacios metricos L2-normalizados de 32 dimensiones, donde cada pregunta estatutaria se evalua contra M prototipos positivos (YES) y M negativos (NO), incluyendo foils de casi-fallo dificiles; la decision queda acotada por similitud geometrica a ejemplares aprendidos, lo que aporta interpretabilidad intrinseca y permite auditar el prototipo ganador y su margen. La capa simbolica toma esas representaciones candidatas y, mediante invariantes de frontera y protocolos de consenso en dos fases, las convierte en nodos AST formalmente tipados.

El ensemble MuStage reparte el ciclo de parsing en tres micro-especialistas acotados y autonomos: S1A-M1 cubre cantidades, ventanas temporales y terminos definidos (MONEY, RATE, DATE, DURATION, COUNT, DEFINED_TERM); S1A-M2 cubre referencias cruzadas legislativas y anclajes estructurales (XREF) entre secciones, subsecciones, clausulas, provisos, schedules y reglas administrativas secundarias sin gazetteers de titulos predefinidos; S1A-M3 cubre operadores ejecutables y modalidades deonticas (OP) con 18 opcodes canonicos, distinguiendo obligaciones (shall, must) de autorizaciones (may), comparadores de umbral (within, not exceeding, more than) y puntos de override (unless, provided that). La model card afirma cero expresiones regulares y cero diccionarios de clase abierta codificados a mano, pero no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Token-classification especializada en dominio legal-financiero: etiquetado de cantidades monetarias, tasas, fechas, duraciones, conteos y terminos definidos.
- Reconocimiento de referencias cruzadas legislativas multinivel (secciones, subsecciones, clausulas, provisos, schedules, reglas secundarias).
- Deteccion de modalidades deonticas y operadores normativos con 18 opcodes canonicos, incluyendo comparadores de umbral y clausulas de excepcion.
- Salida interpretable y auditable: identificador de prototipo ganador y margen de similitud por decision.
- Determinismo declarado del pipeline completo, con cero expresiones regulares y cero diccionarios abiertos.
- Capacidad de alimentar etapas posteriores de compilacion simbolica a AST tipado, Catala DSL o solvers SMT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa; el multi-paso se limita al pipeline de tres especialistas.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking, vision y audio no disponibles.

## Casos de uso

- Extraccion de umbrales financieros en estatutos corporativos: S1A-M1 identifica caps, floors, porcentajes escalonados y plazos de cumplimiento en textos como el Companies Act, produciendo etiquetas MONEY, RATE y DURATION listas para un motor de reglas.
- Compilacion de normativa a Catala DSL: el pipeline convierte referencias cruzadas y obligaciones detectadas por S1A-M2 y S1A-M3 en nodos AST tipados que alimentan el compilador, reduciendo la transcripcion manual de estatutos a codigo verificable.
- Auditoria de contratos y clausulas de excepcion: S1A-M3 aisla juncturas unless y provided that, permitiendo revisar sistematicamente que excepciones normativas se aplican en cada provision.
- Construccion de grafos de citas legislativas: S1A-M2 resuelve citas jerarquicas sin gazetteers, lo que sirve para generar grafos de dependencias entre secciones, schedules y reglas administrativas secundarias.
- Verificacion de cumplimiento en tiempo real: con latencia declarada de 124 ms neuronales y 338,4 ms extremo a extremo, el modelo puede integrarse en servicios de validacion de documentos regulatorios con requisitos de baja latencia.
- Preprocesado para solvers SMT: las etiquetas de comparadores de umbral y modalidades deonticas se traducen a restricciones SMT, habilitando la comprobacion formal de consistencia normativa.
- Despliegue en infraestructura limitada: con menos de 180 MB de VRAM y binarios de 6,5 MB, cabe en entornos edge o contenedores pequenos donde un LLM de 7B no es viable.
- Anonimizacion y enmascarado de datos sensibles en textos legales: el etiquetado de terminos definidos y cantidades permite localizar y tratar campos especificos antes de compartir documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta cifras de latencia y huella: 124,0 ms neuronales y 338,4 ms extremo a extremo por provision, 817K parametros totales, 6,5 MB binario y menos de 180 MB de VRAM.

## Requisitos de hardware

- VRAM estimada: menos de 180 MB para el ensemble completo en inferencia, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 180 MB de VRAM libre; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, por la huella declarada; la model card no detalla modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: los pesos se distribuyen como ficheros PyTorch .pt; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 124,0 ms neuronales y 338,4 ms extremo a extremo por provision; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge law2code-msparser-mspmf1 | 817K (ensemble) | No disponible | Neuro-simbolico Proto-CBM, 3 micro-especialistas | Apache 2.0 | Hugging Face |
| LegalBERT | 110M | No disponible en la informacion | Etiquetado secuencial transformer | No disponible en la informacion | Hugging Face |
| RoBERTa | 125M-355M | No disponible en la informacion | Etiquetado secuencial transformer | No disponible en la informacion | Hugging Face |
| GPT-4 / LLaMA (referencia generativa) | 7B-70B | No disponible en la informacion | Generacion autoregresiva | No disponible en la informacion | APIs / Hugging Face |

La comparativa se basa en la tabla incluida en la model card del autor, que situa a los modelos generativos en 1.500-4.000 ms por provision y a los etiquetadores genericos en 300-800 ms, frente a los 124,0 ms neuronales y 338,4 ms extremo a extremo declarados para este modelo. No se dispone de resultados de benchmarks que permitan comparar calidad de extraccion.

## Limitaciones y advertencias

- Solo soporta ingles; no cubre normativa en otros idiomas.
- El dominio esta restringido a estatutos corporativos, comerciales y financieros; su comportamiento fuera de ese dominio no esta documentado.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en extraccion no puede verificarse con la informacion disponible.
- La model card no detalla el dataset de entrenamiento ni el proceso de validacion, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinacion: la model card afirma determinismo total, pero esa afirmacion no esta respaldada por metricas publicadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias ni limitaciones de responsabilidad para uso en produccion legal.
- El repositorio ocupa 0,0 GB y no se especifican formatos alternativos (GGUF, safetensors), lo que puede complicar el despliegue fuera de PyTorch.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-msparser-mspmf1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
