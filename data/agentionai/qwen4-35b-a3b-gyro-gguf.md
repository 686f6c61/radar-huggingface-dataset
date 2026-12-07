# agentionai/Qwen4-35B-A3B-Gyro-GGUF

## Resumen

Qwen4-35B-A3B-Gyro-GGUF es una cuantizacion de la familia Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen y publicado bajo licencia Apache-2.0. La cuantizacion la firma AgentionAI, un proyecto unipersonal, que aplica su propio esquema de compresion denominado Gyro-L sobre los expertos enrutados del modelo base. El objetivo es reducir el peso del modelo hasta unos 16,9 GB manteniendo una divergencia baja respecto a la referencia de 8 bits, algo especialmente relevante para desplegar un MoE de 35.896.231.808 parametros en hardware de consumo.

El resultado es un archivo GGUF que no funciona con llama.cpp estandar, sino exclusivamente con el motor propio Gyro Engine (a partir de la version 0.1.0-beta.19). El modelo base tiene 35.896.231.808 parametros totales y, por la nomenclatura A3B, aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion proporcionada. La ventana de contexto recomendada en el ejemplo de carga es de 65.536 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion alternativa (Gyro-L) que compite con los esquemas de Unsloth e ISTA-DASLab en archivos de tamano similar; por otro, advierte de que el ecosistema de despliegue es cerrado y depende de un motor concreto, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags del repo |
| Parametros totales | 35.896.231.808 |
| Parametros activos | A3B (aproximadamente 3.000 millones, segun nomenclatura; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de carga con Gyro Engine) |
| Tipos de cuantizacion | Gyro-L (esquema propio de AgentionAI); el repo tambien referencia AP-Q4_K_XL y Q8_0-PLE en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Gyro-L, requiere Gyro Engine 0.1.0-beta.19 o superior) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35.896.231.808 parametros totales y activacion dispersa de tipo A3B. La model card del autor no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen4-35B-A3B y no se reproducen aqui. La innovacion destacable de esta publicacion no es el entrenamiento, sino la cuantizacion: Gyro-L almacena los expertos enrutados con un "rotor code" propio de AgentionAI, disenado para reducir la divergencia KL respecto a la referencia de 8 bits en archivos de tamano comparable a los de Unsloth e ISTA-DASLab.

Un detalle tecnico relevante es que el archivo no es autocontenido: requiere cargar por separado la tabla n-gram (PLE) de 20,27 GiB desde el repo hermano agentionai/Qwen4-35B-A3B-AP-GGUF. Ademas, el archivo incluye la capa de prediccion multi-token de Qwen, que Gyro Engine aprovecha por defecto para decodificacion especulativa (drafting). El motor solo se ha probado en AMD Ryzen AI Max (Strix Halo), y la model card indica que llama.cpp upstream no puede cargar Gyro-L; para ese caso remite a los archivos de tipo estandar AP-Q4_K_XL.

## Capacidades

- Generacion de texto conversacional en modo chat, con pensamiento activado por defecto ("thinking is on by default").
- Razonamiento multi-paso mediante la capa de prediccion multi-token, usada por Gyro Engine para drafting especulativo.
- Generacion de codigo, con divergencia KL medida especificamente sobre texto de codigo (0,0306 en Gyro-L).
- Soporte de tool calling y transcripciones de llamadas a herramientas, evaluado de forma explicita en las mediciones del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere exposicion via API HTTP en Gyro Engine.

## Casos de uso

- Despliegue local de un MoE de 35B en hardware de consumo: con 16,9 GB de pesos y una tabla n-gram adicional de 20,27 GiB, el conjunto cabe en equipos con 32-48 GB de memoria unificada, como el AMD Ryzen AI Max (Strix Halo) en el que fue construido y probado.
- Asistentes de codigo en estaciones de trabajo: la divergencia KL mas baja en texto de codigo (0,0306) y la coincidencia del 96,8% en el token top respecto a la referencia de 8 bits lo hacen adecuado para autocompletado y generacion de parches en entornos con GPU integrada.
- Agentes con tool calling: la medicion especifica sobre transcripciones de llamadas a herramientas (KL 0,1813, la mas baja de la comparativa) respalda su uso en pipelines de agentes que invocan APIs, aunque la divergencia absoluta es mayor que en texto general.
- Prototipado de sistemas RAG con contexto largo: el ejemplo de carga usa 65.536 tokens de contexto, suficiente para inyectar documentacion extensa en tareas de pregunta-respuesta.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para comparar Gyro-L frente a UD-Q2_K_XL, UD-IQ2_M e IQ3_S en terminos de divergencia KL y coincidencia de token top.
- Investigacion sobre decodificacion especulativa: al incluir la capa de prediccion multi-token de Qwen y aprovecharla Gyro Engine por defecto, sirve para estudiar el impacto del drafting en latencia y calidad.
- Fine-tuning o destilacion sobre un modelo base cuantizado: no recomendado directamente sobre el GGUF, pero el modelo base Qwen/Qwen4-35B-A3B en safetensors es el punto de partida natural para esos flujos.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, el autor reporta divergencia KL media de la distribucion del siguiente token respecto a una referencia de 8 bits, sobre cinco tipos de texto:

| Texto | Gyro-L | unsloth UD-Q2_K_XL | unsloth UD-IQ2_M | ISTA-DASLab IQ3_S |
|---|---:|---:|---:|---:|
| Texto reservado (held-out) | 0,0713 | 0,0864 | 0,1010 | 0,1045 |
| Codigo | 0,0306 | 0,0356 | 0,0410 | 0,0405 |
| Transcripciones de tool calls | 0,1813 | 0,2734 | 0,3249 | 0,3232 |
| Web | 0,0539 | 0,0715 | 0,0843 | 0,0741 |
| Fuera de dominio | 0,0644 | 0,0861 | 0,0995 | 0,0858 |
| Tamano del archivo de pesos (sin tabla n-gram) | 16,9 GB | 16,2 GB | 15,1 GB | 16,6 GB* |

\* incluye un embedding de precision completa de 1,0 GB.

Coincidencia del token top con la referencia de 8 bits en Gyro-L: 88,4% en texto reservado, 96,8% en codigo, 89,2% en tool calls, 89,7% en web y 90,6% fuera de dominio. Como referencia, el archivo AP-Q4_K_XL del mismo autor (23,1 GB, compatible con llama.cpp) obtiene 0,0364 en texto reservado, es decir, una divergencia aproximadamente la mitad que Gyro-L a cambio de 6,2 GB adicionales.

## Requisitos de hardware

- VRAM/memoria estimada: 16,9 GB solo para los pesos Gyro-L, mas 20,27 GiB de la tabla n-gram PLE, mas overhead de contexto. En la practica, el conjunto ronda los 37-40 GB antes de contar el KV cache de 65.536 tokens.
- GPU recomendadas: el autor solo documenta y prueba en AMD Ryzen AI Max (Strix Halo), con memoria unificada. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB si se suma la tabla n-gram; los pesos solos si cabrian, pero el motor no esta validado en CUDA segun la informacion disponible.
- Opciones de despliegue: exclusivamente Gyro Engine 0.1.0-beta.19 o superior (gyro-server con backend gpu). llama.cpp upstream no puede cargar Gyro-L; para ese caso el autor remite a los archivos AP-Q4_K_XL del repo hermano.
- Latencia y throughput: no disponibles. La decodificacion especulativa via capa de prediccion multi-token deberia reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Divergencia KL (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Gyro-L (este) | 35,9B totales / A3B | 65.536 tokens (ejemplo) | 0,0713 | Apache-2.0 | GGUF, solo Gyro Engine |
| Qwen4-35B-A3B AP-Q4_K_XL (mismo autor) | 35,9B totales / A3B | no disponible | 0,0364 | Apache-2.0 | GGUF, llama.cpp v1.1.1+ |
| unsloth UD-Q2_K_XL | 35,9B totales / A3B | no disponible | 0,0864 | Apache-2.0 | GGUF, llama.cpp |
| unsloth UD-IQ2_M | 35,9B totales / A3B | no disponible | 0,1010 | Apache-2.0 | GGUF, llama.cpp |
| ISTA-DASLab IQ3_S | 35,9B totales / A3B | no disponible | 0,1045 | Apache-2.0 | GGUF, llama.cpp |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el archivo no carga en llama.cpp ni en otros runtimes estandar; requiere Gyro Engine 0.1.0-beta.19, que a fecha de la model card aun no estaba publicado.
- Archivo no autocontenido: necesita la tabla n-gram PLE de 20,27 GiB del repo hermano, lo que duplica la gestion de dependencias y eleva el espacio en disco muy por encima de los 16,9 GB anunciados.
- Divergencia en tool calls: la KL de 0,1813 en transcripciones de llamadas a herramientas es la mas alta de las cinco categorias medidas, lo que sugiere mayor riesgo de errores en flujos de agentes que en generacion de texto general.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad ni de tasas de alucinacion; al ser una cuantizacion agresiva (2-3 bits efectivos), el riesgo aumenta respecto al modelo en 8 bits.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingue sin verificacion.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base ni de la cuantizacion.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B deberia revisarse por si anade restricciones adicionales; la model card afirma que los archivos heredan la licencia Apache-2.0 del base.
- Madurez: proyecto unipersonal, primera release (2026-12-06), cero descargas en el momento de la consulta y un ecosistema de herramientas muy joven; no recomendable como dependencia critica en produccion sin validacion propia.
- Hardware: solo validado en AMD Ryzen AI Max (Strix Halo); sin datos de rendimiento en CUDA, ROCm generico ni CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano con tabla PLE y cuantizaciones AP: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Motor Gyro Engine: https://github.com/agentionai/gyro-engine
- Patrocinio del autor: https://github.com/sponsors/agentionai
- Perfil del autor en X: https://x.com/laurent_zw
- Apoyo al autor: https://buymeacoffee.com/agentionai
- Contacto comercial: hello@agention.ai
