# eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-LoRA

## Resumen

EuroLLM-1.7B GDPR + LGPD privacy specialist es un adaptador LoRA con cabeza de puntero (pointer head) construido sobre el modelo base utter-project/EuroLLM-1.7B-Instruct. Lo desarrolla el usuario eduardoworrel y resuelve una tarea muy concreta: dado un fragmento de una politica de privacidad y un requisito de transparencia, el modelo responde si el pasaje aborda o no dicho requisito, emitiendo una decision tipada (Yes/No en ingles, Sim/Não en portugues) con una probabilidad y un margen asociados en un unico forward pass.

La relevancia del modelo esta en su enfoque de "System 1": en lugar de generar texto libre, el adaptador combina un LoRA sobre el LLM con una cabeza de puntero que calcula P(opcion) = softmax sobre el producto escalar entre el estado oculto de un token de decision y el estado oculto del token final de cada opcion. Esto permite clasificacion binaria rapida y calibrada, con la posibilidad de derivar a un "System 2" (el LLM completo) cuando el margen es bajo.

El modelo se entrena sobre datos de GDPR (ingles) y LGPD (portugues de Brasil), con transferencia zero-shot a CCPA. Es un modelo pequeno (1.7B parametros) y especializado, no un asistente general: su valor esta en la evaluacion automatizada de transparencia en politicas de privacidad dentro de pipelines de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base EuroLLM-1.7B-Instruct) + adaptador LoRA + cabeza de puntero (pointer head) |
| Parametros totales | 1.7B en el modelo base; el adaptador LoRA y la cabeza son adicionales (tamano de repo 0.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base EuroLLM-1.7B-Instruct) |
| Tipos de cuantizacion | bfloat16 y float32 en los pesos del adaptador; existe variante ONNX int4 para navegador |
| Idiomas soportados | en (GDPR), pt (LGPD) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (adaptador PEFT + head.safetensors); variante ONNX int4 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de EuroLLM-1.7B-Instruct, un transformer decoder-only de 1.7B parametros, sobre el que se aplica un adaptador LoRA entrenado con PEFT. La innovacion principal es la cabeza de puntero: en lugar de una capa de clasificacion tradicional, se calcula la probabilidad de cada opcion mediante un producto escalar entre la representacion del token de decision (q) y la representacion del token final de cada opcion (k), con dimension 256 y escalado por 16, seguido de softmax. Las opciones estan fijadas literalmente en " Yes"/" No" (ingles) y " Sim"/" Não" (portugues), definidas en los manifiestos manifest.en.json y manifest.pt.json.

El entrenamiento usa datos de GDPR-Transparency-200 (ingles, GPL-3.0), el corpus Claudinha de LGPD (portugues, CC BY 4.0, un anotador por clausula) y datos sinteticos Kev (legacy_policy, composicional). La receta reportada como "Kev-faithful" emplea 2 epocas, la regla de learning rate de Kev y merge en fp32; existe una variante "joint" (1 epoca, merge bf16) con rendimiento mucho peor. El split System 1 / System 2 y la idea del margen provienen de CT0 (Alias Robotics), con los precursores alias3-web y el paper Browser Immune System.

## Capacidades

- Clasificacion binaria de transparencia: responde si un pasaje de politica de privacidad aborda un requisito de transparencia concreto.
- Decision tipada con probabilidad y margen en un unico forward pass (patron System 1).
- Derivacion a System 2: el margen permite decidir cuando escalar al LLM completo para un analisis mas profundo.
- Soporte multilingue limitado a ingles (GDPR) y portugues (LGPD).
- Transferencia zero-shot a CCPA en ingles.
- No es un modelo generativo de proposito general: no se documenta soporte de tool calling, agentes ni razonamiento multi-paso mas alla del patron System 1/System 2.
- Runtime en navegador via ONNX int4 y WebGPU con la libreria s1s2.

## Casos de uso

- Auditoria de transparencia en politicas de privacidad: dado un texto de politica y un requisito (por ejemplo, si se informa sobre retencion de datos), el modelo devuelve Yes/No con probabilidad, permitiendo revisiones masivas automatizadas.
- Cumplimiento GDPR en ingles: evaluacion de politicas de aplicaciones frente a requisitos de transparencia del reglamento europeo, con salida calibrada para priorizar revisiones humanas.
- Cumplimiento LGPD en portugues: analisis de politicas brasilenas con el mismo esquema de decision tipada.
- Triaje con margen: en produccion, umbralizar el margen para enviar solo los casos dudosos a revision legal o a un modelo mayor (System 2), reduciendo coste.
- Deteccion de brechas de transparencia en portales web: integracion en pipelines de scraping y clasificacion para marcar politicas incompletas.
- Evaluacion en navegador sin backend: la variante ONNX int4 permite ejecutar la clasificacion en el cliente via WebGPU, util para herramientas de autoevaluacion de privacidad.
- Transferencia a CCPA: uso zero-shot como primera aproximacion para politicas de California antes de anotar datos especificos.

## Benchmarks y rendimiento

Exactitud balanceada de la cabeza de puntero en conjunto de test held-out, pesos fp32, variante Kev-faithful (2 epocas, regla de learning rate de Kev, merge fp32):

| Conjunto | Exactitud balanceada (%) |
|---|---|
| GDPR (ingles), n = 558 | 83.0 |
| LGPD (portugues), n = 802 | 79.4 |
| CCPA (ingles, zero-shot), n = 420 | 75.2 |

Variante joint (1 epoca, merge bf16): GDPR 53.2 / LGPD 53.7 / CCPA 54.8.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.7B en bf16 ocupa aproximadamente 3.4 GB de pesos; con adaptador y overhead de inferencia, cabe en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060/4060 y superiores); A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas; la variante ONNX int4 reduce aun mas el requisito y permite ejecucion en navegador via WebGPU.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), ONNX Runtime con la libreria s1s2 para navegador; no se documentan integraciones con vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno de un unico forward pass sugiere baja latencia frente a generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-1.7B-GDPR-LGPD-LoRA | 1.7B + LoRA | no disponible | Clasificacion de transparencia GDPR/LGPD | GPL-3.0 | Hugging Face |
| EuroLLM-1.7B-Instruct (base) | 1.7B | no disponible | Generacion general multilingue | Apache-2.0 | Hugging Face |
| alias3-web (Alias Robotics) | no disponible | no disponible | Clasificacion de privacidad en web | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros clasificadores de politicas de privacidad en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre politicas de privacidad de aplicaciones (GDPR, ingles) y politicas brasilenas (LGPD, portugues, un anotador por clausula); CCPA nunca se uso en entrenamiento y solo se evalua zero-shot.
- El modelo indica si un pasaje aborda un requisito de transparencia, no si la politica cumple la ley; no constituye asesoramiento legal.
- Las opciones estan fijadas literalmente (" Yes"/" No", " Sim"/" Não"); traducciones u otras palabras cambian el prompt y rompen la cabeza.
- Licencia GPL-3.0 por los datos GDPR-Transparency-200; restringe el uso comercial en productos propietarios que no cumplan la GPL.
- Riesgo de alucinacion y sesgo inherente al modelo base y a los datos de anotacion (un solo anotador en LGPD).
- Cobertura linguistica limitada a ingles y portugues; no disponible para otras lenguas.
- La variante joint muestra rendimiento cercano al azar (53%), lo que evidencia sensibilidad a la receta de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-LoRA
- Variante ONNX int4: https://huggingface.co/eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- GDPR-Transparency-200: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha (LGPD): https://zenodo.org/records/13371639
- Receta Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
