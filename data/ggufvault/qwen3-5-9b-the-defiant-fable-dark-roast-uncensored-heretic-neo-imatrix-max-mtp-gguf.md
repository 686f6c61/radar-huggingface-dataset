# ggufvault/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Este repositorio es una coleccion de cuantizaciones GGUF estaticas del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un fine-tune multimodal de la familia Qwen3.5 (9,65B parametros, arquitectura Qwen3_5ForConditionalGeneration) publicado por el usuario ggufvault. El modelo base deriva de Qwen3.5-9B, sobre el que DavidAU aplica ajuste fino en varias fases, "abliteration" para retirar rechazos de seguridad y tecnicas de entrenamiento que el autor etiqueta como "NEO Imatrix" y "MAX MTP".

Resuelve el problema de desplegar localmente un modelo de 9,65B con capacidad de vision (pipeline image-text-to-text) mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura de servidor. El repositorio incluye unicamente pesos GGUF estaticos junto con el proyector multimodal (mmproj), calibrados con el corpus bartowski_v6 hibrido (chat multi-turno, tool calling, razonamiento matematico tipo CoT y codigo).

Es relevante porque combina tres piezas poco frecuentes a la vez: cuantizacion con calibracion especifica para vision + tool calling, soporte de plantilla ChatML lista para etiquetas think, y una variante explicitamente "uncensored/abliterated". Ahora bien, la ficha del repositorio no documenta evaluaciones propias de las cuantizaciones ni datos de contexto, y las cifras de benchmark se limitan a imagenes enlazadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 9,65B (segun la model card; tamano de pesos no disponible) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos K-quant con imatrix; la model card menciona iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) en un repositorio hermano i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF + mmproj (proyector multimodal); repositorio de 25,8 GB |

Datos adicionales: libreria transformers, pipeline image-text-to-text, plantilla de chat ChatML (Qwen, compatible con etiquetas think) de 7.756 caracteres, lista para `--jinja`. Tokens de parada: `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B en su variante de generacion condicional, es decir, un transformer de texto acoplado a un codificador visual con tokens de imagen delimitados por `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y con soporte de entradas de video en la plantilla Jinja. El modelo base no informa en esta ficha del numero de tokens de entrenamiento ni de la composicion del dataset; la etiqueta "MTP" sugiere multi-token prediction, pero el repositorio no detalla su implementacion.

Sobre ese modelo, DavidAU aplica ajuste fino "multi-stage", tecnicas de abliteration (retirada de direcciones de rechazo) y, segun las etiquetas, entrenamiento con Unsloth. ggufvault re-cuantiza despues los pesos con llama.cpp usando imatrix estatica: el corpus de calibracion es "bartowski_v6 / GGUFVault v6 Hybrid", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function calling, cadena de pensamiento matematica y fragmentos de codigo. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles y chino, con calidad de razonamiento derivada de Qwen3.5-9B y de la variante "MAX MTP" para prediccion multi-token.
- Comprension de imagenes entrada (image-text-to-text) gracias al mmproj incluido; la plantilla admite tambien clips de video como entrada.
- Tool calling / function calling con formato `<tools>` y `<tool_call>` documentado en la model card (listo para `--jinja`).
- Compatible con modo "thinking" mediante las etiquetas think en la plantilla ChatML.
- Conducta intencionalmente "uncensored/abliterated": busca reducir rechazos, util en pruebas de robustez y en escenarios editoriales creativos.
- Despliegue en motores de inferencia locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Despliegue local en portatil o estacion de trabajo: los GGUF estaticos permiten ejecutar el modelo en llama.cpp/Ollama con CUDA, Metal o CPU, sin servidor GPU dedicado; util para prototipado de agentes offline.
- Analisis de imagenes en un buscador interno: el modelo acepta imagenes y devuelve texto, por lo que se puede integrar en un pipeline de indexado que enriquezca fichas con descripciones generadas.
- Asistente de codigo con herramientas: dado que la model card ofrece plantilla para `<tool_call>` con `--jinja`, el modelo puede invocar funciones (busqueda, ejecucion de tests, consulta de repositorios) desde LM Studio u Open WebUI.
- Razonamiento matematico paso a paso: la calibracion del imatrix incluye gsm8k y el modelo soporta etiquetas think, lo que lo hace adecuado para demos de resolucion de problemas con trazas visibles.
- Aplicaciones editoriales y creativas con contenido sensible: la ablitation reduce refusals en narrativa oscura, guiones y critica literaria, lo que facilita prototipos donde los modelos alineados suelen bloquear la peticion.
- Investigacion de seguridad y robustez de modelos: interesante como caso de estudio de ablitation y de los cambios en distribuciones de rechazo, con licencia Apache 2.0.
- Laboratorio de cuantizaciones: el repositorio sirve como base para evaluar el efecto del imatrix hibrido (chat + code + CoT) frente a cuantizaciones genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente imagenes enlazadas (figuras del modelo base) sin cifras numericas.

## Requisitos de hardware

- VRAM segun cuantizacion: no disponible la tabla exacta de ficheros y sus tamanos en pesos. Orientativamente, con 9,65B y repositorio de 25,8 GB repartido entre varias cuantizaciones, un Q4 ronda los 5-6 GB y un Q8 cerca de 10 GB, valores estimados y no confirmados en la model card.
- GPU recomendadas: no especificadas; para un 9,65B en Q4 en modo multimodal son razonables RTX 3070/4060/4090, A100 u H100, segun presupuesto de contexto.
- Cabe en GPU consumer siempre que se use una cuantizacion Q4/Q5; en Q8 el limite de 8 GB queda ajustado por el proyector visual.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el campo `library_name: transformers` no aplica a los GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Mantenimiento |
|---|---|---|---|---|---|
| ggufvault Qwen3.5-9B Defiant Fable (este) | 9,65B | no disponible | Si | Apache 2.0 | Cuantizacion de un fine-tune comunitario |
| DavidAU Qwen3.5-9B Defiant Fable (base) | 9,65B | no disponible | Si | Apache 2.0 | Modelo original, safetensors |
| Qwen3.5-9B original | no disponible | no disponible | no disponible | no disponible | Modelo oficial |
| Llama-3.2-11B-Vision / Gemma 3 12B (referencia) | 11-12B | no disponible | Si | Llama / Gemma | Solo como comparacion disponible, aunque fuera del repositorio |

La comparativa cuantitativa con alternativas no puede realizarse porque el repositorio no publiza cifras de rendimiento propias.

## Limitaciones y advertencias

- Alucinacion: el ajuste "uncensored/abliterated" suele incrementar la propension a afirmar hechos sin reservas y a inventar en dominios fuera de su calibracion; no hay evaluaciones publicadas que midan la tasa de alucinacion.
- Sesgos: la abliteration reduce la coherencia con politicas de moderacion; el modelo puede producir contenido ofensivo o sensible, por lo que debe ir acompanado de filtros propios si va a servir a terceros.
- Idiomas: solo se declaran en y zh; el soporte en castellano no esta garantizado.
- Contexto y cuantizacion: no se documenta la longitud de ventana del modelo base; con cuantizaciones agresivas esta puede degradarse.
- Licencia apache-2.0 declarada por ggufvault, pero el modelo base combina pesos de Qwen3.5-9B y un fine-tune de terceros; conviene verificar la licencia de la variante base antes de uso comercial.
- La model card no informa del numero de tokens, metodos RLHF/DPO ni cifras de evaluacion; los datos de calidad son escasos.
- Repositorio de cuantizacion con 0 descargas y 0 likes en el momento de la consulta; la fiabilidad de los ficheros no goza de validacion de la comunidad.
- No se han confirmado en esta ficha ni la arquitectura interna de MTP ni el detalle de la cuantizacion i1-GGUF, que se publica en otro repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmark Qwen3.5 (imagen enlazada en la model card): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
