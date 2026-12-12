# meforce/CetinLM-1B-Base

## Resumen

CetinLM Base-v1 es un modelo de lenguaje decoder-only de aproximadamente 1.180 millones de parametros, entrenado desde cero por meforce (Meforce Technology) sobre una corpus propio y con un tokenizador propio, CetinTokenizer-v1, de 48.000 entradas de vocabulario. Se trata de un checkpoint en fase de preentrenamiento base: no ha pasado por instruccion, alineamiento ni ajuste conversacional, por lo que su utilidad practica hoy es la de banco de pruebas de preentrenamiento y evaluacion de dinamicas de lenguaje, no la de asistente listo para produccion.

El modelo es relevante por su caracter abierto y verificable: el autor publica metricas de entrenamiento continuas (perdida de validacion, perplejidad, salud de generacion, comportamiento de EOS) en una pagina de investigacion dedicada, en lugar de dejar cifras congeladas en la model card. La instantanea archivada a 5.15B tokens procesados registra una perdida de validacion de 2.496678 y una perplejidad de 12.142, con un corpus congelado de aproximadamente 11.39B tokens unicos.

La ventana de contexto activa es de 2K tokens, un valor reducido frente a los estandares actuales, coherente con la fase temprana del proyecto. La model card declara soporte para 22 idiomas, si bien el entrenamiento y las etiquetas principales se centran en turco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero) |
| Parametros totales | ~1.18B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2K tokens (contexto de entrenamiento Base-v1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, de, fr, es, pt, it, nl, pl, ru, uk, ar, fa, hi, bn, ur, id, vi, th, zh, ja, ko |
| Licencia | other |
| Formato de pesos | no disponible (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de ~1.18B parametros con tokenizador propio de 48K entradas (CetinTokenizer-v1). El entrenamiento se realiza desde cero sobre un corpus congelado de aproximadamente 11.39B tokens unicos; el autor distingue explicitamente entre tamano del corpus y exposicion acumulada de tokens procesados, que en la instantanea publicada alcanza los 5.15B. No se detalla en la informacion disponible la composicion del dataset, la presencia de RLHF/DPO ni innovaciones de atencion o decodificacion.

El proyecto mantiene una telemetria publica de entrenamiento: en la ventana archivada de 4.80B a 5.15B tokens procesados, la perdida de validacion paso de 2.513649 a 2.496678 y la perplejidad de 12.350 a 12.142. En una evaluacion separada de 1.000 generaciones sobre `web-balanced-v1` a 5.00B tokens se registraron 5 casos de bucle (0.500%), ningun bucle severo, una carga de repeticion del 0.020% (20 de 101.597 tokens generados) y 393 paradas por EOS frente a 602 por limite de longitud, con una media de 101.6 tokens generados.

## Capacidades

- Generacion de texto autoregresiva en fase base, sin ajuste de instrucciones.
- Modelo de lenguaje puro: no se declaran capacidades de vision, audio ni multimodalidad en el checkpoint Base-v1.
- Soporte de tool calling / function calling: no disponible en esta fase; la model card indica que el uso de herramientas pertenece a etapas posteriores de post-entrenamiento.
- Razonamiento multi-paso y comportamiento de agente: no disponible; el autor advierte explicitamente que no deben inferirse de la perdida de preentrenamiento.
- Capacidades multilingues: la model card declara 22 idiomas, con turco e ingles como idiomas principales del proyecto.
- Control de frontera EOS: se publican metricas especificas de salud de EOS (P(EOS@end) = 0.3994, top-1 del 45.0% y top-5 del 75.0% en la instantanea archivada).
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Investigacion en preentrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar la relacion entre tokens procesados, perdida de validacion y perplejidad en un regimen de ~1B parametros, con telemetria publica y comparable.
- Evaluacion de tokenizadores: al emplear un tokenizador propio de 48K entradas, permite analizar el impacto del vocabulario en la eficiencia de compresion y en la calidad de generacion frente a tokenizadores estandar.
- Diagnostico de degeneracion generativa: las metricas de bucles y carga de repeticion sobre `web-balanced-v1` lo hacen util para estudiar colapso de repeticion y comportamiento de EOS en modelos pequenos.
- Generacion de texto turco e ingles en tareas de continuacion: adecuado para experimentos de completado de texto y modelado de lenguaje en estos dos idiomas, no para respuestas conversacionales.
- Base para post-entrenamiento propio: investigadores que quieran aplicar SFT o DPO sobre un checkpoint base abierto y de tamano manejable pueden partir de el, asumiendo la ventana de 2K tokens.
- Experimentos de bajo presupuesto de computo: con ~1.18B parametros, es viable en una unica GPU de gama alta para fine-tuning completo o en consumer GPU con tecnicas de memoria eficiente.
- Analisis de sesgos y factibilidad multilingue: la declaracion de 22 idiomas permite medir hasta que punto un corpus predominantemente turco-ingles transfiere capacidad a lenguas como arabe, hindi o japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Las unicas metricas publicadas son de entrenamiento y de salud de generacion:

| Metrica | Valor (instantanea archivada a 5.15B) |
|---|---|
| Tokens procesados | 5.15B |
| Perdida de validacion | 2.496678 |
| Perplejidad | 12.142 |
| P(EOS@end) | 0.3994 |
| EOS top-1 / top-5 | 45.0% / 75.0% |
| Rango mediano de EOS | 2.0 |

| Metrica de generacion (1.000 generaciones, 5.00B) | Valor |
|---|---|
| Incidentes de bucle | 5/1000 (0.500%) |
| Bucles severos | 0/1000 (0.000%) |
| Carga de repeticion | 0.020% (20/101.597 tokens) |
| Paradas por EOS | 393/1000 |
| Paradas por limite de longitud | 602/1000 |
| Tokens generados (media) | 101.6 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2,4 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, en torno a 1,2-1,5 GB; en 4 bits, alrededor de 0,7-1 GB. Cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precision reducida; A100, H100 o L40S para entrenamiento y evaluacion a escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, incluso en fp16 con contexto de 2K.
- Opciones de despliegue: PyTorch nativo (libreria declarada); vLLM, llama.cpp, Ollama o TGI requeririan conversion de pesos a los formatos soportados, cuyo soporte no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles; con 1.18B parametros y contexto de 2K se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| CetinLM Base-v1 | ~1.18B | 2K | other | Preentrenamiento base | Tokenizador propio 48K; metricas de entrenamiento publicas |
| TinyLlama-1.1B | ~1.1B | 2K | Apache 2.0 | Base + chat | Entrenado sobre ~3T tokens; ecosistema amplio |
| OLMo-1B | ~1.2B | 2K | Apache 2.0 | Base + instruct | Corpus y recetas completamente abiertos |
| MobileLLM-1.4B | ~1.4B | 2K | licencia de investigacion | Base | Optimizado para dispositivos |

La comparacion con alternativas de ~1B parametros muestra que CetinLM Base-v1 parte con una exposicion de entrenamiento mucho menor (5.15B tokens procesados frente a cientos de miles de millones o billones en los modelos citados), lo que se refleja en una perplejidad de 12.142 que no es directamente comparable con la de modelos entrenados sobre volumenes muy superiores. Los datos de los modelos alternativos provienen de sus model cards publicas y pueden variar.

## Limitaciones y advertencias

- Modelo en fase base: no sigue instrucciones, no mantiene formato conversacional y no debe usarse como asistente sin post-entrenamiento.
- Ventana de contexto de 2K tokens, insuficiente para documentos largos, RAG con muchos fragmentos o conversaciones extensas.
- Exposicion de entrenamiento limitada (5.15B tokens procesados sobre un corpus de ~11.39B unicos), lo que implica menor cobertura factica y mayor riesgo de alucinacion.
- Riesgo de bucles y repeticion: aunque las metricas publicadas son bajas (0.500% de incidentes de bucle), el autor senala que la sonda de estres greedy es mas dura y no representa la tasa de usuario.
- Idiomas: aunque se declaran 22, el entrenamiento se centra en turco e ingles; el rendimiento en el resto de idiomas no esta documentado y probablemente sea limitado.
- Licencia "other": no se especifican terminos de uso comercial en la informacion disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier despliegue productivo.
- Sin datos publicados de sesgos, seguridad, tool calling, razonamiento o codigo; el autor advierte explicitamente contra inferir estas capacidades de la perdida de preentrenamiento.
- La capa CetinLM Live (voz en tiempo real) usa software de terceros con licencia MIT (Resemble AI Chatterbox Multilingual V3) y no forma parte del checkpoint Base-v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meforce/CetinLM-1B-Base
- Metricas e investigacion en vivo: https://cetinlm.meforcetechnology.com/research
- Sitio web del proyecto: https://cetinlm.meforcetechnology.com/
- Repositorio publico de investigacion (referenciado en la model card): https://github.com/xertxetin/CetinLM
- Logotipo del proyecto: https://raw.githubusercontent.com/xertxetin/CetinLM/refs/heads/main/docs/cetinlm-logo-lq.png
