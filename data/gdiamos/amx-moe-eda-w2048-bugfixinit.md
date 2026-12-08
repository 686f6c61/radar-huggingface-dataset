# gdiamos/amx-moe-eda-w2048-bugfixinit

## Resumen

amx-moe-eda-w2048-bugfixinit es un modelo de lenguaje de tipo Mixture of Experts (MoE) con enrutamiento por bloques, desarrollado por el usuario gdiamos y publicado en Hugging Face. Con 30 millones de parametros totales y aproximadamente 3,3 millones activos por token, esta especializado en la generacion de funciones C para un corpus reducido de herramientas de automatizacion de diseno electronico (EDA). Su rasgo mas distintivo es que fue entrenado integramente en un unico nucleo de CPU Intel con instrucciones AMX, sin GPU.

El modelo parte de una arquitectura transformer con ventana de atencion de 2048 tokens, ampliada desde los 256 tokens de la version anterior (amx-moe-eda-p250x4), e incorpora una inicializacion mediante un curriculum de correccion de errores sobre codigo C real. Se trata de un artefacto de investigacion orientado a estudiar el comportamiento de modelos de este tamano entrenados en CPU, no de un asistente de programacion listo para produccion.

Su relevancia es metodologica: la model card documenta con detalle estadistico (cross-entropy, tasas de compilacion, tests pareados) que la mejora en perdida no se traduce en una mejora demostrable de la calidad del codigo generado. Es un ejemplo poco habitual de transparencia sobre resultados negativos o no concluyentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con enrutamiento por bloques |
| Parametros totales | 30.029.420 |
| Parametros activos | ~3,3 M por token |
| Longitud de contexto | 2048 tokens (ventana de atencion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 30 M de parametros con enrutamiento por bloques, del que se activan unos 3,3 M por token. La ventana de atencion se amplio de 256 a 2048 tokens respecto a la version previa, motivado por un hallazgo medido: el circuito de copia de esta familia de modelos tiene un limite duro en la ventana de entrenamiento. El modelo de ventana 256 alcanzaba un 74,9% de precision por token al copiar un fragmento literal a distancia 259, pero caia al 0,2% a distancia 367, un comportamiento en escalon mas que de decaimiento gradual. Dado que los prompts de bloques EDA tienen una mediana de 882 tokens, la ventana de 256 dejaba fuera la mayor parte del esqueleto de identificadores a copiar.

El entrenamiento se realizo integramente en un unico nucleo de CPU Intel con AMX, sobre un corpus de 250 programas EDA. La inicializacion de esta version parte de un curriculum de correccion de errores sobre codigo C real, en lugar del preentrenamiento base. El checkpoint publicado es el paso 4.125, seleccionado por cross-entropy en validacion. No se documenta el uso de RLHF ni DPO. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y de codigo C orientado a tareas de EDA (automatizacion de diseno electronico).
- Generacion de funciones C a partir de una especificacion y un contexto de bloque de programa.
- Copia de identificadores y fragmentos literales del prompt, con alcance efectivo hasta la ventana de 2048 tokens.
- Completado de esqueletos de codigo dentro de un programa mayor.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Monolingue en ingles.
- No dispone de modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion sobre entrenamiento en CPU: el modelo sirve como banco de pruebas reproducible para estudiar que rendimiento se obtiene con 30 M de parametros y un solo nucleo AMX, sin acceso a GPU.
- Estudio de circuitos de copia en transformers: la comparacion entre ventanas de 256 y 2048 tokens permite analizar como la longitud de contexto afecta a la capacidad de copiar identificadores literales.
- Evaluacion de curriculums de inicializacion: la diferencia entre inicializar desde preentrenamiento base o desde un curriculum de correccion de errores se puede medir directamente con los checkpoints publicados.
- Generacion asistida de borradores de funciones C para EDA: el modelo puede producir esqueletos que un desarrollador revise y complete, siempre que se apliquen filtros de compilacion y deteccion de cuerpos huecos.
- Docencia y divulgacion sobre MoE de bajo numero de parametros: ilustra el enrutamiento por bloques y el desbalance entre parametros totales y activos en un modelo pequeno y desplegable en cualquier equipo.
- Metodologia de evaluacion: la model card documenta convenciones de medicion (inclusion o no del bloque nrl_main, tests pareados) utiles como referencia para disenar evaluaciones de generacion de codigo mas rigurosas.

## Benchmarks y rendimiento

Resultados medidos en bloques EDA reservados (198 objetivos), cada variante en su mejor checkpoint:

| Inicializacion | Ventana | Cross-entropy en validacion |
|---|---|---|
| Base 4 dias | 256 | 1,3358 |
| Base 4 dias | 2048 | 1,3054 |
| Curriculum de correccion de errores | 2048 | 1,2269 |

Comparacion pareada frente a la inicializacion base con ventana 2048, sobre bloques identicos: -0,0443 nats, t = -3,02 (significativo), con mejora en 122 de 198 bloques (62%).

Tasa de compilacion sobre 61 bloques reservados (incluyendo nrl_main), frente a la inicializacion base:

| Metrica | Base 4 dias | Este modelo | p pareado |
|---|---|---|---|
| Compila | 8,2% | 13,1% | 0,508 |
| Compila y no es stub ni hueco | 6,6% | 8,2% | 1,000 |
| Cuerpo hueco | 6,6% | 14,8% | 0,125 |

Comparacion con la version anterior (p250x4, paso 20.631), ambas incluyendo nrl_main:

| Metrica | p250x4 | Este modelo |
|---|---|---|
| Cross-entropy en validacion | 1,6892 | 1,2269 |
| Bloques que compilan | 8,2% | 13,1% |
| Compila y no es stub ni hueco | 6,6% | 8,2% |
| Cuerpo hueco | 1,6% | 14,8% |
| Coincidencia exacta | 0% | 0% |

Comparacion controlada, ambas en el paso 4.125 e incluyendo nrl_main:

| Metrica | p250x4 | Este modelo |
|---|---|---|
| Cross-entropy en validacion | 1,3358 | 1,2269 |
| Bloques que compilan | 14,8% | 13,1% |
| Compila y no es stub ni hueco | 9,8% | 8,2% |

Conclusion documentada por el autor: la ganancia en cross-entropy es significativa y amplia; ninguna de las seis pruebas pareadas sobre tasa de compilacion alcanza p < 0,05 con n aproximado de 61 y entre 5 y 13 eventos por variante. La ventaja en compilacion no queda establecida y sus compilaciones extra son desproporcionadamente huecas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el repositorio ocupa 0,1 GB.
- GPU recomendadas: innecesarias; el modelo cabe en cualquier GPU consumer e incluso en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en la mayoria de equipos sin GPU dedicada.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| amx-moe-eda-w2048-bugfixinit | 30 M (3,3 M activos) | 2048 | Apache 2.0 | Este modelo; entrenado en CPU AMX |
| gdiamos/amx-moe-eda-p250x4 | 30 M (3,3 M activos) | 256 | Apache 2.0 | Version previa; checkpoint paso 20.631; menor tasa de cuerpos huecos (1,6%) |
| Modelos de codigo de proposito general de 30 M | no disponible | no disponible | no disponible | No se dispone de alternativas comparables documentadas en la informacion proporcionada |

## Limitaciones y advertencias

- No escribe C correcto a partir de una especificacion: 0% de coincidencia exacta en los bloques reservados.
- Solo el 20,5% de los bloques reservados compila tras sustitucion en el programa real (excluyendo nrl_main), y solo el 12,8% compila y ademas referencia algo fuera de su propia firma.
- El 14,8% de las generaciones reservadas son cuerpos huecos que compilan sin referenciar nada externo, casi uno de cada siete; si se cuentan compilaciones sin filtros, el modelo se sobrevalora.
- El bloque nrl_main tiene una mediana objetivo de 1.107 tokens frente a un limite de generacion de 320, por lo que todas sus generaciones se truncan por construccion; representa el 36% del conjunto reservado y distorsiona las metricas si se incluye.
- La ventana de 2048 ayuda menos de lo que sugiere el mecanismo porque solo el 34,5% de las lineas objetivo EDA aparecen literalmente en el prompt (frente al 96% en la tarea de correccion de errores).
- Monolingue en ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion de identificadores y llamadas a funciones inexistentes.
- Seleccion de checkpoint por cross-entropy, no por tasa de compilacion; el modelo publicado no es el que maximiza la utilidad practica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion segun su propio autor.
- Sesgos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/gdiamos/amx-moe-eda-w2048-bugfixinit
- Version anterior: https://huggingface.co/gdiamos/amx-moe-eda-p250x4
