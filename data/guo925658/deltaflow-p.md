# guo925658/DeltaFlow-P

## Resumen

DeltaFlow-P es un modelo de lenguaje de 110,3 millones de parametros desarrollado por Guangfu Guo y colaboradores, presentado en el articulo "DeltaFlow: Noise-Adaptive Bidirectional Gated Delta Networks for Embedded Language Flows" (AAAI 2027). No es un transformer autoregresivo clasico: se trata de un modelo de difusion de texto basado en flow matching, con un backbone de redes delta con compuertas (gated delta networks) que aplica escaneos bidireccionales en cada capa. El modelo esta pensado para generacion de texto no autoregresiva en entornos embebidos, es decir, con un presupuesto de parametros y computo reducido.

El modelo se entrena sobre OpenWebText durante 4 epocas, lo que equivale a unos 36.000 millones de tokens, y publica pesos con media movil exponencial (EMA) de 110,3 M de parametros. Su relevancia actual radica en explorar una alternativa a la decodificacion autoregresiva token a token: la generacion por difusion permite, en principio, paralelizar pasos de refinamiento y modelar dependencias bidireccionales sin la restriccion causal estricta de los transformers decoder-only.

La ficha se basa exclusivamente en la model card y en los metadatos del repositorio de Hugging Face. El autor no publica informacion sobre idiomas soportados, esquemas de cuantizacion ni resultados de benchmarks mas alla de la perplejidad de generacion y la entropia reportadas en el articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de texto con flow matching; backbone de gated delta networks con escaneo bidireccional (paralelo, forward y backward promediados en cada capa) |
| Parametros totales | 110.275.284 (110,3 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el script de ejemplo genera secuencias de 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

DeltaFlow-P sustituye la atencion de un transformer convencional por capas de gated delta networks con un mecanismo de escaneo bidireccional: en cada capa se ejecutan un escaneo hacia delante y otro hacia atras en paralelo, y sus salidas se promedian. Esta construccion permite modelar contexto en ambas direcciones sin la mascara causal tipica de los modelos autoregresivos, algo coherente con el paradigma de difusion de texto. El proceso generativo se formula como flow matching con un schedule de ruido adaptativo (el titulo del articulo lo describe como "noise-adaptive"), y la inferencia se realiza mediante un solver SDE; la model card cita una configuracion "SDE32" en la tabla del articulo.

El entrenamiento se realizo sobre el dataset Skylion007/openwebtext durante 4 epocas, lo que el autor cifra en 36.000 millones de tokens. Los pesos publicados corresponden a una media movil exponencial (EMA) de los parametros, una practica habitual para estabilizar la calidad del modelo final en entrenamientos con objetivos estocasticos como flow matching. No se documenta en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste posterior, ni la composicion detallada del corpus mas alla del uso de OpenWebText.

## Capacidades

- Generacion de texto no autoregresiva mediante difusion con flow matching, con refinamiento iterativo a traves de un solver SDE.
- Modelado bidireccional del contexto gracias al doble escaneo forward/backward promediado en cada capa.
- Generacion de secuencias de hasta 1024 tokens segun el script de ejemplo publicado por el autor (`--length 1024`).
- Capacidad de muestreo multiple en paralelo (`--num-samples 4` en el script de ejemplo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita; los idiomas soportados figuran como no disponibles.
- No se documenta vision, audio, thinking mode ni otras capacidades multimodales.

## Casos de uso

- Investigacion en modelos de difusion de texto: el modelo sirve como implementacion de referencia de gated delta networks con flow matching para experimentos academicos sobre generacion no autoregresiva, con un tamano manejable de 110 M de parametros.
- Prototipado en entornos con recursos limitados: al caber en una sola GPU de consumo y publicarse en safetensors con licencia MIT, permite montar rapidamente un banco de pruebas de generacion por difusion sin infraestructura dedicada.
- Generacion de borradores de texto cortos: con secuencias de hasta 1024 tokens y muestreo multiple en paralelo, encaja en tareas de produccion de variantes de texto para seleccion posterior.
- Experimentos de decodificacion y scheduling: el solver SDE y el schedule de ruido adaptativo son parametros manipulables, utiles para estudiar el compromiso entre calidad (perplejidad de generacion) y coste computacional en el numero de pasos.
- Fine-tuning academico sobre dominios concretos: el tamano reducido y la licencia permisiva facilitan reentrenar o adaptar el modelo a corpus especificos en laboratorios con pocos recursos.
- Educacion y docencia: como ejemplo ejecutable de una arquitectura hibrida entre modelos de estado recurrente (delta networks) y difusion, resulta adecuado para cursos y talleres sobre arquitecturas alternativas a los transformers.
- Comparacion de paradigmas generativos: permite medir en igualdad de condiciones (mismo corpus OpenWebText) diferencias de perplejidad y diversidad frente a modelos autoregresivos pequenos.

## Benchmarks y rendimiento

La model card unicamente reporta las metricas de generacion del articulo (configuracion SDE32, tabla 1 del paper):

| Metrica | Valor |
|---|---|
| Perplejidad de generacion (Gen.PPL) | 21,228 |
| Entropia | 5,084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,45 GB solo para pesos, mas activaciones y estado del solver; en la practica, menos de 2 GB en la mayoria de configuraciones.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB para pesos, holgadamente por debajo de 1 GB con overhead.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; el autor usa `device="cuda"` en el ejemplo. Para lotes grandes o secuencias de 1024 tokens, una RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el autor proporciona un repositorio propio (`DeltaFlow-Code`) con `scripts/sample.py` y un helper `deltaflow.hub.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un transformer autoregresivo ni publicarse en GGUF.
- Latencia y throughput: no disponibles. Dependen del numero de pasos del solver SDE (la referencia del paper es SDE32, es decir, 32 pasos) y del hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. A modo de contexto cualitativo, se puede situar frente a las siguientes alternativas de la misma categoria (modelos de lenguaje pequenos o de difusion de texto), aunque la comparacion numerica no esta disponible:

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaFlow-P | 110,3 M | no disponible (ejemplo con 1024 tokens) | Difusion + flow matching, gated delta networks | MIT | Hugging Face (0 descargas) |
| GPT-2 small | 124 M | 1024 tokens | Transformer autoregresivo | MIT | Ampliamente disponible |
| Diffusion-LM (Li et al., 2022) | ~ 80-350 M segun variante | no disponible | Difusion discreta | Codigo de investigacion | Repositorio de investigacion |
| SEDD (Lou et al., 2023) | ~ 110-330 M segun variante | no disponible | Difusion de score entropy | MIT / investigacion | Hugging Face y GitHub |

La comparacion de rendimiento entre estos modelos no puede establecerse con los datos disponibles; la unica metrica publicada para DeltaFlow-P es su perplejidad de generacion de 21,228, que no es directamente comparable con perplejidades autoregresivas por diferencias en el protocolo de evaluacion.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.
- No se han publicado evaluaciones de sesgo, toxicidad ni alineacion; al entrenarse sobre OpenWebText (texto web sin filtrar), es previsible que reproduzca sesgos presentes en ese corpus.
- Riesgo de alucinacion no cuantificado; la generacion por difusion con 32 pasos SDE puede producir texto incoherente en secuencias largas, y no se documenta comportamiento mas alla de 1024 tokens.
- Idiomas soportados no declarados; no hay garantia de calidad fuera del ingles, idioma dominante en OpenWebText.
- La licencia MIT permite uso comercial, pero el modelo no incluye garantias ni documentacion sobre cumplimiento normativo; el usuario asume el riesgo.
- No hay soporte documentado para tool calling, agentes ni integraciones con servidores de inferencia estandar (vLLM, TGI, Ollama), lo que limita su uso en pipelines de produccion convencionales.
- El articulo esta fechado en AAAI 2027 y el modelo se creo en diciembre de 2026 segun los metadatos; conviene verificar la disponibilidad del paper y del codigo antes de basar trabajo en el.
- La licencia MIT del modelo no cubre necesariamente los datos de entrenamiento (OpenWebText), cuyo uso comercial puede estar sujeto a condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guo925658/DeltaFlow-P
- Codigo: https://github.com/KwongFuk/DeltaFlow-Code
- Pagina del proyecto: https://kwongfuk.github.io/DeltaFlow-Code/
- Dataset de entrenamiento: https://huggingface.co/datasets/Skylion007/openwebtext
