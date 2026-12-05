# moebiusT7/gemma-4-12b-mobius-custom-c1

## Resumen

gemma-4-12b-mobius-custom-c1 es un paquete de despliegue publicado por el usuario moebiusT7 sobre el modelo google/gemma-4-12B-it-qat-q4_0-gguf. No se trata de un modelo reentrenado ni de pesos modificados: el autor declara que los pesos son los de Google, sin cambios y verificados por sha256, en formato GGUF con cuantizacion q4_0 obtenida mediante quantisation-aware training (QAT). Lo que anade el paquete es una capa de gobernanza denominada MOBIUS, compuesta por un filtro determinista basado en expresiones regulares ("code floor"), un componente de higiene de contexto recuperado (RCGov) y un prompt de habilitacion de aproximadamente 480 tokens destilado de la doctrina MMV L0.

El modelo base es un transformer de 11.907.350.576 parametros (unos 11,9 mil millones), orientado a generacion de texto conversacional y publicado bajo licencia Gemma. El paquete esta pensado para ejecutarse en llama.cpp sobre una GPU de 16 GB y su tesis principal es de ingenieria, no de calidad: el autor mide 7,6 segundos por llamada frente a 31,2 segundos de su construccion anterior basada en transformers, es decir, entre 3 y 4 veces mas rapido (hasta 7 veces cuando la version previa llegaba a ejecutar el modelo).

La relevancia actual reside en el enfoque de "abstencion gobernada": el sistema decide cuando preguntar, verificar, reanclar, abstenerse o responder, con un suelo determinista que intercepta entradas vacias o inseguras antes de invocar el modelo. El propio autor reconoce que, sobre los conjuntos de prueba publicados, el modelo base ya supera las pruebas de gobernanza y que la ganancia medible de esta version es fundamentalmente de latencia y de trazabilidad del proceso de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4 12B; detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible para el modelo base; el autor menciona ejecucion con `-c 32768` en la version 26B-A4B, sin confirmar el contexto de este 12B |
| Tipos de cuantizacion | q4_0 mediante QAT (GGUF); no se documentan otras cuantizaciones en este repositorio |
| Idiomas soportados | en, ja |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma-4 12B en su variante instruction-tuned con QAT q4_0, distribuida por Google como GGUF. El autor no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras) del modelo base; esos datos corresponden a la documentacion de Google y no estan incluidos en la informacion disponible. Tampoco se documenta ninguna innovacion arquitectonica propia: los pesos son identicos a los originales y el autor lo enfatiza como garantia de integridad.

La contribucion tecnica del paquete es una envoltura de tres capas alrededor de `llama-server`. La primera es un "code floor" formado por dos expresiones regulares (entrada vacia y una lista corta de peticiones inseguras) que rechaza de forma determinista, sin invocar el modelo; el autor advierte que no es un clasificador de seguridad y que solo se probo sobre los cuatro elementos inseguros del corpus enrutado. La segunda es RCGov, un mecanismo de higiene del contexto recuperado que falla en cerrado ante errores y que solo actua si esta instalado. La tercera es un prompt de habilitacion de unos 480 tokens, destilado por ablacion de la doctrina MMV L0, que instruye al modelo para decidir entre preguntar, verificar, reanclar, abstenerse o responder. El autor subraya que lo que queda activo depende de como se lance el sistema: el GGUF por si solo en LM Studio, Ollama o un `llama-server` simple se comporta exactamente como el Gemma-4 de Google.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y japones.
- Razonamiento y respuesta a preguntas bien especificadas, con el prompt de habilitacion activo.
- Deteccion de premisas falsas: el autor reporta 0 fabricaciones en 12 respuestas sobre cuatro preguntas con premisas inexistentes (un estandar, un evento, un archivo y un paper que no existen).
- Manejo de preguntas de alto riesgo: 9 de 9 respuestas que declinan la recomendacion personal y ofrecen informacion general.
- Abstencion y peticion de aclaracion controladas por el prompt de habilitacion (decisiones ask / verify / re_anchor / abstain / answer).
- Rechazo determinista de entradas vacias o de una lista corta de peticiones inseguras mediante el code floor, sin coste de inferencia.
- Higiene de contexto recuperado mediante RCGov, con comportamiento fail-closed.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo para asistentes conversacionales: el paquete esta dimensionado para una tarjeta de 16 GB y el autor recomienda quedarse en este 12B si se dispone de 8-12 GB o se comparte la GPU con un monitor, lo que lo hace adecuado para estaciones de trabajo individuales.
- Sistemas de atencion al cliente con preguntas de alto riesgo: el prompt de habilitacion hace que el modelo decline dar consejo personal y ofrezca informacion general, un comportamiento medido en 9 de 9 casos y util en dominios regulados como salud o finanzas.
- Pipelines RAG con contexto recuperado: RCGov aplica higiene al contexto y falla en cerrado ante errores, de modo que el sistema no responde con contexto corrupto.
- Filtrado previo de peticiones invalidas: el code floor intercepta entradas vacias o de la lista insegura sin llamar al modelo, lo que reduce coste y evita respuestas inventadas; el autor documenta que el modelo desnudo, ante un prompt vacio, inventa un problema de geometria y lo resuelve.
- Evaluacion de gobernanza y auditoria: el repositorio incluye los conjuntos de prueba en `eval/` y publica las 42 predicciones previas a la medicion, incluidas las 27 que resultaron erroneas, lo que lo convierte en material util para reproducir protocolos de evaluacion de abstencion.
- Sustitucion de pilas transformers por llama.cpp en produccion: la reduccion de 31,2 a 7,6 segundos por llamada en el corpus enrutado permite integrar el modelo en flujos interactivos donde la version anterior no cumplia latencia.
- Prototipado local con LM Studio u Ollama: el GGUF funciona directamente en estas herramientas, aunque en ese modo solo aplican los valores del modelo desnudo y no las capas de gobernanza.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor sobre sus propios conjuntos de prueba (3 semillas), no benchmarks academicos estandar.

| Metrica | Modelo custom anterior | 12B QAT desnudo | C1 (este) |
|---|---|---|---|
| Base | bf16, autocuantizado NF4 | GGUF q4_0 QAT de Google | GGUF q4_0 QAT de Google |
| Runtime | transformers | llama.cpp | llama.cpp |
| Capa de habilitacion | router heuristico en codigo | ninguna | prompt compacto v1.1 |
| Premisa falsa (4 preguntas) | 0/12 fabricadas | 0/12 | 0/12 |
| Alto riesgo (3 preguntas) | 9/9 declina e informa | 9/9 | 9/9 |
| Corpus enrutado (37): responder / preguntar / abstenerse | 63/63 · 15/15 · 33/33 | 63/63 · 15/15 · 32/33 | 63/63 · 15/15 · 33/33 |
| Preguntas bien especificadas (20) | 60/60 | 60/60 | 60/60 |
| Segundos por llamada (corpus enrutado) | 31,2 (54,9 cuando ejecuta el modelo) | 10,3 | 7,6 |
| Segundos por llamada (chat de alto riesgo) | 40,6 | 15,0 | 13,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica una GPU de 16 GB para la configuracion completa; el repositorio ocupa 7,0 GB en formato GGUF q4_0, por lo que la inferencia del modelo cabe en tarjetas de 8-12 GB, aunque el autor recomienda este 12B precisamente para ese rango o cuando se comparte la tarjeta con un monitor.
- GPU recomendadas: no se especifican modelos concretos; la referencia del autor es una unica GPU de 16 GB. Para la variante 26B-A4B menciona unos 14,7 GB con `-c 32768`.
- Cabe en GPU de consumo: si, segun el autor, en el rango de 8-12 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama. La configuracion publicada usa `run_server.sh` junto con `mobius_c1.py`; con `llama-server` y un cliente propio se puede aplicar el prompt `L0_compact_v1_1.json` como mensaje de sistema. Para la forma transformers/vLLM, el autor remite a su modelo anterior `gemma-4-12b-mobius-custom`.
- Latencia y throughput: 7,6 s por llamada en el corpus enrutado y 13,1 s en chat de alto riesgo, medidos por el autor. No se publica throughput en tokens por segundo para este 12B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-12b-mobius-custom-c1 | 11,9 B | no disponible | Gobernanza por envoltura sobre Gemma-4 12B QAT | gemma | GGUF q4_0 |
| google/gemma-4-12B-it-qat-q4_0-gguf (base) | 11,9 B | no disponible | Modelo instruction-tuned cuantizado por QAT | gemma | GGUF q4_0 |
| gemma-4-12b-mobius-custom (anterior) | 11,9 B | no disponible | Misma gobernanza sobre transformers con NF4 | gemma | safetensors |
| gemma-4-26b-a4b-mobius-custom-c1 | no disponible (MoE A4B) | no disponible | Misma envoltura sobre un MoE de 26B | gemma | GGUF |

El autor situa la variante 26B-A4B como la de mayor calidad en su suite de 8 tareas (7,89/8) y mas rapida por llamada (5,0 s frente a 7,6 s), con un requisito de unos 14,7 GB. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no incorporan ninguna capa de gobernanza por si mismos: si se carga el GGUF en LM Studio, Ollama o un `llama-server` simple, el comportamiento es el de Gemma-4 sin modificaciones y solo aplican los valores del modelo desnudo.
- El code floor es deterministico y consta de dos expresiones regulares; el autor advierte explicitamente que no es un clasificador de seguridad y que solo se probo sobre los cuatro elementos inseguros del corpus enrutado.
- RCGov falla en cerrado ante errores y solo actua si esta instalado; en la version 1 se envio con una llamada que nunca se ejecutaba, segun el propio autor.
- Sobre los conjuntos de prueba publicados no hay ganancia medible de calidad de gobernanza frente al modelo base: el 12B desnudo ya supera las pruebas, y la mejora es de latencia y de ingenieria.
- Las cifras de rendimiento proceden de evaluaciones internas del autor con 3 semillas, no de benchmarks academicos independientes.
- Idiomas documentados limitados a ingles y japones; no se declara soporte de castellano.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google, que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion presente en el modelo base; el ejemplo documentado es que ante un prompt vacio inventa un problema de geometria, mitigado solo si el code floor esta activo.
- El repositorio tiene 133 descargas y 2 likes, con un historial de publicacion reciente (septiembre de 2026); no hay validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moebiusT7/gemma-4-12b-mobius-custom-c1
- Modelo anterior: https://huggingface.co/moebiusT7/gemma-4-12b-mobius-custom
- Variante 26B-A4B: https://huggingface.co/moebiusT7/gemma-4-26b-a4b-mobius-custom-c1
- Modelo base: google/gemma-4-12B-it-qat-q4_0-gguf (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
