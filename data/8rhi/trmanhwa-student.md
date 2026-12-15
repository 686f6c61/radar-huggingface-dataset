# 8rhi/trmanhwa-student

## Resumen

trmanhwa-student es un modelo de lenguaje derivado de google/gemma-4-E4B-it, afinado mediante LoRA y fusionado, orientado a la traduccion de dialogo de comics del ingles al arabe para la herramienta de traduccion trmanhwa. El autor del repositorio es 8rhi y el modelo se distribuye en formato GGUF con cuantizacion Q4_K_M, con un tamano de repositorio de 6,3 GB y 7.518.069.290 parametros segun los metadatos del Hub.

El modelo resuelve un problema muy concreto: la traduccion de lineas de dialogo de manhwa y comics, un dominio con jerga, expresiones coloquiales y turnos de conversacion cortos que requieren fidelidad de tono. Su relevancia radica en que es un ejemplo de ajuste fino ligero (LoRA fusionado) sobre un modelo base pequeno, empaquetado directamente en GGUF para su despliegue local con motores de inferencia compatibles.

No se dispone de informacion sobre la arquitectura exacta del modelo base, la longitud de contexto, los idiomas soportados formalmente ni la licencia especifica del modelo derivado, mas alla de la remision a los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | ingles y arabe (segun el caso de uso descrito; no se detalla lista oficial) |
| Licencia | no disponible (sujeto a los terminos del modelo base google/gemma-4-E4B-it) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (accedido a traves de unsloth/gemma-4-E4B-it) y se ha ajustado con LoRA, fusionando posteriormente los adaptadores en los pesos base y exportando el resultado a GGUF con cuantizacion Q4_K_M. No se especifica la arquitectura interna del modelo base (tipo transformer, atencion, etc.) ni el numero de tokens de entrenamiento empleados en el ajuste.

Los datos de entrenamiento proceden de dos fuentes: lineas traducidas por el modelo Gemma 4 26B A4B y traducciones humanas al arabe de Tatoeba, con licencia CC-BY 2.0 FR. No se indica si hubo etapas de RLHF, DPO u otras tecnicas de alineacion adicionales, ni se detalla la composicion exacta del dataset (proporcion entre datos sinteticos y humanos, numero de pares, filtrado).

## Capacidades

- Traduccion de dialogo de comics y manhwa del ingles al arabe, tarea principal para la que fue afinado.
- Generacion de texto conversacional (el repositorio incluye la etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Traduccion de dialogos de manhwa en la herramienta trmanhwa: el modelo recibe lineas en ingles y devuelve su equivalente en arabe, integrándose en el flujo de trabajo de la propia herramienta de traduccion para la que fue entrenado.
- Procesamiento por lotes de capitulos completos: al estar en GGUF Q4_K_M, puede ejecutarse en local y traducir muchos dialogos cortos de forma secuencial sin depender de servicios en la nube.
- Edicion y retraduccion de lineas concretas: en un pipeline de correccion editorial, el modelo permite regenerar frases individuales cuyo tono o registro no encaje.
- Prototipado de herramientas de traduccion de comics: sirve como base para experimentar con flujos de extraccion de texto y traduccion automatica antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: su cuantizacion Q4_K_M y su tamano permiten ejecutarlo en equipos de consumo, util para talleres o proyectos personales de scanlation.
- Generacion de datos de entrenamiento para dominios relacionados: las salidas del modelo pueden usarse como borradores supervisados por humanos en tareas de traduccion ingles-arabe de registro coloquial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con cuantizacion Q4_K_M (el archivo ocupa parte de los 6,3 GB del repositorio); el calculo exacto depende del motor y del contexto configurado.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100 para despliegues de mayor concurrencia.
- Cabe en consumer GPU: si, con cuantizacion Q4_K_M en GPUs con al menos 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere su uso con APIs de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| trmanhwa-student | 7.518.069.290 | no disponible | GGUF Q4_K_M | no disponible (terminos del base) | Afinado para traduccion EN-AR de dialogos de comics |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | terminos del modelo base | Modelo base sin afinado especifico de traduccion de comics |
| Gemma 4 26B A4B | no disponible | no disponible | no disponible | no disponible | Usado para generar parte de los datos de entrenamiento; mayor tamano |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se centra en traduccion de dialogo de comics EN-AR; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion y de traducciones inexactas en expresiones coloquiales o culturalmente especificas, especialmente al tratarse de un modelo pequeno cuantizado a Q4_K_M.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en punto flotante.
- Licencia del modelo derivado no disponible; el uso comercial queda sujeto a los terminos de google/gemma-4-E4B-it, que deben revisarse antes de desplegar en produccion.
- No se documentan sesgos conocidos ni evaluaciones de calidad de traduccion.
- Longitud de contexto no disponible, lo que impide garantizar el manejo de dialogos largos o capitulos completos en una sola pasada.
- Datos de entrenamiento parcialmente sinteticos (traducciones generadas por Gemma 4 26B A4B), lo que puede propagar errores del modelo generador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/8rhi/trmanhwa-student
- Tatoeba (fuente de datos de entrenamiento): https://tatoeba.org
- Modelo base referenciado: google/gemma-4-E4B-it (no se proporciona URL directa en la informacion disponible)
- Repositorio intermedio referenciado: unsloth/gemma-4-E4B-it (no se proporciona URL directa en la informacion disponible)
