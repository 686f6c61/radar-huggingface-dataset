# mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-4B-Heretic-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Fara-1.5-4B-Heretic-Uncensored, publicada por el usuario mradermacher. Se trata de un modelo multimodal de vision-lenguaje orientado a tareas de computer-use (CUA) y automatizacion de navegador, derivado del modelo base Fara de Microsoft Research y posteriormente modificado mediante tecnicas de "abliteration" o "decensoring" para eliminar los mecanismos de rechazo y moderacion.

El modelo original Fara-1.5 esta disenado para operar como agente web: interpreta capturas de pantalla y genera acciones sobre interfaces graficas. Esta version "Heretic" aplica tecnicas de self-distillation y "capability healing" para recuperar capacidades tras el proceso de abliteration, un enfoque cada vez mas comun en la comunidad open source para obtener modelos sin restricciones manteniendo utilidad funcional.

Con 4.205.751.296 parametros totales y licencia MIT, este repositorio ofrece exclusivamente pesos cuantizados (no los pesos originales en safetensors), pensados para despliegue en hardware de consumo mediante llama.cpp y derivados. La relevancia actual radica en la combinacion de un modelo de agentes web de tamano compacto con cuantizaciones imatrix de alta calidad y sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles especificos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix ponderada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix; pesos originales en el repositorio base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su caracter multimodal (vision-lenguaje) y su orientacion a agentes de computer-use. El modelo base Fara-1.5-4B procede de Microsoft Research y esta especializado en interaccion con interfaces web mediante capturas de pantalla. La variante "Heretic-Uncensored" ha sido sometida a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) seguido de tecnicas de self-distillation y "capability healing" para recuperar rendimiento en tareas generales tras la modificacion.

Esta publicacion concreta no entrena el modelo: aplica cuantizacion GGUF con matrices de importancia (imatrix) ponderadas, generando un espectro amplio de niveles de compresion desde IQ1_S (1,6 GB) hasta Q6_K. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO en el modelo original.

## Capacidades

- Computer-use y automatizacion de navegador: interpretacion de capturas de pantalla y generacion de acciones sobre interfaces graficas.
- Vision-lenguaje: procesamiento conjunto de imagenes y texto (requiere el fichero mmproj del repositorio estatico para la parte visual).
- Razonamiento agéntico multi-paso para tareas web.
- Soporte de conversacion multi-turno.
- Capacidades de generacion de texto y codigo heredadas del modelo base.
- Modelo "uncensored": sin mecanismos de rechazo tras el proceso de abliteration.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de tareas web repetitivas: el modelo puede interpretar capturas de pantalla de un navegador y generar acciones (clics, escritura, navegacion) para automatizar flujos como rellenar formularios o extraer datos de portales.
- Testing de interfaces de usuario: integrado en pipelines de QA, permite generar secuencias de interaccion sobre una aplicacion web para validar flujos de usuario de forma automatica.
- Agentes de escritorio en local: con cuantizaciones Q4_K_M (2,8 GB) puede ejecutarse en GPUs de consumo, habilitando asistentes de automatizacion de escritorio sin dependencia de la nube.
- Investigacion en seguridad de agentes: al ser un modelo sin restricciones de contenido, es util para estudiar comportamientos de agentes en escenarios adversarios y evaluar riesgos de automatizacion.
- Scraping asistido por vision: para sitios con contenido renderizado dinamicamente donde el parsing HTML no es viable, el modelo puede extraer informacion a partir de capturas de pantalla.
- Prototipado de asistentes de accesibilidad: generacion de acciones guiadas sobre interfaces para usuarios con dificultades motoras, describiendo y ejecutando pasos en pantalla.
- Despliegue en entornos con requisitos de privacidad: al correr en local mediante llama.cpp, los datos de navegacion no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto, sin mmproj): aproximadamente 2,0-2,5 GB para cuantizaciones IQ2/IQ3, 2,7-2,9 GB para Q4, 3,2 GB para Q5_K_M y en torno a 3,5-4 GB para Q6_K. La parte visual (mmproj) anade requisitos adicionales no especificados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para despliegue comodo con contexto amplio; A100/H100 no necesarias dado el tamano.
- Cabe en GPUs de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar las cuantizaciones Q4 y superiores con margen para contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored (este) | 4,2 B | no disponible | CUA / agente web multimodal, sin censura | MIT | GGUF (este repo) y safetensors (repo base) |
| Fara-1.5-4B (original, Microsoft) | 4,2 B | no disponible | CUA / agente web multimodal | no disponible en la informacion | repo oficial de Microsoft Research |
| Modelos CUA de referencia (p. ej. UI-TARS, Qwen2.5-VL) | variable | variable | Agentes de interfaz grafica | variable | no disponible en la informacion |

La comparacion cuantitativa con alternativas no puede realizarse con los datos disponibles; no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido inapropiado, danino o ilegal sin filtros; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion en la generacion de acciones: un agente CUA puede ejecutar clics o entradas erroneas sobre interfaces reales, con consecuencias irreversibles en entornos de produccion.
- Idiomas: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: planificar el despliegue con margen conservador.
- Las cuantizaciones de muy baja calidad (IQ1, IQ2, Q2_K_S) degradan notablemente el rendimiento; para uso real se recomienda Q4_K_M o superior.
- La parte visual requiere el fichero mmproj del repositorio estatico; sin el, el modelo solo funciona como texto.
- Licencia MIT permite uso comercial, pero la responsabilidad legal sobre el contenido generado y las acciones ejecutadas recae en el desplegador.
- Proceso de cuantizacion de terceros: la calidad final depende de las matrices de importancia generadas; no hay validacion oficial por parte del autor del modelo base.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF
- Modelo base cuantizado: https://huggingface.co/lmcfarlin/Fara-1.5-4B-Heretic-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
