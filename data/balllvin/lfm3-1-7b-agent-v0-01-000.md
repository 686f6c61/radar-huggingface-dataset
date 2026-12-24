# balllvin/LFM3-1.7B-Agent-v0.01.000

## Resumen

LFM3-1.7B-Agent-v0.01.000 es un ajuste fino (SFT) del modelo orcarouter/LFM3-1.7B-abliterated, publicado por el usuario balllvin en Hugging Face. Se trata de un modelo de generacion de texto de 1.728.801.536 parametros (aproximadamente 1,73 mil millones) orientado a tareas de agente y tool calling, entrenado sobre el dataset nvidia/Nemotron-SFT-Agentic-v4. El modelo parte de la familia LFM3 (base arquitectonica no documentada en la informacion disponible) y conserva la caracteristica "abliterated" de su modelo base, es decir, un ajuste destinado a reducir los mecanismos de rechazo del modelo original.

El modelo se distribuye en formato safetensors para la libreria transformers, con codigo personalizado (custom_code) y compatibilidad con endpoints. Su licencia es lfm1.0, lo que condiciona su uso comercial. Se trata de una version experimental temprana (v0.01.000) con muy poca traccion en el Hub (6 descargas, 0 likes en el momento de la consulta) y acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga.

Su relevancia radica en ser un ejemplo de modelo pequeno especializado en agentes y llamadas a herramientas, una categoria en crecimiento para despliegues en entornos con recursos limitados, aunque su caracter experimental y la ausencia de benchmarks publicados exigen cautela antes de considerarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "lfm3"; transformer segun pipeline text-generation) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (tag de idioma: en) |
| Licencia | lfm1.0 (tag "license:other") |
| Formato de pesos | safetensors |

Otros datos del Hub: tamano del repositorio 3,5 GB; acceso restringido (gated); libreria transformers con custom_code; pipeline text-generation; fecha de creacion 2026-11-06; ultima actualizacion 2026-12-19.

## Arquitectura y entrenamiento

No se dispone de documentacion detallada de la arquitectura en la informacion proporcionada. Las etiquetas del Hub indican que el modelo pertenece a la familia LFM3 y que se ejecuta bajo el pipeline text-generation de transformers con codigo personalizado, lo que sugiere una arquitectura no estandar que requiere confiar en el codigo remoto del repositorio. La cifra de parametros totales (1.728.801.536) procede de los metadatos del Hub y no se indica si existe componente MoE.

El entrenamiento consiste en un ajuste supervisado (SFT, segun la etiqueta "sft") sobre el dataset nvidia/Nemotron-SFT-Agentic-v4, partiendo del modelo base orcarouter/LFM3-1.7B-abliterated. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Existe ademas una etiqueta "mlx" que sugiere compatibilidad o conversion para Apple MLX, sin mas detalles disponibles.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Tool calling / function calling (etiqueta "tool-calling").
- Comportamiento orientado a agentes, segun el ajuste SFT sobre un dataset agentico.
- Herencia del ajuste "abliterated" del modelo base, que reduce rechazos del modelo original.
- Capacidades multilingues: no documentadas; unico idioma etiquetado: ingles (en).
- Razonamiento, codigo, matematicas, vision, audio o modo "thinking": no documentados en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de tareas con herramientas: el modelo esta ajustado especificamente para tool calling, por lo que puede invocar APIs y funciones en flujos multi-paso; su tamano reducido facilita despliegues locales.
- Asistentes de desarrollo integrados en editores: puede gestionar invocaciones a herramientas (busqueda en codigo, ejecucion de comandos) en un modelo de 1,7B parametros que cabe en hardware de consumo.
- Prototipado rapido de pipelines de agentes: util como modelo de bajo coste para validar arquitecturas de orquestacion antes de escalar a modelos mayores.
- Automatizacion de soporte tecnico con llamadas a sistemas internos: puede seleccionar funciones de consulta de estado o creacion de tickets, siempre que se valide el comportamiento agentico con pruebas propias.
- Ejecucion en entornos con recursos muy limitados (edge, portatiles, Apple Silicon via MLX): su tamano permite inferencia local sin GPU dedicada de gama alta.
- Investigacion sobre ajustes "abliterated": util como referencia para estudiar el efecto de eliminar mecanismos de rechazo combinado con SFT agentico, aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo de pesos (1,73B parametros x 2 bytes), mas overhead de activaciones y KV cache.
- Con cuantizacion de 4 bits (si se genera o convierte a GGUF, no hay version oficial documentada): alrededor de 1 GB de pesos, aunque los tipos de cuantizacion no estan documentados.
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB de VRAM deberia bastar en FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090); en datacenter, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo y probablemente en Apple Silicon via MLX (etiqueta "mlx").
- Opciones de despliegue: transformers (unica libreria oficialmente etiquetada, con custom_code); vLLM, llama.cpp, Ollama o TGI no estan documentados como soportados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Agent-v0.01.000 | 1,73B | no disponible | no publicados | lfm1.0 | Gated, 6 descargas |
| orcarouter/LFM3-1.7B-abliterated (base) | ~1,7B (inferido del nombre) | no disponible | no disponible | no disponible | no disponible |
| No se dispone de datos de otros modelos comparables en la informacion proporcionada | | | | | |

No es posible establecer una comparativa cuantitativa con alternativas de la misma categoria (modelos de 1-2B ajustados para agentes) sin datos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental en version muy temprana (v0.01.000), con 6 descargas y 0 likes: no hay evidencia de calidad validada por la comunidad.
- Carece de benchmarks publicados; no se puede inferir su rendimiento en MMLU, HumanEval, GSM8K ni en tareas agenticas estandar.
- Hereda el ajuste "abliterated" del modelo base, que reduce los mecanismos de rechazo: mayor riesgo de generar contenido inapropiado o de ignorar instrucciones de seguridad.
- Riesgo de alucinacion no cuantificado; como modelo SFT sobre un dataset agentico, puede invocar herramientas de forma incorrecta o con argumentos inventados.
- Idioma: solo se etiqueta ingles; el soporte multilingue no esta documentado.
- Licencia lfm1.0: sus terminos condicionan el uso comercial (el Hub la clasifica como "other"); es necesario revisar las condiciones antes de cualquier despliegue en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Requiere custom_code: implica ejecutar codigo remoto del repositorio con la confianza que ello conlleva.
- Longitud de contexto desconocida; no apto para tareas que exijan ventanas largas sin verificacion previa.
- No hay informacion sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Agent-v0.01.000
- Modelo base: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
