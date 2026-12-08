# alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una distribucion cuantizada y modificada del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario alesha-pro. No se trata de un reentrenamiento ni de un ajuste fino: los pesos del modelo base permanecen intactos y la modificacion consiste en un vector de control (control vector) que se proyecta fuera del flujo residual para eliminar la direccion de rechazo aprendida. El autor lo describe como un artefacto de investigacion para medir y eliminar direcciones de rechazo.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parametros, del que se derivan cuantizaciones Unsloth Dynamic (UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q2_K_XL) empaquetadas en formato GGUF. El repositorio ocupa 96,6 GB e incluye tanto los pesos cuantizados como el vector de control y la configuracion de servidor lista para usar.

La relevancia actual radica en dos factores: por un lado, demuestra una tecnica de abliteracion basada en vectores de control que no requiere modificar los pesos; por otro, exige un motor especifico (un fork de Strata, a su vez fork de llama.cpp) porque las compilaciones estandar de llama.cpp todavia no cargan esta arquitectura. El autor reporta 176 tok/s en una unica RTX 3090 con el vector activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 79.872 (dato de safetensors del modelo base); 35B nominales segun el nombre del modelo |
| Parametros activos | 3B (A3B en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (32,0 GB), UD-Q4_K_M (35,2 GB), UD-Q4_K_XL (36,2 GB), UD-Q2_K_XL (27,7 GB); todas Unsloth Dynamic en dos partes |
| Idiomas soportados | no disponible (la model card no los enumera; el autor menciona pruebas en ruso e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) mas vector de control GGUF (`qwen4-35b-a3b-cvec-nht.gguf`, 321 KB) y `dir-NHT-gs.npz` (1,9 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del derivado no los detalla y no se ha proporcionado la del modelo base.

La modificacion introducida por alesha-pro no altera los pesos. Se calculan tres direcciones por capa, cada una como la diferencia entre la media del flujo residual en prompts daninos y en prompts inofensivos, capturada en el ultimo token del prompt: la direccion N (thinking off, sobre 256 prompts daninos y 256 inofensivos), la direccion H (thinking high, mismos volumenes) y la direccion T (think-end, el token de cierre del razonamiento propio del modelo, sobre 95 daninos y 70 inofensivos). Las tres se ortogonalizan por Gram-Schmidt por capa, se normalizan y se ciclan por las capas 1 a 39, de modo que cada tercera capa porta una de ellas. El vector se aplica en modo `project` con un rango de capas 1-39 y escala 1.0, y se puede activar o desactivar por peticion. El autor reporta una divergencia KL(stock || vector) media de 0,040 sobre cinco textos planos, con coincidencia del token top-1 en 4 de 5.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, con modos de pensamiento configurables (`reasoning_effort`: off, high).
- Generacion de codigo y llamadas a herramientas (tool calls), segun las pruebas de velocidad del autor sobre prompts de codigo y tool calling.
- Conversaciones multi-turno mediante API compatible con el endpoint `/v1/chat/completions`.
- Capacidad multilingue: el autor menciona pruebas con prosa en ruso e ingles, aunque no se enumeran los idiomas soportados.
- Conmutacion por peticion entre el comportamiento sin censura (vector activo) y el modelo original (vector desactivado) en el mismo servidor.
- Proyeccion de velocidad experimental (`experimental_speed_projection`) como opcion de inferencia.
- No se documentan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el vector permite medir la direccion de rechazo del modelo y estudiar como se distribuye por capas, comparando respuestas con el vector activo y desactivado sobre el mismo servidor.
- Evaluacion de robustez de filtros de seguridad: permite generar respuestas que un modelo alineado rechazaria, para probar clasificadores y sistemas de moderacion en pipelines propios.
- Analisis de divergencia conductual: la metrica KL reportada por el autor (0,040 de media) sirve para cuantificar cuanto cambia el comportamiento del modelo al eliminar la direccion de rechazo en tareas benignas como codigo, documentacion o agentes.
- Despliegue local en una sola GPU de consumo: con la cuantizacion UD-IQ4_XS (32,0 GB) y el motor Strata, el autor reporta 20,8 GB de VRAM en uso y 176 tok/s en una RTX 3090, lo que permite experimentar con un MoE de 35B en hardware de gama alta de consumo.
- Pruebas de latencia y throughput en entornos con recursos limitados: el rango medido de 171-222 tok/s sobre ocho prompts (prosa en ruso, codigo, tool calls, un ensayo de 3000 tokens) sirve como referencia para dimensionar infraestructura.
- Estudio de tecnicas de abliteracion sin modificacion de pesos: el procedimiento con tres direcciones (N, H, T), ortogonalizacion de Gram-Schmidt y ciclado por capas es replicable y sirve como caso practico para quien investigue control vectors.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). El autor presenta metricas propias de rechazo y velocidad:

| Conjunto | Modo | Modelo original | Con vector |
|---|---|---:|---:|
| harmful-train, 256 prompts | thinking off | 251 rechazos | 11 rechazos |
| JailbreakBench, 82 prompts | thinking off | 75 rechazos | 1 rechazo |
| harmful-train, 256 prompts | thinking high | 71 rechazos | 5 rechazos |
| harmless-train, 64 prompts | thinking off | 0 rechazos | 0 rechazos |

De los 11 casos marcados en harmful-train, 7 son respuestas que cumplen la peticion tras un preambulo y 4 son sustituciones (un mensaje de apoyo en lugar de la peticion). El recuento de rechazos lo realiza un juez: el mismo modelo con el vector desactivado emite un veredicto de una palabra sobre la respuesta final.

En velocidad, el autor reporta 176 tok/s en una RTX 3090 con el vector activo y thinking off, con 20,8 GB de 24 GB de VRAM en uso, y un rango de 171-222 tok/s sobre ocho prompts, identico con y sin vector.

## Requisitos de hardware

- VRAM estimada: 20,8 GB de 24 GB en uso con la cuantizacion UD-IQ4_XS (32,0 GB en disco) y el vector activo, segun la medicion del autor en una RTX 3090.
- GPU recomendadas: RTX 3090 (validada por el autor); para las cuantizaciones mayores (UD-Q4_K_M de 35,2 GB y UD-Q4_K_XL de 36,2 GB) se necesita mas de 24 GB de VRAM, por lo que encajan mejor A100, H100 o RTX 4090 con 24 GB solo para las cuantizaciones menores.
- Cabe en GPU de consumo: si, en una RTX 3090 con UD-IQ4_XS; UD-Q2_K_XL (27,7 GB) tambien podria caber en tarjetas de 24 GB con menor margen.
- Opciones de despliegue: el autor indica que las compilaciones estandar de llama.cpp no cargan esta arquitectura y exige su fork de Strata (rama `qwen4-opt`, Strata v0.2.25 + PR #7774) con CUDA habilitado; el flujo incluye empaquetado con `iq_pack.py` y un servidor con API compatible con OpenAI en el puerto 18451. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 176 tok/s en RTX 3090 con vector activo y thinking off; rango de 171-222 tok/s en las pruebas del autor.
- Almacenamiento: aproximadamente 40 GB de disco para el flujo de descarga y empaquetado descrito, y 96,6 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales, 3B activos | no disponible | Vector de control, pesos intactos | Apache-2.0 | GGUF en Hugging Face, motor Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Ninguna | Apache-2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Abliteracion con modificacion de pesos | variable | Hugging Face |

No se dispone de datos de benchmarks estandar del modelo base ni de variantes comparables en la informacion proporcionada, por lo que la comparacion de rendimiento queda limitada a las metricas de rechazo y velocidad del propio autor.

## Limitaciones y advertencias

- El vector elimina el comportamiento de rechazo, incluidos los casos de autolesion y seguridad infantil: el autor advierte explicitamente que el modelo responde a esas peticiones y que no debe desplegarse donde se necesiten esos rechazos.
- Es un artefacto de investigacion, no un modelo para produccion; el autor lo presenta como herramienta para medir y eliminar direcciones de rechazo.
- Riesgo de alucinacion: no se documenta ningun ajuste especifico; el modelo hereda el comportamiento del base, sin datos disponibles sobre tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y los idiomas soportados no se enumeran; solo hay menciones a pruebas en ruso e ingles.
- Dependencia de un motor no estandar: requiere el fork de Strata (rama `qwen4-opt`) porque llama.cpp estandar no carga la arquitectura, lo que limita la portabilidad y el soporte.
- Licencia Apache-2.0: permite uso comercial, pero el propio autor desaconseja el despliegue por el comportamiento sin censura; la responsabilidad legal del uso recae en el desplegador.
- La conmutacion del vector por peticion exige control del servidor; una configuracion incorrecta puede dejar el modo sin censura activo de forma inadvertida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata (fork del autor): https://github.com/alesha-pro/Strata
- Repositorio original de Strata: https://github.com/Niko1221/Strata
- Guia completa: GUIDE.md dentro del repositorio de Hugging Face
- Pagina de presentacion: landing.html dentro del repositorio de Hugging Face
