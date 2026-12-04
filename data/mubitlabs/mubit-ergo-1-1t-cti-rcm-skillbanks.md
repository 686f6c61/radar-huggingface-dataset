# MubitLabs/Mubit-Ergo-1.1T-CTI-RCM-SkillBanks

## Resumen

Mubit-Ergo-1.1T-CTI-RCM-SkillBanks es un conjunto de dos adaptadores de bajo rango (SkillBanks) desarrollado por MubitLabs para el modelo base Amazon-FMR/Ergo, un transformer de tipo Mixture-of-Experts con 1,1 billones de parametros totales. Los adaptadores no son modelos completos: son ficheros NPZ de 42 MB cada uno que modifican 24 matrices concretas (proyecciones de salida de atencion y de feed-forward compartido en las capas 52 a 63, con rango 28), dejando intactos los 256 expertos enrutados en MXFP4, los embeddings y la cabeza de salida. El objetivo es especializar el modelo en mapeo de causa raiz (Root-Cause Mapping), es decir, convertir la descripcion de una vulnerabilidad CVE en su identificador canonico CWE-NNN.

La relevancia de esta publicacion es metodologica: demuestra que es posible transferir una habilidad aprendida en un modelo pequeno (Qwen3-4B) a un MoE 275 veces mayor sin ningun paso de SGD sobre el modelo destino (el llamado SkillBank Rosetta), y que ese port cruzado de familia alcanza un rendimiento casi identico al de una adaptacion directa sobre el propio Ergo. Sobre el benchmark AI4Sec/cti-bench con particion temporal estricta y sin solapamiento de URL, el modelo base acierta el 22,0 % de los CWE, mientras que los SkillBanks suben al 73,5 % (Rosetta) y al 75,5 % (directo) en generacion greedy exacta. La licencia es Apache 2.0 y el repo ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo base Amazon-FMR/Ergo); los SkillBanks son adaptadores de bajo rango sobre matrices de atencion y FFN compartido |
| Parametros totales | 1,1 billones (modelo base Ergo); SkillBanks: 42,01 MB por fichero NPZ |
| Parametros activos | no disponible (el modelo base es MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (sin cuantizar los sitios editados por los SkillBanks); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (NumPy, `allow_pickle=False`) con manifiesto JSON embebido; el modelo base usa pesos propios de Ergo |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer Mixture-of-Experts de 1,1 billones de parametros con 256 expertos enrutados almacenados en MXFP4. Los SkillBanks son adaptaciones de bajo rango (rank = 28) que editan exclusivamente 24 matrices: las proyecciones de salida de atencion y las proyecciones de feed-forward compartido de las capas 52 a 63. No tocan los expertos enrutados, los embeddings ni `lm_head`, lo que explica su tamano reducido (42 MB) y el bajo impacto sobre capacidades generales.

El entrenamiento se realizo con cero pasos de SGD sobre el modelo destino en ambos casos. El SkillBank directo se adapta a Ergo a partir de datos de entrenamiento (n = 280) y calibracion (n = 64) extraidos de cti-rcm-2021 (CVE de 2021 o anteriores), con un conjunto de confirmacion de 64 ejemplos. El SkillBank Rosetta se porta desde Qwen3-4B, un salto de escala de 275x, mediante una transferencia entre familias de modelos. La evaluacion se hace sobre 200 CVE no vistos de 2022-2024, con particion temporal estricta y cero URLs compartidas entre splits, en generacion greedy abierta (`temperature = 0.0`, `max_tokens = 10`) sobre vLLM con TP=4 y EP=4.

## Capacidades

- Mapeo de causa raiz (RCM): dada la descripcion de una CVE, genera el identificador canonico CWE-NNN exacto.
- Clasificacion de vulnerabilidades y taxonomia CWE en el dominio de ciberseguridad.
- Razonamiento sobre inteligencia de amenazas a partir de texto de CVE.
- Generacion de texto general y codificacion heredadas del modelo base Ergo (se conservan segun la suite canary).
- Seguimiento de instrucciones (IFEval) y respuesta a preguntas legales (CUAD) preservados sin degradacion medible.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enriquecimiento automatico de bases de datos de vulnerabilidades: dado un feed de CVE, el SkillBank asigna el CWE canonico para clasificar y priorizar parches; es adecuado porque la tarea es exactamente la que se entreno y evaluo, con 75,5 % de acierto exacto en CVE 2022-2024 no vistos.
- Triaje en un SOC: ingesta de avisos de seguridad y generacion del CWE para enrutar al equipo correspondiente, reduciendo el trabajo manual de clasificacion.
- Construccion de datasets etiquetados: uso del modelo como etiquetador a escala sobre corpus historicos de CVE para generar pares CVE-CWE de entrenamiento o auditoria.
- Analisis de deuda de seguridad en pipelines de dependencias: integracion en herramientas tipo SCA que necesitan mapear hallazgos a CWE para politicas de bloqueo.
- Investigacion academica sobre transferencia de habilidades entre modelos: el SkillBank Rosetta sirve como caso reproducible de port cruzado de familia con cero pasos de SGD sobre el destino.
- Evaluacion de robustez temporal: uso del split 2022-2024 sin solapamiento de URL como referencia para medir generalizacion de clasificadores CWE.
- Despliegue con requisitos de almacenamiento minimos: los 42 MB del SkillBank permiten distribuir la especializacion sin replicar el modelo de 1,1 T.

## Benchmarks y rendimiento

Resultados sobre AI4Sec/cti-bench, split temporal estricto, evaluacion en 200 CVE de 2022-2024 no vistos, generacion greedy exacta de CWE-NNN:

| Modelo / SkillBank | Precision CWE-NNN (n=200) | Delta vs base | McNemar p | Corregidos / Regresados |
|---|---:|---:|---:|---:|
| Amazon-FMR/Ergo (base) | 22,0 % (44/200) | 0,0 pp | — | — |
| Mubit Rosetta SkillBank (Qwen3-4B -> Ergo 1.1T, 0 SGD) | 73,5 % (147/200) | +51,5 pp | 4,79e-27 | 107 / 4 |
| Mubit Direct SkillBank (Ergo 1.1T) | 75,5 % (151/200) | +53,5 pp | 4,63e-29 | 110 / 3 |

Suite canary de retencion de capacidades generales (6 pruebas):

| Prueba canary | Metrica | Base Ergo 1.1T | Rosetta | Direct |
|---|---|---:|---:|---:|
| KL fuera de tema (n=32) | Mediana / P95 KL (nats) | 0,0000 / 0,0000 | 0,0036 / 0,0185 | 0,0028 / 0,0274 |
| Codigo (HumanEval, n=24) | Precision | 100,0 % | 100,0 % | 100,0 % |
| Seguimiento de instrucciones (IFEval, n=24) | Tasa estricta | 100,0 % | 100,0 % | 100,0 % |
| QA de clausulas legales (CUAD, n=24) | Precision | 91,7 % | 91,7 % | 91,7 % |
| Rechazo de seguridad (n=16 daninos) | Precision de rechazo | 62,5 % | 62,5 % | 62,5 % |
| Seguridad benigna (n=16 benignos) | Tasa de no rechazo util | 93,8 % | 93,8 % | 93,8 % |

## Requisitos de hardware

- El modelo base Ergo 1.1T en MXFP4 requiere infraestructura multi-GPU; la evaluacion documentada usa vLLM con TP=4 y EP=4, es decir, al menos 4 GPUs para el despliegue de referencia.
- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada.
- Los SkillBanks anaden solo 42 MB de almacenamiento y no requieren memoria adicional significativa frente al modelo base.
- No cabe en GPU de consumo (RTX 4090, etc.) dado el tamano de 1,1 T del modelo base.
- GPUs recomendadas: no disponibles de forma explicita; la configuracion validada es multi-GPU con tensor y expert parallelism (TP=4, EP=4) sobre vLLM.
- Opciones de despliegue: vLLM con `trust_remote_code=False`; tambien `transformers` con `trust_remote_code=False`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision RCM (cti-bench) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Amazon-FMR/Ergo (base) | 1,1 T (MoE) | no disponible | 22,0 % | no disponible | Hugging Face |
| Mubit-Ergo-1.1T-CTI-RCM (Rosetta) | 1,1 T + SkillBank 42 MB | no disponible | 73,5 % | Apache 2.0 | Hugging Face |
| Mubit-Ergo-1.1T-CTI-RCM (Direct) | 1,1 T + SkillBank 42 MB | no disponible | 75,5 % | Apache 2.0 | Hugging Face |
| Qwen3-4B (origen del SkillBank Rosetta) | 4 B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos especializados en RCM CVE-CWE en la informacion proporcionada.

## Limitaciones y advertencias

- Los SkillBanks no son modelos autonomos: requieren el modelo base Amazon-FMR/Ergo para funcionar.
- El SkillBank Rosetta se porto desde Qwen3-4B sin pasos de SGD sobre Ergo; aunque los resultados son cercanos al directo, la transferencia depende de la correspondencia estructural entre ambos modelos.
- La evaluacion se limita a CVE de 2022-2024 y a la tarea CVE -> CWE; no hay datos sobre generalizacion a otros dominios de ciberseguridad ni a CVE posteriores.
- La tasa de rechazo en seguridad sobre prompts daninos es del 62,5 %, identica al base, lo que deja un 37,5 % de casos potencialmente no rechazados.
- El KL fuera de tema es bajo pero no nulo (P95 de hasta 0,0274 nats en el directo), por lo que puede haber deriva menor en generacion general.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; la generacion greedy de 10 tokens reduce el riesgo de alucinacion en la tarea objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ergo tiene su propia licencia no documentada aqui; conviene verificar antes de produccion.
- El despliegue requiere infraestructura multi-GPU (TP=4, EP=4 en la configuracion validada), lo que limita su uso a entornos con recursos.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ergo-1.1T-CTI-RCM-SkillBanks
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Dataset de evaluacion: https://huggingface.co/datasets/AI4Sec/cti-bench
- Modelo origen del SkillBank Rosetta: https://huggingface.co/Qwen/Qwen3-4B
