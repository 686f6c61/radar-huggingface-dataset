# IsValorum/Inkling-2-Mini-pi-adapted-BF16-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-BF16-GGUF es un artefacto de cuantizacion en formato GGUF (precision BF16) del modelo multimodal Inkling-2-Mini-pi-adapted, publicado por el usuario IsValorum bajo el marco de trabajo que denomina "APEX". El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y texto, adaptado mediante LoRA para tareas agenticas y de generacion de codigo (el sufijo "pi-adapted" y la etiqueta "harness-adapter" asi lo indican). Cuenta con aproximadamente 26.070 millones de parametros totales y un repositorio de 52,2 GB, coherente con un almacenamiento en BF16.

La relevancia de esta publicacion es practica: se trata de un artefacto listo para su uso con llama.cpp y ecosistemas compatibles (Ollama, servidores GGUF), lo que permite desplegar un modelo MoE multimodal de ~26B en infraestructura local sin depender de pesos en safetensors. El autor lo presenta como "artefacto de preparacion APEX", es decir, la base a partir de la cual se generaran las distintas cuantizaciones (tiers) que incluirian mapas de tensores.

No obstante, la informacion publicada es muy limitada: la model card no incluye datos sobre contexto, idiomas, composicion del dataset de entrenamiento, resultados de benchmarks ni detalles de la arquitectura mas alla de las etiquetas. Todo lo que no consta se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (segun etiquetas del autor) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este artefacto); el autor menciona tiers cuantizados adicionales con mapas de tensores, pero no detalla los tipos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |
| Tamano del fichero | 52.226.509.504 bytes (~52,2 GB) |
| SHA256 | cc64738e81b1baa169f0d3fa7573f304df1becf8c2f66f54f1648d1f7499d1b8 |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted (revision 14b5b5ad446a7686eb9cc9f0accfc4e7e4cb0ec2) |
| Fuente del artefacto GGUF | ggml-org/Inkling-2-Mini-GGUF (revision 0bdc580634ceac4c4d921f452777bf44228de9af) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un modelo de arquitectura MoE (etiqueta "moe") con capacidad de procesamiento de imagen y texto (pipeline "image-text-to-text" y etiqueta "vision"). El sufijo "pi-adapted" y la etiqueta "lora" sugieren que el modelo base fue ajustado mediante un adaptador LoRA para un "harness" (arnes) orientado a agentes, probablemente el sistema denominado "pi" o "harbor" en las etiquetas. No se especifica el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de atencion.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo o datos multimodales), ni si hubo fases de RLHF, DPO o ajuste por preferencias. El proceso de cuantizacion a GGUF BF16 se realizo a partir del repositorio ggml-org/Inkling-2-Mini-GGUF, aplicando posteriormente el adaptador pi-adapted, segun la model card. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta "conversational").
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text, etiqueta "vision").
- Razonamiento agentico y multi-paso (etiquetas "agents", "agentic", "harbor", "pi").
- Generacion de codigo (etiqueta "coding").
- Integracion con herramientas y function calling a traves del adaptador "harness-adapter".
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de cuantizacion y despliegue via llama.cpp.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes autonomos de codigo: el adaptador pi-adapted y las etiquetas agentic/coding permiten usar el modelo como nucleo de un agente que planifica, edita ficheros y ejecuta pasos multi-paso en un entorno de desarrollo.
- Automatizacion de tareas de oficina con vision: al aceptar entrada imagen-texto, puede extraer informacion de capturas, diagramas o documentos escaneados y continuar la conversacion en texto.
- Asistente conversacional con contexto de herramientas: la etiqueta endpoints_compatible y el soporte de function calling lo hacen apto para desplegarse tras una API compatible con OpenAI y orquestar llamadas a servicios externos.
- Procesamiento local en estaciones de trabajo: al estar en GGUF BF16, puede cargarse con llama.cpp en equipos con suficiente memoria, sin necesidad de GPUs de datacenter, para prototipado y pruebas de agentes.
- Generacion de codigo asistida en pipelines de CI: el modelo puede integrarse como paso de revision o generacion de parches dentro de un flujo automatizado, siempre que se valide la salida.
- Investigacion sobre adaptadores LoRA y cuantizacion: el artefacto sirve como referencia para estudiar como se comporta un MoE multimodal de ~26B tras aplicar un adaptador y convertir a GGUF BF16.
- Despliegue de demos multimodales: por su licencia Apache 2.0 y formato GGUF, es adecuado para demos internas de imagen-texto sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el fichero ocupa ~52,2 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM unificada) mas overhead de contexto y cache KV; en la practica, 56-64 GB es un minimo realista.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB no bastan para BF16 completo; se requeriria cuantizacion adicional).
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) ni en una RTX 3090 en BF16; seria necesario esperar a los tiers cuantizados (Q4, Q5, Q8) que el autor menciona, o usar RAM del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (si se importa el GGUF), servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE multimodal de ~26B con adaptador agentico) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta contexto, idiomas, dataset ni evaluaciones, lo que impide garantizar su comportamiento en produccion.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks, no se puede estimar su fiabilidad en tareas de codigo o agenticas.
- El adaptador pi-adapted esta orientado a un "harness" concreto; fuera de ese entorno, su rendimiento agentico puede degradarse.
- El tamano BF16 (~52 GB) lo hace inviable en GPUs de consumo individuales; requiere cuantizacion adicional o hardware de gama alta.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base (harness-hub/Inkling-2-Mini-pi-adapted) y de los datos de entrenamiento originales antes de un uso comercial.
- No se especifican sesgos conocidos ni limitaciones de idioma; se desconoce si el modelo esta optimizado para castellano.
- El artefacto es una base de cuantizacion sin mapa de tensores adjunto; los tiers cuantizados con mapas se publicarian por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-BF16-GGUF
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Fuente GGUF original: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
