# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen
hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit es una version "abliterated" (sin filtros de rechazo) del modelo google/gemma-4-26B-A4B-it, convertida a formato MLX en cuantizacion de 4 bits por el usuario hletrd. Se distribuye en Hugging Face bajo licencia apache-2.0, con acceso restringido (gated), y esta pensada para ejecucion en hardware de Apple Silicon mediante la libreria MLX. El repositorio ocupa 14.7 GB y esta etiquetada como moe, por lo que hereda del modelo base una arquitectura mixta de expertos con parametros activos reducidos respecto al total.

La relevancia practica de esta ficha radica en que se trata de una adaptacion de terceros con modificaciones de comportamiento (uncensored/abliterated) y una cuantizacion especifica para Apple Silicon, lo que condiciona tanto el rendimiento como las implicaciones eticas y legales de uso. La informacion publicada en la pagina del modelo es escasa: no se indican idiomas, ni datos de entrenamiento, ni resultados de benchmarks.

Conviene tratar los datos tecnicos del modelo base con cautela: los campos de parametros totales y activos provienen del nombre del repositorio y de sus etiquetas y no han sido verificados; el contexto maximo, la composicion del dataset y el proceso de alineacion no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | 26B segun el nombre del repositorio (no verificado) |
| Parametros activos | 4B segun el nombre del repositorio (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo deriva de google/gemma-4-26B-A4B-it, un modelo de tipo mixture of experts con aproximadamente 26B de parametros totales y 4B activos segun la denominacion del repositorio. Se desconoce la configuracion concreta de la arquitectura (numero de expertos, estrategia de enrutamiento, tipo de atencion, si incorpora atencion lineal o decodificacion especulativa), ya que esos datos no aparecen en la informacion proporcionada.

El autor del repositorio ha aplicado un proceso de abliteracion y cuantizacion a 4 bits en formato MLX. No se han publicado detalles sobre el metodo de abliteracion (lineas de direccion de rechazo, capas intervenidas, evaluacion de degradacion), ni sobre los datos o hiperparametros usados en la cuantizacion. Tampoco hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de datos o si se aplico RLHF o DPO. El repositorio referencia el paper arXiv:2607.02770 en sus etiquetas, pero su contenido no se ha detallado en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multi-turno: la pipeline declarada es text-generation y la etiqueta del modelo indica uso conversacional.
- Razonamiento y matematicas: capacidades propias del modelo base, sin cuantificar en la informacion disponible.
- Generacion de codigo: capacidad esperable del modelo base, sin datos de evaluacion disponibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no figuran idiomas declarados.
- Comportamiento "uncensored/abliterated": el modelo ha sido intervenido para reducir los rechazos ante solicitudes potencialmente sensibles, segun las etiquetas uncensored y abliterated.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso
- Prototipado y experimentacion local en Apple Silicon: el formato MLX 4-bit permite cargar y ejecutar el modelo en Macs con memoria unificada mediante la libreria MLX, acelerando iteraciones de desarrollo sin dependencia de GPUs discretas.
- Investigacion sobre seguridad y alineacion: el modelo "abliterated" puede servir como sujeto de estudio para comparar comportamientos de rechazo frente al modelo base google/gemma-4-26B-A4B-it y evaluar el efecto de la abliteracion.
- Generacion creativa y escritura sin restricciones: util para autores que necesitan generar ficcion, dialogos o contenido maduro sin filtros automáticos, asumiendo la responsabilidad del contenido producido.
- Pruebas de red-teaming y evaluacion de filtros: permite analizar como se comporta un modelo sin salvaguardas y disenar contramedidas o politicas de despliegue mas robustas.
- Asistentes conversacionales en entornos cerrados: en escenarios de uso interno con datos sensibles donde se requiere una ejecucion local en hardware de escritorio y no se desea enviar trafico a la nube.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad entre el modelo base en precision original y la version 4-bit en MLX, informando decisiones de despliegue.
- Prototipos de generacion de codigo o analisis tecnico offline, siempre que se valide la calidad con pruebas propias, dada la ausencia de benchmarks publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 14.7 GB, por lo que se requiere al menos ese tamano en memoria unificada para cargar los pesos en 4 bits; el modelo base tiene 26B de parametros totales y 4B activos, lo que reduce el coste computacional por token.
- GPU recomendadas: plataforma objetivo es Apple Silicon con soporte MLX (chips M-series). No se indican GPUs NVIDIA recomendadas; la ejecucion en esas plataformas requeriria otras librerias no asociadas al repositorio.
- Ajuste en GPU consumer: probablemente ajustable en Macs con 16-32 GB de memoria unificada, en funcion de la ventana de contexto y el overhead; no se detallan requisitos minimos oficiales. No hay datos especificos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: libreria MLX; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible, y el formato MLX no es compatible directamente con ellos sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit | 26B totales / 4B activos (no verificado) | no disponible | 4-bit MLX | apache-2.0 (heredada del modelo base) | gated, repo 14.7 GB |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | original | apache-2.0 | Hugging Face, modelo base |
| Otras versiones "abliterated" de modelos MoE de tamano similar | no disponible | no disponible | variable | variable | no disponible |

No se dispone de datos de rendimiento comparado (benchmarks) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteracion elimina o reduce salvaguardas: el modelo puede generar contenido ofensivo, ilegal, peligroso o incorrecto sin rechazo, y no debe desplegarse en aplicaciones expuestas al publico sin capas externas de moderacion.
- Riesgo de alucinacion: como todo modelo de lenguaje, y previsiblemente agravado por la cuantizacion a 4 bits, puede producir afirmaciones verosimiles pero incorrectas.
- Ausencia de benchmarks: no hay datos que confirmen la calidad tras la cuantizacion 4-bit ni el impacto de la abliteracion frente al modelo base.
- Idioma y contexto desconocidos: no se han declarado idiomas soportados ni la ventana de contexto, lo que dificulta planificar aplicaciones multilingues o con contexto largo.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero el acceso es restringido (gated) y conviene revisar las condiciones de uso del modelo base y la adecuacion legal del uso del modelo modificado en la jurisdiccion del usuario.
- Modelo de terceros: no es una publicacion oficial de Google, por lo que no existe garantia de soporte, mantenimiento ni correccion de vulnerabilidades.
- Atribucion: no se ha confirmado si la abliteracion degrada capacidades generales; no hay evaluaciones que aseguren fidelidad respecto al base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper citado en las etiquetas: https://arxiv.org/abs/2607.02770
- Libreria MLX (Apple): https://github.com/ml-explore/mlx
- Bibliografia de cuantizacion y abliteracion: no disponible en la informacion proporcionada.
