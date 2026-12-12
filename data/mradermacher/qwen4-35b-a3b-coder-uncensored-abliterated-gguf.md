# mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF es una cuantizacion estatica en formato GGUF realizada por mradermacher sobre el modelo base master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated. El nombre sugiere un modelo derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE, por el sufijo A3B que indica parametros activos), especializado en codigo, con ajustes orientados a eliminar el rechazo de peticiones (uncensored) y a la ablacion de direcciones de rechazo (abliterated). La informacion publica disponible es muy limitada: la model card solo indica que se trata de cuantizaciones estaticas del modelo original y lista los tipos de cuantizacion generados.

El dato tecnico mas fiable es el recuento de parametros en safetensors: 56.376.690.560 parametros totales (aproximadamente 56,4 mil millones), lo que no coincide exactamente con el "35B" del nombre, probablemente porque el nombre comercial alude a parametros activos o a una convencion del autor del modelo base. El repositorio ocupa 299,1 GB e incluye 12 variantes de cuantizacion. No hay descargas ni likes registrados, y la licencia, los idiomas y el pipeline no estan declarados en la informacion proporcionada.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion de un modelo derivado, no de un modelo oficial. Cualquier evaluacion rigurosa requiere consultar el modelo base original, cuya model card no se ha proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con 3B de parametros activos; sin confirmar) |
| Parametros totales | 56.376.690.560 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica "A3B", sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 299,1 GB |
| Versión de cuantizacion | quantize_version 2, output_tensor_quantised 1, convert_type hf |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base. El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token, derivada de la familia Qwen4, y un ajuste especifico para generacion de codigo. Los terminos "uncensored" y "abliterated" indican que el modelo base ha sido modificado para reducir o eliminar las respuestas de rechazo, habitualmente mediante tecnicas de ablacion de direcciones en el espacio de activaciones, aunque no se documenta el metodo concreto.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: mradermacher aplica cuantizacion estatica (quantize_version 2, con cuantizacion de tensores de salida) sobre los pesos en formato Hugging Face convertidos a GGUF. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y codigo: el sufijo "Coder" del nombre indica especializacion en tareas de programacion, aunque no se detallan capacidades concretas.
- Conversacion multi-turno: la etiqueta "conversational" aparece en los tags del repositorio.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que las cuantizaciones pueden servirse mediante endpoints compatibles con la API de Hugging Face o con servidores GGUF.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Modo sin censura: por el nombre, se espera una reduccion de rechazos, pero no hay documentacion que lo verifique.

## Casos de uso

- Generacion de codigo en local: al estar en formato GGUF y con variantes desde Q2_K hasta Q8_0, puede desplegarse con llama.cpp u Ollama en estaciones de trabajo sin GPU dedicada de gama alta, usando las cuantizaciones mas pequenas.
- Asistente de programacion en IDE: las cuantizaciones Q4_K_M y Q5_K_M ofrecen un equilibrio razonable entre calidad y memoria para integrarse en extensiones de editor que consuman un servidor GGUF local.
- Prototipado de pipelines conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints permiten montar un servicio de chat multi-turno para pruebas internas.
- Experimentacion con modelos sin censura: util para investigadores que estudian el comportamiento de modelos ablacionados en tareas de red teaming o evaluacion de sesgos, siempre con las advertencias de la seccion de limitaciones.
- Despliegue en entornos con restricciones de red: al ser pesos estaticos descargables, puede ejecutarse en infraestructura aislada sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir la degradacion de calidad segun el nivel de cuantizacion en tareas de codigo.
- Fine-tuning posterior sobre GGUF: no recomendado directamente, pero las variantes x-f16 pueden servir como base para conversiones a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56,4 mil millones de parametros totales, una cuantizacion Q4_K_M requiere aproximadamente 32-35 GB de memoria; Q8_0 se acerca a los 60 GB; Q2_K puede situarse en torno a 20 GB. Estas cifras son estimaciones basadas en el recuento de parametros, no datos publicados.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0, x-f16); RTX 4090 (24 GB) solo permite las cuantizaciones mas agresivas (Q2_K, Q3_K_S) o requiere descarga parcial a CPU.
- Cabe en GPU de consumo: parcialmente; en una RTX 4090 con 24 GB solo entran las variantes Q2_K y posiblemente Q3_K_S, con riesgo de desbordamiento a RAM.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles con la API de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF (este) | 56,4 B | no disponible | no disponible | GGUF |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | no disponible | no disponible | no disponible | GGUF |
| Modelo base master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card detallada, licencia, idiomas ni benchmarks; no es apto para produccion sin evaluacion previa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion no puede acotarse.
- Sesgos conocidos: no documentados; los procesos de ablacion pueden alterar el comportamiento del modelo de formas no previstas.
- Modelo "uncensored" y "abliterated": la reduccion de rechazos implica mayor riesgo de generar contenido danino, ofensivo o incorrecto; requiere filtros externos en cualquier despliegue publico.
- Restricciones de licencia: la licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; debe consultarse el modelo base original.
- Contexto e idiomas: no disponibles; no puede garantizarse soporte multilingue ni ventanas largas.
- Procedencia: es una cuantizacion de un derivado no oficial; la calidad depende del modelo base y del proceso de ablacion, sin garantias del desarrollador original.
- Sin descargas ni validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia empirica sobre su funcionamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
- Ejemplo de cuantizacion previa del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Perfil del autor en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
