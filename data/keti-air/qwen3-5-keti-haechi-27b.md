# KETI-AIR/Qwen3.5-KETI-HAECHI-27B

## Resumen
Qwen3.5-KETI-HAECHI-27B es un ajuste fino multimodal del modelo base Qwen/Qwen3.5-27B, desarrollado por KETI-AIR (Instituto de Tecnología Electrónica de Corea, división de inteligencia artificial). El modelo especializa el checkpoint original en dos ejes concretos: la comprensión del patrimonio cultural coreano (identificación de bienes culturales a partir de imágenes y OCR de texto coreano) y la ejecución de tareas de agente con tool calling y razonamiento multi-paso con estado persistente. Al mismo tiempo, conserva las capacidades generales multimodales, lingüísticas y de código del modelo base.

El modelo tiene 27.356.728.560 parámetros (unos 27,4 mil millones) en formato safetensors, con un repositorio de 54,7 GB. Es un modelo vision-language que procesa entradas de imagen y texto (pipeline image-text-to-text) y soporta instrucciones en coreano e inglés. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: la identificación precisa de patrimonio cultural coreano y el OCR de tipografías coreanas estilizadas, donde el modelo base falla de forma sistemática. Además, el ajuste en tool calling y ejecución de agentes de largo horizonte lo orienta a flujos de trabajo automatizados que requieren mantener estado entre turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (familia Qwen3.5); detalles internos de capas y atención no disponibles |
| Parametros totales | 27.356.728.560 (27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el ejemplo oficial usa bfloat16 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con transformers (AutoModelForMultimodalLM) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (finetune) del checkpoint oficial Qwen/Qwen3.5-27B, que pertenece a la familia Qwen3.5 con soporte multimodal de imagen y texto. La model card no detalla la arquitectura interna (número de capas, mecanismo de atención, integración del codificador visual ni si emplea atención lineal o híbrida), por lo que esos datos deben considerarse no disponibles. El pipeline declarado es image-text-to-text y el modelo se carga mediante `AutoModelForMultimodalLM` y `AutoProcessor`, lo que confirma una arquitectura con torre visual y proyector hacia el modelo de lenguaje.

En cuanto al entrenamiento, la información disponible no especifica el volumen de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta el objetivo del ajuste: mejorar la comprensión de patrimonio cultural coreano, el OCR coreano y el tool calling con ejecución multi-paso con estado. La plantilla de chat incluye modo de razonamiento (thinking) activado por defecto, controlable mediante el parámetro `enable_thinking`, lo que sugiere que el modelo base incorpora capacidades de razonamiento explícito que el ajuste preserva.

## Capacidades
- Identificación de patrimonio cultural coreano: reconoce el nombre oficial de bienes culturales a partir de fotografías (por ejemplo, distingue `경주 첨성대` de otras estructuras) y responde preguntas fundamentadas en imágenes de patrimonio.
- OCR coreano: lee texto en carteles, escenas, tipografías renderizadas y documentos públicos, incluyendo fuentes estilizadas como `비서` o `팔월` donde el modelo base produce errores.
- Comprensión multimodal general: interpreta imágenes y texto conjuntamente y realiza razonamiento visual más allá del dominio del patrimonio.
- Tool calling: selecciona y ejecuta herramientas, transporta información entre múltiples turnos y rastrea cambios de estado.
- Ejecución de agentes de largo horizonte: trabaja hacia un objetivo de extremo a extremo a lo largo de varios pasos.
- Multilingüe: sigue instrucciones en coreano e inglés.
- Modo de razonamiento (thinking): activado por defecto en la plantilla de chat, desactivable con `enable_thinking=False` para respuestas concisas.
- Capacidades generales heredadas del base: lenguaje, código y razonamiento multimodal.

## Casos de uso
- Catalogación de patrimonio cultural: un museo o archivo fotografía una pieza y el modelo devuelve el nombre oficial normalizado, lo que acelera la clasificación de colecciones y reduce errores de etiquetado manual.
- Digitalización de documentos históricos coreanos: el modelo extrae texto de manuscritos, carteles y documentos públicos con tipografías no estándar, donde los OCR genéricos fallan, y alimenta pipelines de transcripción.
- Guía turística interactiva: a partir de una foto del usuario, el modelo identifica el monumento y responde preguntas contextuales en coreano o inglés, con la ventana de contexto suficiente para conversaciones multi-turno (longitud exacta no disponible).
- Agentes de atención al cliente con herramientas: el modelo puede encadenar llamadas a APIs (consulta de pedidos, gestión de incidencias) manteniendo estado entre turnos, adecuado para asistentes que requieren varios pasos para resolver una solicitud.
- Automatización de flujos administrativos: lectura de formularios y documentos con OCR coreano combinada con tool calling para registrar datos en sistemas internos de extremo a extremo.
- Accesibilidad visual: descripción y lectura en voz alta de carteles y textos en imágenes para usuarios con discapacidad visual, con soporte bilingüe coreano-inglés.
- Moderación y verificación de contenido: comprobación de imágenes y texto asociado en plataformas coreanas, aprovechando la comprensión multimodal y el razonamiento del modelo.

## Benchmarks y rendimiento
La model card incluye comparaciones cualitativas y un gráfico de rendimiento, pero no tablas numéricas completas de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos cualitativos publicados son:

| Tarea | Objetivo (referencia) | Qwen3.5-27B base | Qwen3.5-KETI-HAECHI-27B |
|---|---|---|---|
| Reconocimiento de patrimonio | 경주 첨성대 | 경주 대릉원 석물 (incorrecto) | 경주 첨성대 (correcto) |
| Reconocimiento de patrimonio | 금동연가7년명여래입상 | 금동약사여래입상 (incorrecto) | 금동연가7년명여래입상 (correcto) |
| Reconocimiento de patrimonio | 백자 철화포도원숭이문 항아리 | 분청사기철화포도문호 (incorrecto) | 백자 철화포도원숭이문 항아리 (correcto) |
| Reconocimiento de patrimonio | 무령왕 금제 관식 | 금동관식 (incorrecto) | 무령왕 금제 관식 (correcto) |
| OCR de tipografía | 비서 | 日1人→ (incorrecto) | 비서 (correcto) |

No se han publicado resultados numéricos de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos (27,4 B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 64-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriría cuantización a 4 bits (no documentada oficialmente) o descarga por capas en CPU, con latencia muy elevada.
- Opciones de despliegue: transformers con `AutoModelForMultimodalLM` y `AutoProcessor` (versión de transformers desde el commit indicado en la model card); se requiere `torchvision` incluso para inferencia solo de imagen. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Especialización |
|---|---|---|---|---|---|
| Qwen3.5-KETI-HAECHI-27B | 27,4 B | no disponible | ko, en | Apache 2.0 | Patrimonio coreano, OCR coreano, agentes |
| Qwen/Qwen3.5-27B (base) | 27 B (aprox.) | no disponible | no disponible | no disponible en la información | Multimodal general |
| Alternativas de OCR/visión coreana de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. El único contraste documentado es frente al modelo base, donde el ajuste corrige errores sistemáticos de identificación de patrimonio y OCR.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al estar especializado en patrimonio cultural coreano, su cobertura de otras culturas puede ser inferior a la del modelo base.
- Riesgo de alucinación: el modelo puede generar nombres de bienes culturales plausibles pero incorrectos; se recomienda verificación contra catálogos oficiales en producción.
- Limitaciones de idioma: solo se declaran coreano e inglés; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Longitud de contexto: no documentada, lo que dificulta planificar cargas con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-27B por si imponen requisitos adicionales.
- Dependencias frágiles: requiere una versión de transformers desde un commit concreto y `torchvision`; versiones antiguas pueden no soportar `AutoModelForMultimodalLM`.
- Modo thinking activado por defecto: incrementa el consumo de tokens; para respuestas concisas debe desactivarse explícitamente con `enable_thinking=False`.
- Madurez: el repositorio tiene pocas descargas (34) y ningún like en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KETI-AIR/Qwen3.5-KETI-HAECHI-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de transformers (commit de referencia): https://github.com/huggingface/transformers/commit/c93057d4835cd31752bb56f59989dd27696eb45b
- Imagen de referencia del ejemplo (첨성대, Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Cheomseongdae_Observatory_01.jpg
