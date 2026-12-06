# Aobangaming/lightning-105m

## Resumen

Lightning-105m es un modelo de lenguaje autoregresivo de pequeno tamano (105.357.312 parametros) desarrollado por AobanZ bajo el identificador Aobangaming. Se trata de la version ampliada de Lightning-60m y se presenta como un transformer causal denso pensado para generacion de texto en ingles, experimentacion e investigacion. Su arquitectura sigue el esquema clasico de transformer decoder-only con 12 capas, 512 dimensiones de estado oculto y 8 cabezas de atencion, apoyandose en FlashAttention y AdamW para el entrenamiento.

El modelo se entrena sobre el dataset completo BookSum (kmfoda/booksum), una coleccion de resumenes y textos narrativos de aproximadamente 300 MB, lo que orienta su uso hacia la continuacion de texto y la generacion de narrativa breve. No incorpora tecnicas de alineacion como RLHF o DPO, y su model card declara explicitamente que no esta pensado para trabajo pesado, asesoramiento profesional ni usos fuera del ambito del texto conversacional en ingles.

Su relevancia actual es limitada pero clara: sirve como banco de pruebas de bajo coste para estudiar arquitecturas transformer pequenas, hacer fine-tuning en dominios narrativos y desplegar prototipos en hardware muy modesto (el propio autor lo entreno en una RTX 3050 de 6 GB). Con licencia MIT y pesos en safetensors, es facil de integrar en pipelines de transformers, aunque requiere `trust_remote_code` por su codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal denso (12 capas, d_model 512, 8 cabezas de 64 dim) |
| Parametros totales | 105.357.312 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 230 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP32/FP16; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo personalizado `modeling_lightning.py`) |

## Arquitectura y entrenamiento

Lightning-105m es un transformer causal de 12 capas con normalizacion previa a cada subcapa (pre-layer norm), atencion escalada producto punto causal y una red feed-forward con expansion 4x y activacion GELU. Emplea codificacion posicional sinusoidal, embeddings de entrada y salida no atados (untied) y un vocabulario de aproximadamente 65.830 tokens con longitud de secuencia de 230. La implementacion usa FlashAttention/SDPA junto con atencion multi-cabeza (MHA) clasica, y el entrenamiento se realizo con AdamW, precision FP32, learning rate 5e-4 y batch size 24.

El entrenamiento se llevo a cabo sobre el dataset completo BookSum durante 5 epocas, con una perdida media que descendio de 4,937 a 3,046 y una perplejidad que paso de 139,38 a 21,02. El autor indica que no se aplicaron fases de fine-tuning adicionales por problemas de memoria, y que todo el proceso se ejecuto en una unica RTX 3050 de 6 GB durante aproximadamente 6 horas (unas 0,17 kg de CO2e). No se documentan tecnicas de alineacion como RLHF, DPO o decodificacion especulativa; la generacion se realiza con muestreo top-k/top-p, penalizacion de repeticion y temperatura configurables.

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de prompts, parrafos narrativos y respuestas conversacionales breves.
- Generacion de historias y narrativa: el entrenamiento sobre BookSum favorece la produccion de texto con estructura de relato.
- Conversacion de un solo turno o multi-turno corto: la model card lo etiqueta como conversacional y generativo.
- Finalizacion y continuacion de texto: util como modelo base para tareas de completion y resumen extractivo sencillo.
- Fine-tuning en dominios narrativos o de resumen: pensado explicitamente para adaptarse a nuevos textos.
- Capacidades multilingues: no disponibles; solo ingles.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de generacion narrativa: dada su ventana de 230 tokens y su entrenamiento en BookSum, permite generar continuaciones de relatos cortos en local y validar rapidamente ideas de producto antes de escalar a modelos mayores.
- Banco de pruebas de arquitecturas transformer pequenas: investigadores pueden reproducir el entrenamiento (12 capas, d_model 512) en una GPU de consumo y estudiar el efecto de hiperparametros como learning rate o batch size.
- Fine-tuning para asistentes de escritura creativa: el modelo puede adaptarse con un dataset propio de cuentos o guiones para generar borradores de parrafos, dado su bajo coste de entrenamiento.
- Generacion de resumenes de tramas: al haberse entrenado sobre BookSum, es adecuado para experimentar con resumenes de capitulos o sinopsis breves, siempre con revision humana.
- Educacion y docencia: sirve para ilustrar en clase como funciona un transformer causal completo (atencion, layer norm, embeddings no atados) sin necesidad de infraestructura costosa.
- Pruebas de integracion en pipelines de transformers: util para validar codigo de inferencia con `trust_remote_code`, tokenizador personalizado y decodificacion con top-k/top-p antes de migrar a modelos de produccion.
- Experimentos de cuantizacion y despliegue ligero: con 105 M de parametros cabe en CPU y GPUs integradas, lo que permite probar estrategias de despliegue en entornos con recursos minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de entrenamiento:

| Epoca | Perdida media | Perplejidad |
|---|---|---|
| 1 | 4,937238495 | 139,384826660 |
| 2 | 4,020790739 | 55,745159149 |
| 3 | 3,596491258 | 36,470046997 |
| 4 | 3,274661109 | 26,434265137 |
| 5 | 3,045641310 | 21,023511887 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,42 GB solo para pesos (105 M x 4 bytes); en FP16, unos 0,21 GB. Con overhead de activaciones y tokenizador, menos de 1 GB en cualquier caso.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor lo entreno en una RTX 3050 de 6 GB. Funciona tambien en GTX 1650, RTX 2060, T4 o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas e integradas, y en CPU con memoria RAM de 2 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp sin conversion previa.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lightning-105m | 105 M | 230 tokens | MIT | Hugging Face, transformers con codigo custom | Entrenado en BookSum, solo ingles |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face, transformers nativo | Referencia clasica de transformers pequenos, mas contexto |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face, transformers, GGUF | Entrenado en corpus web a gran escala, mejor calidad general |
| Pythia-160m | 160 M | 2.048 tokens | Apache 2.0 | Hugging Face, transformers nativo | Suite de investigacion con checkpoints intermedios |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa con Lightning-105m.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (230 tokens), lo que limita tareas que requieran contexto largo o conversaciones multi-turno extensas.
- Entrenamiento exclusivo en BookSum: el modelo puede reproducir sesgos y estilos del corpus narrativo y no esta alineado con instrucciones ni valores de seguridad.
- Riesgo alto de alucinacion, repeticion y texto incoherente; la propia model card advierte de salidas incompletas, inexactas o no relacionadas con el prompt.
- Solo procesa ingles; no soporta otros idiomas ni tareas fuera del texto conversacional (la model card excluye explicitamente robótica u otros dominios).
- No recomendado para asesoramiento profesional, escritura real ni trabajo pesado; el autor sugiere anadir guardrails y supervisar las salidas.
- Requiere `trust_remote_code=True` y cargar codigo personalizado (`modeling_lightning.py`), lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Licencia MIT permite uso comercial, pero la falta de alineacion y de evaluaciones de seguridad hace desaconsejable su uso directo en productos orientados a usuarios sin filtros adicionales.
- No se publican evaluaciones de sesgo, toxicidad ni robustez; el modelo no ha pasado por RLHF ni DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aobangaming/lightning-105m
- Modelo base Lightning-30m-ft: https://huggingface.co/Aobangaming/lightning-30m-ft
- Modelo base Lightning-60m: https://huggingface.co/Aobangaming/lightning-60m
- Dataset BookSum: https://huggingface.co/datasets/kmfoda/booksum
- Web del autor: https://aobanweb.com
- Paper de impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
