# cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF es una distribucion en formato GGUF del modelo abliterado (con los mecanismos de rechazo eliminados) de la familia Qwen4, concretamente una derivacion de Qwen/Qwen4-35B-A3B. Lo publica el usuario cyberneurova, que mantiene una plataforma de IA y un conjunto de herramientas (app de escritorio, agente de codigo de terminal) bajo la misma marca. El modelo base es una arquitectura Mixture of Experts (MoE) con 35B de parametros nominales y 3B activos por token, segun indica el propio nombre del identificador, aunque el repositorio declara 55.518.065.792 parametros reales en safetensors.

El proposito de esta version es ofrecer una variante sin los filtros de rechazo del modelo original, orientada a casos de uso de ciberseguridad y a escenarios donde el modelo base tiende a negarse a responder. Se distribuye exclusivamente en cuantizaciones GGUF (Q8_0, Q5_K_M y Q4_K_M), pensadas para inferencia con llama.cpp, llama-server y llama-cpp-python. No se publican cuantizaciones por debajo de Q4 por limitaciones arquitectonicas segun el autor.

Es relevante ahora porque combina tres tendencias: la popularidad de los modelos MoE con pocos parametros activos, la demanda de variantes abliteradas para investigacion de seguridad ofensiva y defensiva, y el ecosistema GGUF como via de despliegue en hardware de consumo. El modelo esta etiquetado solo en ingles y hereda la licencia Qwen, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags y nombre del modelo |
| Parametros totales | 55.518.065.792 (dato real en safetensors); 35B nominales segun nombre |
| Parametros activos | 3B (segun nombre del modelo, "A3B") |
| Longitud de contexto | no disponible (los ejemplos de la model card usan 4096 tokens, pero no se declara el maximo) |
| Tipos de cuantizacion | Q8_0 (59 GB), Q5_K_M (40 GB), Q4_K_M (36 GB); no hay Q2_K ni Q3_K |
| Idiomas soportados | en (ingles) |
| Licencia | other (hereda Qwen License Agreement del modelo base) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los aproximadamente 55.500 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Esta variante concreta es una cuantizacion GGUF de la version abliterada en BF16 publicada por el mismo autor (cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated), que a su vez deriva del modelo oficial de Qwen.

La tecnica de abliteration consiste en identificar la direccion en el espacio de activaciones responsable de las respuestas de rechazo y proyectarla fuera de los pesos, de modo que el modelo deja de negarse a responder ante ciertas peticiones. El autor la describe como "permanently abliterated", es decir, aplicada de forma persistente sobre los pesos y no mediante un adaptador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de lo que publique Qwen en su model card original.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y respuesta a instrucciones sin los filtros de rechazo del modelo original (abliterated).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4, aunque no se documentan explicitamente en esta ficha.
- Orientacion declarada a ciberseguridad (tag "cybersecurity"), sin detalle de evaluaciones especificas.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como servicio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking o razonamiento extendido: no disponible.

## Casos de uso

- Investigacion de seguridad ofensiva: el modelo, al carecer de mecanismos de rechazo, permite analizar tecnicas de explotacion, redaccion de PoCs y estudio de vulnerabilidades en entornos controlados de laboratorio, algo que el modelo base bloquea sistematicamente.
- Red teaming y evaluacion de alineamiento: sirve como referencia de "modelo sin filtros" para comparar comportamientos frente a variantes alineadas y medir la eficacia de las defensas.
- Analisis de malware y forense: con 3B de parametros activos y cuantizacion Q4_K_M (36 GB), puede desplegarse en estaciones de trabajo con 40 GB o mas de VRAM/RAM para resumir muestras, explicar tecnicas de ofuscacion y generar reglas de deteccion.
- Asistencia en captura de banderas (CTF): generacion de scripts de explotacion, analisis de binarios y resolucion de retos criptograficos en ingles, con contexto de 4096 tokens en los ejemplos del autor (ampliable segun configuracion de llama-server).
- Despliegue local con llama.cpp: mediante llama-server o llama-cpp-python se puede montar un endpoint HTTP en una maquina con GPU de 48 GB (Q5_K_M) o 64 GB (Q8_0), sin dependencia de APIs externas, util para entornos con requisitos de confidencialidad.
- Generacion de contenido sin restricciones para investigacion linguistica: estudio de sesgos, toxicidad y comportamiento del modelo cuando se eliminan las capas de rechazo, como material para papers sobre seguridad de LLMs.
- Automatizacion de tareas de documentacion tecnica de seguridad: redaccion de informes de pentesting y politicas de divulgacion responsable, aprovechando la ventana de contexto configurable en llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada por el autor: 64 GB+ para Q8_0 (59 GB de fichero), 48 GB+ para Q5_K_M (40 GB) y 40 GB+ para Q4_K_M (36 GB).
- GPU recomendadas: A100 80 GB o H100 para Q8_0; A100 40 GB, L40S 48 GB o RTX 6000 Ada para Q5_K_M; para Q4_K_M se puede usar una RTX 4090 de 24 GB solo si se descarga parte de las capas a RAM del sistema (offloading), ya que el fichero supera la VRAM de cualquier GPU de consumo.
- No cabe integramente en GPUs de consumo (RTX 4090, 5090, 3090) en ninguna de las cuantizaciones disponibles; requiere offloading parcial a RAM o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python; el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo OpenAI API.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el throughput por token deberia ser superior al de un modelo denso de 55B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF | ~55,5B | 3B | no disponible | other (Qwen) | GGUF | Abliterado, solo ingles |
| Qwen/Qwen4-35B-A3B (base) | ~55,5B | 3B | no disponible | Qwen License | safetensors | Modelo original con alineamiento |
| cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated | ~55,5B | 3B | no disponible | other (Qwen) | safetensors (BF16) | Version abliterada sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o peligroso sin advertencia; no es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion y de respuestas plausibles pero falsas, especialmente en dominios tecnicos donde el modelo no tiene conocimiento verificado.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia "other" remite a la Qwen License Agreement, que impone restricciones al uso comercial; es imprescindible revisar el texto original antes de cualquier despliegue productivo.
- No hay cuantizaciones por debajo de Q4_K_M, lo que limita el despliegue en hardware con menos de 40 GB de VRAM/RAM.
- No se publican evaluaciones de seguridad, sesgos ni benchmarks; el modelo no ha pasado por un proceso de validacion independiente conocido.
- El repositorio ocupa 259,7 GB, lo que exige planificar el almacenamiento antes de la descarga.
- La fecha de creacion (2026-12-04) y el modelo base Qwen4 no aparecen verificados en fuentes independientes en la informacion disponible; conviene contrastar la procedencia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF
- Version abliterada BF16: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Web del autor: https://cyberneurova.com/
- Documentacion de la app de escritorio: https://cyberneurova.com/docs/desktop
- Chat: https://chat.cyberneurova.ai/login
- Descargas: https://chat.cyberneurova.ai/downloads
- GitHub del autor: https://github.com/CyberNeurova
