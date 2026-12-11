# guo925658/DeltaFlow-A

## Resumen

DeltaFlow-A es un modelo de generacion de texto de 110,3 millones de parametros desarrollado por Guangfu Guo y colaboradores, presentado en el articulo "DeltaFlow: Noise-Adaptive Bidirectional Gated Delta Networks for Embedded Language Flows" (AAAI 2027). A diferencia de los transformers autoregresivos convencionales, el modelo se enmarca en el paradigma de los modelos de difusion para lenguaje, concretamente mediante flow matching, y sustituye la atencion por capas gated DeltaNet con direccion de escaneo alternada entre capas.

El modelo esta entrenado sobre OpenWebText durante 4 epocas, lo que equivale a unos 36 mil millones de tokens, y se distribuye con pesos EMA (media movil exponencial) de 110,3 millones de parametros. Su interes reside en que explora una arquitectura hibrida poco comun (redes Delta con compuertas combinadas con flujos de difusion) a una escala pequena, lo que lo hace adecuado para investigacion y experimentacion mas que para produccion.

Por su tamano y su naturaleza experimental, DeltaFlow-A es relevante para quienes investigan alternativas a la atencion cuadratica y a la generacion autoregresiva, no como sustituto de modelos de proposito general. La licencia MIT facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet bidireccional con flow matching (difusion para lenguaje) |
| Parametros totales | 110.275.284 (110,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre OpenWebText, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

DeltaFlow-A emplea una arquitectura de red Delta con compuertas (gated DeltaNet) en la que la direccion de escaneo se alterna entre capas (scan alternado). En lugar de la generacion autoregresiva token a token, el modelo se entrena como un flujo de difusion (flow matching) adaptado al ruido, lo que permite generar secuencias de forma bidireccional. Esta combinacion busca mitigar las limitaciones de la atencion cuadratica clasica y del sesgo unidireccional de los transformers causales.

El entrenamiento se realizo sobre el dataset Skylion007/openwebtext durante 4 epocas, lo que supone aproximadamente 36 mil millones de tokens procesados. Los pesos distribuidos corresponden a una media movil exponencial (EMA) de 110,3 millones de parametros. La model card reporta valores de perplejidad generativa y entropia bajo muestreo SDE con 32 pasos (Gen.PPL 24,724 / entropia 5,149, segun la Tabla 1 del articulo). No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto no autoregresiva mediante muestreo por difusion (flow matching) con decodificacion SDE.
- Generacion bidireccional de secuencias gracias al escaneo alternado entre capas.
- Modelado de lenguaje a escala reducida (110 M de parametros), orientado a investigacion.
- Entrenamiento sobre corpus en ingles (OpenWebText); capacidades multilingues no documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en arquitecturas alternativas a la atencion: el modelo sirve como banco de pruebas para estudiar redes gated DeltaNet frente a transformers clasicos en tareas de modelado de lenguaje.
- Experimentacion con modelos de difusion para texto: permite reproducir y extender los resultados del articulo DeltaFlow con pesos publicos y codigo asociado.
- Generacion de texto controlada en entornos de laboratorio: util para comparar la calidad y diversidad de muestras frente a modelos autoregresivos de tamano similar.
- Docencia y formacion: su reducido tamano (110 M de parametros, repo de 0,4 GB) facilita su ejecucion en entornos academicos con recursos limitados.
- Estudio de la perplejidad y entropia en muestreo SDE: los valores reportados (Gen.PPL 24,724 / entropia 5,149) permiten replicar analisis de calibracion.
- Prototipado de pipelines de generacion basados en flow matching antes de escalar a modelos mayores.
- Analisis de sesgos y comportamiento en corpus OpenWebText: util para estudiar como se reflejan sesgos del corpus en un modelo de difusion pequeno.

## Benchmarks y rendimiento

La model card unicamente reporta metricas de generacion bajo muestreo SDE con 32 pasos, segun la Tabla 1 del articulo:

| Metrica | Valor |
|---|---|
| Gen.PPL (SDE, 32 pasos) | 24,724 |
| Entropia (SDE, 32 pasos) | 5,149 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (110 M de parametros en fp32 ocupan aproximadamente 0,44 GB; en fp16 unos 0,22 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como GTX 1650, RTX 3060 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia de baja exigencia.
- Opciones de despliegue: el codigo oficial (repositorio DeltaFlow-Code) mediante `scripts/sample.py` y la API `deltaflow.hub.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; dependen del numero de pasos de muestreo SDE (32 pasos en la configuracion reportada).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con modelos de la misma categoria (modelos de difusion para lenguaje o redes Delta de escala similar). Como referencia de escala, un transformer autoregresivo de ~110 M de parametros (por ejemplo, GPT-2 small, 124 M) comparte orden de magnitud, pero no se han publicado comparaciones directas en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Paradigma |
|---|---|---|---|---|
| DeltaFlow-A | 110,3 M | no disponible | MIT | Difusion / flow matching con gated DeltaNet |
| GPT-2 small | 124 M | 1024 | MIT | Transformer autoregresivo |
| Comparativas adicionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion a escala reducida (110 M de parametros); su calidad de generacion no es comparable a la de modelos de proposito general de mayor tamano.
- Entrenado exclusivamente sobre OpenWebText, corpus predominantemente en ingles; el rendimiento en castellano y otros idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion y de reproduccion de sesgos presentes en OpenWebText, sin que se documenten mitigaciones (RLHF/DPO no confirmados).
- Longitud de contexto no especificada; no se garantiza el manejo de secuencias largas.
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales.
- El muestreo requiere multiples pasos SDE (32 en la configuracion reportada), lo que incrementa el coste de inferencia frente a una decodificacion autoregresiva de un solo paso por token.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un uso en produccion.
- Fecha de publicacion en el hub (2026) y articulo en AAAI 2027: verificar la vigencia y posibles actualizaciones del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/guo925658/DeltaFlow-A
- Codigo: https://github.com/KwongFuk/DeltaFlow-Code
- Pagina del proyecto: https://kwongfuk.github.io/DeltaFlow-Code/
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Articulo (referencia bibliografica): Guo, G. et al. "DeltaFlow: Noise-Adaptive Bidirectional Gated Delta Networks for Embedded Language Flows", AAAI 2027.
