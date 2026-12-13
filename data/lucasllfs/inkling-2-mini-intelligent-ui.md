# Lucasllfs/inkling-2-mini-intelligent-ui

## Resumen

Inkling 2 Mini Intelligent UI es un adaptador LoRA publicado por Lucasllfs sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a la generacion de interfaces de usuario generativas (generative UI). En lugar de responder con texto plano, el modelo produce bloques en OpenUI Lang que se renderizan como tarjetas, graficos, tablas o formularios. El adaptador se entrena con SFT para que el modelo active este modo de respuesta con un system prompt minimo de 18 tokens, sustituyendo al prompt oficial de OpenUI, que ronda los 17.000 tokens por peticion.

El modelo resuelve un problema de eficiencia y coste: incorporar la capacidad de generar UI directamente en los pesos permite prescindir de un prompt de sistema extenso en cada llamada. El adaptador se aplica unicamente sobre las capas de atencion de texto del modelo base, con rango 32 y alpha 64, y se distribuye como safetensors junto con un registro de fusion (`genui_merge.json`) para reconstruir los pesos evaluados.

Se trata de un artefacto de investigacion con licencia Apache-2.0, desarrollado para la competicion White Circle Halo (track `ft-inkling`). El repositorio no contiene los pesos fusionados completos, sino el adaptador y las instrucciones para descargar el modelo base y plegarlo. Su relevancia actual radica en demostrar que la generacion de UI puede integrarse en modelos pequenos autoalojados con un coste de prompt minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Inkling-2-Mini); atencion de texto |
| Parametros totales | no disponible (depende del modelo base; el adaptador LoRA es r32) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el servicio vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el servicio de referencia usa precision completa en vLLM) |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado exclusivamente sobre las capas de atencion de texto del modelo base `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). El entrenamiento se realizo con la herramienta Halo (rama `competition`, commit `71fadc48`) mediante SFT, una sola epoca, semilla 42, sobre una unica GPU H200. El checkpoint publicado corresponde al paso 642 de 712, seleccionado mediante una sonda de validacion. La receta de entrenamiento es `genui/train/inkling2-mini-genui-sft.yaml`.

Los datos de entrenamiento provienen del dataset `Lucasllfs/intelligent-ui-data`, carpeta `sft_v1/`. El adaptador se pliega en la atencion del modelo base para producir los pesos evaluados: el script `genui/tools/fetch_artifacts.py` descarga el modelo base publico, aplica el adaptador y verifica los ficheros fusionados contra el sha256 registrado en `genui/train/logs/repro_final_sha256.txt`. La innovacion principal es la compactacion del prompt de sistema: el modelo aprende a activar el modo OpenUI con una instruccion de 18 tokens, frente al prompt oficial de aproximadamente 17.000 tokens. Se probo una ronda de DPO sobre este checkpoint, pero no mejoro los resultados y no forma parte de los pesos publicados.

## Capacidades

- Generacion de interfaces de usuario en OpenUI Lang: tarjetas, graficos, tablas y formularios, cuando la peticion se beneficia de una interfaz.
- Activacion del modo UI mediante un system prompt minimo de 18 tokens ("OpenUI mode: when an interface helps, answer with an openui-lang block.").
- Tool calling y function calling, con parser dedicado en vLLM (`--tool-call-parser inkling`).
- Razonamiento con niveles de esfuerzo configurables (evaluado en esfuerzo bajo).
- Generacion de texto general, matematicas e instrucciones (hereda las capacidades del modelo base).
- Soporte multilingue limitado a ingles y portugues en la evaluacion realizada.
- Cache de prefijos compatible con el servicio de referencia en vLLM.

## Casos de uso

- Asistentes de busqueda con respuesta visual: el modelo puede devolver tarjetas de resultados y tablas comparativas en lugar de parrafos, con un coste de prompt minimo. En los datos reales de busqueda y pagina evaluados obtuvo 0,8194 frente a 0,6065 del modelo base con el prompt oficial.
- Paneles de datos autoalojados: generacion de graficos y tablas a partir de consultas en lenguaje natural, desplegable con vLLM en GPUs Blackwell y sin dependencia de APIs externas.
- Formularios dinamicos en aplicaciones internas: el modelo produce formularios OpenUI que se renderizan en el cliente, reduciendo el trabajo de frontend para flujos repetitivos.
- Chat de atencion al cliente con respuestas estructuradas: el modo UI permite devolver fichas de producto o resumenes de pedido en formato de tarjeta, con contexto de hasta 65.536 tokens.
- Prototipado rapido de interfaces: un equipo puede describir una pantalla y obtener un bloque OpenUI valido como punto de partida, aunque la tasa de validez del parser es del 82 % en los elementos de generador.
- Integracion en pipelines con tool calling: el soporte de function calling y el parser de vLLM permiten encadenar el modelo con herramientas externas en flujos de agentes.
- Localizacion ingles-portugues de interfaces: generacion de UI en ambos idiomas, los unicos evaluados.

## Benchmarks y rendimiento

UI Score (0 a 1), metrica propia determinista que evalua validez, fidelidad numerica, cobertura de hechos, ajuste de componentes y uso de UI donde se espera. Esfuerzo de razonamiento bajo, temperatura 0,8.

| Elementos de evaluacion | Base, trigger | Base, prompt oficial | Este modelo, trigger |
|---|---|---|---|
| Generador, semillas 0-2 | 0,0598 | 0,7549 | 0,7481 |
| Familias vistas en entrenamiento | 0,0789 | 0,7495 | 0,8003 |
| Familias no vistas en entrenamiento | 0,0000 | 0,7717 | 0,5848 |
| Generador, semilla nueva 20261213 | 0,0606 | 0,7557 | 0,7105 |
| Datos reales de busqueda y pagina, 3 semillas | 0,0000 | 0,6065 | 0,8194 |

Suite general sin el trigger, 3 semillas:

| | IFEval prompt strict | MMLU-Pro (500) | GSM8K (500) | BFCL subset (300) |
|---|---|---|---|---|
| Base | 0,9100 | 0,8273 | 0,9700 | 0,8533 |
| Este modelo | 0,8971 | 0,8160 | 0,9740 | 0,8222 |

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el servicio de referencia requiere aproximadamente 40 GB en disco para el modelo fusionado y configura `--gpu-memory-utilization 0.92`.
- GPU recomendadas: GPU Blackwell, concretamente RTX PRO 6000 o B200. La imagen de vLLM indicada no incluye kernels para Hopper.
- Compatibilidad con GPU de consumo: no confirmada; la RTX PRO 6000 es una GPU profesional Blackwell, no una consumer convencional. No hay datos de despliegue en RTX 4090.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai@sha256:a485440c62099c39659a7b723636073ed726dcb41f94cf6326e16af3a1d6f6bc`, con `--reasoning-parser inkling --tool-call-parser inkling --enable-auto-tool-choice --max-model-len 65536 --enable-prefix-caching`. El repositorio incluye `genui/eval/vllm_serve.sh`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UI Score (datos reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (adaptador) | no disponible (LoRA r32 sobre Inkling-2-Mini) | 65.536 | 0,8194 | Apache-2.0 | Adaptador en Hugging Face |
| Inkling-2-Mini base con prompt oficial | no disponible | no disponible | 0,6065 | Apache-2.0 | Modelo base publico |
| Inkling-2-Mini base con trigger | no disponible | no disponible | 0,0000 | Apache-2.0 | Modelo base publico |

No se dispone de datos de otros modelos de UI generativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En los elementos de generador, el modelo esta a la par del base con prompt oficial en conjunto (0,7481 frente a 0,7549) y por debajo en familias de peticiones no vistas en entrenamiento; el peor caso son quizzes y flashcards (0,141 frente a 0,782).
- Solo el 82 % de las UIs generadas en elementos de generador pasan el parser de OpenUI, frente al 96 % del base con el prompt completo.
- IFEval, MMLU-Pro y BFCL, promediados sobre 3 semillas, son inferiores a los del modelo base; las respuestas son algo mas largas.
- Una ronda de DPO sobre este checkpoint no mejoro los resultados y no forma parte de los pesos.
- El UI Score es una metrica heuristica: no hay estudio de preferencia humana ni prueba de renderizado en navegador.
- Solo se evaluaron peticiones en ingles y portugues, con esfuerzo de razonamiento bajo.
- La comprobacion de BFCL es una version simplificada propia, no la oficial.
- El repositorio no contiene los pesos fusionados completos; es necesario descargar el modelo base y plegar el adaptador con el script proporcionado.
- Los repositorios previos `Lucasllfs/inkling-2-mini-openui` y `Lucasllfs/inkling-ui-data` estan deshabilitados en Hugging Face desde el 10 de diciembre de 2026.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasllfs/inkling-2-mini-intelligent-ui
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasllfs/intelligent-ui-data
- Demo y writeup: https://huggingface.co/spaces/Lucasllfs/intelligent-ui
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de la submission y release: https://github.com/Lucasllfs/halo/releases/tag/genui-final
- Herramienta Halo: https://github.com/whitecircle/halo
- OpenUI Lang: https://github.com/thesysdev/openui
