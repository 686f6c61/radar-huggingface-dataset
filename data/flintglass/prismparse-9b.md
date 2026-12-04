# flintglass/PrismParse-9B

## Resumen

PrismParse-9B es un modelo de vision-lenguaje (VLM) especializado en OCR y parseo de documentos, desarrollado por flintglass y publicado bajo licencia Apache 2.0. Se construye mediante fine-tuning de parametros completos (SFT en BF16) sobre el modelo base Qwen/Qwen3.5-9B, con 9.409.813.744 parametros totales. Su proposito es convertir imagenes de documentos (recibos, facturas, tablas cientificas, formulas matematicas y preguntas sobre documentos) en salidas estructuradas fiables: JSON valido, HTML de tablas y LaTeX.

El modelo aborda un problema concreto de los pipelines de ingestion documental: los modelos base generalistas generan texto plausible pero no respetan esquemas estrictos ni producen formatos validables de forma consistente. PrismParse-9B se entrena sobre 40.044 imagenes de documentos con licencias permisivas y sin fugas de datos, y reporta un 91,16% de precision media en un banco de pruebas propio de 2.244 imagenes retenidas, lo que supone +37,10 puntos sobre el modelo base Qwen3.5-9B.

Es relevante ahora porque ofrece una alternativa de pesos abiertos y licencia comercial permisiva para tareas de extraccion documental que habitualmente requieren servicios propietarios de OCR o VLMs cerrados, con cuantizaciones GGUF publicadas para despliegue local en llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (derivada de Qwen3.5-9B); detalles internos de la arquitectura no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF: Q4_K_M (5,3 GB), Q6_K (6,9 GB), Q8_0 (8,9 GB), mmproj-F16 (876 MB) |
| Idiomas soportados | Ingles y multilingue (segun metadatos; sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF con mmproj (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

PrismParse-9B parte de Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text, y se somete a un ajuste supervisado (SFT) de parametros completos en precision BF16. El entrenamiento emplea 40.044 imagenes de documentos con licencias estrictamente permisivas y sin fugas de datos; segun la model card, se detectaron y eliminaron 482 fugas de evaluacion LaTeX de los conjuntos de entrenamiento. El modelo cubre cinco tareas centrales de ingestion en produccion: recibos, facturas, tablas de PDF cientificos, OCR de matematicas (LaTeX) y DocVQA.

La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La evaluacion se realiza con decodificacion greedy determinista (temperature=0, enable_thinking=False), lo que indica que el modelo expone un modo de razonamiento desactivable mediante plantilla de chat (etiquetas think), aunque la model card no describe innovaciones arquitectonicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Extraccion de campos estructurados de recibos a JSON valido (esquema con claves como menu, sub_total, total), con 100% de JSON valido en la evaluacion reportada.
- Extraccion de campos estructurados de facturas a JSON valido (claves como header, items, summary), con 100% de JSON valido.
- Conversion de tablas de PDF cientificos a HTML de tablas (thead/tbody) con formato validable.
- OCR de formulas matematicas a LaTeX, tanto impresas como manuscritas.
- DocumentVQA: respuesta a preguntas sobre imagenes de documentos.
- Generacion de texto conversacional multimodal (pipeline image-text-to-text).
- Soporte multilingue declarado en metadatos, sin desglose de idiomas.
- Modo de razonamiento desactivable mediante plantilla de chat (enable_thinking=False en los ejemplos).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Automatizacion de gastos: procesar imagenes de recibos y extraer JSON con subtotal, total y lineas de pedido para alimentar sistemas de contabilidad; el modelo garantiza JSON valido en el 100% de los casos evaluados y un Field F1 de 89,01% en CORD-v2.
- Procesamiento de facturas en cuentas a pagar: extraer cabecera, lineas y resumen a JSON estructurado (91,84% Field F1) para conciliacion automatica con ERP, gracias a su adherencia a esquemas estrictos.
- Digitalizacion de literatura cientifica: convertir tablas de PDF a HTML (85,50% Cell F1, 93,87% HTML 1-NED) para poblar bases de datos de resultados experimentales o repositorios de revision sistematica.
- Conversion de formulas a LaTeX: transcribir ecuaciones impresas o manuscritas (95,76% 1-NED global) en flujos de edicion cientifica, digitalizacion de apuntes o publicacion en plataformas tipo arXiv.
- Busqueda documental y QA sobre documentos escaneados: responder preguntas sobre facturas, formularios o informes (93,67% ANLS en DocVQA) en asistentes internos de consulta de archivo.
- Despliegue en local o en el borde: las cuantizaciones GGUF (Q4_K_M de 5,3 GB) permiten ejecutar la extraccion documental en estaciones de trabajo sin GPU de datacenter, con llama.cpp, Ollama o LM Studio.
- Enriquecimiento de pipelines ETL documentales: integrar el modelo como etapa de parseo en un pipeline que valide el JSON de salida con un esquema y derive a revision humana los casos con baja confianza.

## Benchmarks y rendimiento

Evaluacion determinista (temperature=0, enable_thinking=False) sobre 2.244 imagenes retenidas, sin solapamiento con entrenamiento:

| Modelo (Apache 2.0) | Media 5 bench | CORD-v2 recibos (Field F1 / JSON valido) | Facturas (Field F1 / JSON valido) | PubTabNet (Cell F1 / HTML 1-NED) | LaTeX-OCR (1-NED / Exact) | DocVQA (ANLS) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B (base) | 49,65% | 2,87% / 99,0% | 3,08% / 100% | 61,99% / 64,50% | 90,71% / 37,68% | 89,62% |
| Qwen3.5-4B (base) | 53,83% | 7,75% / 100% | 3,60% / 78,9% | 72,84% / 67,84% | 91,59% / 40,67% | 93,36% |
| Qwen3.5-9B (base) | 54,06% | 4,64% / 100% | 2,35% / 76,3% | 76,81% / 70,92% | 92,52% / 46,65% | 94,00% |
| PrismParse-2B | 88,44% | 87,27% / 100% | 91,45% / 100% | 79,58% / 90,98% | 95,07% / 57,04% | 88,82% |
| PrismParse-4B | 90,05% | 87,61% / 100% | 91,18% / 100% | 83,95% / 93,00% | 95,80% / 59,33% | 91,69% |
| PrismParse-9B | 91,16% | 89,01% / 100% | 91,84% / 100% | 85,50% / 93,87% | 95,76% / 58,27% | 93,67% |

Desglose LaTeX-OCR (impreso frente a manuscrito):

| Modelo | Impreso (n=500, 1-NED / Exact) | Manuscrito (n=68, 1-NED / Exact) |
|---|---:|---:|
| Qwen3.5-9B (base) | 92,23% / 42,60% | 94,64% / 76,47% |
| PrismParse-2B | 95,26% / 54,40% | 93,63% / 76,47% |
| PrismParse-4B | 95,79% / 56,80% | 95,89% / 77,94% |
| PrismParse-9B | 95,96% / 56,20% | 94,30% / 73,53% |

Datos adicionales reportados: en CORD-v2 alcanza un 44,0% de coincidencia JSON exacta de recibo completo; en PubTabNet genera un 92,0% de HTML valido. No se han publicado resultados de benchmarks estandar externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 18,8 GB de pesos, por lo que se recomiendan 24 GB o mas de VRAM (A100 40/80 GB, H100, L40S, RTX 4090 24 GB al limite).
- Cuantizaciones GGUF: Q4_K_M 5,3 GB, Q6_K 6,9 GB y Q8_0 8,9 GB, mas mmproj-F16 de 876 MB para el codificador visual.
- GPU de consumo: Q4_K_M y Q6_K caben en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); Q8_0 requiere 12-16 GB.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama y LM Studio mediante los GGUF publicados; no se documenta soporte verificado en vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 5 bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismParse-9B | 9,41B | no disponible | 91,16% | Apache 2.0 | HF (safetensors + GGUF) |
| PrismParse-4B | 4,5B | no disponible | 90,05% | Apache 2.0 | HF (safetensors + GGUF) |
| PrismParse-2B | 2,2B | no disponible | 88,44% | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3.5-9B (base) | 9B | no disponible | 54,06% | Apache 2.0 | HF |

Frente a los modelos base de Qwen, la familia PrismParse mejora de forma sustancial las tareas con esquema estricto (recibos y facturas) manteniendo un DocVQA cercano al base. La eleccion entre tamanos depende del presupuesto de VRAM: PrismParse-4B ofrece un 90,05% medio con la mitad de parametros, y PrismParse-2B un 88,44% con un coste de despliegue mucho menor. No se dispone de comparativas con otros VLMs especializados en documentos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son propios del autor (2.244 imagenes retenidas) y no han sido validados de forma independiente; deben tomarse como indicativos.
- En CORD-v2 el modelo alcanza un 44,0% de coincidencia JSON exacta de recibo completo: la extraccion campo a campo es fiable, pero la reconstruccion integra del documento falla en mas de la mitad de los casos.
- El modelo base Qwen3.5-9B tiende a inventar nombres de clave en JSON; PrismParse lo corrige mediante entrenamiento, pero no se garantiza adherencia a esquemas personalizados no vistos en entrenamiento.
- El rendimiento en matematicas manuscritas (73,53% Exact) es inferior al del modelo base (76,47% Exact) y al de PrismParse-4B (77,94% Exact): el salto de tamano no mejora esta subtarea.
- El DocVQA de PrismParse-9B (93,67% ANLS) queda ligeramente por debajo del base Qwen3.5-9B (94,00% ANLS).
- Idiomas: solo se declara ingles y "multilingue" sin lista detallada; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible; documentos de muchas paginas pueden requerir troceado previo.
- Riesgo de alucinacion en campos ausentes o ilegibles: conviene validar la salida contra un esquema y aplicar umbrales de confianza en produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez ante documentos degradados, rotados o de baja resolucion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y los datasets de entrenamiento deben verificarse por separado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-9B
- GGUF de PrismParse-9B: https://huggingface.co/flintglass/PrismParse-9B-GGUF
- PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B
- GGUF de PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B-GGUF
- PrismParse-2B: https://huggingface.co/flintglass/PrismParse-2B
- GGUF de PrismParse-2B: https://huggingface.co/flintglass/PrismParse-2B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
