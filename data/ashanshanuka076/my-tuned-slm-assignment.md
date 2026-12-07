# ashanshanuka076/my-tuned-slm-assignment

## Resumen

`ashanshanuka076/my-tuned-slm-assignment` es un adaptador LoRA publicado en Hugging Face por el usuario ashanshanuka076 sobre el modelo base `HuggingFaceTB/SmolLM3-3B`. Se trata, por tanto, de un ajuste fino con PEFT (version 0.21.2 declarada en la model card) que no constituye un modelo completo, sino un conjunto de pesos de adaptador que deben cargarse junto al modelo base para su uso. El repositorio tiene un tamano de 0.0 GB, lo que es coherente con un adaptador LoRA de baja dimension y no con un checkpoint completo.

El modelo base, SmolLM3-3B, es un modelo de lenguaje de Hugging Face TB de aproximadamente 3.000 millones de parametros, orientado a generacion de texto y conversacion. El adaptador hereda las capacidades del modelo base en la medida en que el ajuste fino no las altere, pero la model card no documenta ni el dataset de entrenamiento, ni los hiperparametros, ni la tarea concreta para la que se ajusto (el propio autor deja practicamente todos los campos como "More Information Needed").

La relevancia de esta ficha es limitada: el repositorio no presenta descargas ni likes, no declara licencia, no especifica idiomas y no aporta resultados de evaluacion. Se trata de un artefacto de tipo "assignment" (probablemente una entrega academica) sin documentacion tecnica sustantiva. Cualquier uso en produccion exigiria una evaluacion independiente y la verificacion de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (SmolLM3-3B) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene ~3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base, no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT 0.21.2 y compatible con `transformers`. La arquitectura subyacente es la del modelo base SmolLM3-3B, un transformer decoder-only de aproximadamente 3.000 millones de parametros. El adaptador anade matrices de bajo rango sobre determinadas capas del base, pero la model card no especifica el rango, los modulos objetivo (`target_modules`), el alpha ni el dropout utilizados.

No se documenta ningun detalle del entrenamiento: ni el numero de tokens, ni la composicion del dataset, ni si hubo RLHF, DPO o simplemente ajuste supervisado. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "More Information Needed". Tampoco se indica la precision de entrenamiento (fp32, bf16, etc.) ni la infraestructura de computo empleada. La unica referencia tecnica identificable es el paper de Lacoste et al. (2019) sobre emisiones de carbono, que aparece en la plantilla estandar y no aporta informacion sobre el modelo.

## Capacidades

- Generacion de texto y conversacion: heredadas del modelo base SmolLM3-3B, en la medida en que el ajuste fino no las degrade.
- Razonamiento y codigo: presumiblemente presentes por herencia del base, aunque no verificados ni documentados para este adaptador.
- Tool calling / function calling: no confirmado para el adaptador; depende del base y del ajuste.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no declaradas; los idiomas del adaptador no estan especificados.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.

## Casos de uso

- Prototipado de ajuste fino sobre SmolLM3-3B: el adaptador sirve como ejemplo de como aplicar LoRA con PEFT sobre un modelo de 3B, util para desarrolladores que quieran replicar el flujo de trabajo.
- Experimentacion academica: al tratarse de un artefacto de tipo "assignment", puede emplearse como referencia en cursos o talleres sobre fine-tuning eficiente.
- Evaluacion comparativa de adaptadores: permite medir el efecto de un ajuste LoRA concreto frente al modelo base en tareas de generacion de texto, siempre que se disponga de un conjunto de evaluacion propio.
- Base para un ajuste adicional: el adaptador puede combinarse o continuar entrenandose con nuevos datos, dado que se distribuye en formato PEFT estandar.
- Pruebas de integracion con `transformers` y PEFT: util para validar pipelines de carga de adaptadores en entornos de investigacion.
- Demostraciones educativas de despliegue: puede servirse con `text-generation-inference` o `vLLM` (con soporte de adaptadores) para ilustrar el despliegue de modelos con LoRA.

En ningun caso se recomienda su uso en produccion sin una evaluacion previa, dada la ausencia de documentacion, licencia e idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y el autor no aporta metricas de ningun tipo (MMLU, HumanEval, GSM8K ni otras).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base SmolLM3-3B. En fp16, el base requiere aproximadamente 6-7 GB de VRAM; en cuantizacion de 8 bits, unos 3-4 GB; en 4 bits, unos 2-3 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100 (40/80 GB) ofrecen margen sobrado; una RTX 3090 (24 GB) tambien es suficiente. Para cuantizacion 4/8 bits, cabe en GPUs consumer de 8-12 GB (RTX 3060, RTX 4060 Ti, etc.).
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas, aplicando cuantizacion al modelo base.
- Opciones de despliegue: `transformers` + PEFT (carga directa del adaptador), `text-generation-inference` (soporte de adaptadores LoRA), `vLLM` (soporte de LoRA), `llama.cpp`/`Ollama` solo si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ashanshanuka076/my-tuned-slm-assignment | LoRA sobre ~3B | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador sin documentar |
| HuggingFaceTB/SmolLM3-3B | ~3B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base; consultar su model card |
| Adaptadores LoRA genericos sobre SmolLM3-3B | variable | heredado del base | depende del autor | Hugging Face | Ecosistema PEFT estandar |

La comparativa con alternativas concretas no esta disponible porque no se han identificado en la informacion proporcionada otros adaptadores o modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el comportamiento del modelo base, pueden persistir los sesgos de este, pero no se han analizado para el adaptador.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni pruebas de fidelidad, no puede descartarse.
- Limitaciones de contexto o idioma: no declaradas; se desconoce si el ajuste fino afecta al soporte multilingue del base.
- Restricciones de licencia: la licencia del adaptador no esta disponible; ademas, el uso comercial queda condicionado por la licencia del modelo base SmolLM3-3B, que debe consultarse por separado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no incluye ejemplos de uso ni codigo de carga, y la model card es la plantilla por defecto sin rellenar. No debe desplegarse en produccion sin evaluacion independiente, verificacion de licencia y pruebas de calidad.
- El tamano del repo (0.0 GB) sugiere que el adaptador es muy pequeno o que los pesos podrian no estar completamente subidos; conviene verificar la integridad de los ficheros antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashanshanuka076/my-tuned-slm-assignment
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
