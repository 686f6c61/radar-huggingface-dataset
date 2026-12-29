# ggufvault/Shield-Jev-1.0-9B-GGUF

## Resumen

Shield-Jev-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Shield-Jev-1.0-9B, desarrollado por ant-intl y distribuido en cuantizaciones por ggufvault. El modelo esta disenado para tareas de gestion de riesgos, cumplimiento normativo y toma de decisiones, e incorpora capacidades de vision e imagen-texto a texto. Esta construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con aproximadamente 9.410 millones de parametros segun la model card (8.953.803.264 parametros en los metadatos del Hub) y una linea de ascendencia que se remonta a baselabs/elephant-1.

La relevancia de esta publicacion reside en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listas para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo especializado en analisis de riesgos y cumplimiento en infraestructura propia sin necesidad de GPUs de gran tamano. El repositorio tiene un tamano total de 22,0 GB e incluye los ficheros necesarios para inferencia multimodal mediante mmproj.

La model card destaca que el modelo soporta plantilla de chat ChatML con modo de razonamiento (etiquetas think) y function calling mediante etiquetas tool_call, aunque solo declara el ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (con mmproj para vision) |

Datos adicionales relevantes: el modelo base es ant-intl/Shield-Jev-1.0-9B, el pipeline es image-text-to-text, la plantilla de chat es ChatML (Qwen, compatible con modo thinking y con `--jinja`), los tokens de parada/EOS son `<|im_end|>` e `<|im_start|>`, y el repositorio ocupa 22,0 GB con 1.133 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una arquitectura de transformer multimodal de la familia Qwen con soporte de entrada de imagen y video (la plantilla Jinja muestra tokens especificos `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y `<|video_pad|>`). La model card indica que el modelo pertenece a la estirpe de ant-intl/Shield-Jev-1.0-9B, que a su vez deriva de baselabs/elephant-1. En las imagenes de la model card se menciona un marco denominado CMDA para la arquitectura y el entrenamiento, pero no se proporcionan detalles explicitos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Respecto al proceso de cuantizacion, ggufvault ha utilizado el metodo estatico K-Quant de llama.cpp con un corpus de calibracion llamado `bartowski_v6` en su variante v6 Hybrid, que combina Chat + Tool + Code + CoT. La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca cubrir conversacion multiturno, function/tool calling, razonamiento matematico encadenado y fragmentos de codigo para minimizar la perdida de calidad en las cuantizaciones.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con plantilla ChatML preparada para etiquetas think.
- Capacidades multimodales de imagen-texto a texto: procesamiento de imagenes y, segun la plantilla Jinja, tambien de video.
- Soporte de tool calling / function calling mediante etiquetas tool_call y esquema JSON de herramientas.
- Especializacion declarada en gestion de riesgos, cumplimiento normativo (compliance) y modelos de decision, segun las etiquetas de la model card.
- Capacidad de conversacion multiturno (tag conversational).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declara soporte multilingue: unicamente ingles.

## Casos de uso

- Evaluacion de riesgos en documentos tecnicos con imagenes: el modelo puede analizar informes tecnicos con diagramas, graficos o capturas de pantalla e identificar elementos de riesgo o incumplimiento, combinando la entrada visual con el razonamiento textual.
- Revision de cumplimiento normativo asistida: dado un extracto de normativa o una politica empresarial, el modelo puede generar resumenes y comprobar requisitos, apoyandose en su especializacion en compliance y risk management.
- Toma de decisiones estructurada con function calling: en un pipeline de gestion de riesgos, el modelo puede emitir llamadas a herramientas (por ejemplo, consultar un inventario de riesgo o registrar una decision) mediante el formato tool_call.
- Analisis de capturas de auditoria o paneles de control: al soportar image-text-to-text, puede interpretar paneles, tablas o capturas de sistemas y extraer hallazgos relevantes para auditoria.
- Asistente local de cumplimiento en entorno aerogapado: gracias a las cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K) se puede desplegar en estacion de trabajo sin conexion con Ollama o LM Studio, lo que encaja con requisitos de confidencialidad de compliance y riesgos.
- Soporte a la revision de codigo con foco en riesgo: el corpus de calibracion incluye codigo Python y la plantilla admite tool calling, por lo que puede usarse para revisar fragmentos de codigo y señalar riesgos, con la advertencia de que su idioma principal es el ingles.
- Generacion de borradores de informes de riesgo encadenados (chain-of-thought): con el modo thinking y el formato ChatML puede estructurar analisis paso a paso antes de emitir conclusiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card muestra imagenes de resultados (por ejemplo `grc_9b_dual.png` con resultados globales y por pilar del modelo de 9B), pero los valores concretos no estan disponibles en el texto proporcionado. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explicito; de forma orientativa, un modelo de 9,41B en Q4_K_M suele situarse en el rango de 5-7 GB de VRAM, en Q5_K_M en torno a 6-8 GB y en Q6_K en torno a 7-9 GB, mas el componente mmproj para vision (estimacion no confirmada por la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; no se enumeran GPU concretas.
- Encaje en GPU de consumo: no se afirma explicitamente en la model card; el repo se orienta a ejecucion local con llama.cpp/Ollama/LM Studio, por lo que es plausible en GPU de consumo con cuantizacion Q4_K_M o inferior, pero no hay confirmacion ni modelo recomendado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; plantilla Jinja embebida compatible con `--jinja`.
- Latencia y throughput estimados: no disponible.
- Nota sobre el tamano del repo: 22,0 GB totales, lo que incluye todas las cuantizaciones y el mmproj; el usuario debe descargar solo el fichero que necesite.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas oficiales en la informacion proporcionada. Se comparan a continuacion las caracteristicas conocidas con la variante sin cuantizar del mismo modelo y con su ascendencia declarada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Shield-Jev-1.0-9B-GGUF | ~9,41B | no disponible | other | GGUF cuantizado, ejecucion local |
| ant-intl/Shield-Jev-1.0-9B | ~9,41B | no disponible | other | Modelo base en HF |
| baselabs/elephant-1 | no disponible | no disponible | no disponible | Ascendencia declarada |

Otras alternativas de la misma categoria (modelos multimodales de ~9B para ejecucion local) no se han facilitado en la informacion; el resto de datos comparativos se consideran no disponibles.

## Limitaciones y advertencias

- Solo declara soporte del ingles; no hay informacion sobre otros idiomas, por lo que no es adecuado para castellano u otras lenguas sin validacion previa.
- Licencia "other": no se especifican los terminos exactos de uso comercial ni las restricciones en la model card proporcionada. Es imprescindible revisar la licencia del modelo base ant-intl/Shield-Jev-1.0-9B antes de cualquier despliegue en produccion.
- Modelo especializado en riesgo, compliance y decision: su construccion tematica puede implicar sesgos hacia ese dominio y un rendimiento menor en tareas generales fuera de ese ambito.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasa de alucinacion; en tareas de compliance y riesgo las consecuencias de una salida incorrecta son elevadas, por lo que se recomienda supervision humana.
- La model card no especifica la longitud de contexto, lo que impide planificar correctamente casos de uso con documentos largos.
- Las cuantizaciones K-Quant introducen perdida de precision; no se publican metricas de degradacion respecto al modelo base.
- El pipeline image-text-to-text depende de un fichero mmproj para vision; no se describen limitaciones de resolucion ni de numero de imagenes.
- El estado del repositorio puede no reflejar la version mas reciente del modelo base (creado el 2026-12-20, actualizado el 2026-12-28).
- No hay informacion sobre sobreajuste, sesgos de genero, raciales u otros; no se dispone de evaluaciones independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Repositorio i1-GGUF (cuantizaciones iMatrix: IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Ascendencia declarada: https://huggingface.co/baselabs/elephant-1
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagenes de referencia de arquitectura y resultados en la model card del modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/main/assets/overview_paradigm.png, https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/main/assets/cmda_framework.png, https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/main/assets/grc_9b_dual.png
