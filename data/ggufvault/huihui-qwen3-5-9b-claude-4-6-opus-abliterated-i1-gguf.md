# ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-i1-GGUF

## Resumen

`ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-i1-GGUF` es una distribucion cuantizada en formato GGUF del modelo `huihui-ai/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated`, un modelo denso multimodal de 9,65B parametros derivado de Qwen3.5 y destilado en razonamiento a partir de trazas tipo Claude 4.6 Opus. El autor de la cuantizacion es ggufvault, que aplica ponderacion iMatrix sobre los pesos con `llama.cpp` para generar ficheros IQ4_NL acompanados de proyector multimodal (`mmproj`).

El modelo resuelve el problema de ejecutar localmente un LLM de ~9B con capacidad de vision, modo de razonamiento encadenado y soporte de tool calling, sin depender de APIs cerradas. La variante "abliterated" elimina direcciones de rechazo del modelo base, de modo que el modelo responde a peticiones que el original filtraria; esto lo hace relevante para investigadores que estudian comportamiento de modelos sin censura, evaluacion de seguridad y analisis de sesgos, y no tanto para despliegues de cara al publico.

El repositorio ocupa 6,4 GB y se publica bajo licencia Apache 2.0, con plantilla de chat ChatML embebida en los GGUF y pipeline `image-text-to-text`. No se han publicado datos de contexto, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso multimodal, imagen-texto) |
| Parametros totales | 9,65B (9.197.093.888 en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (i1-GGUF con iMatrix ponderada); proyector `mmproj` incluido |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para vision |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer denso de la familia Qwen3.5 con cabeza condicional que extiende el modelo a entrada imagen-texto. El modelo intermedio es `Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2`, es decir, una destilacion de razonamiento a partir de trazas generadas por Claude 4.6 Opus sobre la base Qwen3.5-9B. Sobre ese checkpoint, huihui-ai aplica una ablacion de direcciones de rechazo ("abliterated"), una tecnica de edicion de pesos consistente en proyectar fuera las componentes de activacion asociadas a rechazos, sin reentrenamiento completo.

El proceso de cuantizacion de ggufvault emplea `llama.cpp` con ponderacion iMatrix (tipo i1-GGUF) para asignar mayor precision a las capas con mayor sensibilidad, generando ficheros IQ4_NL. Cada GGUF embebe la plantilla de chat (`tokenizer.chat_template`, formato ChatML con soporte de reasoning y etiquetas think) y los tokens de parada `<|im_end|>` y `<|im_start|>`. No constan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento encadenado (chain-of-thought) con etiquetas think heredado de la destilacion de Claude 4.6 Opus.
- Capacidad multimodal de entrada imagen-texto mediante el proyector `mmproj` (pipeline `image-text-to-text`).
- Tool calling y function calling: la plantilla soporta bloques `<tools>` y respuestas `<tool_call>` con JSON, ademas de multi-step tool use con `<tool_response>`.
- Agentes y razonamiento en varios pasos, con gestion explicita de turnos de herramienta en la plantilla Jinja2 embebida.
- Generacion sin filtrado de rechazo en la variante abliterated (comportamiento util para evaluacion y analisis, no para produccion publica).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y robustez de LLM: la variante abliterated permite medir que peticiones acepta el modelo frente al original, util para construir conjuntos de test de red-team.
- Investigacion sobre ablacion de rechazo: comparar activaciones y tasas de rechazo entre `huihui-ai/...-abliterated` y el checkpoint Qwen3.5-9B original en carga IQ4_NL.
- Despliegue local en estacion de trabajo con vision: con 6,4 GB de repo y cuantizacion IQ4_NL, el modelo cabe en GPU de 8-12 GB y permite clasificar capturas, extraer texto de imagenes o responder preguntas sobre diagramas.
- Asistentes de analisis de documentos con imagenes: el soporte `mmproj` permite pasar paginas escaneadas junto con texto y encadenar razonamiento antes de responder.
- Automatizacion con tool calling en local: la plantilla ChatML con `<tool_call>` permite integrar el modelo en un agente que invoque APIs o scripts mediante JSON, sin exponer datos a terceros.
- Generacion de codigo asistida en entornos aislados: el modelo puede servir en un IDE offline o en un pipeline de documentacion tecnica donde no se admite trafico externo.
- Analisis de contenido sensible en investigacion academica: por su comportamiento sin censura, encaja en estudios sobre sesgos, toxicidad y seguridad, siempre conforme a la legislacion aplicable.

## Benchmarks y rendimiento

La model card no incluye cifras numericas de benchmarks; solo enlaza imagenes de la model card de `Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2`, sin transcribir los valores.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-6 GB para los pesos IQ4_NL de 9,65B, mas 1-2 GB de overhead de contexto y KV cache; con `mmproj` activo, sumar unos 0,5-1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB para contextos grandes; en servidor, A100 40/80 GB o H100 si se precisa batched inference con vLLM/HF.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas, siempre que el contexto y el proyector multimodal se mantengan acotados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; para la version original en safetensors, transformers y TGI. vLLM es posible, pero no esta documentado para este GGUF.
- Latencia y throughput: no disponibles. Solo se reporta el tamano del repo (6,4 GB) y la cuantizacion IQ4_NL; no hay medidas de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-i1-GGUF (este) | 9,65B | no disponible | Si (mmproj) | Apache 2.0 | GGUF IQ4_NL | Destilado en razonamiento; sin filtro de rechazo; 6,4 GB |
| Qwen3.5-9B base (family Qwen3.5) | ~9B | no disponible | Segun checkpoint | Apache 2.0 | safetensors, GGUF | Modelo original con filtros de seguridad; sin destilacion Claude |
| Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2 | 9,65B | no disponible | no disponible | no disponible | safetensors | Referencia upstream de la destilacion |
| huihui-ai/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated | 9,65B | no disponible | Si | Apache 2.0 | safetensors | Antes de cuantizar; mismo linaje sin iMatrix |

Los datos de contexto y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante "abliterated" elimina direcciones de rechazo: el modelo puede producir contenido sensible, violento o legalmente problematico; no es apta para uso en productos publicos sin filtros adicionales.
- Riesgo de alucinacion propio de LLM de 9B, agravado por la cuantizacion IQ4_NL, que puede degradar matematicas finas y codigo largo frente al checkpoint original en precisión completa.
- Contexto, idiomas y datos de entrenamiento no constan en la informacion disponible; no asumas una ventana larga ni cobertura multilingue amplia.
- La licencia Apache 2.0 cubre el repositorio declarado, pero el linaje de destilacion desde trazas de Claude 4.6 Opus puede plantear dudas legales en jurisdicciones que restringen el entrenamiento con salidas de modelos cerrados; no hay aclaracion del autor.
- El modelo es experimental (0 descargas, 0 likes en el momento de la ficha; publicacion 2026-12-30): no hay comunidad, pruebas de regresion ni garantias de mantenimiento.
- El `mmproj` debe cargarse junto al GGUF principal; sin el, las capacidades de vision no funcionan.
- La precision de la plantilla de chat embebida depende de la version de llama.cpp; conviene verificar compatibilidad de tool calling antes de llevarlo a produccion.

## Enlaces

- Repositorio HF (cuantizado): https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated
- Upstream de destilacion: https://huggingface.co/Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
