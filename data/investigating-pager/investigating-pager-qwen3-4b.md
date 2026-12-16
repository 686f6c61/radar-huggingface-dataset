# investigating-pager/investigating-pager-qwen3-4b

## Resumen

Investigating Pager (Qwen3-4B, v5b) es un modelo especializado en investigacion de incidentes y analisis de causa raiz, obtenido mediante ajuste fino con LoRA SFT (adaptador fusionado en los pesos) sobre Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario investigating-pager para la competicion White Circle Halo, en la pista `ft-hf`. Su proposito es acotado: el modelo recibe un incidente, interroga cuatro herramientas (`read_logs`, `read_metrics`, `read_events`, `list_dependencies`) con un presupuesto de 8 llamadas y 12 turnos, y responde con el par `service|fault` citando los identificadores de linea de log que sustentan la respuesta.

La relevancia practica esta en que demuestra que un modelo de 4.000 millones de parametros puede superar ampliamente a su base en una tarea de diagnostico operativo cuando se le entrena especificamente para usar herramientas y fundamentar sus respuestas. Segun la model card, pasa de un 1,7% a un 90,7% de aciertos fundamentados en incidentes simulados de test, y de un 3,3% a un 82,2% en incidentes reales redactados a partir de postmortems publicos.

El modelo esta publicado con licencia Apache-2.0 y pesos en formato safetensors, con un repositorio de 8,1 GB. Solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no declara ventana de contexto; el protocolo de evaluacion limita la generacion a 1.024 tokens nuevos) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors sin cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3, y aplica sobre el un ajuste fino supervisado con LoRA en Halo. El adaptador LoRA ya esta fusionado en los pesos publicados, de modo que no hace falta cargarlo por separado. El entrenamiento se ejecuto con una sola GPU H100 en Modal durante 726 segundos, con una perdida final de entrenamiento de 0,330. La eleccion entre dos checkpoints candidatos se hizo exclusivamente sobre particiones de validacion.

Los datos de entrenamiento proceden del dataset `investigating-pager/investigating-pager-sft-v5b`, con 1.740 filas; su tarjeta detalla las fuentes y licencias. La innovacion tecnica del modelo no reside en la arquitectura, sino en el protocolo de interaccion: un bucle de uso de herramientas con presupuesto cerrado (8 llamadas, 12 turnos) y una salida obligada a fundamentar la respuesta con identificadores de linea de log, lo que permite evaluar no solo si la respuesta es correcta sino si esta respaldada por evidencia ("grounded-correct").

## Capacidades

- Investigacion de incidentes mediante cuatro herramientas: `read_logs`, `read_metrics`, `read_events` y `list_dependencies`.
- Uso de herramientas (tool calling) dentro de un presupuesto acotado de 8 llamadas y 12 turnos.
- Razonamiento multi-paso para encadenar lecturas de logs, metricas y dependencias antes de emitir diagnostico.
- Analisis de causa raiz con salida estructurada en el formato `service|fault`.
- Citacion de evidencia: el modelo devuelve los identificadores de linea de log que sustentan la respuesta.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: el prompt de sistema y el protocolo de herramientas son parte de la tarea; no se declaran modos de razonamiento adicionales, vision ni audio.
- Generacion de texto general: heredada del modelo base, aunque no es el objetivo del ajuste.

## Casos de uso

- Diagnostico automatico en guardias de produccion: ante una alerta, el modelo consulta logs, metricas, eventos y dependencias en un maximo de 8 llamadas y devuelve el servicio y el fallo probables junto con las lineas de log que lo justifican, lo que acelera el triage inicial del ingeniero de guardia.
- Enriquecimiento de tickets de incidentes: integrado en una plataforma de gestion de incidentes, el modelo preanaliza el ticket, ejecuta las consultas disponibles y adjunta un borrador de causa raiz con evidencia citada antes de que el equipo humano lo revise.
- Postmortems asistidos: dado un incidente historico con telemetria accesible, el modelo reconstruye la secuencia de eventos y produce una hipotesis de causa raiz fundamentada que sirve como punto de partida para el documento de postmortem.
- Deteccion de fallos a nivel de nodo en sistemas distribuidos: en la evaluacion sobre OpenRCA Market, todos los aciertos fueron fallos a nivel de nodo (75 de 153 episodios de host), lo que lo hace util como primer filtro en entornos donde los fallos de host son frecuentes.
- Automatizacion de runbooks de diagnostico: el bucle de herramientas con presupuesto cerrado encaja en pipelines donde se requiere una cota superior de coste y latencia por investigacion, por ejemplo en un bot de chat operativo que responde en un tiempo acotado.
- Formacion y simulacion de guardias: al estar entrenado sobre incidentes simulados, puede usarse en entornos de practica para que ingenieros junior comparen su diagnostico con el del modelo y con la evidencia citada.
- Clasificacion previa de incidentes en un pipeline de observabilidad: el par `service|fault` puede alimentar un enrutador que asigne el incidente al equipo responsable, siempre que se acepte la tasa de acierto medida en el dominio de despliegue.

## Benchmarks y rendimiento

Resultados declarados en la model card, con temperatura 0,7, top_p 0,8, top_k 20 y 1.024 tokens nuevos, promediados sobre 3 semillas. "Grounded-correct" significa que la respuesta es correcta y las lineas citadas la demuestran.

| Evaluacion | Base Qwen3-4B | Este modelo |
|---|---:|---:|
| Incidentes simulados de test (100), grounded-correct | 1,7% | 90,7% |
| Incidentes simulados heldout (500), familias de fallo no vistas en entrenamiento, grounded-correct | 1,9% | 48,1% |
| Incidentes del mundo real (30), redactados a partir de postmortems publicos, grounded-correct | 3,3% | 82,2% |
| OpenRCA Market, sistema real no visto en entrenamiento (294 episodios), componente raiz correcto | 8 / 294 | 75 / 294 |

Notas de la model card sobre estos resultados:

- En los incidentes del mundo real, este modelo puntua por debajo del checkpoint anterior v3 (82,2% frente a 95,6%).
- En OpenRCA Market, todos los aciertos son fallos a nivel de nodo: 75 de 153 episodios de host y 0 de 141 episodios de pod.
- La configuracion de OpenRCA es una variante guiada (ventana de media hora, linea de vision general y lista de causas posibles) y no es comparable con la tabla oficial de OpenRCA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 8,1 GB en safetensors, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: el entrenamiento se realizo en una H100; para inferencia no se publican recomendaciones.
- Cabe en GPU de consumo: no disponible (no se publican cuantizaciones oficiales ni guias de despliegue en GPU de consumo).
- Opciones de despliegue: no se documentan en la model card; al ser pesos safetensors de un modelo Qwen3, los servidores compatibles con transformers/vLLM serian los candidatos habituales, pero no hay confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Investigating Pager Qwen3-4B (v5b) | No disponible (base Qwen3-4B) | No disponible | 90,7% grounded-correct en test simulado; 82,2% en incidentes reales | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B (familia Qwen3-4B) | No disponible en la informacion | 1,7% grounded-correct en test simulado; 3,3% en incidentes reales | Apache-2.0 | Hugging Face |
| Investigating Pager v3 (checkpoint anterior del mismo autor) | No disponible | No disponible | 95,6% en incidentes reales (mejor que v5b en ese conjunto) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el modelo solo declara ingles y esta entrenado sobre un dataset pequeno (1.740 filas), lo que limita su generalizacion.
- Riesgo de alucinacion: el protocolo exige citar lineas de log, pero la evaluacion heldout con familias de fallo no vistas cae al 48,1%, lo que indica que fuera de la distribucion de entrenamiento la fundamentacion es fragil.
- Limitacion de dominio: en OpenRCA Market no acierta ningun episodio de pod (0 de 141); solo funciona en fallos de nodo. No debe usarse como diagnostico general de sistemas distribuidos.
- Limitacion de idioma: solo ingles declarado.
- Restriccion de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento incluyen 95 filas derivadas de telemetria de OpenRCA, que es CC BY-NC 4.0; conviene revisar la tarjeta del dataset antes de un uso comercial.
- Caveat de evaluacion: los resultados de OpenRCA corresponden a una variante guiada y no son comparables con la tabla oficial; los resultados de incidentes reales se basan en solo 30 casos.
- Regresion frente a v3: en incidentes reales, v5b rinde peor que el checkpoint anterior (82,2% frente a 95,6%).
- Presupuesto de interaccion: el modelo esta disenado para 8 llamadas y 12 turnos; fuera de ese protocolo su comportamiento no esta evaluado.
- Datos no verificados: el recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/investigating-pager/investigating-pager-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/investigating-pager/investigating-pager-sft-v5b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup del autor: https://investigating-pager.lovable.app/
- Codigo: https://github.com/ishitab02/halo/tree/investigating-pager
