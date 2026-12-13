# mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-4B-Heretic-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Fara-1.5-4B-Heretic-Uncensored, publicada por el usuario mradermacher. El modelo base, desarrollado por lmcfarlin, es un ajuste fino orientado a tareas de computer use y automatizacion de navegador (web-agent, browser-automation), construido sobre una arquitectura vision-language multimodal de aproximadamente 4.200 millones de parametros. La variante "Heretic-Uncensored" indica que se ha aplicado un proceso de abliteration o decensoring para reducir los rechazos del modelo ante determinadas peticiones.

Este repositorio concreto no contiene un modelo nuevo, sino un conjunto de cuantizaciones con imatrix (metodo i1) que permiten ejecutar el modelo en hardware modesto, desde 1,6 GB en IQ1_S hasta aproximadamente 3 GB en Q5_K_M. El interes practico es poder desplegar un agente visual de navegacion en GPUs de consumo, manteniendo las capacidades multimodales del modelo original mediante los ficheros mmproj alojados en el repositorio estatico.

La relevancia actual radica en la combinacion de tres factores: un modelo especializado en interaccion con interfaces graficas y navegadores, una licencia MIT permisiva y una amplia bateria de cuantizaciones que facilitan la experimentacion local. El modelo esta etiquetado unicamente para ingles y su pipeline no esta declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (familia Fara, no se detalla en la informacion disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M (y superiores segun el listado de quants) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); mmproj en el repositorio estatico |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal vision-language y su orientacion a computer use. El modelo original Fara-1.5-4B parece derivar de una familia de modelos para agentes de navegador (etiquetas "fara", "magentic", "cua"), con capacidades de vision para interpretar capturas de pantalla e interactuar con elementos de interfaz. La variante Heretic-Uncensored incorpora tecnicas de abliteration y decensoring (etiquetas "heretic", "abliterated", "decensored") junto con lo que el autor denomina "capability-healing" y "authorization-healing", presumiblemente para recuperar capacidades tras el proceso de abliteration mediante LoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Las cuantizaciones de este repositorio se generaron con imatrix (fichero .imatrix.gguf incluido) y estan etiquetadas como "convert_type: hf".

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y capturas de pantalla (vision-language).
- Computer use: interpretacion y accion sobre interfaces graficas.
- Automatizacion de navegador (browser-automation) y tareas de web-agent.
- Soporte de agentes y razonamiento multi-paso orientado a la ejecucion de acciones.
- Integracion con el ecosistema Magentic (etiqueta "magentic").
- Comportamiento "uncensored"/abliterated: menor tasa de rechazos ante peticiones.
- Capacidad de ejecucion local mediante llama.cpp y derivados gracias al formato GGUF.

## Casos de uso

- Automatizacion de tareas de navegador: el modelo puede interpretar capturas de pantalla de una pagina web y decidir la siguiente accion (clic, escritura, navegacion), lo que permite construir agentes que rellenen formularios o extraigan datos de portales sin API.
- Testing de interfaces de usuario: un agente basado en este modelo puede recorrer flujos de una aplicacion web y verificar visualmente que los elementos aparecen y responden como se espera, complementando pruebas E2E tradicionales.
- Asistencia en escritorio remoto o RPA ligera: al ser un modelo de 4B cuantizado a 2-3 GB, puede desplegarse en equipos de sobremesa para automatizar tareas repetitivas sobre aplicaciones locales con interfaz grafica.
- Prototipado de agentes visuales en investigacion: la licencia MIT y el tamano reducido permiten experimentar con pipelines de computer use sin depender de APIs propietarias ni de GPUs de datacenter.
- Extraccion de informacion de documentos escaneados o capturas: la componente de vision permite transcribir y estructurar contenido visible en imagenes dentro de un flujo conversacional.
- Despliegue en entornos con restricciones de censura: la variante abliterated resulta util en investigacion sobre robustez y sesgos, o en aplicaciones donde los rechazos del modelo base interrumpen flujos legitimos.
- Ejecucion en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten correr el modelo en GPUs con 4-6 GB de VRAM o incluso en CPU, habilitando demos locales de agentes de navegacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6-2,1 GB para IQ1/IQ2, 2,2-2,6 GB para IQ3/Q3, 2,6-2,9 GB para IQ4/Q4, y 3,1 GB o mas para Q5_K_S y superiores (sin contar el fichero mmproj de vision ni el contexto KV cache).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para las cuantizaciones Q4/IQ4; una RTX 3060, RTX 4060, RTX 4070 o superior ofrece margen comodo. Para Q5 o cuantizaciones mayores, se recomienda 8 GB o mas. En A100/H100 el modelo es sobredimensionado para el hardware y quedaria limitado por latencia, no por memoria.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas, e incluso en CPU con llama.cpp para las cuantizaciones mas bajas.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con llama.cpp. Para la parte de vision es necesario cargar tambien el fichero mmproj del repositorio estatico.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored (este, i1-GGUF) | 4,2B | no disponible | MIT | GGUF | Vision-language, computer use, abliterated |
| Fara-1.5-4B-Heretic-Uncensored (repo estatico GGUF) | 4,2B | no disponible | MIT | GGUF | Mismas capacidades, quants estaticos y mmproj |
| Fara-1.5-4B-Heretic-Uncensored (base en transformers) | 4,2B | no disponible | MIT | safetensors | Modelo original sin cuantizar |
| Modelos generalistas 4B (p. ej. Qwen o Llama de 4B) | ~4B | variable | variable | varios | No especializados en computer use; comparacion no disponible en detalle |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- La variante abliterated/uncensored reduce los rechazos de seguridad, lo que implica un mayor riesgo de generar contenido inapropiado o de seguir instrucciones daninas; no es recomendable en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o interpretacion de interfaces poco comunes.
- La longitud de contexto no esta documentada, lo que dificulta planificar agentes con historiales largos.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para uso real se recomienda IQ4_XS o Q4_K_M como minimo.
- Para usar la vision hay que descargar el fichero mmproj del repositorio estatico, no incluido en este repositorio i1.
- La licencia MIT del modelo base se mantiene, pero el proceso de abliteration puede afectar a la calidad en tareas que requieren matices o rechazos justificados.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/lmcfarlin/Fara-1.5-4B-Heretic-Uncensored
- Repositorio estatico de cuantizaciones y mmproj: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
