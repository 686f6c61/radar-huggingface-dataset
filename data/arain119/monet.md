# Arain119/Monet

## Resumen

Monet es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por Arain119. Su proposito es convertir el modelo base en un "pintor de acuarela" multimodal que genera codigo de forma end-to-end: a partir de una instruccion, produce codigo `p5.js v2` con la libreria `p5.brush` (WebGL) que renderiza escenas de acuarela con simulacion fisica de pigmentos y pinceles. El proyecto se inspira en el trabajo de Surya Narreddi sobre pintura code-based.

El adaptador se entrena en dos fases: un calentamiento SFT multiturno seguido de RLVR (reinforcement learning with verifiable rewards) con el algoritmo GSPO, hasta el paso 8. La configuracion LoRA utiliza rango 32, alpha 32, dropout 0 y modulos objetivo "all-linear". El espacio de acciones es puramente incremental: cada turno el modelo emite capas de codigo que se acumulan sobre el lienzo, lo que permite pintar de forma iterativa.

Es relevante ahora porque demuestra un caso concreto de RLVR aplicado a generacion de codigo creativo con recompensas verificables (estetica local, PickScore y una compuerta de validez del codigo), un patron emergente para entrenar modelos que producen artefactos visuales mediante codigo ejecutable en lugar de pixeles directos. El repositorio ocupa 1,5 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini` (arquitectura del base no disponible) |
| Parametros totales | no disponible (adaptador LoRA con r=32, alpha=32, target_modules="all-linear") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

Monet no es un modelo completo sino un adaptador LoRA de PEFT montado sobre `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de Thinking Machines Lab. El adaptador emplea rango 32, `lora_alpha=32`, `lora_dropout=0` y aplica LoRA a todos los modulos lineales ("all-linear"). El repo pesa 1,5 GB, coherente con un adaptador de ese rango sobre un modelo base de tamano medio.

El entrenamiento combina un calentamiento SFT multiturno con RLVR multiturno mediante GSPO, en la iteracion etiquetada como Step 8. El espacio de acciones es codigo `p5.js v2` mas `p5.brush` (WebGL), emitido como deltas incrementales por turno que se componen en un lienzo. Las recompensas provienen de metricas verificables: una compuerta de validez del codigo (Gate Pass Rate), PickScore, estetica local y una recompensa agregada. El pipeline completo, el sandbox WebGL de acuarela fisica y el grabador de screencast a 720p estan en el repositorio de GitHub del autor.

## Capacidades

- Generacion de codigo `p5.js v2` con `p5.brush` para renderizado WebGL de acuarela con fisica de pigmentos y pinceles.
- Generacion multimodal end-to-end: a partir de una instruccion produce el codigo que dibuja la escena.
- Edicion iterativa multiturno mediante deltas de codigo acumulativos sobre el lienzo.
- Razonamiento de tipo RLVR orientado a recompensas verificables (validez de codigo y metricas esteticas).
- Salida de codigo ejecutable en navegador (WebGL) sin dependencia de generacion de imagenes por difusion.
- Capacidades del modelo base `Inkling-2-Mini` (idiomas, tool calling, agentes, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion automatica de ilustraciones de acuarela para web: el modelo emite codigo p5.js/p5.brush que se incrusta en una pagina y renderiza la escena en WebGL, evitando servir imagenes raster y permitiendo animacion y parametrizacion.
- Prototipado artistico iterativo: un usuario describe una escena y refina capa a capa; el modelo aplica deltas de codigo por turno sobre el lienzo existente, lo que encaja con flujos de diseno exploratorio.
- Educacion en programacion creativa: el modelo produce ejemplos comentados de p5.js con p5.brush que sirven como material didactico para ensenar graficos generativos y simulacion fisica de medios.
- Investigacion en RLVR para codigo creativo: el adaptador y su pipeline sirven como referencia reproducible para entrenar con recompensas verificables (compuerta de validez, PickScore, estetica local) en tareas de generacion de codigo visual.
- Generacion de fondos y texturas procedurales: el codigo resultante puede parametrizarse para producir variaciones de una misma escena (paleta, humedad, difusion del pigmento) sin regenerar el modelo.
- Demos interactivas y visualizaciones en tiempo real: al ser codigo WebGL, la salida puede integrarse en aplicaciones web con control en vivo de parametros de pincel y capa.
- Benchmarking de estetica generada por codigo: el conjunto de 12 prompts y las metricas (PickScore, estetica local, recompensa) permiten comparar variantes del adaptador o del base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de 12 prompts (evaluacion del adaptador final, GSPO RLVR Step 8):

| Metrica | Valor |
|---|---|
| Gate Pass Rate | 100% |
| Mean PickScore | 20,42 (pico 21,67) |
| Mean Local Aesthetic | 0,4803 |
| Mean Reward | 0,5338 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del modelo base `Inkling-2-Mini` (tamano no disponible) mas el adaptador LoRA de 1,5 GB; el ejemplo de carga usa `dtype=torch.bfloat16` y `device_map="auto"`.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de la model card asume una GPU con suficiente VRAM para el base en bfloat16.
- Cabe en GPU de consumo: no disponible; depende del tamano del base, no especificado.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador o fusion con `merge_and_unload()` para obtener pesos standalone). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA para generacion de codigo artistico p5.js con RLVR). Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base `thinkingmachines/Inkling-2-Mini`, sobre el que Monet anade el adaptador LoRA; no hay datos de rendimiento del base en la informacion disponible para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador esta especializado en un dominio muy concreto (codigo p5.js v2 + p5.brush para acuarela WebGL); su comportamiento fuera de ese espacio de acciones no esta documentado.
- No se dispone de datos sobre sesgos, idiomas soportados ni comportamiento multilingue del adaptador; la model card esta en ingles y chino, pero no confirma capacidades linguisticas del modelo.
- Riesgo de alucinacion en la generacion de codigo: aunque la Gate Pass Rate reportada es del 100% en 12 prompts, la muestra es pequena y no garantiza validez del codigo en entradas fuera de distribucion.
- Las metricas esteticas (PickScore, estetica local) son proxies; no equivalen a evaluacion humana y pueden no correlacionar con calidad percibida en produccion.
- La evaluacion se limita a 12 prompts; no hay validacion en conjuntos mas amplios ni comparativas con otros modelos.
- Licencia MIT del adaptador: permisiva para uso comercial, pero el uso del modelo base `Inkling-2-Mini` queda sujeto a la licencia de dicho base, no detallada en la informacion disponible.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo. El ejemplo de carga usa `AutoModelForMultimodalLM`, una clase que puede no estar disponible en todas las versiones de `transformers`.
- No hay informacion sobre cuantizacion, contexto maximo ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Arain119/Monet
- GitHub: https://github.com/Arain119/Monet
- ModelScope: https://www.modelscope.cn/models/Arain119/Monet
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- p5.brush: https://github.com/acamposuribe/p5.brush
- Trabajo de referencia (Surya Narreddi): https://surya.website/work
