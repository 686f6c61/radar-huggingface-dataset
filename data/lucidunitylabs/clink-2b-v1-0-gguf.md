# lucidunitylabs/Clink-2B-v1.0-GGUF

## Resumen

Clink-2B v1.0 (GGUF) es un ajuste fino multimodal del modelo Qwen/Qwen3.5-2B, desarrollado por lucidunitylabs y orientado a entornos con recursos muy limitados: portatiles antiguos, dispositivos con 4-8 GB de RAM y chat en navegador mediante WebGPU. El modelo combina capacidades de generacion de texto, razonamiento, codigo, llamada a herramientas y vision, empaquetado en cuantizaciones GGUF de entre 1,10 GB y 1,32 GB mas un proyector visual opcional de 0,67 GB.

La relevancia de esta variante radica en su enfasis en el rechazo de herramientas irrelevantes durante la llamada a funciones en linea, asi como en su ajuste especifico con datos de razonamiento matematico (OpenR1-Math-220k) y de tool calling (ToolACE), mediante una metodologia denominada Dr.GRPO. La cuantizacion con llama-imatrix reduce la perplejidad respecto a la cuantizacion estandar, lo que hace viable su despliegue en hardware de consumo.

Con licencia Apache-2.0 y un tamano de repositorio de 3,1 GB, el modelo se presenta como una alternativa compacta para aplicaciones locales de asistencia conversacional multimodal con soporte de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B) con proyector de vision separado |
| Parametros totales | 1.942.653.248 (aproximadamente 1,94 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (con imatrix), IQ3_M (con imatrix); el proyecto aloja tambien una variante WebGPU q4f16_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj F16 para vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de aproximadamente 1,94 mil millones de parametros, y se ajusta como fine-tune manteniendo la arquitectura base. El procesamiento de imagenes se realiza mediante un proyector de vision independiente almacenado en un archivo GGUF de 0,67 GB (`clink-2b-v1-mmproj-f16.gguf`), que solo es necesario cuando el usuario envia imagenes.

El entrenamiento utiliza los conjuntos de datos open-r1/OpenR1-Math-220k (razonamiento matematico) y Team-ACE/ToolACE (llamada a herramientas). Segun la model card, se emplea una tecnica de ajuste denominada on-policy ToolACE Dr.GRPO. La cuantizacion se realiza con `llama-imatrix`, lo que reduce la perplejidad en comparacion con la cuantizacion Q4_K_M estandar: el archivo Q4_K_M con imatrix registra una perplejidad held-out de 2,8205 frente a 2,8559 de la version Q4_K_M sin imatrix. La variante IQ3_M reduce el tamano un 17,1 % adicional (1,10 GB) con una perplejidad de 2,8982.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico, entrenado con datos de OpenR1-Math-220k.
- Generacion de codigo (evaluado en HumanEval+).
- Llamada a herramientas y funciones (function calling / tool calling), con enfasis declarado en el rechazo de herramientas irrelevantes en vivo (tasa del 60 % al 82 % segun el autor).
- Comprension de imagenes y texto mediante el proyector de vision opcional (pipeline image-text-to-text).
- Uso local en navegador mediante WebGPU (build q4f16_1 verificada en texto y vision).
- Compatibilidad con endpoints de inferencia.
- No se declaran de forma explicita capacidades de modo pensamiento (etiquetas think) activables, aunque el autor evalua el modelo con el razonamiento desactivado ("Thinking Off").

## Casos de uso

- Asistencia conversacional local en portatiles antiguos: con 1,10-1,32 GB de pesos en cuantizacion, el modelo cabe en equipos con 4-8 GB de RAM, permitiendo un asistente de chat sin conexion.
- Chat en navegador via WebGPU: la build q4f16_1 habilita una experiencia multimodal interactiva directamente en el navegador sin servidor dedicado.
- Automatizacion de funciones (tool calling) en backend local: el ajuste con ToolACE y el enfasis en rechazar herramientas irrelevantes lo hacen adecuado para pipelines de agentes con un catalogo de herramientas amplio donde la seleccion precisa es critica.
- Procesamiento de imagenes y descripcion textual: mediante llama-mtmd-cli y el proyector mmproj, puede describir fotos o extraer texto de imagenes en aplicaciones de escritorio.
- Generacion asistida de codigo en entornos de desarrollo integrados locales: con HumanEval+ del 45 % en BF16, sirve para autocompletado y sugerencias basicas a baja latencia.
- Razonamiento matematico educacional offline: los datos de OpenR1-Math-220k le otorgan cierta competencia en problemas matematicos para aplicaciones de tutoria sin conexion.

## Benchmarks y rendimiento

Resultados verificados en BF16 con el modo de razonamiento desactivado, comparados con el modelo base Qwen3.5-2B:

| Benchmark | Qwen3.5-2B (stock) | Clink-2B v1.0 | p emparejado |
|---|---:|---:|---:|
| Official BFCL v4 subset (300 tareas) | 76,3 % | 78,3 % | 0,430 |
| HumanEval+ (80 tareas a 4096) | 38,8 % | 45,0 % | 0,267 |
| MMMU vision (100 tareas a 768) | 45,0 % | 40,0 % | 0,359 |
| Suite mixta interna (210 tareas) | 77,6 % | 83,8 % | 0,029 |

Rendimiento medido en Apple M4: 52,2 tok/s con Q4_K_M.

Segun el propio autor, las mejoras en BFCL (+2,0 pp) y HumanEval+ (+6,25 pp) son direccionales con n=80-300 y no alcanzan significacion estadistica (p > 0,05). La mejora en BFCL proviene principalmente del rechazo de herramientas irrelevantes (60 % a 82 %). La caida en MMMU-100 frente al modelo base no es significativa (p = 0,359).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,10-1,32 GB para los pesos en texto, mas 0,67 GB adicionales si se usa el proyector de vision (entorno de 2-4 GB en total).
- GPU recomendadas: no se especifican GPU dedicadas; el autor menciona Apple M4 como plataforma de referencia medida (52,2 tok/s con Q4_K_M).
- Cabe en GPU de consumo: por el tamano de los pesos (<2 GB con proyector), es compatible con practicamente cualquier GPU de consumo actual y con equipos integrados; no se especifican cuales en la informacion disponible.
- Opciones de despliegue: Ollama (`ollama run hf.co/lucidunitylabs/Clink-2B-v1.0-GGUF:Q4_K_M`), llama.cpp (llama-mtmd-cli para vision) y WebGPU en navegador (build q4f16_1 en clank.online/chat).
- Latencia y throughput: 52,2 tok/s en Apple M4 con Q4_K_M segun el autor; no disponible para el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL | HumanEval+ | Multimodal | Tamano (cuantizado) | Licencia |
|---|---|---:|---:|---:|---|---|---:|
| Clink-2B v1.0 | ~1,94 B | no disponible | 78,3 % | 45,0 % | Si (texto + vision) | 1,10-1,32 GB | Apache-2.0 |
| Qwen3.5-2B (base) | ~1,94 B | no disponible | 76,3 % | 38,8 % | Si (base) | no disponible | no disponible |
| openbmb/MiniCPM5-2B | ~2 B | no disponible | 82,0 % | 68,8 % | Solo texto | 1,56 GB | no disponible |

Segun la propia model card, openbmb/MiniCPM5-2B obtiene mejores puntuaciones en BFCL (82,0 %) y HumanEval+ (68,8 %) que Clink-2B, pero Clink-2B es mas pequeno (1,32 GB frente a 1,56 GB), multimodal y ejecutable en WebGPU.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de ~2 B de parametros, no se documentan controles especificos contra alucinaciones; puede inventar contenido en tareas complejas.
- Sesgos conocidos: no se documentan en la informacion disponible.
- La caida en MMMU vision (40,0 % frente a 45,0 % del base) sugiere un posible deterioro en comprension visual tras el ajuste, aunque el autor indica que no es estadisticamente significativa.
- Las mejoras en BFCL y HumanEval+ no son estadisticamente significativas con los tamanos de muestra evaluados (p > 0,05); los resultados deben interpretarse como direccionales.
- El modelo se evalua con el modo de razonamiento desactivado; el comportamiento con razonamiento activado no se detalla.
- El rendimiento en generacion de codigo es limitado (45 % en HumanEval+ en BF16), inferior a la alternativa de solo texto MiniCPM5-2B (68,8 %).
- La longitud de contexto no esta documentada en la ficha, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- La licencia Apache-2.0 permite uso comercial sin restricciones mas alla de las condiciones de la licencia; no obstante, el ajuste fino podria heredar derechos o restricciones del modelo base Qwen3.5-2B no detalladas.
- Para vision es imprescindible descargar y cargar el archivo mmproj adicional (0,67 GB); sin el, las capacidades visuales no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucidunitylabs/Clink-2B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo de chat WebGPU: https://clank.online/chat
- Benchmarks y metodologia: https://clank.online/benchmarks
- Dataset de matematicas: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de tool calling: https://huggingface.co/datasets/Team-ACE/ToolACE
