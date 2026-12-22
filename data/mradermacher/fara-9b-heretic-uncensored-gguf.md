# mradermacher/fara-9b-heretic-uncensored-GGUF

## Resumen

`mradermacher/fara-9b-heretic-uncensored-GGUF` es la version cuantizada en formato GGUF del modelo `FerroLoop/Fara-1.5-9B-Heretic-Uncensored`, un modelo multimodal de vision-lenguaje de 9B de parametros orientado a computer-use (CUA), automatizacion de navegador y agentes web. Lo publica mradermacher, conocido por generar cuantizaciones GGUF de terceros para su uso en llama.cpp y entornos locales. El modelo base deriva del proyecto Fara y ha sido modificado mediante tecnicas de abliteration y LoRA de "capability healing" y "authorization healing" para eliminar los filtros de rechazo del modelo original.

La relevancia de esta ficha reside en que combina dos cosas poco frecuentes: capacidades de agente web multimodal (interaccion con navegadores y escritorios mediante capturas de pantalla) y una politica de contenido sin censura. El repo GGUF ocupa 83,4 GB en total y distribuye cuantizaciones desde Q2_K (4,0 GB) hasta f16 (18,0 GB), ademas de los ficheros `mmproj` necesarios para el soporte de vision en llama.cpp.

Se trata de una cuantizacion estatica generada a partir de los pesos del modelo base, con licencia MIT y soporte de idioma unicamente en ingles segun los metadatos del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; transformer segun tags) |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien existe el modelo base en formato transformers/safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su caracter multimodal vision-lenguaje y de los tags que indican un transformer con adaptadores LoRA. El modelo original pertenece a la familia Fara, orientada a computer-use y agentes web, con soporte de procesamiento de imagenes (capturas de pantalla) y texto. Los tags `magentic`, `fara` y `browser-automation` sugieren entrenamiento orientado a tareas de automatizacion web y orquestacion de agentes.

La modificacion "Heretic Uncensored" del modelo base se realizo mediante abliteration (ablacion de direcciones de rechazo en los pesos) combinada con adaptadores LoRA de "capability healing" y "authorization healing", segun los tags del repo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto).
- Computer-use (CUA): interaccion con interfaces graficas mediante capturas de pantalla.
- Automatizacion de navegador y agentes web.
- Soporte de agentes y razonamiento multi-paso (tag `magentic`, `agent`).
- Capacidades de vision-lenguaje para interpretar pantallas, botones y elementos de UI.
- Modelo "uncensored" / "abliterated": sin filtros de rechazo del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: el modelo puede interpretar capturas de pantalla de una pagina web y decidir clics, relleno de formularios o navegacion entre secciones, gracias a su naturaleza vision-lenguaje y a los tags de `browser-automation`.
- Agentes de computer-use en escritorio: integrado en un bucle de agente que captura pantalla, razona sobre el estado de la UI y ejecuta acciones, util para RPA (automatizacion robotica de procesos) en entornos donde no hay API.
- Testing de interfaces web: el modelo puede recorrer una aplicacion y verificar visualmente estados, util en pipelines de QA visual.
- Prototipado de agentes magenticos: su tag `magentic` lo hace adecuado para experimentar con arquitecturas de orquestacion multi-agente en entornos de investigacion.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated, sirve para estudiar el efecto de la ablacion de direcciones de rechazo en modelos multimodales.
- Despliegue local en hardware consumer: las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPUs de 8-12 GB con llama.cpp, ideal para entornos sin acceso a la nube.
- Generacion de contenido sin restricciones editoriales: en aplicaciones creativas o de investigacion donde los filtros de contenido del modelo base resultan limitantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y pesos del repo):
  - Q2_K (4,0 GB): ~5-6 GB de VRAM.
  - Q4_K_M (5,8 GB): ~7-8 GB de VRAM, recomendado para calidad/velocidad.
  - Q5_K_M (6,6 GB): ~8-9 GB de VRAM.
  - Q8_0 (9,6 GB): ~11-12 GB de VRAM.
  - f16 (18,0 GB): ~20 GB de VRAM.
  - Sumar ~0,7-1,0 GB para el fichero `mmproj` si se usa la parte de vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o despliegues de alto throughput.
- Cabe en GPU consumer: si, en GPUs de 8 GB o superiores con cuantizaciones Q4_K_M o inferiores; en GPUs de 6 GB con Q2_K o Q3.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. Para el modelo base en transformers, vLLM o TGI (no verificado para esta cuantizacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-9B-Heretic-Uncensored (base) | 9B | no disponible | si | MIT | HF (transformers) |
| mradermacher/fara-9b-heretic-uncensored-GGUF (este) | 9B | no disponible | si | MIT | HF (GGUF) |
| Modelos CUA comparables (p. ej. familias Qwen2.5-VL, UI-TARS) | 7B-9B | no disponible en esta fuente | si | variables | HF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo abliterated, es previsible que aumente la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no cuantificado; los modelos de computer-use son propensos a errores de interpretacion de UI que pueden traducirse en acciones incorrectas.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos a las condiciones del proyecto Fara original (no verificadas aqui).
- Caveat para produccion: al tratarse de un modelo uncensored/abliterated, no es adecuado para aplicaciones orientadas al usuario final sin una capa de moderacion adicional; la cuantizacion Q2_K y Q3 degradan notablemente la calidad.
- La cuantizacion GGUF puede perder precision en tareas de vision y computer-use respecto al modelo base en f16.
- El recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el sin comprobar los tamanos de fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#fara-9b-heretic-uncensored-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
