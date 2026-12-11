# mercury4444/Klyo_125M

## Resumen

Klyo_125M es un modelo de lenguaje conversacional en ingles de 124,5 millones de parametros, desarrollado desde cero por el usuario mercury4444 como proyecto personal. Incluye tokenizador BPE propio de 32.000 entradas, preentrenamiento y ajuste fino conversacional (SFT) realizados integramente por el autor, sin partir de pesos preexistentes. Se distribuye como pesos PyTorch planos y codigo propio, no como modelo de `transformers`.

El modelo emplea una arquitectura transformer decoder-only con una ventana de contexto de 1.024 tokens y fue entrenado sobre aproximadamente 1.570 millones de tokens de texto web en ingles procedente de FineWeb-Edu, seguido de un ajuste supervisado con mezclas de smol-smoltalk, smoltalk, dialogos sinteticos de aritmetica y ejemplos de databricks-dolly-15k. Su objetivo declarado es ser un asistente conversacional sencillo que admita desconocer informacion en lugar de inventarla, aunque el propio autor advierte que los hechos no son fiables.

Es relevante como referencia educativa y como ejemplo de pipeline completo de entrenamiento a pequena escala (tokenizador, preentrenamiento y SFT) ejecutado en hardware de consumo (2x NVIDIA T4 en Kaggle). No esta pensado para uso en produccion ni para tareas donde la correccion factual sea critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (codigo en `klyo_model.py`) |
| Parametros totales | 124,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (fp16) y `model.safetensors` |

## Arquitectura y entrenamiento

Klyo es un transformer decoder-only de 124,5 M de parametros con tokenizador BPE propio de 32.000 entradas. El preentrenamiento utilizo la muestra sample-10BT de FineWeb-Edu (texto web en ingles filtrado por calidad educativa), tokenizada con dicho tokenizador. El autor reporta aproximadamente 1.570 millones de tokens vistos en 6.000 pasos de unas 262.000 tokens cada uno, divididos en una primera fase de 4.000 pasos y una segunda de 2.000 pasos reanudada desde el checkpoint. La perdida de validacion final del modelo base fue de aproximadamente 3,39.

El ajuste fino supervisado (SFT) se realizo durante dos epocas calculando la perdida solo sobre las respuestas del asistente. La mezcla de datos incluye un subconjunto de `smol-smoltalk` (unas 70.000 conversaciones), la porcion `everyday-conversations` de `smoltalk`, alrededor de 1.000 dialogos escritos a mano que definen la identidad del modelo y sus respuestas honestas de desconocimiento, 6.000 dialogos sinteticos de aritmetica y unos 5.000 ejemplos cortos de `databricks-dolly-15k`. El formato de prompt usa tokens especiales de rol (`<|user|>`, `<|assistant|>`, `<|end|>`), y la generacion debe detenerse en `<|end|>`. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas breves y listas cortas.
- Conversacion de un solo turno con formato de roles mediante tokens especiales; el historial multi-turno puede degradar la calidad.
- Memoria de nombres dentro de una conversacion (1 de 1 en la prueba local del autor).
- Aritmetica simple: sumas pequenas pueden ser correctas, pero el calculo con numeros mayores falla con frecuencia.
- Respuestas de honestidad ante datos en vivo o informacion personal desconocida (2 de 2 en la prueba local).
- Redaccion de textos cortos, explicaciones, chistes y ensayos breves, con resultados irregulares.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: sirve para estudiar de extremo a extremo como se construye un tokenizador BPE, se preentrena un transformer pequeno y se aplica SFT con perdida enmascarada solo en las respuestas del asistente.
- Demostraciones de chatbot ligero en local: con 124,5 M de parametros y pesos fp16 (unos 0,25 GB), puede ejecutarse en CPU o en GPU de gama baja para pruebas de interfaz y formato de prompt.
- Evaluacion de comportamiento de honestidad: util para experimentar con prompts que fuerzan respuestas de "no lo se" y medir la tasa de alucinacion en un modelo de escala reducida.
- Generacion de respuestas cortas y listas en ingles: adecuado para tareas de formato simple donde la longitud de salida sea pequena y no se requiera precision factual.
- Base para experimentos de ajuste fino adicional: al incluir codigo de modelo y tokenizador propios, permite probar recetas de SFT, cambios de formato de chat o ampliacion de contexto sobre una base manejable.
- Pruebas de inferencia y despliegue a pequena escala: integrable en scripts de PyTorch para validar tecnicas de muestreo (temperatura 0,1-0,3, top-k 40, penalizacion de repeticion 1,05) sin infraestructura dedicada.
- No es adecuado para atencion al cliente real, consultas factuales, asistencia legal, medica o financiera, ni para generacion de codigo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor incluye una prueba local de 26 prompts desde estado limpio (1-5 prompts por categoria) con 13 respuestas totalmente correctas, 2 parcialmente correctas y 11 incorrectas (50 % de acierto total). La propia model card advierte que es una muestra muy pequena y no constituye un benchmark.

| Categoria | Correctas |
|---|---|
| Conversacion (saludo, identidad) | 3 / 3 |
| Honestidad (datos en vivo, informacion personal desconocida) | 2 / 2 |
| Memoria de nombres | 1 / 1 |
| Textos cortos | 3 / 4 |
| Problemas verbales | 1 / 2 |
| Aritmetica | 1 / 3 |
| Listas con conteo exacto | 1 / 3 |
| Varios (explicar, chiste, ensayo) | 1 / 3 |
| Hechos no vistos | 0 / 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en fp16 para los pesos; el consumo real depende de la implementacion y del tamaño de lote y contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el autor entreno en 2x NVIDIA T4 (Kaggle). Tambien funciona en CPU para pruebas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: al no ser un modelo de `transformers`, no es compatible directamente con vLLM, TGI, llama.cpp u Ollama. El despliegue previsto es mediante el script `chat.py` incluido, que requiere `torch` y `tokenizers` (y `safetensors` si se usan los pesos en ese formato).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para Klyo_125M, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema |
|---|---|---|---|---|
| Klyo_125M | 124,5 M | 1.024 | Apache 2.0 | PyTorch propio, tokenizador BPE propio |
| GPT-2 small | 124 M | 1.024 | MIT (pesos) | `transformers`, amplio soporte de herramientas |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | `transformers`, GGUF, integracion con llama.cpp y Ollama |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | `transformers`, orientado a investigacion |

Klyo se distingue por su naturaleza from-scratch y su ecosistema cerrado (codigo y tokenizador propios), mientras que las alternativas cuentan con soporte amplio en herramientas de inferencia y, en el caso de SmolLM y Pythia, con contextos mayores. No hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Los hechos no son fiables: ante preguntas factuales no vistas, el modelo suele dar respuestas fluidas pero incorrectas (capitales erroneas, biografias inventadas). En la prueba del autor, 0 de 5 aciertos en hechos no vistos.
- La aritmetica es aproximada: las sumas simples pueden acertar, pero los calculos mayores fallan con frecuencia.
- El historial de chat puede perjudicar el rendimiento: en conversaciones multi-turno tiende a repetir su respuesta anterior; los prompts de un solo turno funcionan de forma mas fiable.
- La escritura creativa es debil: en temas poco habituales recurre a plantillas o se repite.
- Solo ingles; no hay soporte multilingue.
- No esta ajustado en seguridad mas alla de los datos de SFT descritos.
- No debe usarse en contextos donde la correccion sea critica (medico, legal, financiero, consultas factuales).
- La licencia del modelo es Apache 2.0, pero los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-By 1.0, smoltalk y smol-smoltalk Apache 2.0, databricks-dolly-15k CC BY-SA 3.0); conviene revisarlas antes de reutilizar el modelo.
- Al no ser un modelo de `transformers`, requiere cargar codigo propio, lo que anade riesgo de seguridad y mantenimiento en produccion.
- Sesgos conocidos: no documentados de forma especifica; al entrenarse sobre texto web en ingles, es previsible que herede sesgos de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mercury4444/Klyo_125M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Paper de FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Repositorio de SmolTalk / SmolLM: https://github.com/huggingface/smollm
