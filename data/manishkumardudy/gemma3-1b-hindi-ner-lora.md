# manishkumardudy/gemma3-1b-hindi-ner-lora

## Resumen
`gemma3-1b-hindi-ner-lora` es un adaptador LoRA de PEFT desarrollado por Manish Kumar sobre el modelo base `google/gemma-3-1b-it` (1.000 millones de parametros) de Google. Su proposito es la extraccion de entidades nombradas (NER) en hindi, devolviendo un objeto JSON estricto por frase con las categorias PER (persona), ORG (organizacion) y LOC (localizacion). El adaptador anade 13.045.760 parametros entrenables (aproximadamente el 1,288 % del total) sobre las capas de atencion y MLP del transformer.

El modelo resuelve un problema concreto de ingenieria: convertir texto hindi no estructurado en salida JSON valida y consumible por pipelines, algo que el modelo base solo logra de forma muy limitada en modo few-shot (F1 de 0,3119 frente a 0,7652 del adaptador). Es relevante porque demuestra que un adaptador ligero de ~13 millones de parametros, entrenado en una unica GPU Tesla T4 en FP32, puede mejorar de forma sustancial una tarea de extraccion estructurada en un idioma de bajos recursos como el hindi.

El repositorio ocupa 0,1 GB e incluye solo el adaptador y los ficheros del tokenizador, no los pesos base de Gemma. La licencia declarada es la licencia Gemma, y el idioma soportado es exclusivamente hindi (`hi`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Gemma 3 1B Instruct) con adaptador LoRA de PEFT |
| Parametros totales | 1.012.931.712 (modelo base) + 13.045.760 entrenables en el adaptador (~1,288 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar sobre `google/gemma-3-1b-it` |

Detalles adicionales del adaptador: metodo LoRA con rango 16, alpha 32 y dropout 0,05; modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; entrenado en precision FP32 sobre una NVIDIA Tesla T4.

## Arquitectura y entrenamiento
El modelo es un transformer causal decoder-only de la familia Gemma 3 en su variante de 1.000 millones de parametros, ajustado mediante instrucciones (instruct). Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 que afecta a las proyecciones de atencion (query, key, value y output) y a las proyecciones del bloque MLP (gate, up y down). El adaptador no modifica los pesos base, que deben descargarse por separado desde el repositorio gated de Google.

El entrenamiento se realizo sobre una muestra de 12.000 filas extraida de un pool limpio de 286.004 filas, derivado a su vez de una auditoria determinista (semilla 42) de 300.000 filas del corpus `ai4bharat/naamapadam` en configuracion hindi. Los ejemplos sin entidades se limitaron al 25 %. La ejecucion final codifico y uso 11.965 filas (35 descartadas por longitud de secuencia), y la validacion de 1.000 filas uso 992 (8 descartadas). No se documento el uso de RLHF ni DPO; el ajuste es supervisado sobre pares de frase y JSON objetivo. Se uso una unica semilla de entrenamiento (42).

## Capacidades
- Extraccion de entidades nombradas en hindi con las categorias PER, ORG y LOC.
- Generacion de salida JSON estricta con el esquema `{"entities": [{"text": "...", "type": "..."}]}`; para frases sin entidades devuelve `{"entities": []}`.
- Generacion de texto conversacional heredada del modelo base `gemma-3-1b-it`.
- Cumplimiento de esquema validado: 867 de 867 salidas (100 %) fueron JSON y esquema validos en el conjunto de test.
- Capacidad de seguir instrucciones de formato gracias al ajuste instruct del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso
- Extraccion de entidades en articulos de prensa hindi: el modelo convierte frases en JSON con personas, organizaciones y lugares, lo que permite alimentar bases de datos de conocimiento o indices de busqueda sin postprocesado manual.
- Enriquecimiento de corpus para investigacion en PNL: procesar grandes volumenes de texto hindi para anotar entidades de forma automatica y revisar despues las salidas, dado que el modelo esta pensado para investigacion y experimentacion.
- Construccion de pipelines de analisis de opinion o monitorizacion de medios: identificar que personas y organizaciones se mencionan en noticias y agregar frecuencias por entidad.
- Prototipado de asistentes de extraccion estructurada: integrar el adaptador en un flujo que reciba texto libre en hindi y devuelva JSON consumible por un backend, gracias a la validez de esquema del 100 % en el conjunto evaluado.
- Anotacion asistida para etiquetado humano: preanotar entidades en hindi y usarlas como punto de partida para revision manual, reduciendo el coste de anotacion en proyectos de datos.
- Investigacion sobre comportamiento de modelos con salida restringida por JSON: el adaptador sirve como caso de estudio de como un LoRA pequeno mejora el cumplimiento de esquema frente al modelo base en modo few-shot (F1 de 0,7652 frente a 0,3119).
- Evaluacion comparativa de tecnicas de limpieza de datos: el repositorio documenta una ablacion entre datos limpios y sin filtrar (F1 de 0,7652 frente a 0,7755), util para estudiar el impacto de la limpieza en NER.

## Benchmarks y rendimiento
Evaluacion sobre el fichero de test hindi de 867 filas del proyecto, con un scorer estricto a nivel de entidad (coincidencia de texto normalizado y tipo). Las salidas JSON o de esquema invalidas cuentan como cero predicciones.

| Entidad | Precision | Recall | F1 |
|---|---:|---:|---:|
| PER | 0,7880 | 0,8139 | 0,8007 |
| ORG | 0,6702 | 0,7314 | 0,6995 |
| LOC | 0,7729 | 0,7818 | 0,7773 |
| Micro global | 0,7498 | 0,7812 | 0,7652 |

Datos adicionales de la evaluacion:
- Intervalo de confianza bootstrap al 95 % (2.000 remuestreos) para el F1 global: 0,7442-0,7858.
- Validez estricta de esquema: 867/867 (100 %; 0 invalidas).
- F1 del modelo base en modo few-shot: 0,3119 (IC 95 %: 0,2813-0,3446).
- Diferencia emparejada ajustado menos baseline: +0,4208 a +0,4872 de F1.
- Coste de inferencia: 2.338,29 segundos (38,97 minutos) para 867 frases, batch size 1, Tesla T4; 2,70 segundos por frase de media.
- Ablacion de limpieza de datos: datos sin filtrar 0,7755 frente a datos limpios 0,7652; IC 95 % emparejado limpio menos sin filtrar [-0,0280, +0,0072], sin beneficio estadisticamente claro.

Estos resultados describen este conjunto de datos y protocolo de evaluacion concretos; no constituyen una afirmacion de rendimiento general de NER en hindi en otros dominios.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base tiene 1.012.931.712 parametros; en FP16/BF16 los pesos ocupan aproximadamente 2 GB, y en cuantizacion de 4 bits alrededor de 0,6-0,8 GB, mas overhead de activaciones y KV cache no cuantificado en la informacion disponible.
- GPU recomendadas: el adaptador se entreno en una NVIDIA Tesla T4; el modelo base de 1B cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4-6 GB de VRAM en FP16, y en GPUs integradas o de gama baja con cuantizacion.
- Opciones de despliegue: carga mediante `transformers` + `peft` (segun el ejemplo de la model card, con `AutoTokenizer`, `AutoModelForCausalLM` y `PeftModel`); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: 2,70 segundos por frase con batch size 1 en una Tesla T4, segun la evaluacion del autor; no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma3-1b-hindi-ner-lora` (adaptador LoRA) | 1.012.931.712 base + 13.045.760 adaptador | No disponible | NER hindi a JSON (PER/ORG/LOC) | Gemma | Hugging Face, requiere aceptar terminos del modelo base gated |
| `google/gemma-3-1b-it` (modelo base) | 1.012.931.712 | No disponible | Generacion de texto instruct general | Gemma | Hugging Face (gated) |
| Adaptadores NER hindi genericos | No disponible | No disponible | NER hindi | No disponible | No disponible |

La comparacion mas directa disponible es con el propio modelo base: en modo few-shot obtiene un F1 de 0,3119 frente a 0,7652 del adaptador, una mejora de mas de 0,42 puntos de F1. No se dispone de datos de otros adaptadores NER en hindi para establecer una comparativa adicional.

## Limitaciones y advertencias
- Los datos de entrenamiento provienen de una muestra pequena de 12.000 filas de un corpus con etiquetas proyectadas automaticamente desde ingles mediante alineamiento de palabras, por lo que persiste ruido en las etiquetas.
- La evaluacion cubre solo la configuracion hindi y los tipos de entidad PER, ORG y LOC; no se ha validado para otros idiomas ni otras categorias de entidad.
- El corpus fuente contiene ruido de transliteracion, ortografia, limites de entidad y entidades no detectadas.
- Una revision manual de 30 registros encontro desajustes de limite o span (12), entidades gold no detectadas (6), falsos positivos (6), discrepancias ortograficas (3), confusion de tipo de entidad (1) y posibles anomalias en las etiquetas gold (2).
- Se uso una unica semilla de entrenamiento (42); no se completo un experimento multi-semilla, por lo que la varianza del rendimiento no esta caracterizada.
- La ablacion de limpieza de datos no mostro un beneficio estadisticamente claro (los datos sin filtrar obtuvieron 0,7755 frente a 0,7652 de los limpios).
- La cobertura linguistica del modelo base Gemma 3 1B no debe inferirse de las variantes mayores de Gemma 3; este adaptador solo se evaluo en los datos hindi proporcionados.
- Uso fuera de alcance: no debe emplearse como unica base para decisiones que afecten a derechos, acceso a servicios, empleo, educacion, aplicaciones de la ley, inmigracion, atencion medica o situacion financiera; no esta validado para decisiones de alto riesgo, resolucion de identidad, vigilancia ni perfilado.
- Restricciones de licencia: la licencia Gemma impone terminos de uso que deben revisarse antes de un uso comercial; el dataset procesado asociado declara CC BY-NC 4.0, lo que restringe su uso a fines no comerciales.
- La metadata de licencia del dataset upstream presenta una discrepancia documentada: la model card muestra CC0-1.0 mientras que el script `naamapadam.py` declara CC BY-NC 4.0.
- El modelo base es gated: es necesario iniciar sesion en Hugging Face y aceptar los terminos de acceso antes de cargarlo.

## Enlaces
- Repositorio del adaptador en Hugging Face: https://huggingface.co/manishkumardudy/gemma3-1b-hindi-ner-lora
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset procesado (splits de investigacion): https://huggingface.co/datasets/manishkumardudy/naamapadam-hindi-ner-cleaned
- Dataset fuente Naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Revision de licencia de datos en GitHub: https://github.com/manishkumardudy/hindi-ner-gemma3-lora/blob/main/DATA_LICENSE_REVIEW.md
- Repositorio del proyecto en GitHub: https://github.com/manishkumardudy/hindi-ner-gemma3-lora
