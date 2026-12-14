# daveytea/halo-tess-qwen35-4b

## Resumen

Halo TESS Qwen3.5-4B es un adaptador PEFT (LoRA) sobre el modelo multimodal Qwen3.5-4B, desarrollado por el usuario daveytea en el marco de la White Circle Halo Competition. Su proposito es acotado y muy especifico: dada una curva de luz de dos visitas del telescopio TESS junto con un periodo y un tiempo de evento ya conocidos, el adaptador emite una puntuacion que favorece la hipotesis de planeta en transito frente a la de binaria eclipsante. No descubre orbitas, no confirma planetas y no identifica la estrella que se atenua.

El modelo no es un asistente general, sino una herramienta de segunda opinion para la revision de candidatos a transito. Segun la model card, el adaptador mejora de forma sustancial la separacion entre planetas y binarias respecto al Qwen3.5-4B sin ajustar (ROC AUC de 0,9329 frente a 0,6440 sobre 64 estrellas no vistas), aunque queda por detras de una regresion logistica numerica clasica (0,9863). Es, por tanto, relevante como ejemplo de aplicacion de modelos vision-lenguaje a un problema astronomico concreto y de como un ajuste LoRA ligero puede reorientar un modelo generalista hacia una tarea de clasificacion cientifica.

El repositorio es de pequeno tamano (0,0 GB) porque solo contiene los pesos del adaptador, no el modelo base. La licencia es Apache-2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre las proyecciones de atencion de lenguaje de Qwen3.5-4B (transformer multimodal) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | daveytea/halo-tess-review |
| Libreria | peft |
| SHA-256 del adaptador | 8d8119ab997345a0ddf927e0fe9db6d810b19bbdb1e2b8879a88d6d0befebf04 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente sobre las proyecciones de atencion de lenguaje del modelo base Qwen3.5-4B. El modelo base es multimodal (procesa imagen y texto), lo que permite alimentar graficos de curvas de luz TESS junto con el prompt textual. El adaptador no modifica la torre visual ni otras capas, de modo que la capacidad de lectura de graficos recae en el modelo base y el ajuste solo reorienta la decision final.

El entrenamiento se realizo con Halo 1.3.0 sobre una unica GPU H100 en Modal, con semilla 42, learning rate 0,0001, una epoca supervisada, cuatro graficos por actualizacion y 102 actualizaciones (408 graficos en total, procedentes de 102 estrellas de entrenamiento). Las estrellas de monitorizacion y de evaluacion son disjuntas de las de entrenamiento. La evaluacion usa el procesador del modelo base fijado, temperatura cero y un unico token de salida, comparando log P(A) menos log P(B) para favorecer la hipotesis de planeta. El pipeline de inferencia recomendado es la imagen Halo vLLM 0.32.0-1.3.0 del fork de la competicion. No se documentan datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de candidatos a transito: puntua si una senal observada en dos visitas TESS es mas compatible con un planeta en transito o con una binaria eclipsante, dado un periodo y un tiempo de evento ya conocidos.
- Lectura de graficos de curvas de luz: procesa imagenes de las curvas de luz de dos visitas TESS junto con el prompt textual.
- Razonamiento comparativo A/B: emite una puntuacion basada en log P(A) menos log P(B) donde A es planeta y B es binaria.
- Integracion en flujos de revision astronomica como segunda opinion, no como detector autonomo.
- No soporta descubrimiento de orbitas, confirmacion de planetas ni identificacion de la estrella atenuada.
- No se documentan capacidades de tool calling, agentes, multilingueismo ni modo thinking para este adaptador.
- Capacidad general de texto, codigo o matematicas: no evaluada en la model card; el adaptador esta especializado en la tarea astronomica.

## Casos de uso

- Revision de candidatos a transito TESS: el adaptador se usa como segunda opinion sobre candidatos ya detectados por pipelines de busqueda, comparando la hipotesis planeta frente a binaria eclipsante con un ROC AUC de 0,9329 en estrellas no vistas.
- Triaje previo a revision humana: al reducir las binarias aceptadas de 154/164 (modelo sin ajustar) a 72/164, permite priorizar que candidatos requieren inspeccion manual detallada.
- Validacion cruzada con metodos numericos: se emplea junto a una regresion logistica (ROC AUC 0,9863) para contrastar discrepancias; los casos en que solo el adaptador o solo el modelo base aceptan un candidato senalan objetos que merecen revision adicional.
- Docencia y divulgacion en astronomia computacional: sirve como ejemplo reproducible de ajuste LoRA multimodal sobre datos TESS, con dataset, codigo y receta publicados.
- Investigacion sobre modelos vision-lenguaje en ciencia: permite estudiar como un adaptador ligero reorienta un modelo generalista hacia una tarea de clasificacion cientifica concreta.
- Prototipado de pipelines de revision automatizada: integrado en la imagen vLLM de la competicion, puede incorporarse a flujos que ya dispongan de periodo y tiempo de evento y necesiten una puntuacion adicional de plausibilidad planetaria.

## Benchmarks y rendimiento

| Revisor | ROC AUC en 64 estrellas no vistas | Planetas retenidos en 197 estrellas | Binarias aceptadas ahi |
|---|---:|---:|---:|
| Qwen sin ajustar | 0,6440 | 31/33 | 154/164 |
| Adaptador Halo | 0,9329 | 31/33 | 72/164 |
| Regresion logistica numerica | 0,9863 | 32/33 | 40/164 |

El panel principal contiene 32 pares emparejados; la media usa las semillas de inferencia 43, 44 y 45 sobre un unico ajuste; la unidad independiente es un par de estrellas. El diagnostico de senal debil usa la semilla 43 y umbrales fijados sobre 34 estrellas de monitorizacion. Dos planetas pasaron solo el umbral del adaptador y dos solo el del modelo base. La model card advierte que estas muestras seleccionadas no permiten estimar el rendimiento en el cielo en general.

## Requisitos de hardware

- El adaptador en si ocupa muy poco (repositorio de 0,0 GB); el coste real lo determina el modelo base Qwen3.5-4B.
- Entrenamiento: una unica GPU H100 en Modal segun la model card.
- Inferencia: la model card recomienda la imagen Halo vLLM 0.32.0-1.3.0 del fork de la competicion, con el procesador del modelo base fijado, temperatura cero y un token de salida.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 4B.
- GPU consumer: no confirmado; un modelo de 4B es en principio viable en GPUs consumer con cuantizacion adecuada, pero la model card no lo verifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC AUC (64 estrellas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Halo TESS Qwen3.5-4B (adaptador) | LoRA sobre 4B | no disponible | 0,9329 | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B sin ajustar | 4B | no disponible | 0,6440 | Apache-2.0 | Hugging Face |
| Regresion logistica numerica | no aplica (modelo clasico) | no aplica | 0,9863 | no disponible | Metodo de referencia en la model card |

No se dispone de otros adaptadores astronomicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea muy restringida: solo clasifica planeta frente a binaria eclipsante con periodo y tiempo de evento ya conocidos; no descubre orbitas, no confirma planetas ni identifica la estrella.
- Rendimiento inferior a la regresion logistica numerica (0,9329 frente a 0,9863): la model card recomienda usar primero la revision numerica y mantener supervision humana.
- Las muestras de evaluacion son seleccionadas y no permiten estimar el rendimiento en el cielo en general.
- Sensibilidad a la semilla y a los umbrales: la evaluacion usa semillas concretas (43, 44, 45) y umbrales fijados sobre 34 estrellas de monitorizacion.
- Dependencia del renderizador y del prompt exactos del release; desviarse de ellos puede degradar los resultados.
- Riesgo de alucinacion y sesgos: no documentados especificamente, pero inherentes a un modelo vision-lenguaje de 4B.
- Idiomas soportados: no disponibles; la tarea es en ingles y de dominio cientifico.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen3.5-4B.
- Requiere la imagen vLLM especifica del fork de la competicion para reproducir la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daveytea/halo-tess-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset: https://huggingface.co/datasets/daveytea/halo-tess-review
- Writeup interactivo: https://huggingface.co/spaces/daveytea/halo-search
- Codigo y receta: https://github.com/mrdavey/halo/tree/codex/qwen4b-release/competition/tess-review
- Halo (framework): https://github.com/whitecircle/halo
