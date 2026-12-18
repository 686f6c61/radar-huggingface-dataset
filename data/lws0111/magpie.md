# lws0111/MAGPIE

## Resumen

MAGPIE (Memory-augmented Affordance Grounding via Point-cloud Instance Selection) es un conjunto de checkpoints y salidas intermedias asociado a un trabajo de investigacion presentado en ICLR 2027, publicado por el usuario lws0111 en Hugging Face. El repositorio no contiene un modelo generativo de texto ni un modelo multimodal al uso, sino los pesos de varias cabezas de prediccion (MLP de tipo de affordance, refine-head y set-selector) entrenadas sobre representaciones congeladas de un encoder de nubes de puntos 3D llamado Concerto, junto con ficheros JSON de seleccion de vistas, cajas delimitadoras y etiquetas generadas con modelos Qwen.

La relevancia del repositorio es acotada: se trata de material de reproducibilidad para un paper de investigacion sobre affordance grounding en escenas 3D (SceneFun3D, LASO y AGPIL), no de un modelo listo para produccion. El tamano del repositorio es de 0,1 GB, lo que confirma que solo se distribuyen cabezas ligeras y anotaciones, no el encoder de nubes de puntos completo, cuyas caracteristicas deben extraerse ejecutando los scripts del repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion (MLP, refine-head, set-selector) sobre encoder de nubes de puntos 3D congelado (Concerto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) y JSON |

## Arquitectura y entrenamiento

El repositorio agrupa tres bloques de artefactos. El primero corresponde a SceneFun3D e incluye un MLP de tipo de affordance, un refine-head y un set-selector (todos con sufijo `concerto`), es decir, cabezas entrenadas sobre caracteristicas extraidas de un encoder Concerto congelado. El segundo bloque contiene salidas de parseo de consultas generadas con Qwen3.5-9B (campos estructurados, tipo de affordance y seleccion de vistas) y cajas delimitadoras producidas por LocateAnything-3B. El tercer bloque incluye cabezas para los benchmarks LASO (escenarios seen, unseen y co-entrenamiento LASO+AGPIL) y AGPIL (variantes Full, Partial y Rotation por cada particion Seen/Unseen).

La innovacion descrita en el titulo del trabajo es un mecanismo de memoria aumentada para el grounding de affordances mediante seleccion de instancias de nube de puntos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que el modelo no es un modelo de lenguaje. Las caracteristicas del encoder Concerto no se incluyen en el repositorio y deben regenerarse con los scripts del codigo fuente.

## Capacidades

- Prediccion de tipos de affordance sobre escenas 3D representadas como nubes de puntos (cabezas MLP para SceneFun3D).
- Refinamiento de predicciones de affordance mediante una cabeza dedicada (refine-head).
- Seleccion de instancias de nube de puntos relevante (set-selector) como parte del mecanismo de memoria.
- Evaluacion en los benchmarks SceneFun3D, LASO y AGPIL, con particiones seen/unseen y variantes de vista (Full, Partial, Rotation).
- Parseo de consultas en lenguaje natural a campos estructurados y tipos de affordance mediante salidas de Qwen3.5-9B.
- Seleccion de vistas de renderizado mediante Qwen3.5-9B.
- Localizacion de objetos raiz y frases objetivo mediante cajas delimitadoras de LocateAnything-3B.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multimodalidad general.

## Casos de uso

- Reproduccion de resultados de investigacion: descargar el repositorio con `hf download lws0111/MAGPIE --local-dir work` y ejecutar los scripts del repositorio de codigo para regenerar las caracteristicas de Concerto y evaluar las cabezas en SceneFun3D, LASO y AGPIL.
- Investigacion en affordance grounding 3D: utilizar las cabezas entrenadas como linea base para comparar nuevos metodos de seleccion de instancias de nube de puntos o de memoria aumentada.
- Desarrollo de pipelines de robotica asistida: emplear las predicciones de tipo de affordance sobre nubes de puntos para identificar superficies manipulables en escenas interiores, siempre que se integre el encoder Concerto y el preprocesado de SceneFun3D.
- Analisis de seleccion de vistas: reutilizar `view_select.json` y las camaras de los ocho renders center-out para estudiar que vistas aportan mas informacion al grounding.
- Generacion de etiquetas asistida por LLM: aprovechar los ficheros de parseo de Qwen3.5-9B (`qtype_qwen.json`, `llm_parse_qwenonly`) como referencia para construir anotaciones estructuradas de consultas en nuevos datasets.
- Estudio de localizacion de objetos con modelos fundacionales: usar `la_boxes.json` y `la_boxes_target.json` de LocateAnything-3B como comparativa frente a detectores propios en tareas de grounding de frases.
- Evaluacion de robustez a cambios de punto de vista: las cabezas AGPIL con variantes Full, Partial y Rotation permiten medir la degradacion del rendimiento cuando se reduce o rota la informacion visual disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que el almacenamiento necesario para los checkpoints y JSON es minimo.
- La inferencia requiere, ademas, ejecutar el encoder Concerto sobre nubes de puntos 3D; no se dispone de datos sobre su coste de VRAM.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion proporcionada.
- No se puede confirmar si el pipeline completo cabe en GPU de consumo; las cabezas MLP son ligeras, pero el encoder de nubes de puntos es el componente determinante.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante los scripts del repositorio de codigo en Python con PyTorch.
- No se dispone de estimaciones de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (affordance grounding 3D con seleccion de instancias de nube de puntos) ni resultados numericos que permitan establecer una comparacion.

## Limitaciones y advertencias

- El repositorio no incluye el encoder Concerto; sin el y sin los scripts de extraccion de caracteristicas, los checkpoints no son utilizables de forma autonoma.
- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con los autores antes de cualquier despliegue productivo.
- Los datos de parseo y seleccion de vistas dependen de salidas de Qwen3.5-9B y LocateAnything-3B, con los sesgos y errores de alucinacion propios de esos modelos heredados en los ficheros JSON.
- El ambito esta restringido a escenas 3D de los benchmarks SceneFun3D, LASO y AGPIL; no hay evidencia de generalizacion a otros dominios o idiomas.
- No se documentan idiomas soportados ni cobertura multilingue de las consultas.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de material muy reciente y sin validacion comunitaria.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El uso en produccion exigiria validar el pipeline completo, incluyendo el preprocesado de nubes de puntos y la calibracion de camaras de los renders.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lws0111/MAGPIE
- Paper (OpenReview): https://openreview.net/forum?id=7l7yCCeSYj
- Codigo fuente: https://github.com/Flora-Liao/MAGPIE
- Encoder Concerto: https://github.com/Pointcept/Concerto
