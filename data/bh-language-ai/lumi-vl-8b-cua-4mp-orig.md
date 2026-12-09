# BH-Language-AI/lumi-vl-8b-cua-4mp-orig

## Resumen

Lumi VL 8B CUA 4MP Orig es un adaptador LoRA experimental publicado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B, orientado a computer-use agents (CUA) y, en concreto, a la tarea de gui-grounding: localizar elementos de interfaz (texto e iconos) en capturas de pantalla de alta resolucion y devolver coordenadas utiles para automatizacion de escritorio. No es un modelo completo, sino pesos PEFT (0,5 GB en el repositorio) que requieren cargar el base de 9,41 B parametros para funcionar.

El modelo se enmarca en una cadena de entrenamiento por etapas documentada por el autor: base 2,5 % en ScreenSpot-Pro, Stage-1 39 %, Stage-2 a 2 MP 51,25 % y Stage-2 a 4 MP 64,5 %. Esta variante concreta ("orig") corresponde a una continuacion de Stage-5 sobre el dataset original de 102k con 600 pasos y learning rate 3e-5, y su resultado medido es de 60,0 % (240/400 a 4 MP), es decir, un retroceso respecto a Stage-2 por olvido catastrófico del comportamiento a 4 MP.

Es relevante ahora porque el autor mantiene publicada una comparacion honesta entre etapas y porque la linea de produccion recomendada es otro checkpoint (lumi-vl-8b-cua) y, mas recientemente, un sistema en cascada de tres modelos (gama-cascade-sspro) que reporta 85,71 % sobre las 1.581 anotaciones completas de ScreenSpot-Pro. Este repositorio se conserva exclusivamente por reproducibilidad de resultados antiguos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B (vision + texto) |
| Parametros totales | 9,41 B en el modelo base; el adaptador LoRA no declara numero de parametros propios (no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (262k) segun el modelo base |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar, no documentada en la card) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (adaptador y base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere pesos del base Qwen/Qwen3.5-9B |

Datos adicionales del base: 32 capas, hidden size 4096, precision bf16 con un peso aproximado de 18,8 GB.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que procesa imagen y texto, con 32 capas, dimension oculta de 4096 y una ventana de contexto de 262k tokens. Sobre el se aplica un adaptador LoRA entrenado especificamente para gui-grounding: dada una instruccion en lenguaje natural y una captura de pantalla, el modelo debe emitir un punto que caiga dentro del bounding box del elemento objetivo, sin tolerancia (regla estricta declarada por el autor).

El entrenamiento se organiza en etapas encadenadas. La Stage-2 se entreno sobre imagenes a 2 MP y luego se adapto a 4 MP, alcanzando 64,5 % en 400 muestras de ScreenSpot-Pro. Esta variante "orig" es una Stage-5 que continua desde Stage-2 sobre el dataset original de 102k durante 600 pasos con learning rate 3e-5; el autor documenta que esa configuracion degrada el modelo por olvido del comportamiento a 4 MP (60,0 % frente a 64,5 %). No se detalla en la informacion disponible la composicion exacta del dataset de 102k, ni si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Gui-grounding: localizacion de elementos de interfaz (texto e iconos) en capturas de pantalla, devolviendo coordenadas dentro del bounding box objetivo.
- Computer-use agents: soporte para tareas de automatizacion de escritorio guiadas por instrucciones en lenguaje natural.
- Procesamiento multimodal: entrada conjunta de imagen y texto gracias al base Qwen3.5-9B.
- Razonamiento y generacion de texto heredados del modelo base (no evaluados de forma especifica en esta variante).
- Resolucion de trabajo a 4 MP, relevante para pantallas de alta densidad donde los elementos son pequenos.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para esta variante.
- Capacidades multilingues: no documentadas.
- Modo thinking, audio u otras capacidades especiales: no documentadas.

## Casos de uso

- Automatizacion de pruebas de interfaz de usuario: el adaptador puede localizar botones, campos y enlaces en capturas de alta resolucion para generar acciones de clic en pipelines de QA, aunque su uso en produccion esta desaconsejado por el propio autor.
- Reproducibilidad de investigacion: sirve para replicar la curva de entrenamiento por etapas (base 2,5 % → Stage-1 39 % → Stage-2 51,25 % → Stage-2 @4MP 64,5 %) y estudiar el olvido catastrófico al subir el learning rate.
- Agentes de escritorio experimentales: prototipos de asistentes que interpretan una pantalla y deciden donde pulsar, aprovechando la ventana de 262k tokens del base para incluir historial de acciones.
- Extraccion de datos de capturas: identificar campos de formulario o etiquetas de precio en imagenes de aplicaciones para volcarlas a un sistema estructurado.
- Benchmarking interno de gui-grounding: comparar contra el checkpoint de produccion (lumi-vl-8b-cua) y contra la cascada gama-cascade-sspro usando el mismo harness oficial de ScreenSpot-Pro.
- Educacion y divulgacion: ejemplo didactico de como un adaptador LoRA pequeno modifica el comportamiento de un modelo multimodal grande en una tarea concreta.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScreenSpot-Pro (400 muestras, 4 MP) | Stage-5 orig, lr 3e-5, 600 pasos | 60,0 % (240/400) |
| ScreenSpot-Pro (400 muestras, 4 MP) | Stage-2 de referencia | 64,5 % (258/400), card-reported |
| ScreenSpot-Pro (400 muestras, 4 MP) | Re-medicion independiente del Stage-2 | 64,25 % (257/400) |
| ScreenSpot-Pro (1.581 items, resolucion nativa) | Stage-2, run independiente | 64,71 % (1.023/1.581); texto 76,05 % (743/977); iconos 46,36 % (280/604) |
| ScreenSpot-Pro (1.581 items) | Cascada gama-cascade-sspro (sistema de tres modelos) | 85,71 % (1.355/1.581); texto 92,9 %; iconos 74,0 % |

El autor aclara que las cifras de esta card se refieren solo a este modelo individual y que la comparacion entre 64,5 % y 64,25 % difiere en un unico item. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base en bf16 ocupa aproximadamente 18,8 GB, por lo que se necesitan al menos 20-24 GB de VRAM para cargarlo sin cuantizar, mas el overhead del adaptador y de las imagenes de entrada a 4 MP.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia comoda y lotes mayores; RTX 4090 (24 GB) puede funcionar en bf16 con margen ajustado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16; en GPUs de 16 GB seria necesario cuantizar el base, opcion no documentada en la card.
- Opciones de despliegue: transformers con PEFT (unico flujo documentado en la card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-4mp-orig (este) | 9,41 B (base) + LoRA | 262k | 60,0 % (400 @4MP) | Apache-2.0 | Experimental, no produccion |
| lumi-vl-8b-cua (Stage-2) | 9,41 B (base) + LoRA | 262k | 64,5 % (400 @4MP) / 64,71 % (1.581 nativo) | Apache-2.0 | Recomendado por el autor para produccion |
| gama-cascade-sspro | Cascada de tres modelos publicos | no disponible | 85,71 % (1.581) | Apache-2.0 (componentes) | Sistema medido, con scorer publico |

No se dispone de datos de otros modelos de gui-grounding comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el propio autor indica explicitamente que no se recomienda para produccion.
- Regresion respecto a Stage-2: el entrenamiento Stage-5 con lr 3e-5 y 600 pasos provoca olvido del comportamiento a 4 MP (60,0 % frente a 64,5 %).
- Rendimiento desequilibrado: el grounding de iconos (46,36 %) es mucho peor que el de texto (76,05 %) en la evaluacion a resolucion nativa.
- Dependencia del modelo base: no es un modelo autonomo; requiere cargar Qwen3.5-9B y aplicar el adaptador, lo que complica el despliegue.
- Riesgo de alucinacion de coordenadas: al ser un modelo generativo, puede emitir puntos fuera del bounding box; la metrica del autor exige caida estricta dentro del bbox, sin tolerancia.
- Idiomas y sesgos: no documentados; se desconoce el comportamiento fuera del ingles y los sesgos del base.
- Espejos desactualizados: el autor advierte que los mirrors (GitCode, CSDN) no se actualizan y pueden contener versiones antiguas, incluida una correccion de tokenizer del 5 de diciembre de 2026.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la falta de validacion en produccion y las cifras limitadas a una tarea concreta desaconsejan su uso directo en sistemas criticos.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-orig
- Modelo de produccion (Stage-2): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Sistema en cascada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones nativas (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones a 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio y scorer: https://github.com/gamai-io/cua
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate 1.0.58: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
