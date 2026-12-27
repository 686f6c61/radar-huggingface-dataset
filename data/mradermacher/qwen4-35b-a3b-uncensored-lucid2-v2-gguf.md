# mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF

## Resumen

Cuantizacion estatica en formato GGUF del modelo electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2, un fine-tuning sin censura (uncensored) derivado de la familia Qwen4-35B-A3B. La nomenclatura indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. El modelo base conserva capacidad conversacional y esta orientado a tareas de generacion de texto en ingles.

La ficha corresponde al repositorio de cuantizaciones publicado por mradermacher el 24 de diciembre de 2026, que incluye un rango completo de cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), ademas de ficheros mmproj para un componente multimodal (Q8_0 de 0,7 GB y f16 de 1,0 GB). El repositorio acumulaba 2.201 descargas en el momento de la consulta.

Es relevante porque ofrece una alternativa ejecutable en hardware local mediante llama.cpp o Ollama con un MoE de gran tamano y activacion esparsa, lo que reduce el coste de inferencia por token respecto a modelos densos equivalentes. La licencia no esta declarada en los metadatos del Hub, lo que impide confirmar su viabilidad para uso comercial sin consultar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura A3B (no confirmado en model card) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; ~56,4B) |
| Parametros activos | ~3B (por nomenclatura "A3B"; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion estatica); repo base y mmproj incluidos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. La nomenclatura "Qwen4-35B-A3B" sugiere una arquitectura MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, pero no se detalla en la informacion disponible el numero de expertos, el mecanismo de enrutado ni la composicion del entrenamiento.

El modelo base (electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2) incorpora la etiqueta "shared-subspace-steering", lo que indica que el proceso de fine-tuning aplica tecnicas de steering sobre subespacios compartidos para eliminar o reducir sesgos de rechazo (uncensored). No se documenting el dataset, numero de tokens, ni si hubo RLHF o DPO. Las cuantizaciones de mradermacher son estaticas (quantized_by: mradermacher, quantize_version: 2); existen tambien variantes con imatrix en el repositorio `-i1-GGUF` del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo "uncensored": el fine-tuning de steering reduce los rechazos del modelo base, segun la etiqueta `shared-subspace-steering` y la nomenclatura.
- Soporte multimodal segun los ficheros `mmproj` incluidos en el repo (componente Q8_0 de 0,7 GB y f16 de 1,0 GB); no se especifica el tipo exacto de modalidad (vision u otra).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, agentes, code, matematicas ni modo de razonamiento "thinking".
- Idiomas: unicamente ingles segun metadatos.

## Casos de uso

- Inferencia local en equipo de desarrollo: usar la cuantizacion Q4_K_M (36,7 GB) para desplegar un MoE de gran tamano en una maquina con 48 GB de RAM/VRAM y activacion esparsa que reduce el coste por token frente a modelos densos de 30-40B.
- Prototipado de asistentes conversacionales sin filtros de seguridad: la naturaleza uncensored permite probar escenarios de red-team y evaluacion de robustez frente a prompts maliciosos en investigacion.
- Fine-tuning y evaluacion de steering: como checkpoint de partida para estudios de shared-subspace-steering en subespacios de activacion, comparando el modelo uncensored con su base Qwen4.
- Generacion de codigo en pipelines CI/CD: el modelo acepta peticiones conversacionales, aunque no se documenta tool calling; puede utilizarse como generador de texto en pasos automatizados de documentacion o mensajes de commit.
- Ejecucion en CPU con llama.cpp/Ollama: la cuantizacion Q2_K (25,7 GB) permite ejecutar el modelo en estaciones de trabajo con 32 GB de RAM, a costa de degradar la calidad.
- Chatbot interno con contexto de empresa: con contextos medianos y cuantizacion Q5_K_M (41,6 GB) en una GPU A6000/L40S se puede mantener una conversacion multi-turno en ingles.
- Investigacion sobre sesgos: evaluar el efecto del steering en sesgos y refusal rates frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun tamano del fichero cuantizado): Q2_K ~25,7 GB; Q4_K_M ~36,7 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Sumar 1-2 GB para contexto y overhead.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB. En consumer, RTX 6000 Ada (48 GB) o 2x RTX 4090 (48 GB total) para Q4_K_M; una unica RTX 4090 (24 GB) no es suficiente para el fichero completo, pero el mecanismo MoE permite offload parcial con llama.cpp.
- Cabe en consumer GPU con offload: Q2_K y Q3_K_S pueden residir parcialmente en GPUs de 16-24 GB combinado con RAM del sistema.
- Despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), LM Studio; vLLM y TGI no soportan de forma estandar pesos GGUF cuantizados y no son opciones recomendadas para este repositorio.
- Latencia y throughput estimados: no disponibles; dependen del modelo MoE (~3B activos) y del grado de offload. Con activacion ~3B y Q4, cabe esperar orden de decenas de tokens/s en GPU consumer con offload parcial, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF (este) | ~56,4B totales, ~3B activos (MoE) | No disponible | No disponible | GGUF | Cuantizacion de la variante uncensored |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos (MoE) | No disponible | No disponible | safetensors/GGUF | Modelo base de la familia Qwen4 |
| Mixtral 8x7B | ~47B totales, ~13B activos | 32K | Apache 2.0 | GGUF | MoE comunitario comparable, mas contexto documentado |
| Llama 3.1 70B | 70B densos | 128K | Llama 3.1 Community | GGUF | Mas grande, sin activacion esparsa |

No se dispone de datos de rendimiento comparativo por falta de benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede asumir permiso para uso comercial; consultar el modelo base antes de produccion.
- La etiqueta "uncensored" implica reduccion de rechazos de seguridad: alto riesgo de generar contenido inapropiado o peligroso; requiere moderacion downstream.
- Riesgo de alucinacion no evaluado; sin benchmarks publicados no se garantiza fiabilidad en tareas sensibles.
- Idioma limitado a ingles; no se declara soporte multilingue.
- Longitud de contexto no documentada; no se puede planificar para tareas de contexto largo sin comprobacion adicional.
- Componente multimodal con ficheros `mmproj` pero sin documentacion de capacidades (vision, audio u otras) ni prompt template compatible.
- Las cuantizaciones Q2_K/Q3_K tienen degradacion de calidad considerable; las recomendadas por el autor son Q4_K_S/Q4_K_M y Q8_0.
- Repositorio de 413 GB y modelo base de 56B: no apto para entornos con presupuesto de memoria restringido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2
- Variantes con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF
- Pagina de vista general y descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF
- Guia de uso de GGUF referenciada (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplexidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ / peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- Organizacion nethype GmbH: https://www.nethype.de/
