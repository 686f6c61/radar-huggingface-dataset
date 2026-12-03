# bartowski/allenai_molmoweb2_4B-GGUF

## Resumen

MolmoWeb2 4B es un modelo vision-lenguaje especializado en automatizacion de navegador web, desarrollado por el Allen Institute for AI (Ai2). Se trata de un fine-tuning del modelo vision-lenguaje Qwen3.5-4B orientado a la tarea de "computer use": dado un objetivo en lenguaje natural y una captura de pantalla del navegador, el modelo genera una traza breve de razonamiento y emite la siguiente accion sobre la interfaz (clic, escritura, scroll o navegacion a una URL). La ficha que nos ocupa es la cuantizacion GGUF publicada por bartowski, que permite ejecutar el modelo en llama.cpp sobre hardware de consumo.

El modelo resuelve un problema concreto y creciente: convertir agentes de navegador en componentes desplegables localmente, sin depender de APIs propietarias de vision. Con 4.205.751.296 parametros totales en el checkpoint safetensors, se situa en la franja de modelos pequenos capaces de correr en GPU de consumo y en CPU, lo que lo hace atractivo para automatizacion de tareas web en entornos controlados.

La relevancia actual viene de su enfoque: no es un modelo generalista, sino un agente web entrenado con datasets especificos (MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding) y una licencia Apache 2.0 que permite uso comercial. La publicacion de cuantizaciones GGUF con soporte multimodal (fichero mmproj) amplia su accesibilidad a equipos sin GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (fine-tuning de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (el autor de la model card cita 5B para el checkpoint fuente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S (lista parcial en la informacion disponible) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la torre de vision); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer vision-lenguaje, y se afina especificamente para la tarea de agente web. La arquitectura combina una torre de vision que procesa capturas de pantalla del navegador con un decoder de lenguaje que genera, en primer lugar, una traza corta de razonamiento y, a continuacion, la accion concreta sobre la interfaz. El prompt utiliza el formato ChatML con etiquetas think para el razonamiento y un esquema XML de tool calling para las llamadas a funciones.

El entrenamiento se realizo sobre tres datasets propios de Ai2: MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, orientados respectivamente a la mezcla general de tareas web, a pregunta-respuesta visual y a localizacion de elementos en pantalla (grounding). La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La cuantizacion de bartowski se genero con llama.cpp release b12843, usa imatrix para preservar pesos sensibles y no emplea decodificacion especulativa.

## Capacidades

- Generacion de acciones de navegador a partir de capturas de pantalla: clic, escritura de texto, scroll y navegacion a URLs.
- Traza de razonamiento breve antes de cada accion (etiquetas think), lo que facilita la depuracion de agentes.
- Comprension de imagenes de interfaz (image-text-to-text) mediante el fichero mmproj en formato GGUF.
- Tool calling / function calling con un formato XML estructurado definido en el prompt del sistema.
- Razonamiento multi-paso orientado a completar una tarea de navegacion a lo largo de varias interacciones.
- Capacidades VQA y grounding de elementos sobre la pantalla, derivadas de los datasets de entrenamiento.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Automatizacion de tareas web repetitivas: el modelo recibe la captura del navegador y el objetivo ("rellena el formulario de alta"), y emite la siguiente accion de clic o escritura en cada paso, lo que permite construir agentes ligeros que corren en local.
- Testing end-to-end de aplicaciones web: integrado en un pipeline de CI, el modelo puede navegar por la aplicacion bajo prueba, detectar elementos por su representacion visual y generar las acciones necesarias para recorrer flujos criticos sin selectores fragiles.
- Extraccion de datos de portales sin API: el agente navega, localiza los campos relevantes mediante grounding y extrae la informacion visible, util para portales administrativos o de proveedores.
- Asistencia a usuarios en tareas de navegacion: dado un objetivo y la pantalla actual, el modelo propone el siguiente paso, lo que sirve como base para asistentes de accesibilidad o guias interactivas.
- Automatizacion de back-office en entornos controlados: con licencia Apache 2.0 y ejecucion local via llama.cpp, encaja en organizaciones que no pueden enviar capturas de pantalla a APIs externas por motivos de privacidad.
- Investigacion en agentes web: su tamano de 4B y su formato GGUF lo hacen util para experimentar con tecnicas de prompting, memoria y planificacion en agentes de navegador sin grandes presupuestos de computo.
- Prototipado rapido de flujos RPA: el modelo puede sustituir scripts de automatizacion basados en coordenadas fijas por decisiones visuales adaptativas durante la fase de prototipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q4_K_M (2,74 GB de pesos) mas el fichero mmproj y el contexto; en torno a 4,5-5 GB con Q8_0 (4,48 GB de pesos); unos 9 GB con bf16 (8,42 GB de pesos).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para bf16 y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas usando Q4_K_M o Q5_K_M; tambien en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (release b12843 o posterior, con soporte mmproj para vision), Ollama y otros frontends compatibles con GGUF; los endpoints convierten el modelo en compatible con APIs tipo OpenAI segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2 4B (esta ficha, GGUF) | 4,2B | no disponible | Agente web multimodal | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | Vision-lenguaje generalista | no disponible en esta informacion | safetensors en Hugging Face |
| Alternativas de agente web de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Es un modelo especializado en navegacion web: fuera de ese dominio su calidad como modelo generalista sera inferior a la de su base Qwen3.5-4B.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la generacion de acciones; en produccion conviene validar cada accion antes de ejecutarla.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni tasas de exito en tareas web en la informacion disponible.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas que requieran historiales largos de interaccion.
- Requiere el fichero mmproj para procesar imagenes; sin el, el modelo solo funciona como texto.
- La model card del cuantizador cita 5B parametros para el checkpoint fuente, mientras que los safetensors reportan 4,2B; conviene verificar el dato en el repositorio original antes de dimensionar el hardware.
- Aunque la licencia es Apache 2.0, el uso comercial de un agente que opera sobre sitios de terceros debe respetar los terminos de servicio de dichos sitios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/allenai_molmoweb2_4B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B
- Fichero Q4_K_M recomendado: https://huggingface.co/bartowski/allenai_molmoweb2_4B-GGUF/blob/main/allenai_molmoweb2_4B-Q4_K_M.gguf
- llama.cpp (release b12843): https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
