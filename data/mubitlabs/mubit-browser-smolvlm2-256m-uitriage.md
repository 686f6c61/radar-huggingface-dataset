# MubitLabs/Mubit-Browser-SmolVLM2-256M-UITriage

## Resumen

Mubit-Browser-SmolVLM2-256M-UITriage es un modelo vision-lenguaje (image-text-to-text) de 256 millones de parametros desarrollado por MubitLabs. Se construye sobre HuggingFaceTB/SmolVLM2-256M-Video-Instruct mediante una tecnica que el autor denomina "weight-space programming" (programacion en el espacio de pesos), aplicada con la plataforma Mubit. El objetivo es especializar un modelo pequeno en una tarea concreta: la triage estructurada de errores de interfaz de usuario en el navegador, a partir de capturas de pantalla.

El problema que aborda es la deteccion y clasificacion automatica de fallos visuales en aplicaciones web (roturas de layout, solapamiento de modales, trazas de consola visibles, diagramas de arquitectura y estados saludables), emitiendo la respuesta en JSON estricto. Segun la model card, el ajuste eleva la precision de triage de errores de 0,0% a 100,0% y la validez de JSON estricto de 24,5% a 100,0% en un conjunto de evaluacion retenido de 49 capturas, manteniendo una deriva nula en los logits de texto (bit-exact).

Es relevante ahora por su enfoque de despliegue en el borde del navegador: el autor declara una huella de aproximadamente 185 MB en cuantizacion Q4 para WebGPU, compatibilidad con transformers y exportacion a ONNX/WebGPU mediante Transformers.js. El modelo tiene licencia Apache-2.0 y no requiere codigo remoto de confianza (trust_remote_code=False).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLM2 (vision-lenguaje, transformer; encoder visual + decoder de lenguaje) |
| Parametros totales | 256.484.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4, Q4F16 (exportacion ONNX WebGPU); bfloat16 en transformers |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); exportable a ONNX (WebGPU) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLM2 de su base, un modelo multimodal que combina un encoder de vision con un decoder de lenguaje para tareas image-text-to-text. La model card no detalla la composicion interna (numero de capas, dimension del encoder visual, atencion) ni la longitud de contexto, por lo que estos datos se consideran no disponibles.

El entrenamiento no sigue un pipeline clasico de preentrenamiento o RLHF descrito en la informacion disponible. En su lugar, el autor aplica "weight-space programming" mediante la plataforma Mubit, que compila habilidades de dominio y guardrails directamente en los pesos del modelo base. La model card afirma que este proceso preserva de forma exacta (bit-exact) el comportamiento en modo solo texto (deriva maxima de logits de 0,000000) y mantiene compatibilidad estandar con transformers y WebGPU sin hooks de runtime personalizados. Los datos de construccion y evaluacion son exclusivamente conjuntos con licencias permisivas: ServiceNow/ui-vision (MIT) y benchmarks de triage de UI con licencia Apache-2.0.

## Capacidades

- Generacion de texto e imagen-a-texto (image-text-to-text) sobre capturas de pantalla de interfaz.
- Triage estructurado de errores de UI en cinco clases: layout_break, modal_overlap, console_trace, architecture_diagram y healthy_ui.
- Emision de JSON estricto conforme a un esquema (100,0% de validez en el conjunto retenido, segun el autor).
- Localizacion de regiones de interes en la captura (region accuracy del 29,2% en ServiceNow/ui-vision).
- Categorizacion de elementos de UI (category accuracy del 37,5% en ServiceNow/ui-vision).
- Compatibilidad con tooling estandar de transformers y exportacion a ONNX/WebGPU para ejecucion en navegador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible.

## Casos de uso

- Monitorizacion de calidad visual en CI/CD: el modelo puede analizar capturas generadas por pruebas end-to-end (Playwright, Cypress) y clasificar automaticamente si la pagina presenta layout_break, modal_overlap u otro fallo, bloqueando el pipeline cuando la triage no devuelve healthy_ui y el JSON es valido.
- Deteccion de regresiones de UI en produccion: integrado en un sistema de captura periodica de pantallas de la aplicacion, el modelo emite JSON estructurado que un backend puede ingerir para abrir incidencias automaticamente, aprovechando la validez del 100,0% de JSON declarada.
- Asistente de soporte tecnico en el navegador: al ejecutarse en WebGPU con una huella de aproximadamente 185 MB en Q4, puede desplegarse del lado del cliente para diagnosticar visualmente el estado de la interfaz que el usuario esta viendo y devolver una categoria de error al equipo de soporte.
- Clasificacion de capturas en herramientas de feedback: en un formulario donde el usuario adjunta una imagen de su pantalla, el modelo etiqueta el tipo de problema visual antes de enrutar el ticket al equipo correspondiente.
- Auditoria de accesibilidad y consistencia visual a escala: procesado por lotes de capturas de ServiceNow/ui-vision u otras colecciones para categorizar elementos y detectar patrones de fallo, con la advertencia de que la precision de region y categoria en ese conjunto es moderada (29,2% y 37,5%).
- Extension de navegador para desarrolladores: ejecucion local del modelo via Transformers.js y ONNX WebGPU para inspeccionar capturas y obtener una triage inmediata sin enviar imagenes a un servidor, gracias a la compatibilidad declarada con el ecosistema transformers.js.

## Benchmarks y rendimiento

Resultados de la evaluacion retenida del autor (N=49 capturas: 24 de ServiceNow/ui-vision y 25 capturas de error de navegador no vistas):

| Metrica | Base (SmolVLM2-256M) | Mubit-Browser-SmolVLM2-256M-UITriage | Delta |
|---|---|---|---|
| Precision global de triage y region (retenido) | 0,0% | 65,3% | +65,3 pp |
| Precision de triage de error de navegador (5 clases) | 0,0% | 100,0% | +100,0 pp |
| Macro-F1 de triage de error de navegador | 0,000 | 1,000 | +1,000 |
| Precision de region en ServiceNow/ui-vision (MIT) | 0,0% | 29,2% | +29,2 pp |
| Precision de categoria en ServiceNow/ui-vision (MIT) | 0,0% | 37,5% | +37,5 pp |
| Validez de esquema JSON estricto | 24,5% | 100,0% | +75,5 pp |
| Deriva maxima absoluta de logits en solo texto | 0,000000 | 0,000000 | 0,000000 (bit-exact) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,5 GB de pesos (256M parametros); en Q4 WebGPU, el autor declara una huella de aproximadamente 185 MB.
- GPU recomendadas: cualquier GPU consumer moderna con soporte WebGPU para la variante ONNX; para transformers en bfloat16 basta con una GPU con al menos 1-2 GB de VRAM libre.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja e integradas con WebGPU.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), Transformers.js con ONNX/WebGPU (tres subgrafos: vision_encoder.onnx, embed_tokens.onnx, decoder_model_merged.onnx). No se mencionan vLLM, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Browser-SmolVLM2-256M-UITriage | 256M | no disponible | Triage de UI en navegador | Apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM2-256M-Video-Instruct | 256M | no disponible | Vision-lenguaje general (imagen y video) | Apache-2.0 | Hugging Face |
| SmolVLM2 en otros tamanos (familia SmolVLM2) | no disponible en la informacion | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la familia SmolVLM2, ya que la informacion proporcionada no incluye otros modelos especializados en triage de UI. No se dispone de datos de rendimiento comparativo frente a alternativas fuera de esta familia.

## Limitaciones y advertencias

- El conjunto de evaluacion retenido es pequeno (N=49) y en su mayoria lo componen capturas del propio autor; los resultados del 100,0% en triage de error de navegador deben interpretarse con cautela.
- La precision de region (29,2%) y de categoria (37,5%) en ServiceNow/ui-vision es baja, lo que limita su uso para localizacion fina de elementos.
- El modelo es una especializacion estrecha: no se han documentado capacidades generales de razonamiento, codigo o matematicas, y su comportamiento fuera de la tarea de triage de UI no esta caracterizado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion mas alla de la validez de JSON declarada.
- La model card no detalla la longitud de contexto, lo que impide evaluar su idoneidad para conversaciones multi-turno largas.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el autor no documenta garantias ni limitaciones de responsabilidad mas alla de la licencia estandar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de terceros sobre los resultados declarados.
- La tecnica de "weight-space programming" y la plataforma Mubit son propietarias; la reproducibilidad del proceso de construccion no esta documentada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Browser-SmolVLM2-256M-UITriage
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct
- Plataforma Mubit: https://beta.mubit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Dataset ServiceNow/ui-vision: no disponible como enlace directo en la informacion proporcionada
- benchmark_summary.json, onnx_webgpu_config.json y sha256_manifest.json: referenciados en la model card dentro del repositorio del modelo
