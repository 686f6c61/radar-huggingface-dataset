# ItsnotAilabs/Sovereign-EIP4907-Entitlement-v1

## Resumen

Sovereign-EIP4907-Entitlement-v1 es un modelo PyTorch de extraccion de caracteristicas (feature extraction) publicado por ItsnotAilabs (Dallas, Texas) bajo licencia Apache 2.0. Segun su model card, esta orientado a la gestion de licencias Web3 y SaaS empresarial, concretamente al "leasing" dinamico de licencias B2B, la liquidacion temporal de derechos de uso (entitlement clearing) y el reparto de ingresos entre creadores, con integracion declarada en RevenueCat.

El modelo es de un tamano muy reducido: 1.436.552 elementos en el state dict, de los cuales 796.552 son parametros entrenables y 640.000 corresponden al buffer constante de codificacion posicional. El checkpoint ocupa 5,5 MB y el repositorio completo 0,1 GB. Se entrenó con AdamW durante 10 epocas sobre datasets de dominio segun la informacion del autor.

Su relevancia es limitada fuera de ese nicho: no es un modelo generativo de lenguaje, sino un transformer de auto-atencion multi-cabeza orientado a tareas de extraccion de caracteristicas y calculo de metricas de dominio. La model card incluye una formulacion matematica de coste (Base/720 * 1,15 * delta t) y metricas empiricas declaradas por el autor, sin publicacion de benchmarks estandar comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con auto-atencion multi-cabeza (multi-head self-attention) |
| Parametros totales | 1.436.552 elementos de state dict (796.552 entrenables + 640.000 de codificacion posicional) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de auto-atencion multi-cabeza, segun los tags del repositorio y la model card. El autor desglosa explicitamente los parametros aprendidos (796.552, con requires_grad=True) frente al buffer constante de codificacion posicional (640.000 elementos en pos_encoder.pe), lo que da el total de 1.436.552 elementos del state dict. El checkpoint pesa 5,5 MB.

El entrenamiento se realizo con el optimizador AdamW durante 10 epocas sobre "domain datasets", sin que la informacion proporcionada detalle el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF o DPO. La model card afirma una coincidencia estricta del state dict del 100% y cero parametros "dummy", asi como metodos internos que calculan metricas de dominio sin cadenas de fallback arbitrarias. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de caracteristicas (feature extraction) sobre entradas de dominio, segun el pipeline_tag declarado.
- Calculo de metricas de dominio para licenciamiento: coste basado en la formulacion Cost = (Base/720 * 1,15) * delta t.
- Soporte declarado para leasing dinamico de licencias B2B y liquidacion temporal de derechos (entitlement clearing).
- Reparto de ingresos entre creadores (creator revshare splits) segun la model card.
- Integracion declarada con RevenueCat para sincronizacion de entitlements.
- Generacion de "pasaportes" programables de arrendamiento de software.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento general, codigo, matematicas, vision ni audio.
- Capacidad multilingue: solo ingles.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Gestion de entitlements en SaaS: el modelo puede procesar el estado de suscripcion de un cliente y calcular el derecho de uso vigente, integrandose con RevenueCat para sincronizar permisos entre plataformas.
- Facturacion por tiempo de uso: la formulacion de coste incluida permite calcular cargos proporcionales al intervalo de uso (delta t) en modelos de leasing de software B2B.
- Reparto de ingresos entre creadores: aplicable a marketplaces de software o contenido donde varios creadores participan en un mismo producto y necesitan splits programables.
- Pasaportes de licencia programables: emision y verificacion de credenciales de arrendamiento de software en entornos Web3, usando el modelo como extractor de caracteristicas sobre los metadatos de la licencia.
- Clearing temporal de derechos: liquidacion de derechos de uso con caducidad, adecuado para licencias de corta duracion o pruebas de producto.
- Validacion de estado de licencia en pipelines internos: dado su tamano (5,5 MB) y su latencia declarada de 1,034 ms, puede ejecutarse como paso de validacion en flujos de aprovisionamiento sin coste apreciable de infraestructura.
- Extraccion de caracteristicas para clasificacion de registros de entitlement: util como componente previo a un clasificador o motor de reglas en sistemas de gestion de licencias.

## Benchmarks y rendimiento

La model card incluye metricas empiricas declaradas por el autor, no benchmarks estandar comparables con otros modelos:

| Metrica | Valor medido (segun el autor) |
|---|---|
| Perdida de validacion (MSE) | 0,00835 |
| Precision / exactitud empirica | 0,9999 |
| Latencia de inferencia | 1,034 ms |
| Coincidencia estricta del state dict | 100% PASS |
| Parametros dummy | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (checkpoint de 5,5 MB y 1,4 millones de elementos), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o CPU es viable.
- Cabe en GPU consumer: si, en todas las gamas, incluida GTX 1050 o inferiores.
- Opciones de despliegue: PyTorch nativo (la model card muestra un ejemplo con un agente propio, SovereignEIP4907EntitlementAgent). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de inferencia declarada de 1,034 ms; no se proporciona throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (transformers de extraccion de caracteristicas orientados a licenciamiento Web3/SaaS). Los modelos de extraccion de caracteristicas habituales (por ejemplo, familia BERT) tienen ordenes de magnitud mas parametros y proposito general, pero no se dispone de datos para una comparacion rigurosa en esta ficha.

## Limitaciones y advertencias

- El modelo es de proposito muy especifico (licenciamiento Web3/SaaS) y no es un modelo de lenguaje general: no genera texto libre ni razona sobre lenguaje natural.
- Solo soporta ingles.
- No se documenta la longitud de contexto, lo que impide evaluar su comportamiento en entradas largas.
- Las metricas de rendimiento (precision 0,9999, MSE 0,00835) son declaradas por el autor sin validacion externa ni conjuntos de evaluacion publicos; deben tratarse con cautela.
- Riesgo de sobreajuste a los "domain datasets" de entrenamiento, dado el reducido tamano del modelo y las 10 epocas con AdamW.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de producir metricas de dominio incorrectas si las entradas se salen de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- El repositorio tiene solo 29 descargas y 1 like, lo que indica escasa validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-09-11) es posterior a la fecha actual de referencia habitual, lo que conviene verificar en la pagina del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ItsnotAilabs/Sovereign-EIP4907-Entitlement-v1
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
