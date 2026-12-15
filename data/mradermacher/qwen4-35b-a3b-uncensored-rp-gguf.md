# mradermacher/Qwen4-35B-A3B-Uncensored-RP-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-RP-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Shifusen/Qwen4-35B-A3B-Uncensored-RP, una variante "uncensored" y orientada a roleplay del modelo Qwen4-35B-A3B de Qwen. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun indica su denominacion, y con capacidad de vision-lenguaje. La variante ha sido abliterated (eliminacion de direcciones de rechazo) y ajustada mediante LoRA fusionado para roleplay sin filtros.

La relevancia de esta ficha radica en que ofrece pesos GGUF listos para inferencia local en llama.cpp y derivados, con un rango amplio de cuantizaciones (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) que permiten desplegar el modelo en hardware de consumo y estaciones de trabajo. El repositorio ocupa 413 GB e incluye tambien los ficheros mmproj para el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con proyector multimodal (vision-language) |
| Parametros totales | 35.000 millones (segun denominacion del modelo; no verificado) |
| Parametros activos | ~3.000 millones (segun denominacion "A3B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del identificador. Incluye un proyector multimodal (ficheros mmproj) que habilita entrada de imagenes junto con texto. El modelo base es Qwen4-35B-A3B de Qwen, sobre el que Shifusen aplico tecnicas de abliteration (supresion de direcciones de rechazo en el espacio de activaciones) y un ajuste LoRA fusionado orientado a roleplay sin censura.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La informacion disponible se limita a los metadatos de la model card y a la lista de cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y personajes.
- Capacidad multimodal vision-lenguaje mediante el proyector mmproj incluido en el repositorio.
- Comportamiento "uncensored": el ajuste de abliteration elimina o reduce los rechazos del modelo base ante contenido sensible.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificados en esta variante).
- Soporte de conversaciones multi-turno (pipeline conversacional segun los tags).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste LoRA y la abliteration estan especificamente orientados a personajes y ficcion sin filtros, lo que lo hace adecuado para plataformas de角色扮演 conversacional en ingles.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas sensibles donde los modelos alineados aplican rechazos, aprovechando el ajuste uncensored.
- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU consumer.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (25,7 GB) permite ejecutar el modelo en GPUs de 24-32 GB con perdida de calidad aceptable para tareas creativas.
- Analisis de imagenes con descripcion conversacional: el proyector mmproj habilita entrada multimodal para tareas de vision-lenguaje en ingles.
- Prototipado de chatbots de personaje: la naturaleza conversacional y el formato GGUF facilitan pruebas rapidas con llama.cpp u Ollama antes de pasar a produccion.
- Investigacion sobre abliteration y alineacion: util como referencia para estudiar el efecto de la supresion de direcciones de rechazo en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~25,7 GB de pesos, ~28-30 GB de VRAM con overhead.
  - Q4_K_M: ~36,7 GB de pesos, ~40 GB de VRAM con overhead.
  - Q8_0: ~60,4 GB de pesos, ~64 GB de VRAM con overhead.
  - Proyector multimodal: 0,7-1,0 GB adicionales.
- GPUs recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB (para Q4_K_M), configuraciones multi-GPU (2x RTX 4090 24 GB) para cuantizaciones medias.
- En GPU consumer: Q2_K y Q3_K_S pueden caber en GPUs de 24-32 GB (RTX 3090/4090, RTX 5090). Las cuantizaciones Q4 o superiores requieren 48 GB o multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, se espera throughput elevado respecto a modelos densos de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-GGUF (este) | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF | Variante uncensored con vision y roleplay |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | apache-2.0 | safetensors/GGUF | Modelo original alineado de Qwen |
| Shifusen/Qwen4-35B-A3B-Uncensored-RP | 35B totales / ~3B activos | no disponible | apache-2.0 | safetensors | Modelo fuente antes de cuantizar |
| mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF (imatrix) | Cuantizaciones ponderadas de mayor calidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" y la abliteration reducen los filtros de seguridad, lo que aumenta el riesgo de generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo en esta variante.
- Idiomas soportados limitados al ingles segun la model card; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo esta orientado a roleplay; su rendimiento en tareas tecnicas (codigo, matematicas) puede degradarse respecto al modelo base alineado.
- El repositorio ocupa 413 GB; la descarga de todas las cuantizaciones no es practica, conviene seleccionar solo la variante necesaria.
- Licencia apache-2.0 heredada del modelo base; verificar los terminos del modelo Qwen4-35B-A3B original para uso comercial.
- Los parametros totales y activos se infieren de la denominacion y no estan verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-GGUF
- Modelo fuente: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-RP-GGUF
- Guia de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
