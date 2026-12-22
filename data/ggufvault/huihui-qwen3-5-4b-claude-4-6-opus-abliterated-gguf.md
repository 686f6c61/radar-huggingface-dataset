# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, un modelo multimodal de 4,66 B de parametros derivado de Qwen3.5-4B y destilado a partir de trazas de razonamiento de Claude 4.6 Opus. La cuantizacion la firma ggufvault y esta pensada para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con variantes estaticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) y una familia aparte de iQuants con iMatrix.

El modelo conserva la arquitectura Qwen3_5ForConditionalGeneration, con soporte de vision (archivos mmproj), plantilla ChatML lista para modo razonamiento y etiquetas think, y capacidad de tool calling mediante bloques XML. Su rasgo diferencial es el proceso de abliteration del modelo base, que elimina direcciones de rechazo para reducir las negativas del modelo, algo relevante para quien necesite un asistente sin filtros en entornos controlados.

Es relevante ahora porque combina tres cosas poco frecuentes en un mismo paquete: tamano pequeno (4,66 B), capacidad multimodal y una destilacion de razonamiento orientada a mejorar tareas de tipo GPQA o ARC, todo con licencia Apache 2.0 y pesos listos para consumir en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso multimodal) |
| Parametros totales | 4,66 B (4.326.350.848 en metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF |
| Idiomas soportados | no disponible (etiqueta de idiomas ausente en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.047 caracteres, compatible con --jinja |
| Corpus de calibracion | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Tamano del repo | 10,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con cabeza multimodal (pipeline image-text-to-text), por lo que acepta imagenes junto a texto. El modelo base es huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, que a su vez parte de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled: un Qwen3.5-4B destilado sobre trazas de razonamiento de Claude 4.6 Opus para reforzar cadenas de pensamiento. Sobre ese destilado, huihui-ai aplico abliteration, una tecnica de edicion de pesos que proyecta fuera la direccion de rechazo para reducir la tasa de negativas.

La cuantizacion de ggufvault es estatica (K-Quant) mediante llama.cpp, calibrada con un corpus estratificado multi-dominio (bartowski_v6) que mezcla chat multi-turno, tool calling, matematicas de tipo GSM8K y codigo Python. El repositorio incluye la plantilla Jinja2 embebida en tokenizer.chat_template, con soporte explicito de <tools>, <tool_call> y <tool_response>, y tokens de parada <|im_end|> y <|im_start|>. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset original ni si hubo RLHF o DPO en etapas previas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con cadena de pensamiento: la plantilla esta marcada como "Thinking-Ready" y el modelo proviene de un destilado de razonamiento.
- Vision: pipeline image-text-to-text con archivo mmproj para procesar imagenes junto a texto.
- Tool calling / function calling: plantilla con soporte de <tools>, <tool_call> y <tool_response>, incluido multi-step tool use.
- Razonamiento matematico (el corpus de calibracion incluye GSM8K) y generacion de codigo (python_code_instructions en la mezcla).
- Modo abliterated: menor tasa de rechazo en prompts sensibles, orientado a uso sin filtros.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente local multimodal: analizar capturas de pantalla o diagramas junto a una pregunta de texto usando el mmproj, con Q4_K_M para caber en GPU de consumo.
- Atencion al cliente automatizada: conversaciones multi-turno con plantilla ChatML y tool calling para consultar APIs internas mediante <tool_call>.
- Generacion de codigo asistida en local: el modelo trae calibracion con codigo Python y puede integrarse en editores o pipelines CI/CD para autocompletar y explicar cambios.
- Razonamiento matematico y resolucion de problemas: la destilacion de cadenas de pensamiento y la calibracion con GSM8K lo hacen adecuado para tutores o validadores de ejercicios.
- Agentes multi-paso: la plantilla soporta encadenamiento de <tool_response> y reintentos, util para flujos de automatizacion con varias llamadas a herramientas.
- Entornos sin censura controlada: investigacion sobre comportamiento de modelos abliterated, red teaming o generacion de contenido en dominios donde el modelo base rechazaria prompts legitimos.
- Despliegue en estaciones de trabajo sin GPU dedicada: variantes Q4_K_M y Q5_K_M ejecutables en CPU con llama.cpp u Ollama para prototipado rapido.

## Benchmarks y rendimiento

Los datos provienen del modelo destilado pre-cuantizacion (Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled), por lo que son cifras de referencia y no del GGUF final.

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones Q6_K, Q5_K_M y Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 en torno a 5 GB, Q6_K alrededor de 4 GB, Q5_K_M aproximadamente 3,5 GB y Q4_K_M cerca de 3 GB, sumando el mmproj para vision y el overhead de contexto.
- GPU recomendadas: A100, H100 o L40S para servidores; RTX 4090, RTX 4080 y RTX 3090 para estaciones de trabajo con margen amplio de contexto.
- Cabe en GPU de consumo: si, desde RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso RTX 4060 8 GB con Q4_K_M y contexto moderado.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja2 compatible con --jinja.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated (GGUF) | 4,66 B | no disponible | Si (mmproj) | Apache 2.0 | Destilado de razonamiento + abliterated |
| Qwen3.5-4B (base) | ~4 B | no disponible | Si | Apache 2.0 | Sin destilacion de Claude ni abliteration |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | ~4 B | no disponible | Si | Apache 2.0 | Destilado de razonamiento, sin abliteration |
| Llama 3.2 3B Instruct | 3,2 B | 128 K | Si | Llama 3.2 Community | Alternativa de tamano similar sin abliteration |

La comparativa se limita a la informacion disponible; no se dispone de cifras de contexto ni de benchmarks cruzados entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: la edicion de pesos para eliminar rechazos puede degradar la coherencia en tareas sensibles y aumentar la probabilidad de contenido inapropiado; no es apto para productos de cara al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 4 B destilado sobre trazas de otro modelo; conviene validar salidas en dominios factuales.
- Longitud de contexto no documentada en la informacion disponible; asumir ventanas cortas si no se verifica en la configuracion del runtime.
- Idiomas soportados no declarados en el Hub; el modelo base Qwen3.5 suele cubrir varios idiomas, pero no hay confirmacion en esta ficha.
- Las cifras de benchmarks son del modelo destilado pre-cuantizacion; las cuantizaciones Q4_K_M y Q5_K_M introducen perdida adicional no medida.
- La licencia Apache 2.0 permite uso comercial, pero el origen destilado de Claude 4.6 Opus puede plantear dudas sobre los terminos de los datos de destilacion; revisar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del proceso de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Linea upstream (destilado): https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Variante iQuant: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
