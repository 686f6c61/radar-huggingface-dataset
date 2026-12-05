# lowattnspan/Qwen4-35B-A3B-TLDR

## Resumen

Qwen4-35B-A3B-TLDR es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE con 35B de parametros totales y 3B activos, segun la nomenclatura del autor) publicado por el usuario lowattnspan. El objetivo del modelo es reducir el numero de tokens de razonamiento ("thinking tokens") que el modelo base genera en tareas de matematicas y conocimiento experto, sin degradar sustancialmente la precision. Para ello se entrena un adaptador LoRA (rango 64) sobre respuestas correctas del propio modelo base, recortando aquellas respuestas excesivamente largas y plegando despues el adaptador en los pesos finales.

El modelo conserva la misma arquitectura, los mismos ficheros de tokenizer y los mismos niveles de `reasoning_effort` que el base, por lo que es un reemplazo directo en pipelines existentes. La motivacion es practica: en produccion, un porcentaje pequeno de respuestas consume la mayor parte del presupuesto de tokens de razonamiento, y reducirlas abarata la inferencia y reduce la latencia.

Es relevante porque el autor documenta un protocolo de evaluacion pre-registrado (con intervalos de confianza por bootstrap pareado) y reconoce abiertamente que el modelo **no** cumple la regla de aceptacion fijada de antemano: la reduccion media de tokens es del 15,9% con una perdida media de 2,0 puntos de precision, y el peor benchmark cae 5,3 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (56,8B, segun safetensors) |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal (pipeline image-text-to-text), con aproximadamente 56,8B de parametros totales y 3B activos por token. Sobre esa base se entrena un adaptador LoRA de rango 64 aplicado a las proyecciones de atencion y al experto compartido, que luego se pliega en los pesos con una intensidad de 1,05x (elegida sobre problemas de practica).

El procedimiento de datos fue el siguiente: el modelo base respondio 2.987 problemas de entrenamiento con `reasoning_effort="high"` (2.000 de matematicas de competicion de DeepScaleR y 987 de MMLU-Pro, ninguno presente en los conjuntos de practica o test). Las respuestas correctas con menos de 4.000 tokens de razonamiento se conservaron intactas; las mas largas se truncaron en el primer paso tras el cual el modelo, forzado a responder en ese punto tres veces, acerto las tres. Con las 2.780 respuestas resultantes se entreno el LoRA durante dos epocas. El autor documenta tambien un intento fallido: una edicion de pesos sin entrenamiento que eliminaba la direccion de activacion previa a la "duda" del modelo hizo que este pensara durante mas tiempo.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento explicito (etiquetas think) y niveles de `reasoning_effort` (`high`, `low`) heredados del base.
- Razonamiento matematico de competicion (entrenado y evaluado sobre problemas tipo AIME, HMMT y DeepScaleR).
- Conocimiento experto y preguntas de nivel avanzado (SuperGPQA hard, GPQA-Diamond, MMLU-Pro).
- Seguimiento de instrucciones estrictas (evaluado con IFBench en modo strict).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque el ajuste se centro en razonamiento textual.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como API.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de tokens ajustado: el modelo reduce un 21,5% los tokens de pensamiento en SuperGPQA hard y un 9,9% en HMMT, lo que abarata la factura de inferencia en pipelines de resolucion de problemas numericos.
- Evaluacion de conocimiento experto a gran escala: util para clasificar o responder preguntas de nivel avanzado (MMLU-Pro, GPQA) manteniendo precision casi identica al base (+0,1 puntos en MMLU-Pro) con un 16,2% menos de tokens.
- Sustitucion directa en despliegues existentes de Qwen4: al conservar arquitectura, ficheros y niveles de `reasoning_effort`, se puede intercambiar por el base sin cambiar el codigo de integracion.
- Seguimiento de instrucciones estrictas en agentes: el modelo mantiene un comportamiento razonable en IFBench (43,0% frente a 45,3% del base) con menos tokens, adecuado para tareas de formato rigido donde el coste por llamada importa.
- Investigacion sobre eficiencia de razonamiento: sirve como referencia reproducible para estudiar el compromiso entre tokens de pensamiento y precision, con intervalos de confianza publicados.
- Prototipado multimodal: al heredar la capacidad image-text-to-text del base, puede usarse en tareas que combinen imagen y texto, aunque el ajuste no se valido en ese dominio.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test nuevo (pre-registrado, primera exposicion del modelo a esas preguntas), ambos modelos en `high`:

| Benchmark | Precision base | Precision TLDR | Diferencia (IC 95%) | Tokens base | Tokens TLDR | Reduccion |
|---|---|---|---|---|---|---|
| SuperGPQA hard (500 x 2 semillas) | 63,2% | 62,4% | -0,8 (-2,8 a +1,1) | 9.251 | 7.259 | 21,5% |
| HMMT Feb 2026 (33 x 8 semillas) | 87,1% | 81,8% | -5,3 (-9,5 a -1,1) | 20.829 | 18.771 | 9,9% |
| MMLU-Pro (segundo corte de 1.000) | 85,1% | 85,2% | +0,1 (-1,4 a +1,6) | 1.298 | 1.087 | 16,2% |

Resultados sobre el primer conjunto de test (tercer modelo evaluado con esas preguntas):

| Benchmark | Precision base | Precision TLDR | Diferencia (IC 95%) | Reduccion de tokens |
|---|---|---|---|---|
| GPQA-Diamond (198 x 4 semillas) | 87,2% | 86,5% | -0,8 (-2,9 a +1,4) | 32,7% |
| AIME 2026 (30 x 8 semillas) | 92,5% | 91,7% | -0,8 (-4,6 a +2,9) | 11,9% |
| MMLU-Pro (1.000 preguntas) | 85,9% | 86,0% | +0,1 (-1,3 a +1,5) | 16,8% |
| IFBench strict | 45,3% | 43,0% | -2,3 (-7,0 a +2,3) | 8,6% |

Comparacion frente a bajar el esfuerzo del base a `low`: el base en `low` usa un 22,5% menos de tokens con -1,3 puntos de precision media (peor benchmark -1,9); TLDR en `high` usa un 15,9% menos con -2,0 puntos. En `low`, TLDR reduce tokens entre un 13,4% y un 24,0% segun benchmark, con perdidas de hasta 3,0 puntos en HMMT.

## Requisitos de hardware

- VRAM estimada: con 56,8B parametros en BF16 se necesitan aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; no disponible una estimacion oficial para cuantizaciones.
- GPU recomendadas para BF16: multiples A100 80GB o H100 80GB (el autor ejecuto las evaluaciones en una sola GPU con vLLM `vllm/vllm-openai:qwen4` y pesos BF16, lo que sugiere una GPU de gran capacidad o configuracion no detallada).
- GPU de consumo: no cabe en GPUs consumer de 24 GB en BF16; requeriria cuantizacion agresiva no documentada.
- Despliegue: vLLM (stack usado por el autor), transformers; otras opciones (llama.cpp, Ollama, TGI) no confirmadas en la informacion.
- Latencia y throughput: no disponibles; la reduccion de tokens de pensamiento (9,9%-32,7% segun benchmark) implica menor tiempo de generacion, pero no se publican medidas absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-TLDR | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Reduce tokens de pensamiento con perdida de precision variable |
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Referencia; mayor precision, mas tokens |
| Qwen4-35B-A3B en `low` | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Alternativa sin reentrenar; -1,3 puntos medios, -22,5% tokens |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo **no** cumple la regla de aceptacion pre-registrada (>=10% menos tokens, <=1,5 puntos de perdida media, ningun benchmark con mas de 3 puntos de caida).
- Caida de precision acusada en HMMT Feb 2026: -5,3 puntos (IC 95% -9,5 a -1,1), el peor resultado documentado.
- Perdida de precision en IFBench strict (-2,3 puntos) y en modo `low` (hasta -3,0 en HMMT).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el truncado de cadenas de razonamiento podria aumentar errores en problemas que requieren verificacion larga.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado.
- Los resultados del primer conjunto de test estan contaminados por exposicion previa (tercer modelo evaluado), por lo que las cifras principales deben tomarse del conjunto nuevo.
- No hay datos de rendimiento multimodal ni de tool calling, pese a heredar esas capacidades del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowattnspan/Qwen4-35B-A3B-TLDR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Protocolo pre-registrado: https://github.com/CarlKho-Minerva/qwen4-short-thinking/blob/main/PREREG.md
- Repositorio del proyecto: https://github.com/CarlKho-Minerva/qwen4-short-thinking
