# bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_c0345e5a

## Resumen

NovoMolGen_qwen3_5m_safe_atomwise_c0345e5a es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) publicado por bisectgroup, orientado a la generacion de moleculas. Se construye sobre la arquitectura Qwen3 con una configuracion muy reducida: 4.755.840 parametros totales (aproximadamente 4,76 millones), lo que lo situa en la categoria de modelos diminutos para generacion de texto especializado en notacion quimica.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, y este checkpoint concreto emplea `d_model = 192`, por lo que requiere aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / 192 = 2`). Esta particularidad es critica para la inferencia: no debe muestrearse directamente con `AutoModelForCausalLM` sin instalar el hook de escalado muP, algo que la funcion `load_novomolgen` del repositorio del autor gestiona automaticamente.

Su relevancia radica en ser un ejemplo de modelo especializado de muy bajo coste computacional para generacion molecular atomwise, con licencia Apache 2.0 y formato safetensors compatible con transformers y text-generation-inference. El checkpoint aparece publicado en el Hub con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags del Hub) |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 192 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 2 (384 / 192) |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Qwen3, es decir, un transformer decoder-only con atencion causal, adaptado al dominio quimico mediante preentrenamiento sobre representaciones de moleculas (generacion atomwise, segun el nombre del checkpoint). El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de parametrizacion que permite transferir hiperparametros optimos entre anchuras de modelo distintas; en este caso la anchura base es 384 y el checkpoint tiene anchura 192.

Como consecuencia directa de muP, la lectura de logits debe escalarse con el factor `384 / d_model`, que para este checkpoint vale 2. El autor advierte explicitamente de que muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador produce una temperatura efectiva incorrecta. El numero de tokens de entrenamiento, la composicion exacta del dataset, y si hubo etapas de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto especializado en quimica y generacion molecular atomwise (segun tags `chemistry` y `molecular-generation`).
- Generacion autoregresiva de secuencias en notacion quimica (el formato exacto de la representacion no se detalla en la informacion disponible).
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun los tags del Hub.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear secuencias moleculares en lote para construir conjuntos de candidatos que despues se filtran con criterios de docking o propiedades fisicoquimicas. Su tamano de 4,76 M de parametros permite generar grandes volumenes en CPU o en una sola GPU consumer.
- Filtrado previo en pipelines de descubrimiento de farmacos: al ser un modelo ligero, puede ejecutarse como primera etapa de generacion y dejar el cribado fino a modelos de docking o a simulacion molecular, reduciendo el coste total del pipeline.
- Aumento de datos para modelos quimicos mayores: las moleculas generadas pueden servir como datos sinteticos para preentrenar o afinar modelos mas grandes de prediccion de propiedades.
- Experimentacion academica en muP: el checkpoint es un caso practico para validar tecnicas de maximal-update parameterization a distintas anchuras (`d_base = 384`, `d_model = 192`) en un dominio cientifico concreto.
- Prototipado de modelos quimicos en entornos con recursos limitados: al ocupar 0,2 GB en el repositorio y tener menos de 5 M de parametros, es viable entrenar y evaluar variantes en una unica GPU de gama media o incluso en CPU para inferencia.
- Integracion en servicios de generacion via TGI: los tags `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse como endpoint de generacion de texto estandar, siempre que se aplique el escalado muP de logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 20 MB para los pesos (4,76 M de parametros x 4 bytes), mas overhead de activaciones y contexto; en la practica, cabe holgadamente en cualquier GPU.
- En fp16/bf16: aproximadamente 10 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; tambien es viable la inferencia en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (segun tags), endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_safe_atomwise_c0345e5a | 4,76 M | no disponible | Apache 2.0 | Qwen3 con muP, dominio quimico |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- El checkpoint requiere aplicar el multiplicador muP `logit_mult = 384 / 192 = 2` en la lectura de logits. Muestrear con `AutoModelForCausalLM` sin el hook de escalado produce una temperatura efectiva incorrecta y, por tanto, salidas de baja calidad o mal calibradas.
- El modelo tiene solo 4,76 M de parametros, por lo que su capacidad de razonamiento y de generalizacion fuera del dominio quimico es muy limitada.
- No hay informacion sobre sesgos, riesgo de alucinacion en notacion quimica ni validacion de las moleculas generadas (validez quimica, sintetizabilidad, toxicidad). Cualquier uso en produccion farmaceutica debe pasar por validacion externa.
- No se especifican los idiomas soportados ni la longitud de contexto; no se recomienda asumir capacidades multilingues.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad o seguridad de las moleculas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_c0345e5a
- Repositorio del autor (referenciado en la model card mediante `src.utils.runtime`): no disponible como URL en la informacion proporcionada.
- Paper, blog o demo: no disponible en la informacion proporcionada.
