# davolu/modcluster-legal-contract-reviewer

## Resumen

ModCluster Offline Legal Contract & NDA Reviewer v1 es un conjunto de cuatro modelos especializados en revision de contratos legales y NDA, publicado por el usuario davolu bajo licencia Apache 2.0. El paquete agrupa tres clasificadores BiGRU cuantizados a int8 (extraccion de clausulas, marcado de riesgos y deteccion de clausulas no estandar) junto a un modelo generativo Mamba con Copy-Head cuantizado a int4 orientado a sugerir redlines. El repositorio ocupa 0,3 GB y esta disenado para inferencia en CPU, sin dependencia de GPU.

El problema que aborda es la revision automatizada de clausulas legales en entornos con requisitos de privacidad o sin acceso a modelos de gran tamano: cada componente pesa entre 8,5 MB y 63,4 MB, lo que permite ejecutar el pipeline completo en local. Los modelos se evaluan sobre conjuntos publicos del dominio (LEDGAR, CUAD y ContractNLI) con resultados reportados en la propia model card, aunque el componente generativo de redlines muestra un rendimiento debil (ROUGE-L 0,5008 frente al profesor). No se dispone de informacion sobre arquitectura de tokenizador, longitud de contexto, idiomas soportados ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU (tres clasificadores) y Mamba con Copy-Head (generador de redlines) |
| Parametros totales | no disponible (tamanos en disco: 8,55 MB, 8,54 MB, 8,53 MB y 63,4 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (BiGRU) e int4 (Mamba) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pesos por componente en v1/<model>/) |

## Arquitectura y entrenamiento

El paquete combina dos familias de arquitectura. Los tres clasificadores (legal-clause-extractor, legal-risk-flagger y legal-nonstandard-detector) usan BiGRU cuantizada a int8, con un agregador basado en reglas en el caso del detector de clausulas no estandar. El cuarto componente, legal-redline-suggester, emplea una arquitectura Mamba con Copy-Head cuantizada a int4, orientada a generar sugerencias de redaccion alternativa.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El repositorio incluye una linea base TF-IDF de referencia en baseline_v0/ y un fichero SUMMARY.json con todas las metricas y advertencias. El codigo de entrenamiento y evaluacion reside en un repositorio GitHub privado del autor, por lo que no es auditable publicamente.

## Capacidades

- Extraccion de clausulas legales (LEDGAR): clasificacion de fragmentos de contrato en categorias de clausula.
- Marcado de riesgos (CUAD): identificacion de clausulas de riesgo con niveles de severidad.
- Deteccion de clausulas no estandar (ContractNLI): identificacion de clausulas atipicas mediante BiGRU mas agregador de reglas.
- Sugerencia de redlines: generacion de texto alternativo para clausulas, con calidad limitada segun las metricas reportadas.
- Inferencia en CPU: todos los componentes estan pensados para ejecutarse sin GPU.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Triaje inicial de contratos en despachos pequenos: el extractor de clausulas (micro-F1 0,8678 en LEDGAR) permite segmentar y etiquetar automaticamente un contrato antes de la revision humana, reduciendo el tiempo de lectura inicial.
- Revision de NDA en entornos con requisitos de confidencialidad: al ejecutarse en CPU y en local, el pipeline no envia documentos legales a servicios externos, lo que encaja con politicas de privacidad estrictas.
- Marcado de riesgos en contratos de suministro o servicios: el flagger (precision 0,4835 y recall 0,5552 en clausulas de alto riesgo) sirve como senal de alerta para priorizar la revision humana de las clausulas mas sensibles.
- Deteccion de clausulas no estandar en plantillas corporativas: el detector (exactitud 0,8149 en ContractNLI) puede integrarse en un flujo de aprobacion para marcar desviaciones respecto a la plantilla estandar antes de la firma.
- Asistencia a la redaccion de redlines: el sugeridor Mamba puede proponer borradores de clausulas alternativas, siempre con revision humana obligatoria dado su ROUGE-L de 0,5008 frente al profesor.
- Clasificacion masiva de clausulas en corpus legales: los modelos BiGRU int8 de 8,5 MB permiten procesar grandes volumenes de contratos en CPU con bajo coste de infraestructura.
- Integracion en pipelines de compliance documental: el conjunto de clasificadores puede encadenarse para extraer, evaluar riesgo y detectar anomalias en un unico flujo offline.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|---|
| legal-clause-extractor | LEDGAR test | micro-F1 | 0,8678 |
| legal-risk-flagger | CUAD test | exactitud por nivel | 0,8523 |
| legal-risk-flagger | CUAD test (alto riesgo) | precision / recall | 0,4835 / 0,5552 |
| legal-nonstandard-detector | ContractNLI test | exactitud | 0,8149 |
| legal-nonstandard-detector | ContractNLI test | macro-F1 | 0,7566 |
| legal-redline-suggester | 40 clausulas held-out | ROUGE-L vs profesor | 0,5008 (debil) |

## Requisitos de hardware

- VRAM estimada: no aplica; los modelos estan disenados para inferencia en CPU.
- GPU recomendadas: no se requiere GPU; el autor etiqueta el modelo con "cpu".
- Cabe en consumer GPU: si, aunque el diseno apunta a ejecucion en CPU.
- Opciones de despliegue: PyTorch (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El paquete es un conjunto de clasificadores ligeros y un generador pequeno especifico para dominio legal, sin alternativas documentadas en la model card.

## Limitaciones y advertencias

- El autor indica explicitamente que es una ayuda automatizada de revision y no asesoramiento legal.
- El componente legal-redline-suggester tiene un rendimiento debil (ROUGE-L 0,5008 frente al profesor) y no deberia usarse sin revision humana.
- El flagger de alto riesgo presenta precision y recall moderados (0,4835 / 0,5552), con riesgo de falsos positivos y falsos negativos.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- El codigo de entrenamiento esta en un repositorio GitHub privado, lo que limita la reproducibilidad y auditoria.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no sustituye la revision de un profesional legal.
- No se documentan mecanismos de mitigacion de alucinacion en el componente generativo.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-legal-contract-reviewer
