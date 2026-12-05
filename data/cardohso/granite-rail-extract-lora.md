# cardohso/granite-rail-extract-lora

## Resumen

Granite-rail-extract-lora es un conjunto de adaptadores LoRA publicados por el usuario cardohso sobre el modelo base ibm-granite/granite-4.2-3b de IBM. Su funcion es extraer requisitos medibles de fragmentos de las Especificaciones Tecnicas de Interoperabilidad (TSI) ferroviarias de la Union Europea, devolviendo un JSON estructurado en el que cada requisito incluye parametro, comparador, valor o rango, unidad, condiciones y una cita literal del texto fuente. El modelo resuelve el problema de convertir prosa regulatoria densa en datos estructurados y verificables, una tarea de extraccion de informacion con estructura fija.

Los adaptadores se crearon como artefacto de investigacion para una comparacion pre-registrada entre fine-tuning y prompting, y no como herramienta de cumplimiento normativo. El repositorio incluye tres semillas (C2-s1, C2-s2, C2-s3) con hashes SHA-256 verificables, y los resultados publicados promedian las tres. El modelo base es un transformer de 3.000 millones de parametros con licencia Apache 2.0, y los adaptadores anaden 10,5 millones de parametros entrenables sobre las proyecciones de atencion.

La relevancia actual reside en que demuestra, con intervalos de confianza bootstrap, que un adaptador LoRA de bajo coste (24-29 minutos de entrenamiento en una T4) supera de forma clara al prompting del mismo modelo base en extraccion estructurada (+0,298 de F1) y se situa a la par de un modelo API propietario. El contexto y los datos de entrenamiento son limitados, y el propio autor advierte de que las etiquetas fueron generadas por LLM sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (base: ibm-granite/granite-4.2-3b) |
| Parametros totales | 10,5 M entrenables en el adaptador (base de 3.000 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | fp16 en entrenamiento; evaluado tambien en 4-bit NF4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors por semilla) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre las proyecciones q_proj, k_proj, v_proj y o_proj del modelo base granite-4.2-3b, lo que resulta en 10,5 millones de parametros entrenables. El entrenamiento uso AdamW con learning rate 1e-4, 10% de warm-up lineal, 4 epocas, batch size 4 y precision fp16. Cada semilla se entreno en una unica GPU Tesla T4 durante aproximadamente 24-29 minutos, con un pico de 11,6 GB de memoria. La configuracion C2 fue seleccionada como la mejor de 8 probadas sobre validacion.

El corpus de entrenamiento consta de 250 pasajes procedentes de 7 TSI y de la Directiva de Interoperabilidad; la TSI INF se reservo como conjunto de test fuera de dominio. El adaptador espera la instruccion de entrenamiento (prompt v1) y la plantilla de chat del modelo base con el modo de razonamiento desactivado (etiquetas think desactivadas). Las predicciones de referencia se generaron con decodificacion greedy en fp16, con un maximo de 2.048 tokens nuevos.

## Capacidades

- Extraccion de informacion estructurada: convierte pasajes regulatorios en JSON con campos de parametro, comparador, valor o rango, unidad, condiciones y cita literal.
- Salida con esquema fijo, compatible con decodificacion restringida por esquema (schema-constrained decoding), que mejora el F1 de 0,690 a 0,726.
- Procesamiento de texto tecnico y regulatorio en ingles.
- Generacion de citas verbatim para trazabilidad de cada requisito extraido.
- No dispone de tool calling ni de capacidades de agente documentadas.
- No dispone de capacidades multimodales (vision o audio) documentadas.
- Capacidad multilingue limitada al ingles.
- Modo de razonamiento desactivado por requisito del adaptador.

## Casos de uso

- Auditoria interna de documentacion ferroviaria: el modelo extrae requisitos medibles de pasajes TSI y los devuelve como JSON, lo que permite a un equipo de ingenieria de cumplimiento revisar parametros, comparadores y valores de forma sistematica en lugar de leer prosa regulatoria manualmente.
- Construccion de bases de datos de requisitos normativos: los campos estructurados (parametro, comparador, unidad, condiciones) se pueden cargar directamente en una base de datos relacional para consultas y comparaciones entre distintas TSI.
- Investigacion sobre fine-tuning frente a prompting: el repositorio incluye codigo, datos, predicciones y el informe completo, lo que lo convierte en un caso reproducible para estudiar el impacto de LoRA en tareas de extraccion con esquema fijo.
- Prototipado de pipelines de extraccion en entornos con GPU de gama media: al entrenar en una T4 con 11,6 GB de pico, el flujo completo es replicable en hardware asequible.
- Verificacion de citas en revision documental: la cita literal incluida en cada requisito permite a un revisor humano localizar el fragmento fuente y contrastar la extraccion, lo que reduce el tiempo de revision.
- Evaluacion de decodificacion restringida: el modelo sirve como banco de pruebas para medir la mejora de F1 al aplicar decodificacion con esquema sobre un modelo pequeno con adaptador.
- Generacion de conjuntos de datos etiquetados de partida: las predicciones del adaptador pueden usarse como pre-etiquetado para revision humana posterior en corpus regulatorios similares.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test principal (70 pasajes), F1 micro por campo con intervalo de confianza bootstrap del 95%:

| Sistema | F1 |
|---|---|
| Estos adaptadores, sin restricciones, media de 3 semillas | 0,690 [0,562, 0,802] |
| Los mismos, con decodificacion restringida por esquema | 0,726 [0,621, 0,809] |
| Mismo modelo base, mejor prompt, sin adaptador | 0,392 [0,265, 0,502] |
| gemini-3.5-flash-lite, con esquema impuesto | 0,592 [0,416, 0,753] |
| Expresiones regulares | 0,347 [0,224, 0,463] |

- Frente al prompting del mismo modelo base: +0,298 [+0,147, +0,443].
- Frente al modelo API: los dos no se pueden distinguir estadisticamente.
- Sobre la TSI INF reservada (30 pasajes): F1 de 0,455 [0,180, 0,788], y la mejora frente a prompting no es clara.
- Con cuantizacion 4-bit NF4: el F1 de test cae a 0,534.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere el modelo base de 3.000 M de parametros; en fp16 se estiman alrededor de 6-7 GB solo para pesos, mas memoria para el contexto y la cache KV. El entrenamiento del adaptador registro un pico de 11,6 GB en una T4.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento y la evaluacion), asi como cualquier GPU con al menos 12-16 GB de VRAM para fp16.
- Compatibilidad con GPU de consumo: es probable que quepa en tarjetas de consumo con 12 GB o mas en fp16, y con cuantizacion 4-bit NF4 en tarjetas de 8 GB, aunque la cuantizacion reduce el F1 a 0,534.
- Opciones de despliegue: transformers con peft (flujo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion uso decodificacion greedy en fp16 con un maximo de 2.048 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test 70 pasajes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-rail-extract-lora (este) | 10,5 M adaptador sobre 3.000 M base | no disponible | 0,690 sin restriccion / 0,726 con esquema | apache-2.0 | Hugging Face |
| granite-4.2-3b sin adaptador (mejor prompt) | 3.000 M | no disponible | 0,392 | no disponible | Hugging Face |
| gemini-3.5-flash-lite | no disponible | no disponible | 0,592 con esquema impuesto | propietaria | API |
| Expresiones regulares (baseline) | no aplica | no aplica | 0,347 | no aplica | no aplica |

## Limitaciones y advertencias

- Todas las etiquetas fueron generadas por LLM (Claude Sonnet 5.5 y Opus 5.5) y nunca fueron revisadas por un humano; las puntuaciones miden la concordancia con esas etiquetas, no con una verdad de referencia verificada.
- El conjunto de datos es pequeno: 250 pasajes de entrenamiento, 70 de test y 30 reservados.
- El texto es exclusivamente en ingles.
- Los adaptadores fallan mas en el campo de condiciones que en cualquier otro.
- En la TSI INF reservada el rendimiento cae a 0,455 y la mejora frente a prompting no es concluyente.
- La cuantizacion 4-bit NF4 degrada el F1 de test a 0,534.
- Los textos consolidados de EUR-Lex no tienen efecto legal y nada de lo producido por el modelo constituye asesoramiento juridico.
- Es un artefacto de investigacion, no una herramienta de cumplimiento: no debe usarse para decidir si algo cumple una normativa.
- El adaptador exige la instruccion de entrenamiento (prompt v1) y la plantilla de chat con el razonamiento desactivado; usarlo con otras instrucciones puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cardohso/granite-rail-extract-lora
- Repositorio con codigo, datos, predicciones e informe: https://github.com/cardohso/rail-extract-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Fuente de los textos: EUR-Lex (https://eur-lex.europa.eu), reutilizados bajo la Decision 2011/833/EU
