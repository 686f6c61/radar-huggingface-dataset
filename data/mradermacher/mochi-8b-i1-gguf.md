# mradermacher/mochi-8b-i1-GGUF

## Resumen

mochi-8b-i1-GGUF es la version cuantizada en formato GGUF del modelo mochi-8b de skyuu72, un modelo de lenguaje conversacional de 8.030.261.312 parametros (~8B) afinado para roleplay y personajes, con etiquetas que lo identifican como orientado a "puppygirl", "femboy", "transfem" y "sillytavern". La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF con metodos imatrix de modelos de terceros para su uso en llama.cpp y entornos de inferencia local.

El modelo base emplea una arquitectura tipo transformer derivada de la familia Llama 3.1 y Hermes 3, con plantilla de chat ChatML y entrenamiento orientado a conversacion en ingles. Su relevancia practica reside en que permite ejecutar un modelo de roleplay de 8B en hardware de consumo mediante cuantizaciones que van de 2,1 GB (IQ1_S) a 6,7 GB (Q6_K), facilitando su despliegue en herramientas como SillyTavern, Ollama o llama.cpp.

La licencia es wtfpup-1.0, una licencia personalizada del autor original cuyo texto se enlaza en el repositorio de GitHub de Metrix187, por lo que conviene revisarla antes de cualquier uso comercial. El repositorio acumula 4.874 descargas y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.1 / Hermes 3, segun etiquetas) |
| Parametros totales | 8.030.261.312 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | ingles (en) |
| Licencia | wtfpup-1.0 (licencia personalizada, enlace en GitHub Metrix187/wtfpup) |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base skyuu72/mochi-8b es un transformer de ~8B parametros etiquetado como llama-3.1 y hermes-3, lo que sugiere una arquitectura derivada de Llama 3.1 con un ajuste fino de estilo Hermes 3 (orientado a conversacion e instrucciones). La plantilla de chat es ChatML. No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion de mradermacher emplea el metodo imatrix (matriz de importancia) con el formato i1, que produce cuantizaciones de mayor calidad que las estaticas para el mismo tamano. El repositorio incluye tambien el fichero imatrix (0,1 GB) necesario para generar cuantizaciones propias. Existe una version estatica de las cuantizaciones en mradermacher/mochi-8b-GGUF. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y personajes.
- Soporte de conversaciones multi-turno con plantilla ChatML.
- Perfil de personaje especializado ("puppygirl", "femboy", "transfem", "uwu"), pensado para roleplay y escenarios interactivos.
- Compatible con SillyTavern, segun las etiquetas del modelo.
- Compatible con endpoints de inferencia estandar (etiqueta endpoints_compatible).
- No se documentan capacidades de codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo esta afinado para personajes y puede ejecutarse en llama.cpp u Ollama con cuantizaciones Q4_K_M (5,0 GB), ideal para sesiones de roleplay en SillyTavern sin depender de APIs externas.
- Personajes de chat para comunidades: su perfil tematico (puppygirl, transfem, femboy) lo hace adecuado para bots de personaje en Discord o foros, con respuestas coherentes en conversaciones multi-turno en ingles.
- Prototipado de experiencias de ficcion interactiva: desarrolladores que construyen narrativa interactiva pueden integrar el modelo via la API compatible de llama.cpp y ajustar el prompt de sistema para definir personalidad y escenario.
- Evaluacion de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite comparar calidad frente a tamano en un caso real de 8B para decidir el equilibrio adecuado en hardware limitado.
- Despliegue en equipos sin GPU: las cuantizaciones IQ2/IQ3 (2,5-4,4 GB) permiten ejecutar el modelo en CPU con llama.cpp en portatiles modestos, aunque con perdida de calidad en las variantes mas agresivas.
- Base para ajuste fino adicional: al estar disponible el modelo base en safetensors (skyuu72/mochi-8b), se puede partir de el para LoRA o fine-tuning de personajes especificos antes de recuantizar a GGUF.
- Investigacion sobre modelos de rol y sesgos: util como caso de estudio de modelos pequenos especializados en subculturas de internet y su comportamiento conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. IQ1_S (~2,1 GB), Q4_K_M (~5,0 GB), Q6_K (~6,7 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; GPUs de datacenter (A100, H100) no son necesarias para un modelo de 8B.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas con cuantizaciones Q4 o inferiores; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo comparte familia (Llama 3.1 / Hermes 3) con otros modelos de 8B de la misma base, pero no se aportan datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mochi-8b-i1-GGUF | ~8B | no disponible | wtfpup-1.0 | GGUF en HF |
| Alternativas de 8B basadas en Llama 3.1 | ~8B | no disponible | variable | no disponible |
| Alternativas de roleplay de 8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el perfil tematico del modelo (subcultura "uwu", "puppygirl") puede producir respuestas muy estilizadas fuera de su dominio previsto.
- Riesgo de alucinacion: inherente a los modelos de 8B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia wtfpup-1.0 es personalizada; es imprescindible revisar el texto en el enlace del autor antes de cualquier uso comercial o redistribucion.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como de baja calidad ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. No hay datos de contexto maximo ni de estabilidad en conversaciones largas.
- El modelo esta orientado a roleplay y personajes; no es adecuado para tareas de razonamiento, codigo o matematicas sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/mochi-8b-i1-GGUF
- Modelo base: https://huggingface.co/skyuu72/mochi-8b
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/mochi-8b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#mochi-8b-i1-GGUF
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
