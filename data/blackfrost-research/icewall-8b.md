# Blackfrost-Research/IceWall-8B

## Resumen

IceWall-8B es un modelo de decisión especializado en seguridad defensiva, desarrollado por Blackfrost-Research y publicado en Hugging Face bajo acceso restringido. Se trata de un fine-tuning de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, orientado a tareas de clasificación y decisión estructurada en el ámbito de la ciberseguridad: detección de prompt injection, seguridad de agentes, seguridad de navegador, seguridad de endpoint, seguridad de cadena de suministro y detección de fraude.

El modelo cuenta con 8.489.553.920 parámetros en precisión BF16 y un repositorio de 17,0 GB. Su pipeline declarado es `text-classification`, aunque la librería asociada es `vllm` y el formato de pesos es `safetensors`, lo que indica que está pensado para servirse como modelo generativo con salida estructurada (decisiones) más que como un clasificador clásico de etiquetas.

Su relevancia radica en que cubre un nicho poco habitual: modelos abiertos de pesos diseñados específicamente como "decider" de seguridad, con soporte para salida estructurada, orientados a integrarse en pipelines de defensa y agentes autónomos. La licencia es OpenMDW-1.1 y el acceso está restringido (gated), lo que obliga a aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de NVIDIA Nemotron-3.5-Decision-8B; detalles internos no disponibles) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos en safetensors); se menciona compatibilidad con llama-cpp, sin lista de cuantizaciones publicada |
| Idiomas soportados | Ingles y multilingue (sin lista detallada) |
| Licencia | OpenMDW-1.1 (acceso restringido/gated) |
| Formato de pesos | safetensors (repo de 17,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que IceWall-8B es un fine-tuning del modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, de NVIDIA. Los tags incluyen `ministral3` y `nemotron-3.5`, lo que sugiere que la arquitectura subyacente combina elementos de la familia Ministral 3 con la linea Nemotron 3.5 de NVIDIA, aunque no se detalla la configuracion exacta de capas, atencion ni dimensiones de embedding.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning ni si se emplearon tecnicas de RLHF, DPO u otras. El tag `no-dwm` y la denominacion `blackfrost-pro` apuntan a una variante propietaria de entrenamiento de Blackfrost-Research, pero sin detalles tecnicos publicos. El modelo esta etiquetado como `custom_code`, lo que implica que requiere codigo personalizado para su carga y ejecucion, y se declara compatible con vLLM y llama-cpp.

## Capacidades

- Clasificacion y decision de seguridad: el pipeline declarado es `text-classification` y el modelo se presenta como "decision-model" con soporte de salida estructurada.
- Deteccion de prompt injection y ataques a agentes.
- Seguridad de navegador (browser security) y de endpoint.
- Seguridad de cadena de suministro (supply-chain security).
- Deteccion de fraude.
- Salida estructurada (structured output), adecuada para integrarse en sistemas que consumen decisiones en formato JSON o similar.
- Soporte multilingue, aunque el ingles es el idioma principal declarado.
- Compatibilidad con vLLM y llama-cpp para despliegue.
- No se mencionan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Filtrado de prompt injection en agentes LLM: el modelo puede actuar como decider previo o posterior a cada turno de un agente, clasificando entradas sospechosas y bloqueando instrucciones maliciosas antes de que lleguen al modelo principal. Su orientacion especifica a `prompt-injection` y `agent-security` lo hace adecuado para esta funcion.
- Proteccion de navegadores automatizados: integrado en un pipeline que evalua acciones de un agente de navegador (clics, navegacion, envio de formularios) y decide si la accion es segura, gracias a su tag `browser-security`.
- Seguridad de endpoint: clasificacion de eventos y comandos en estaciones de trabajo para detectar comportamiento anomalo o malicioso, con salida estructurada consumible por un SIEM.
- Analisis de cadena de suministro de software: evaluacion de paquetes, dependencias y metadatos de repositorios para detectar riesgo, aprovechando el tag `supply-chain-security`.
- Deteccion de fraude en transacciones: clasificacion de solicitudes o eventos financieros como legitimos o sospechosos, con decision estructurada para integrarse en sistemas de scoring.
- Moderacion de contenido en plataformas: uso como clasificador de seguridad en pipelines de moderacion, con la ventaja de ser un modelo abierto de pesos y desplegable en infraestructura propia.
- Evaluacion de politicas en entornos corporativos: el modelo puede servir como arbitro de decisiones de seguridad en flujos multi-paso, dado su enfoque en "decision-model" y salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB seria necesario cuantizar, aunque no se publica lista oficial de cuantizaciones.
- Opciones de despliegue: vLLM (libreria declarada) y llama-cpp (tag `llama-cpp`); no se confirma soporte de Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IceWall-8B | 8,49 B | no disponible | Seguridad defensiva / decision | OpenMDW-1.1 (gated) | Hugging Face, acceso restringido |
| NVIDIA Nemotron-3.5-Decision-8B-BF16 | ~8 B (modelo base) | no disponible | Decision general | no disponible en la informacion | Hugging Face (modelo base) |
| Llama Guard (familia) | variable (1B-8B) | variable | Moderacion de contenido | Llama Community License | Abierto con condiciones |
| Granite Guardian | variable | variable | Seguridad y moderacion | Apache 2.0 (segun version) | Abierto |

La comparativa se limita a categorias generales porque no se dispone de datos de benchmarks ni de contexto para IceWall-8B. Frente al modelo base de NVIDIA, IceWall-8B anade especializacion en dominios concretos de seguridad (prompt injection, agente, navegador, endpoint, cadena de suministro, fraude). Frente a Llama Guard o Granite Guardian, IceWall-8B se posiciona como un decider de seguridad mas amplio que un simple moderador de contenido, aunque con acceso restringido y licencia OpenMDW-1.1 en lugar de licencias mas permisivas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en entornos automatizados o de investigacion sin cuenta verificada.
- Licencia OpenMDW-1.1: no es una licencia permisiva tipo Apache o MIT; es necesario revisar sus terminos antes de uso comercial.
- Requiere `custom_code`: la carga y ejecucion del modelo depende de codigo personalizado, lo que anade complejidad de despliegue y riesgo de mantenimiento.
- No se publican datos de contexto, cuantizaciones oficiales ni benchmarks, lo que dificulta la evaluacion previa a produccion.
- Riesgo de alucinacion y falsos positivos/negativos en clasificacion de seguridad: al ser un modelo de decision, los errores pueden traducirse en bloqueos indebidos o en fugas de amenazas; se recomienda validacion en el dominio objetivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idioma: el ingles es el idioma principal; el soporte multilingue se declara pero no se detalla su calidad.
- El modelo es un fine-tuning de un modelo base de NVIDIA; las limitaciones y sesgos del base pueden heredarse.
- Fecha de creacion muy reciente (diciembre de 2026) y cero descargas en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/IceWall-8B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
