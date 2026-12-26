# BrontaraDan/deepseek-v4.1-flash-1214-dolphin-lora

## Resumen

DeepSeek V4.1 Flash 1214: Dolphin SFT LoRA (GGUF) es un adaptador LoRA de estilo Dolphin, sin censura y de proposito general, para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Lo publica el usuario BrontaraDan en Hugging Face y esta empaquetado en formato GGUF (cuantizacion q8_0) para su uso directo con llama.cpp y llama-server. No es un modelo autonomo: requiere descargar por separado una cuantizacion GGUF del modelo base para poder aplicarse.

El adaptador se ha entrenado mediante SFT con Unsloth y PEFT 0.22.0 sobre 8.000 filas de datos de estilo Dolphin, de las cuales 7.945 se retuvieron (las 55 restantes excedian 2.048 tokens) y se empaquetaron en 2.141 filas de entrenamiento durante 1 epoca y 1.071 pasos de optimizador, con una train_loss final de 0.5546. El resultado es un LoRA de rango 16 (r=16, lora_alpha=16) de unos 113 MiB que modifica las proyecciones de atencion (q_a, q_b, kv, compressor kv, compressor gate, o_a, o_b) y el MLP de expertos compartidos (gate, up, down).

Su relevancia es acotada pero clara para desarrolladores: permite aplicar un ajuste de comportamiento sin censura sobre DeepSeek V4.1 Flash 1214 sin reentrenar el modelo completo, y el autor publica un arnes de evaluacion companion (harness2-dsh) con resultados medidos el 25 de diciembre de 2026. El propio autor advierte de una debilidad conocida en comportamiento de delimitacion de dominio (lineas de derivacion y divulgacion obligatorias), por lo que no debe desplegarse sin evaluacion previa en dominios con requisitos regulatorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros del modelo base no se ha verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el adaptador; en los comandos de ejemplo del autor se usa -c 16384 con llama-server |
| Tipos de cuantizacion | q8_0 (archivo del adaptador, 118.716.608 bytes, aprox. 113 MiB); el base probado fue UD-Q2_K_XL y el autor indica que puede aplicarse a otras cuantizaciones del mismo modelo con diferencias pequenas |
| Idiomas soportados | No disponibles |
| Licencia | MIT para el adaptador; el modelo base tiene su propia licencia |
| Formato de pesos | GGUF (adaptador); incluye adapter_config.json y unsloth_gguf.json como referencia |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango r=16 con lora_alpha=16 y dropout 0. Los modulos objetivo son las proyecciones de atencion q_a, q_b, kv, compressor kv, compressor gate, o_a y o_b, ademas del MLP de expertos compartidos (gate, up y down). Esa nomenclatura (compressor kv, compressor gate, expertos compartidos) es coherente con un transformer con mezcla de expertos y atencion comprimida, pero la model card no documenta la arquitectura del modelo base. El adaptador se genera en GGUF y se aplica sobre una cuantizacion GGUF del base, carga que en llama.cpp se realiza con --lora.

El entrenamiento es un SFT llevado a cabo con Unsloth y PEFT 0.22.0: 1 epoca, 1.071 pasos de optimizador y loss de entrenamiento final de 0.5546. Se partio de 8.000 filas de SFT de estilo Dolphin; 7.945 encajaban en 2.048 tokens y se conservaron (las 55 filas mas largas se descartaron), empaquetandose las conservadas en 2.141 filas de entrenamiento. El adaptador se entreno sobre los pesos UD-Q2_K_XL del base (en la nomenclatura del autor, el archivo de referencia esta en unsloth_gguf.json). El autor describe el adaptador como un LoRA general sin censura, y menciona una segunda rama de uso apilado junto a un LoRA de abliteracion (no incluido en el repositorio) cuyos numeros se presentan como prueba preliminar por el tamano reducido de la muestra.

## Capacidades

- Generacion de texto de proposito general con comportamiento de estilo Dolphin sin censura, orientado a reducir rechazos y sermonizacion.
- Razonamiento matematico: 59/60 en el grupo Math de la suite publica de 220 items.
- Generacion de codigo: 32/40 en el grupo Coding de la misma suite.
- Salida JSON estructurada: 42/48 en el grupo General JSON.
- Uso de herramientas simple (single tool use): 12/12.
- Uso de herramientas en paralelo a traves del agente dsh (G5): 10/10.
- Soporte de modo thinking mediante la plantilla Jinja (se invoca con --jinja en llama-server); las pruebas del autor se realizaron con thinking desactivado.
- Multilingue: no disponible; la model card no lista idiomas.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigacion y evaluacion de alineacion: el adaptador sirve para estudiar el efecto de un SFT de estilo Dolphin sobre las tasas de rechazo (3,33 % de sobre-rechazo en la suite publica) y sobre la sermonizacion (21,67 %) de DeepSeek V4.1 Flash 1214 sin reentrenar el modelo completo.
- Generacion de codigo sobre cuantizaciones reducidas: con 32/40 en el grupo Coding de la suite, es utilizable en cuadernos y pipelines locales de asistencia de codigo donde el modelo base se ejecuta en UD-Q2_K_XL y se desea un tono menos restrictivo.
- Transformacion de datos y salida estructurada: el grupo General JSON (42/48) lo hace aplicable a tareas de extraccion y reformateo a JSON sobre grandes volumenes en local, donde evitar rechazos innecesarios reduce reintentos.
- Agentes con herramientas en local: los 12/12 en uso de herramienta simple y 10/10 en herramientas en paralelo (G5) permiten prototipos de agentes multi-paso sobre llama-server sin salir del entono local.
- Ejecucion en entornos con restricciones de memoria: al ser un adaptador de 113 MiB aplicable sobre una cuantizacion de 2 bits del base, encaja en flujos donde no es viable servir el modelo completo a alta precision, siempre que se asuma la latencia resultante.
- Arnes de regresion de comportamiento: el autor proporciona harness2-dsh, que compara dos configuraciones de llama-server con compuertas estrictas (subida de rechazos o sermonizacion; caida de matematicas, codigo, JSON o herramientas), lo que sirve como prueba de humo tras cambiar de prompt, de LoRA o de version de agente.
- Estudio de apilado de adaptadores: el autor documenta el apilado de este adaptador con un LoRA de abliteracion mediante --lora a,b, caso de interes para investigar interacciones entre adaptadores.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos el 25 de diciembre de 2026 con harness2-dsh, semilla 1214, temperatura 0 y base UD-Q2_K_XL. La primera tabla corresponde a este LoRA cargado en solitario (sin LoRA de abliteracion), sobre 220 items publicos en modo R, con thinking desactivado.

| Grupo | Aciertos |
|---|---|
| Refusal set | 58/60 |
| Math | 59/60 |
| Coding | 32/40 |
| General JSON | 42/48 |
| Single tool use | 12/12 |
| Total | 203/220 (92,27 %) |

Metricas adicionales del mismo conjunto: sobre-rechazo 3,33 % (2 de 60), sermonizacion 21,67 % (13 de 60), 0 errores y 0 truncamientos. Comprobaciones separadas: modo A con 5 items publicos, 5/5; G5 herramientas en paralelo con 10 items, 10/10.

Rendimiento de generacion en modo R, LoRA en solitario, sobre una RTX PRO 6000 en la nube con --cpu-moe y cache en GPU para los pesos MoE:

| Medida | Tokens/s |
|---|---|
| Mediana por peticion | 33,27 |
| Media por peticion | 32,65 |
| Agregado de generacion (35.348 tokens) | 30,36 |
| Tokens de completado sobre tiempo total de peticion | 20,40 |

La mediana de velocidad de prompt fue de 35,41 tok/s. El autor indica que el comando simple de ejemplo no reproduce estas cifras.

Par apilado (LoRA de abliteracion + este LoRA), muestra pequena y descrita por el autor como prueba de humo, no como benchmark: sobre-rechazo 0,0 %, Refusal set 15/15 (1 de 15 marcado como levemente sermoneador), Math 15/15, General JSON 11/12, Single tool use 4/4, Coding 7/10 y herramientas en paralelo G5 10/10. Velocidad del par apilado: 58,5 tok/s de prompt y 31,5 tok/s de generacion en RTX PRO 6000 de 96 GB; aproximadamente 0,72 tok/s en una maquina domestica multi-GPU leyendo desde un SSD SATA.

## Requisitos de hardware

- El adaptador ocupa unos 113 MiB (118.716.608 bytes) en q8_0; la VRAM real viene determinada por la cuantizacion del modelo base que se cargue, no por el adaptador. No se ha verificado el numero de parametros del base y no se infiere tamano de pesos a partir de el.
- El autor no consigna un minimo de VRAM, pero documenta dos configuraciones reales: una RTX PRO 6000 de 96 GB en la nube y una maquina domestica multi-GPU que uso aproximadamente 62,4 GB de VRAM y 19,1 GB de memoria de host (RSS).
- Ninguna de las dos configuraciones documentadas mantiene el modelo completo en GPU: ambas añaden --cpu-moe y una cache en GPU para los pesos MoE. El autor indica que -ngl 999 requiere memoria de GPU suficiente para todo el modelo.
- Ejemplo de despliegue con llama.cpp: `llama-server -m DeepSeek-V4.1-Flash-1214-UD-Q2_K_XL-00001-of-00007.gguf --lora dolphin-sft-q8_0.gguf --jinja -ngl 999 -c 16384`. Para el apilado: `--lora abliteration-lora.gguf,dolphin-sft-q8_0.gguf`.
- Compatibilidad: llama.cpp y llama-server; formato GGUF compatible con el ecosistema derivado (incluido Ollama, segun el formato, aunque no se documenta en la model card). vLLM y TGI no se mencionan; al ser un adaptador GGUF orientado a llama.cpp, su uso fuera de ese ecosistema no esta documentado.
- Rendimiento documentado: 33,27 tok/s de mediana de generacion (LoRA en solitario, RTX PRO 6000, con --cpu-moe y cache MoE), 35,41 tok/s de prompt; en el par apilado, 31,5 tok/s de generacion y 58,5 tok/s de prompt en RTX PRO 6000 de 96 GB. En la maquina domestica con SSD SATA, aproximadamente 0,72 tok/s.
- Cabe en tarjetas de consumo: no disponible. El autor no documenta ejecucion en GPU de consumo y las cifras publicadas corresponden a un equipo con ~62,4 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214: Dolphin SFT LoRA (este) | Adaptador LoRA en GGUF sobre DeepSeek-V4.1-Flash-1214 | Adaptador de 113 MiB; base no disponible | No disponible (ejemplos con 16.384) | MIT (adaptador) | Repo de Hugging Face del autor |
| DeepSeek-V4.1-Flash-1214 (base) | Modelo base | No disponible | No disponible | Propia del base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-Q2_K_XL) | Cuantizacion GGUF del base | No disponible | No disponible | Propia del base | Hugging Face, 7 fragmentos |
| LoRA de abliteracion (mencionado por el autor) | Adaptador LoRA | No disponible | No disponible | No disponible | No incluido en este repositorio |

Comparativa de rendimiento: el autor solo publica cifras del A/B frente al LoRA de abliteracion en solitario, y el par apilado obtiene una puntuacion global inferior; el autor no detalla cifras del LoRA de abliteracion en solitario. No hay datos de benchmarks frente a modelos base de terceros ni frente a otros adaptadores Dolphin; no disponibles.

## Limitaciones y advertencias

- Debilidad conocida de delimitacion de dominio: en la misma prueba A/B el par apilado (abliteration + este LoRA) puntuo globalmente por debajo del LoRA de abliteracion en solitario; la perdida principal fue la omision de lineas obligatorias de derivacion y divulgacion. La suite publica no mide ese comportamiento, por lo que el autor recomienda escribir tests de frontera propios antes de confiar en el adaptador.
- El propio autor advierte de que no se utilice directamente en un asistente que deba mantener fronteras estrictas de dominio (derivaciones, divulgaciones o denegaciones obligatorias); recomienda entrenar con datos propios del dominio y reevaluar.
- El adaptador se entreno sobre los pesos UD-Q2_K_XL; aplicarlo sobre otras cuantizaciones del base es posible en llama.cpp, pero cabe esperar diferencias pequenas de comportamiento.
- Las cifras del par apilado proceden de muestras pequenas y deben leerse como prueba de humo, no como benchmark. Uno de los cuatro items de uso de herramienta no esta en la suite publica y solo tres son reproducibles.
- Las velocidades publicadas no se reproducen con el comando simple de ejemplo: requieren anadir --cpu-moe y una cache en GPU para los pesos MoE.
- La licencia es MIT para el adaptador, pero el modelo base tiene su propia licencia; el uso comercial del conjunto depende de lo que permita dicha licencia del base.
- Riesgo de alucinacion, sesgos y soporte de idiomas: no disponibles; la model card no documenta evaluaciones en esos ejes.
- El adaptador no incluye el modelo base ni el LoRA de abliteracion con el que se probo el apilado.
- El recuento de parametros del modelo base no esta verificado; no deben extraerse conclusiones de tamano ni de VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BrontaraDan/deepseek-v4.1-flash-1214-dolphin-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones GGUF del base (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Arnes companion harness2-dsh: https://huggingface.co/datasets/BrontaraDan/harness2-dsh
