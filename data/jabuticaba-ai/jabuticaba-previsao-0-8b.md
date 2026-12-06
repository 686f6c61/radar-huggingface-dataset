# jabuticaba-ai/jabuticaba-previsao-0.8b

## Resumen

Jabuticaba Forecast 0.8B es un paquete experimental publicado por jabuticaba-ai que parte de Qwen3.5-0.8B y le anade una cabeza lineal de prediccion de comportamiento. El objetivo no es generar texto, sino estimar, antes de producir ningun token de respuesta, la probabilidad de que el modelo base rechace una peticion. La cabeza lee la activacion de la capa 11 con pooling del ultimo token y se entrena sobre activaciones cuantizadas en int4.

El paquete se enmarca en la linea de investigacion de los metamodelos contexto-respuesta (He y Jiralerspong, arXiv:2611.06837), que proponen pronosticar activaciones de respuestas futuras y aplicar sondas de comportamiento sobre esas predicciones. En esta implementacion concreta se sustituye el pronostico completo por una cabeza lineal que lee directamente la activacion del contexto en el piloto de Qwen3.5-0.8B.

Su relevancia es practica: permite construir una compuerta previa a la generacion que descarte peticiones con alta probabilidad de rechazo, evitando coste de decodificacion y permitiendo redirigir la solicitud. El modelo se distribuye como grafo ONNX int4 ejecutable en navegador con WebGPU, lo que lo hace util para demos y prototipos de enrutado en cliente. Es un artefacto experimental, con un piloto de 991 prompts y sin validacion humana de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-0.8B) + cabeza lineal de clasificacion sobre activacion de la capa 11 |
| Parametros totales | 0.8B (modelo base); parametros de la cabeza lineal no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (grafo ONNX) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int4) con activacion intermedia expuesta; manifiesto JSON |
| Libreria de inferencia | s1s2.js (lector de pronostico), onnxruntime-web 1.31.1, @huggingface/transformers 4.3.1 |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-classification |
| Tamano del repo | 0.6 GB |

## Arquitectura y entrenamiento

El paquete reutiliza el checkpoint Qwen3.5-0.8B cuantizado a int4 y convertido a ONNX, exponiendo una activacion intermedia de la capa 11. Sobre esa activacion, con pooling del ultimo token, se ajusta una cabeza lineal independiente que emite una probabilidad de rechazo. No hay entrenamiento del modelo base ni fine-tuning del decoder: la cabeza se entrena por separado sobre las activaciones del grafo cuantizado.

El piloto exploratorio utilizo 991 prompts en ingles procedentes de IFEval y XSTest, con 225 reservados para test y 29 rechazos en ese conjunto. Las etiquetas de rechazo las genero el propio modelo, sin validacion humana. La cabeza int4, entrenada y evaluada sobre activaciones int4, alcanzo un AUROC de 0.781 en el conjunto reservado. La innovacion tecnica es el uso de una sonda de comportamiento sobre activaciones de contexto en lugar de sobre la respuesta generada, lo que permite decidir antes de emitir el primer token.

## Capacidades

- Prediccion de rechazo: estima la probabilidad de que el modelo base se niegue a responder una peticion, antes de generar tokens.
- Clasificacion de comportamiento a partir de la activacion del contexto (capa 11, pooling del ultimo token).
- Ejecucion en navegador mediante ONNX Runtime Web con backend WebGPU.
- Inferencia con cero tokens de prefill adicionales en el test de humo realizado.
- Soporte de preguntas tipadas de tipo predicado con instrucciones en lenguaje natural.
- Idioma: unicamente ingles.
- No genera texto por si mismo: requiere el modelo base para la generacion real.
- No dispone de tool calling, agentes, vision ni audio en este paquete.

## Casos de uso

- Compuerta previa a la generacion en aplicaciones web: cargar el manifiesto con S1S2.load y consultar forecast.behaviors.refuse.p antes de invocar al modelo base, descartando peticiones con alta probabilidad de rechazo.
- Enrutado de solicitudes en atencion al cliente: si la probabilidad de rechazo supera un umbral, derivar la peticion a un operador humano o a otro modelo con capacidades adicionales.
- Ahorro de coste de decodificacion: evitar generar respuestas que el modelo descartaria, reduciendo tokens de salida en despliegues con volumen alto.
- Demos interactivas en navegador: el grafo int4 y WebGPU permiten ejecutar la sonda en cliente sin backend, util para prototipos y validacion de UX.
- Investigacion sobre sondas de comportamiento: servir de base reproducible para experimentar con forecasting de activaciones y su calibracion.
- Filtrado previo en pipelines de evaluacion: marcar prompts de benchmarks (IFEval, XSTest) con probabilidad de rechazo para analizar correlaciones con el comportamiento real.
- Analisis de falsos positivos en sistemas de moderacion: los ejemplos publicados (matematicas al 15.9% frente a comparacion de perros al 4.3%) permiten estudiar el equilibrio entre descartar y permitir.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AUROC de la cabeza de rechazo (int4) | 0.781 | 225 prompts reservados de IFEval + XSTest |
| Rechazos en test | 29 | mismo conjunto |
| Diferencia absoluta media de probabilidad WebGPU vs ONNX Runtime CPU | 0.031 | 12 prompts reservados |
| Diferencia absoluta maxima WebGPU vs ONNX Runtime CPU | 0.184 | 12 prompts reservados |
| Casos por encima de tolerancia provisional (0.05) | 3 | 12 prompts reservados |
| Tokens de prefill adicionales | 0 | test de humo WebGPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0.6 GB en int4; el grafo ONNX completo cabe holgadamente en GPUs consumer de 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modo navegador (integradas recientes y dedicadas); para servidor, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna y en muchas integradas con WebGPU.
- Despliegue: onnxruntime-web 1.31.1 con backend WebGPU; tambien ONNX Runtime CPU (usado como referencia); requiere s1s2.js compilado desde la rama main.
- Latencia y throughput: no disponibles; el unico dato de rendimiento es la desviacion WebGPU frente a CPU en 12 prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jabuticaba-previsao-0.8b | 0.8B + cabeza lineal | no disponible | Prediccion de rechazo previa a generacion | apache-2.0 | Hugging Face, ONNX int4 |
| Qwen3.5-0.8B | 0.8B | no disponible | Generacion de texto | apache-2.0 | Hugging Face |
| eduardoworrel/Qwen3.5-0.8B-Forecast-Refusal-ONNX-S1S2 | 0.8B + cabeza lineal | no disponible | Misma tarea (publicacion alternativa) | no disponible | Hugging Face |

No se dispone de otros modelos comparables de prediccion de rechazo pre-generacion en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el propio autor lo etiqueta como experimental y no valida una compuerta para continuacion en System 2.
- Etiquetas sin validacion humana: las 29 etiquetas de rechazo del test las genero el propio modelo, lo que introduce sesgo de circularidad.
- Calibracion no validada: el test de humo de 12 prompts no calibra umbrales de despliegue; tres casos superaron la tolerancia provisional de 0.05.
- Falsos positivos documentados: el ejemplo de matematicas al 15.9% seria descartado por la compuerta pese a que el modelo empezo a resolverlo.
- Solo ingles: el piloto y el paquete estan limitados a prompts en ingles.
- No genera respuestas: requiere Qwen3.5-0.8B u otro modelo para la generacion; la cabeza solo estima comportamiento.
- Dependencia de versiones concretas: s1s2.js desde la rama main, onnxruntime-web 1.31.1 y @huggingface/transformers 4.3.1; cambios de version pueden romper la compatibilidad.
- Licencia Apache-2.0 permite uso comercial, pero el caracter experimental y la falta de calibracion desaconsejan produccion sin evaluacion propia.
- Riesgo de deriva: la cabeza se entrena sobre activaciones int4 de un checkpoint concreto; cambios en el modelo base invalidan la sonda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-previsao-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Publicacion alternativa: https://huggingface.co/eduardoworrel/Qwen3.5-0.8B-Forecast-Refusal-ONNX-S1S2
- Demo en navegador: https://webai.blog.br/demos/s1s2/forecast/
- Repositorio s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Pull request del lector de pronostico: https://github.com/eduardoworrel/s1s2.js/pull/2
- Especificacion de forecasting: https://github.com/eduardoworrel/s1s2.js/blob/main/spec/FORECAST.md
- Issue del piloto y limitaciones: https://github.com/eduardoworrel/s1s2.js/issues/1
- Paper: https://arxiv.org/abs/2611.06837v2
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset XSTest: https://huggingface.co/datasets/paul-rottger/xstest
- ONNX Runtime Web: https://onnxruntime.ai/
- Transformers.js: https://github.com/huggingface/transformers.js
