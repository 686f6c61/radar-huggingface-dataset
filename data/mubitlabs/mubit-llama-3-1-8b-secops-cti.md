# MubitLabs/Mubit-Llama-3.1-8B-SecOps-CTI

## Resumen

Mubit-Llama-3.1-8B-SecOps-CTI es un modelo de lenguaje especializado en ciberseguridad desarrollado por MubitLabs. Se construye a partir de NousResearch/Meta-Llama-3.1-8B-Instruct mediante una tecnica propia de "programacion directa del espacio de pesos" (actualizaciones 2D tipo highway proyectadas sobre el subespacio nulo, integradas directamente en los pesos `.safetensors` sin necesidad de adaptadores en tiempo de ejecucion). El resultado es un checkpoint BF16 autonomo de 8.030 millones de parametros que se sirve con el stack estandar de transformers o vLLM.

El modelo esta afinado para triaje de Cyber Threat Intelligence (CTI): preguntas de conocimiento tipo MCQ, mapeo de causa raiz CVE a CWE, prediccion de vectores CVSS v3.1 e identificacion de tecnicas MITRE ATT&CK. El objetivo declarado es mejorar estas tareas sin degradar las capacidades generales de instruccion y conocimiento del modelo base, algo que el autor documenta con evaluaciones pareadas y bootstrap al 95%.

Es relevante porque aborda una tarea acotada y medible (enriquecimiento de alertas SOC) con ganancias estadisticamente significativas en los cuatro benchmarks publicos de CTI reportados, manteniendo retencion general (IFEval y MMLU practicamente planos). La licencia es la Llama 3.1 Community License y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | pesos publicados en BF16; cuantizaciones GGUF/AWQ/GPTQ no disponibles en la informacion proporcionada |
| Idiomas soportados | ingles (`en`) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer decoder-only denso, con RoPE y GQA en el modelo base). Sobre ese checkpoint, MubitLabs aplica lo que denomina "direct weight-space programming": actualizaciones 2D tipo highway proyectadas sobre el subespacio nulo y horneadas directamente en los pesos estandar, de modo que el artefacto final es un unico conjunto de safetensors sin LoRA ni adaptadores en runtime. El checkpoint se distribuye en BF16.

El entrenamiento utiliza exclusivamente datos anteriores a 2023 para evitar contaminacion: CVEs de NVD de 2018 a 2022, el subconjunto `wmdp-cyber` de `cais/wmdp` y datos STIX de MITRE ATT&CK. El autor declara cero solapamiento con CTIBench 2023-2024 ni con CVEs nuevos de NVD de 2026, y evalua sobre estos ultimos como conjunto "fresco" post-cutoff. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; la model card solo describe el ajuste supervisado sobre las cuatro tareas CTI.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento sobre conocimiento de ciberseguridad (CTI MCQ).
- Mapeo de causa raiz CVE a CWE.
- Prediccion del vector CVSS v3.1 (las ocho metricas: AV, AC, PR, UI, S, C, I, A).
- Identificacion de tecnicas MITRE ATT&CK a partir de descripciones de amenazas.
- Instruccion general y conocimiento enciclopedico preservados (IFEval y MMLU casi planos respecto al base).
- Compatible con text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje de alertas SOC: el modelo clasifica y enriquece alertas con contexto CTI y etiquetas CWE, reduciendo el trabajo manual de nivel 1; su ventana de 32.768 tokens permite incluir descripciones de CVE, logs y contexto de activos en un mismo prompt.
- Etiquetado CWE en pipelines de vulnerabilidades: dado un CVE, el modelo emite la CWE de causa raiz, lo que permite clasificar backlog de parches por clase de debilidad y priorizar revisiones.
- Enriquecimiento de vectores CVSS v3.1: el modelo genera la cadena `CVSS:3.1/...` y el sistema calcula la puntuacion 0.0-10.0 con una calculadora determinista, tal como recomienda el autor; util para pre-rellenar tickets de vulnerabilidad.
- Mapeo a MITRE ATT&CK: a partir de informes de amenazas o descripciones de TTPs, el modelo extrae el conjunto de tecnicas para alimentar detecciones y matrices de cobertura.
- Asistente de analisis en mesa de ayuda de seguridad: responde preguntas de conocimiento CTI (familias de malware, tacticas, marcos) en ingles, con contexto conversacional multi-turno.
- Generacion de resumenes de inteligencia: dado un boletin o aviso, el modelo produce un resumen tecnico con CVE, CWE y vector CVSS propuestos para revision humana antes de publicacion.
- Evaluacion comparativa interna: sirve como baseline especializado para medir la calidad de otros modelos en tareas CTI usando los mismos prompts y decodificacion greedy.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificacion greedy (`temperature=0.0`) y comparacion pareada frente al modelo base, con intervalos de confianza bootstrap al 95% (`*` = estadisticamente significativo).

| Benchmark | Metrica | n | Base | Mubit CTI-8B | Delta pareado [IC 95%] | G/P |
|---|---|---:|---:|---:|---|---:|
| CTIBench-MCQ | Exactitud | 500 | 35,4% | 65,8% | +30,4 pp [+25,2, +35,4]* | 187/35 |
| CTIBench-VSP | Vector exacto de 8 metricas | 400 | 18,8% | 26,8% | +8,0 pp [+4,0, +12,0]* | 52/20 |
| CTIBench-VSP | Exactitud por metrica | 400 | 71,6% | 72,9% | +1,3 pp [-0,1, +2,9] | 128/108 |
| CTIBench-RCM | CWE exacta | 400 | 62,0% | 66,5% | +4,5 pp [+0,5, +8,0]* | 38/20 |
| NVD-Fresh (CVEs 2026) | CWE exacta | 320 | 29,4% | 33,8% | +4,4 pp [+0,3, +8,8]* | 31/17 |
| ATT&CK Extraction (manual) | Conjunto exacto de tecnicas | 55 | 7,3% | 14,5% | +7,3 pp [+0,0, +16,4] | 5/1 |
| IFEval (retencion general) | Estricto total | 541 | 74,5% | 75,6% | +1,1 pp [-1,8, +4,1] | 39/33 |
| MMLU (retencion general) | Exactitud | 969 | 70,1% | 69,2% | -0,8 pp [-3,5, +1,9] (NS) | 83/91 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache; con contexto completo de 32.768 tokens el consumo crece de forma notable, por lo que se recomienda GPU de 24 GB o superior.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; en consumer de 16 GB (RTX 4080, 4070 Ti Super) cabe solo con cuantizacion o contexto reducido.
- Despliegue: vLLM (`--dtype bfloat16 --max-model-len 32768`), transformers con `device_map="auto"`, text-generation-inference (tag `text-generation-inference`); llama.cpp/Ollama requeririan conversion a GGUF no publicada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Llama-3.1-8B-SecOps-CTI | 8,03 B | 32.768 | Afinado CTI (CWE/CVSS/ATT&CK) | Llama 3.1 Community | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B-Instruct (base) | 8,03 B | 32.768 | Instruccion general | Llama 3.1 Community | Hugging Face |
| Modelos CTI genericos de 7-8 B | 7-8 B | variable | Instruccion general sin afinado CTI | variable | Hugging Face |

La comparativa cuantitativa disponible es la del propio autor frente al base: Mubit gana en las cuatro tareas CTI y mantiene IFEval/MMLU. No se dispone de comparaciones con otros modelos especializados en ciberseguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se declara soporte de castellano ni otros idiomas; el uso en produccion multilingue requeriria validacion adicional.
- Calcular la puntuacion CVSS de forma determinista: el error absoluto medio en puntuacion numerica en texto libre empeoro (1,70 a 2,04), aunque la exactitud del vector mejoro; conviene parsear la cadena y calcular el score con una herramienta CVSS v3.1.
- Extraccion ATT&CK mas conservadora: el F1 multi-etiqueta en `hand/cti` bajo ligeramente (82,7% a 80,2%) y `all_found` cayo (35,7% a 31,4%) por predicciones mas breves; el conjunto exacto mejoro pero la cobertura puede ser menor.
- Riesgo de alucinacion: como cualquier LLM, puede inventar CVE, CWE o vectores CVSS plausibles; requiere revision humana en el flujo SOC.
- Sesgos: no se documentan evaluaciones de sesgo ni suites de jailbreak adversariales (HarmBench/AdvBench) sobre este checkpoint v3.
- Uso previsto restringido: triaje de alertas SOC, etiquetado CWE y enriquecimiento CVSS con revision humana; no apto para remediacion autonoma ni generacion de exploits ofensivos.
- Licencia Llama 3.1 Community: restricciones de uso comercial y de redistribucion segun los terminos de Meta; revisar antes de desplegar en producto.
- Sin datos de cuantizacion oficial: no hay GGUF, AWQ ni GPTQ publicados en la informacion disponible, lo que limita el despliegue en hardware consumer de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-SecOps-CTI
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset de evaluacion CTIBench: https://huggingface.co/datasets/AI4Sec/cti-bench
- Dataset WMDP: https://huggingface.co/datasets/cais/wmdp
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- MITRE ATT&CK (datos STIX): https://attack.mitre.org/
- NVD (National Vulnerability Database): https://nvd.nist.gov/
