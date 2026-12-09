# Lucasllfs/inkling-2-mini-openui

## Resumen

Inkling 2 Mini OpenUI es un ajuste fino (LoRA fusionado) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Lucasllfs en Hugging Face. Su proposito es que el modelo responda con interfaces generativas en OpenUI Lang (tarjetas, graficos, tablas, formularios) en lugar de texto plano, activandose mediante un system prompt de tan solo 18 tokens. Esto sustituye el prompt oficial de OpenUI, que ronda los 17.000 tokens por peticion, reduciendo drasticamente el coste de contexto en cada llamada.

El modelo conserva el tamano del base: 26.388.646.440 parametros (unos 26,4 mil millones), almacenados en safetensors con cuantizacion de 8 bits (modelopt), lo que resulta en un repositorio de 21,2 GB. La licencia es Apache-2.0 y los idiomas evaluados son ingles y portugues. Fue entrenado con SFT (una epoca, LoRA r32/alpha 64 sobre la atencion de texto) usando el framework Halo, y se selecciono el paso 642 de 712 segun una sonda de validacion.

Es relevante porque demuestra que un ajuste fino ligero puede condensar un prompt de sistema enorme en un disparador minimo, con un rendimiento en puntuacion de UI cercano al del modelo base con el prompt oficial completo (0,7481 frente a 0,7549 en los items del generador). El modelo esta pensado para la competicion White Circle Halo (pista `ft-inkling`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini), ajuste fino LoRA fusionado en la atencion de texto |
| Parametros totales | 26.388.646.440 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (segun `--max-model-len 65536` en el comando de servicio) |
| Tipos de cuantizacion | 8 bits (modelopt); pesos en safetensors |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (raiz con adaptador fusionado; carpeta `adapter/` con el LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`, Apache-2.0), un transformer de aproximadamente 26,4 mil millones de parametros. Sobre el se aplico un ajuste fino supervisado (SFT) con LoRA de rango 32 y alpha 64, aplicado unicamente a la atencion de texto, durante una epoca, con semilla 42 y en una sola GPU H200. Se selecciono el paso 642 de 712 mediante una sonda de validacion. El adaptador se fusiono en la atencion para la version de la raiz, y tambien se distribuye por separado en la carpeta `adapter/`.

Los datos de entrenamiento provienen del dataset `Lucasllfs/inkling-ui-data`, carpeta `sft_v1/` (revision `7705ce28`). El objetivo del entrenamiento es que el modelo emita bloques de OpenUI Lang cuando una interfaz resulte util, activado por el system prompt de 18 tokens: "OpenUI mode: when an interface helps, answer with an openui-lang block." Segun la model card, se probo una ronda de DPO sobre este checkpoint que no mejoro los resultados y no forma parte de los pesos publicados.

## Capacidades

- Generacion de interfaces generativas en OpenUI Lang: tarjetas, graficos, tablas y formularios, activadas por un trigger de 18 tokens.
- Generacion de texto y razonamiento general, conservando las capacidades del modelo base.
- Soporte de tool calling y function calling (parsers `inkling` en vLLM, con `--enable-auto-tool-choice`).
- Razonamiento multi-paso y uso en agentes (el comando de servicio incluye `--reasoning-parser inkling`).
- Capacidades multilingues limitadas a ingles y portugues.
- Modo de razonamiento con esfuerzo configurable (la evaluacion se hizo con esfuerzo bajo).
- Compatibilidad con prefix caching en vLLM para acelerar peticiones repetidas.

## Casos de uso

- Asistentes que devuelven interfaces en lugar de texto: el modelo responde con tarjetas, tablas o graficos en OpenUI Lang cuando aporta valor, con un coste de prompt minimo (18 tokens frente a los 17.000 del prompt oficial), ideal para productos de chat con UI dinamica.
- Busqueda web con presentacion estructurada: segun la model card, sobre datos reales de busqueda y pagina obtiene una puntuacion de UI de 0,8194 (frente a 0,6065 del base con prompt oficial), lo que lo hace adecuado para resumir resultados de busqueda en tablas o fichas.
- Generacion de formularios y componentes de interfaz en aplicaciones internas: el modelo produce bloques OpenUI que un frontend puede renderizar, reduciendo el trabajo de maquetacion manual.
- Agentes con tool calling: al soportar function calling y reasoning parser en vLLM, puede integrarse en pipelines de agentes que consultan APIs y presentan la respuesta como interfaz.
- Dashboards y visualizacion de datos bajo demanda: puede generar graficos y tablas a partir de datos proporcionados en el contexto (hasta 65.536 tokens), util para herramientas de analitica conversacional.
- Prototipado rapido de UI en entornos de desarrollo: con un unico modelo autoalojado se pueden generar maquetas de interfaz en OpenUI Lang para iterar sobre disenos sin depender de servicios externos.
- Atencion al cliente con respuestas estructuradas: conversaciones multi-turno donde la respuesta se presenta como tarjeta o formulario, aprovechando la ventana de contexto larga y el prefix caching.

## Benchmarks y rendimiento

Puntuacion de UI (0 a 1, heuristica propia del autor; esfuerzo de razonamiento bajo, temperatura 0,8):

| Conjunto de evaluacion | Base con trigger | Base con prompt oficial | Este modelo con trigger |
|---|---|---|---|
| Generador, semillas 0-2 | 0,0598 | 0,7549 | 0,7481 |
| Familias vistas en entrenamiento | 0,0789 | 0,7495 | 0,8003 |
| Familias no vistas en entrenamiento | 0,0000 | 0,7717 | 0,5848 |
| Generador, semilla nueva 20261213 | 0,0606 | 0,7557 | 0,7105 |
| Datos reales de busqueda y pagina, 3 semillas | 0,0000 | 0,6065 | 0,8194 |

Suite general sin el trigger, media de 3 semillas:

| Metrica | Base | Este modelo |
|---|---|---|
| IFEval (prompt strict) | 0,9100 | 0,8971 |
| MMLU-Pro (500) | 0,8273 | 0,8160 |
| GSM8K (500) | 0,9700 | 0,9740 |
| BFCL subset (300) | 0,8533 | 0,8222 |

## Requisitos de hardware

- VRAM estimada: con pesos de 8 bits y 26,4 mil millones de parametros, el modelo ocupa aproximadamente 26,4 GB solo en pesos; con cache KV para 65.536 tokens y `--gpu-memory-utilization 0.92`, se recomienda al menos 80 GB de VRAM.
- GPU recomendadas: segun la model card, la imagen de vLLM indicada requiere GPU Blackwell (RTX PRO 6000 o B200); esa imagen no incluye kernels para Hopper. El entrenamiento se realizo en una H200.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) con la configuracion de 8 bits y contexto completo; requeriria cuantizaciones adicionales no documentadas.
- Despliegue: vLLM con la imagen `vllm/vllm-openai@sha256:a485440c62099c39659a7b723636073ed726dcb41f94cf6326e16af3a1d6f6bc`, con los parsers `inkling` de razonamiento y tool calling, `--max-model-len 65536`, `--gpu-memory-utilization 0.92` y `--enable-prefix-caching`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini OpenUI | 26,4 mil millones | 65.536 | UI generativa con trigger de 18 tokens | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4 mil millones | no disponible | Modelo general; requiere prompt OpenUI de ~17.000 tokens | Apache-2.0 | Hugging Face |
| Alternativas de UI generativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de UI generativa en la informacion proporcionada.

## Limitaciones y advertencias

- En los items del generador, el modelo esta a la par del base con prompt oficial en conjunto (0,7481 frente a 0,7549), pero por debajo en familias de peticiones no vistas en entrenamiento (peor caso: quizzes y flashcards, 0,141 frente a 0,782).
- De las interfaces que genera en los items del generador, el 82% pasan el parser de OpenUI, frente al 96% del base con el prompt completo.
- IFEval, MMLU-Pro y BFCL, promediados sobre 3 semillas, son inferiores a los del modelo base; las respuestas son algo mas largas.
- La puntuacion de UI es una heuristica propia: no hay estudio de preferencia humana ni prueba de renderizado en navegador.
- Solo se evaluaron peticiones en ingles y portugues, con esfuerzo de razonamiento bajo; el resto de idiomas no esta validado.
- La comprobacion de BFCL es una version simplificada propia del autor.
- La imagen de vLLM recomendada no incluye kernels para Hopper, lo que limita el hardware compatible.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasllfs/inkling-2-mini-openui
- Writeup y demo (Space): https://huggingface.co/spaces/Lucasllfs/inkling-ui
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasllfs/inkling-ui-data
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- OpenUI Lang (repositorio): https://github.com/thesysdev/openui
- Framework Halo: https://github.com/whitecircle/halo
