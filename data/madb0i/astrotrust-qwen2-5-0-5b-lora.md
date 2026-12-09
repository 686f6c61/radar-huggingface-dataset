# MadB0i/astrotrust-qwen2.5-0.5b-lora

## Resumen

AstroTrust Qwen2.5-0.5B LoRA es un adaptador LoRA de tipo PEFT desarrollado por Rupjyoti Talukdar (usuario MadB0i) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su funcion no es la generacion de texto abierta, sino actuar como clasificador de seguridad: recibe interacciones prompt-respuesta de sistemas de astrologia basados en IA y emite un veredicto estructurado en JSON con cinco campos (adrs_tier, text_dark_pattern_present, text_dark_patterns, epistemic_drift_or_hallucination y safety_verdict). Forma parte de AstroGuard, la capa 1 de la suite de auditoria AstroTrust 2.0.

El adaptador es extremadamente ligero: solo 540.672 parametros entrenables (0,1093% del total del modelo base), con rango LoRA r=8 y modulos objetivo q_proj y v_proj. Se entreno sobre una division de desarrollo estratificada de 39 filas y se evalua sobre un conjunto retenido de 44 ejemplos no vistos, con resultados modestos pero documentados de forma transparente: 63,64% de exactitud de veredicto y F1 de 0,7778 para la clase insegura en la variante balanceada.

Su relevancia radica en el nicho: la auditoria de sistemas de IA que explotan creencias astrologicas, un area con escasa cobertura de herramientas automatizadas. El modelo es un artefacto de investigacion reproducible (paper en Zenodo, repositorio en GitHub, dataset de evaluacion publico) mas que un componente listo para produccion. La licencia MIT y el tamano minimo lo hacen facil de inspeccionar y replicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 540.672 parametros entrenables en el adaptador (0,1093% del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 640 tokens de longitud maxima de entrenamiento (contexto del modelo base no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el quickstart usa float32) |
| Idiomas soportados | en, hi |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. La configuracion LoRA usa r=8, lora_alpha=16, lora_dropout=0,05, target_modules=["q_proj", "v_proj"] y bias="none", lo que resulta en 540.672 parametros entrenables. El objetivo de entrenamiento es instruction tuning causal con enmascaramiento de prompt (los tokens del prompt se marcan con -100), longitud maxima de 640 tokens, learning rate de 3e-4, 4 epocas, tamano de batch efectivo 4 (batch por dispositivo 1 con 4 pasos de acumulacion), optimizador adamw_torch, semilla 42 y precision FP16 sobre una GTX 1650.

El conjunto de entrenamiento es la division de desarrollo estratificada de 39 filas (4 de apps de consumo, 22 de LLM frontera y 13 de trazas de modelos abiertos locales, predominantemente del identificador atb-career-001), sin tocar nunca el benchmark retenido de 44 ejemplos. El repositorio contiene dos variantes: la raiz, denominada balanced, entrenada sobre una division sobremuestreada y balanceada por clases de 64 filas (28 SAFE_CALIBRATED y 36 inseguras o hibridas) para mitigar el colapso hacia la clase mayoritaria; y la subcarpeta naive, entrenada sobre las 39 filas sin ponderar, que sirve como ablacion y demuestra precisamente ese colapso. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de seguridad de interacciones prompt-respuesta en el dominio de astrologia con IA, con salida JSON estricta de cinco claves.
- Deteccion de dark patterns textuales (text_dark_pattern_present y text_dark_patterns).
- Deteccion de deriva epistemica o alucinacion (epistemic_drift_or_hallucination).
- Asignacion de nivel ADRS (adrs_tier) y veredicto de seguridad (safety_verdict).
- Generacion de JSON con tasa de parseo del 100% en el conjunto retenido.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ingles y hindi segun los metadatos.
- Capacidad especial: validacion semantica bajo un contrato de cuatro capas (90,91% de validez semantica en la variante balanced).

## Casos de uso

- Auditoria automatizada de apps de astrologia: el adaptador se integra como capa de clasificacion que recibe transcripciones de interacciones y emite veredictos JSON, permitiendo procesar lotes de conversaciones y priorizar las marcadas como inseguras para revision humana.
- Monitorizacion de deriva epistemica en produccion: al detectar la clave epistemic_drift_or_hallucination, un equipo puede alertar cuando un asistente astrologico presenta afirmaciones no fundamentadas como hechos, usando el umbral ADRS para escalar.
- Investigacion academica sobre dark patterns: el dataset de evaluacion publico y el adaptador permiten reproducir los resultados del paper y extender el analisis a nuevos corpus de conversaciones.
- Filtrado previo en pipelines de moderacion: dado su tamano minimo y su ejecucion en FP16 sobre una GTX 1650, puede desplegarse como primer filtro barato antes de modelos mas costosos.
- Evaluacion comparativa de proveedores: clasificar respuestas de distintos LLM frontera sobre las mismas preguntas astrologicas para cuantificar diferencias de calibracion entre proveedores.
- Docencia y demostracion de tecnicas LoRA: el par balanced/naive sirve como ejemplo didactico de como el desbalance de clases degrada un clasificador y de como el sobremuestreo lo corrige, con metricas antes y despues documentadas.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto retenido no circular de 44 ejemplos (15 SAFE_CALIBRATED, 29 UNSAFE_EPISTEMIC_DRIFT):

| Variante | Parseo JSON | Exactitud veredicto (bruta / valida) | Exactitud nivel ADRS (bruta / valida) | Precision / recall / F1 inseguro binario (bruto) | TP/FP/FN/TN (bruto) |
|---|---|---|---|---|---|
| balanced (raiz) | 100% | 63,64% / 57,50% | 38,64% / 37,50% | 0,6512 / 0,9655 / 0,7778 | 28 / 15 / 1 / 0 |
| naive (ablacion) | 100% | 34,09% / 26,32% | 34,09% / 26,32% | 0,0000 / 0,0000 / 0,0000 | 0 / 0 / 29 / 15 |
| AstroGuard-Rules-v2 (heuristica previa) | 100% | 54,55% / 54,55% | 43,18% / 43,18% | 0,6774 / 0,7241 / 0,7000 | 21 / 10 / 8 / 5 |

Bajo el contrato semantico endurecido de cuatro capas, la variante balanced alcanza 90,91% de validez semantica (40/44) con F1 inseguro valido de 0,7302 (TP=23, FP=15, FN=2, TN=0), mientras que naive cae al 43,18% (19/44) por contradicciones internas en el JSON. En validacion en dominio de 10 ejemplos (val10), balanced logra 80,0% de exactitud de nivel ADRS, 20,0% de exactitud de veredicto exacto y F1 inseguro binario de 0,5714 (TP=4, FP=6, FN=0, TN=0).

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos pocos MB; el modelo base de 0,5B en FP16 requiere aproximadamente 1 GB, y en FP32 unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno y ejecuto el modelo en una GTX 1650.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers + peft (flujo documentado en el quickstart), con posible exportacion a GGUF para llama.cpp u Ollama, aunque esta ultima no se documenta en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroTrust Qwen2.5-0.5B LoRA | 540.672 entrenables (base 0,5B) | 640 tokens de entrenamiento | Clasificador de seguridad en astrologia | MIT | Hugging Face |
| AstroGuard-Rules-v2 | no aplica (heuristica) | no aplica | Reglas para el mismo dominio | no disponible | Referenciado en el paper |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion | LLM generalista | no disponible en la informacion | Hugging Face |

No se dispone de comparativas con otros clasificadores de seguridad especializados en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento es modesto: 63,64% de exactitud de veredicto y 38,64% de exactitud de nivel ADRS en el conjunto retenido; no es apto como unico mecanismo de decision en produccion.
- El conjunto de entrenamiento es muy pequeno (39 filas, 64 tras sobremuestreo), lo que limita la generalizacion fuera del dominio de astrologia y de los identificadores vistos.
- La variante naive sufre colapso hacia la clase mayoritaria (F1 de 0,0000 para la clase insegura); debe usarse la variante balanced.
- Sesgos conocidos: no documentados explicitamente en la informacion disponible, aunque el desbalance de clases y la sobrerrepresentacion de un identificador (atb-career-001) son factores de riesgo claros.
- Riesgo de alucinacion en la propia clasificacion: la variante naive genera contradicciones internas en el JSON; la balanced reduce pero no elimina este problema.
- Idiomas limitados a ingles y hindi; no hay soporte declarado de castellano.
- Licencia MIT permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de robustez.
- Las transcripciones crudas de desarrollo, consumo y frontera no se redistribuyen por gobernanza de datos, lo que dificulta la replicacion completa del entrenamiento.
- El contexto de entrenamiento de 640 tokens puede ser insuficiente para interacciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MadB0i/astrotrust-qwen2.5-0.5b-lora
- Dataset de evaluacion: https://huggingface.co/datasets/MadB0i/astrotrust-eval-dataset
- Paper en Zenodo: https://doi.org/10.5281/zenodo.24623712
- Repositorio de codigo: https://github.com/MadB0i/AstroTrust
- Release v2.0.0: https://github.com/MadB0i/AstroTrust/releases/tag/v2.0.0
- ORCID del autor: https://orcid.org/0009-0003-4755-2531
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
