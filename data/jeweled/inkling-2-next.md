# jeweled/Inkling-2-Next

## Resumen

Inkling-2-Next es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el usuario jeweled, que parte del modelo base thinkingmachines/Inkling-2-Small y lo somete a un proceso de ajuste fino orientado a razonamiento matematico, ciberseguridad y criptografia. El modelo acepta entradas de imagen y texto (pipeline image-text-to-text) y esta disenado para tareas que requieren razonamiento multi-paso, con especial enfasis en dominios tecnicos donde la precision es critica.

La arquitectura incorpora innovaciones poco habituales: memoria condicional basada en n-gramas (etiquetada como "engram"), un mecanismo de muestreo denominado dynamic-top-p, decodificacion especulativa y entrenamiento mediante RLVR (Reinforcement Learning with Verifiable Rewards). El repositorio ocupa 191,8 GB, lo que sugiere pesos en precision alta o multiples variantes, y el acceso esta restringido (gated) en Hugging Face, requiriendo aceptar condiciones antes de la descarga.

Su relevancia actual radica en la combinacion de un modelo MoE con memoria condicional y RLVR aplicado a dominios verificables (matematicas, criptografia), un enfoque que busca reducir alucinaciones en tareas donde existe una respuesta comprobable. La licencia Apache 2.0 facilita su adopcion comercial, aunque el acceso restringido anade una capa de control por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con memoria condicional basada en n-gramas ("engram") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en formato transformers; se desconoce si hay GGUF) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers; tamano del repo 191,8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre thinkingmachines/Inkling-2-Small mediante ajuste fino. La arquitectura es un transformer con capas Mixture of Experts, complementado por un mecanismo de memoria condicional basado en n-gramas que la model card denomina "engram". Este componente parece almacenar y recuperar patrones de secuencias frecuentes para mejorar la coherencia en contextos largos o en tareas con estructura repetitiva, aunque no se especifican los detalles de implementacion ni el numero de expertos.

El entrenamiento combina ajuste supervisado con RLVR (Reinforcement Learning with Verifiable Rewards), una tecnica que utiliza recompensas comprobables automaticamente, adecuada para matematicas y criptografia donde la respuesta correcta es verificable. Tambien se menciona decodificacion especulativa como tecnica de aceleracion en inferencia y dynamic-top-p como estrategia de muestreo adaptativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO convencional.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con enfasis en dominios verificables.
- Razonamiento matematico y resolucion de problemas cuantitativos.
- Conocimiento especializado en ciberseguridad y criptografia.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite tareas de comprension visual combinada con razonamiento.
- Soporte de tool calling / function calling (indicado por el tag endpoints_compatible y el ecosistema transformers).
- Capacidades de agente y razonamiento multi-paso, alineadas con el entrenamiento RLVR.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa integrada para acelerar la generacion.
- Modo de memoria condicional (engram) para recuperacion de patrones n-gram.

## Casos de uso

- Resolucion de problemas matematicos verificables: el modelo, entrenado con RLVR, puede emplearse en sistemas de tutoria o correccion automatica donde la respuesta final se valida con un solucionador simbolico, reduciendo el riesgo de pasos erroneos no detectados.
- Analisis de criptografia aplicada: util para revisar implementaciones de cifrados, detectar patrones debiles en esquemas de clave o asistir en la generacion de pruebas de concepto en entornos controlados, gracias a su especializacion en criptografia.
- Auditoria de seguridad asistida: el modelo puede analizar fragmentos de codigo o configuraciones en busca de vulnerabilidades conocidas y proponer mitigaciones, integrándose en pipelines de revision de codigo.
- Extraccion de informacion de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para procesar capturas de pantalla, diagramas de red o tablas escaneadas y convertirlas en texto estructurado o analisis.
- Agentes de razonamiento multi-paso con herramientas: mediante tool calling, puede orquestar llamadas a calculadoras, interpretes o APIs de escaneo para tareas de analisis tecnico encadenadas.
- Asistencia en investigacion en seguridad: como apoyo para explorar escenarios de ataque y defensa en laboratorios, con la ventaja de que las respuestas en dominios verificables pueden contrastarse automaticamente.
- Generacion de codigo en entornos bilingues (ingles/chino): adecuado para equipos que trabajan con documentacion tecnica en ambos idiomas y necesitan asistencia de codigo con contexto de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de 191,8 GB sugiere pesos en precision alta (posiblemente bf16/fp16) y un modelo de gran tamano. Para inferencia en bf16 se requeriria un multiplo de esa cifra en memoria, lo que apunta a configuraciones multi-GPU.
- GPU recomendadas: no disponibles de forma especifica; por el tamano del repo, se anticipan GPUs de centro de datos como A100 80 GB u H100 en configuracion multiple. No se confirma que quepa en RTX 4090 (24 GB) sin cuantizacion agresiva, y no se documentan variantes GGUF.
- Cabe en consumer GPU: no confirmado; sin cuantizaciones publicadas, es improbable en GPUs de 24 GB o menos.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con endpoints (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa deberia mejorar la latencia frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Inkling-2-Next | no disponible (MoE) | no disponible | Apache 2.0 | Restringido (gated) | Especializado en matematicas, ciberseguridad y criptografia; multimodal |
| thinkingmachines/Inkling-2-Small (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva; sin el ajuste especializado |
| Alternativas MoE open source de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion en dominios no verificables; el entrenamiento RLVR mitiga errores en matematicas y criptografia, pero no garantiza correccion fuera de esos ambitos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- Tamano del repositorio (191,8 GB) y ausencia de cuantizaciones documentadas dificultan el despliegue en hardware modesto.
- No se documentan sesgos conocidos, pero al derivar de un modelo base con datos de entrenamiento no especificados, pueden persistir sesgos de idioma y dominio.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer terminos adicionales que deben revisarse antes de produccion.
- El uso en ciberseguridad y criptografia debe limitarse a entornos autorizados; el modelo podria generar contenido sensible si se emplea sin salvaguardas.
- No hay informacion sobre longitud de contexto, numero de parametros ni benchmarks, lo que impide evaluar su idoneidad frente a alternativas consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/jeweled/Inkling-2-Next
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
