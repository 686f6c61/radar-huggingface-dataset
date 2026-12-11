# Ireliya/DisasterSAGE-7B

## Resumen

DisasterSAGE-7B es un modelo de vision-lenguaje de 7B parámetros desarrollado por el grupo de investigación de la Chinese University of Hong Kong, Shenzhen (autores Yuhang Yan, Xuning Tan, Junsheng Yao, Bokang Yang y Qingyu Li), aceptado en AAAI-AISI 2027. El modelo aborda la evaluacion de danos por desastres a partir de imagenes de teledeteccion (remote sensing), transformando evidencia visual en acciones recomendadas mediante un pipeline de aprendizaje denominado "Evidence-to-Action" (E2A).

Tecnicamente se construye sobre la arquitectura `Qwen2_5_VLForConditionalGeneration` y se entrena en tres fases encadenadas: inicializacion mediante task-vectors de vision-codigo, fine-tuning supervisado E2A, Grounding RL y, finalmente, Action RL. El checkpoint publicado corresponde al resultado final de esa cadena, no a un adaptador intermedio ni a la inicializacion cruda.

Su relevancia radica en que aplica aprendizaje por refuerzo sobre tareas de evaluacion de desastres con restricciones de reglas, un dominio poco cubierto por los VLM genericos. La licencia Apache 2.0 y la compatibilidad con el ecosistema Transformers facilitan su evaluacion por parte de investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (vision-lenguaje transformer) |
| Parametros totales | 7B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16, formato `.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.bin` (requiere PyTorch >= 2.6) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura multimodal de Qwen2.5-VL, que combina un encoder visual con un decoder de lenguaje para tareas image-text-to-text. El pipeline de entrenamiento consta de cuatro etapas segun la model card: (1) inicializacion con task-vectors de vision y codigo, (2) fine-tuning supervisado E2A (Evidence-to-Action), (3) Grounding RL y (4) Action RL. Esta combinacion de SFT con dos fases de aprendizaje por refuerzo (una orientada a grounding visual y otra a la seleccion de acciones) es la innovacion central del trabajo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles de la funcion de recompensa de las fases RL. El modelo se apoya en las familias Qwen2.5-VL, Qwen2.5 y Qwen2.5-Coder. El checkpoint publicado es el resultado final de Action RL, no un adaptador intermedio.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en el dominio de teledeteccion.
- Evaluacion de danos en escenarios de desastre a partir de imagenes individuales o pares pre/post-desastre.
- Razonamiento "evidence-to-action": transformar evidencia visual en acciones recomendadas bajo restricciones de reglas.
- Grounding visual sobre regiones de la imagen (entrenado especificamente en esta tarea via Grounding RL).
- Inferencia sin motor externo de ejecucion de codigo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de danos post-desastre: el modelo procesa pares de imagenes pre/post-evento para identificar edificios, infraestructura o vegetacion afectada y generar una evaluacion textual de la severidad, aprovechando su entrenamiento especifico en grounding visual.
- Priorizacion de acciones de respuesta: dada una escena aerea, el modelo puede proponer acciones de respuesta bajo restricciones de reglas (E2A), util como capa de apoyo a la toma de decisiones en centros de coordinacion de emergencias.
- Investigacion en vision-lenguaje aplicada a teledeteccion: sirve como baseline reproducible para experimentos academicos sobre razonamiento visual en dominios de desastre.
- Analisis de imagenes satelitales en pipelines de monitoreo: integrable via Transformers para procesar lotes de imagenes y generar informes textuales de situacion.
- Evaluacion comparativa de tecnicas RL sobre VLM: el checkpoint final permite estudiar el efecto de la cadena SFT + Grounding RL + Action RL frente a inicializaciones sin RL.
- Docencia y prototipado en IA para gestion de desastres: modelo abierto con licencia Apache 2.0 adecuado para cursos y pruebas de concepto, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-17 GB para los pesos, mas memoria para el encoder visual y el cache KV; se recomienda un minimo de 24 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia comoda y procesamiento por lotes; RTX 4090 (24 GB) viable en bfloat16 para una sola imagen.
- Cabe en GPU de consumo: si, en RTX 4090 / RTX 3090 (24 GB) con bfloat16; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: Transformers con `device_map="auto"` y `attn_implementation="sdpa"` (configuracion probada por el autor); el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se detalla. No se documenta soporte GGUF/llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DisasterSAGE-7B | 7B | no disponible | Teledeteccion y desastres | Apache 2.0 | Pesos publicos en HF |
| Qwen2.5-VL-7B | 7B | no disponible | Vision-lenguaje general | Apache 2.0 | Pesos publicos en HF |
| Modelos VLM de 7B especializados en remote sensing | no disponible | no disponible | Teledeteccion | variable | no disponible |

La comparacion cuantitativa de rendimiento frente a Qwen2.5-VL-7B u otros VLM de 7B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los autores advierten explicitamente que las salidas pueden contener errores visuales, numericos o de razonamiento y no son recomendaciones operativas listas para el terreno.
- No debe usarse como unica base para decisiones de respuesta a emergencias; requiere supervision humana.
- Las imagenes del dataset de entrenamiento no estan incluidas en el repositorio y estan sujetas a las licencias de sus fuentes.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: reconocido implicitamente por los autores en la seccion de uso previsto.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dominio de aplicacion (respuesta a desastres) exige validacion independiente antes de cualquier despliegue real.
- El codigo completo de entrenamiento y el dataset DisasterSAGE-Bench estan marcados como "coming soon", lo que limita la reproducibilidad por ahora.
- El checkpoint `.bin` requiere PyTorch >= 2.6 con los controles de seguridad actuales de Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ireliya/DisasterSAGE-7B
- Repositorio de inferencia y evaluacion: https://github.com/Ireliya/DisasterSAGE
