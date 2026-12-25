# LaertesAI/Telemach-1.5B

## Resumen

Telemach-1.5B es un modelo de lenguaje especializado en generacion de codigo de 1.543.714.304 parametros, desarrollado por LaertesAI y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, orientado a su uso como trabajador local de implementacion rapida dentro del arnes de agentes Penelope. La propuesta del autor es que un modelo pequeno y verificado localmente asuma la generacion de unidades de codigo acotadas y comprobables mediante pruebas, reduciendo el consumo de tokens en la nube.

El modelo se ha post-entrenado con RLVR (reinforcement learning con recompensas verificables) basado en GRPO, empleando retroalimentacion de pruebas unitarias y del compilador. Segun los datos declarados por el autor, supera a su modelo base en todas las suites oficiales de EvalPlus, con incrementos de entre +2,4 y +5,3 puntos, y reduce el uso de tokens en la nube un 91,4 % en construcciones DAG multi-modulo verificadas con Penelope.

Su relevancia actual reside en que demuestra que un modelo denso de 1,5B parametros puede alcanzar resultados competitivos en HumanEval+ (68,3 %) frente a modelos sensiblemente mayores, siendo ejecutable en portatiles y GPU de consumo gracias a sus cuantizaciones GGUF (Q4_K_M de aproximadamente 1,0 GB). Los idiomas declarados son ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (familia Qwen2.5-Coder) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0, Q4_K_M); pesos nativos en BF16 |
| Idiomas soportados | Ingles, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio LaertesAI/Telemach-1.5B-GGUF |

## Arquitectura y entrenamiento

Telemach-1.5B es un transformer denso de decodificacion autoregresiva derivado de Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parametros. El ajuste se ha realizado mediante GRPO con recompensas verificables (RLVR), es decir, senales de recompensa obtenidas de pruebas unitarias ejecutables y de la salida del compilador, en lugar de preferencias humanas. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

El modelo esta pensado para integrarse en el arnes Penelope (implementado en Rust), que descompone una tarea en unidades de codigo pequenas y verificables mediante compuertas de prueba deterministas. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. El repositorio tiene un tamano de 3,1 GB, con los pesos BF16 ocupando aproximadamente 2,9 GB.

## Capacidades

- Generacion de codigo: implementacion de funciones y modulos con foco en la correccion funcional verificada por tests.
- Razonamiento de apoyo al codigo: descomposicion en unidades pequenas orientadas a una interfaz y una prueba concreta.
- Generacion de texto conversacional: hereda el formato de chat del modelo base (apply_chat_template).
- Soporte de agentes: preparado para el arnes Penelope y para flujos de implementacion por tareas acotadas.
- Multilingue limitado: ingles y aleman declarados como idiomas de la model card.
- No se dispone de informacion sobre capacidades de vision, audio, tool calling/function calling formal ni modo de razonamiento explicito.

## Casos de uso

- Implementacion de funciones y modulos en un arnes de pruebas deterministas: Penelope descompone el trabajo en unidades y Telemach las implementa localmente, validandose con tests que solo dejan pasar el codigo correcto. El modelo es adecuado porque se ha optimizado precisamente con retroalimentacion de pruebas y compilador.
- Autocompletado y edicion en el IDE: al pesar 1,5B y disponer de GGUF Q4_K_M de aproximadamente 1,0 GB, puede ejecutarse en local en portatil o GPU de baja VRAM para sugerencias y ediciones de codigo con latencia baja, sin enviar codigo a la nube.
- Reduccion de costes en pipelines de agentes: en lugar de delegar toda la generacion de codigo a un modelo remoto o a uno de mayor tamano, el modelo cubre los slots de implementacion repetitivos y deja para la nube solo la planificacion o las tareas complejas; el autor documenta un ahorro del 91,4 % de tokens en la nube en un DAG de tres modulos.
- Generacion de pruebas unitarias y correccion de fragmentos: puede utilizarse para escribir tests y corregir funciones a partir de mensajes de error del compilador, aprovechando su entrenamiento con feedback compilador.
- Entorno de desarrollo con aislamiento de datos: el despliegue local con Ollama, llama.cpp o LM Studio permite procesar codigo sensible sin salida a servidores externos, gracias a la licencia Apache 2.0 y a los formatos GGUF.
- Evaluacion e investigacion en RLVR: sirve como linea base reproducible para estudiar recompensas verificables en modelos pequenos, comparando resultados frente al base Qwen2.5-Coder-1.5B-Instruct mediante el runner oficial de EvalPlus.
- Despliegue en entornos con hardware modesto: mediante vLLM, Ollama o llama.cpp es viable atender peticiones de generacion de codigo de baja concurrencia en CPU o en GPU de consumo.

## Benchmarks y rendimiento

Los resultados que siguen son los declarados por el autor en el model-index y en la model card, evaluados con evalplus.evaluate --backend vllm --greedy (temperatura 0,0) sobre las suites completas. No estan verificados por terceros.

| Suite | Qwen2.5-Coder-1.5B-Instruct (base) | Telemach-1.5B | Delta |
|---|---:|---:|---:|
| EvalPlus HumanEval (164 tareas), pass@1 | 70,1 % (115/164) | 73,2 % (120/164) | +3,1 pts |
| EvalPlus HumanEval+ (164 tareas), pass@1 | 65,9 % (108/164) | 68,3 % (112/164) | +2,4 pts |
| EvalPlus MBPP (378 tareas), pass@1 | 68,5 % (259/378) | 72,5 % (274/378) | +4,0 pts |
| EvalPlus MBPP+ (378 tareas), pass@1 | 59,8 % (226/378) | 65,1 % (246/378) | +5,3 pts |

| Rendimiento en Penelope (DAG de 3 modulos: models -> storage -> service) | Pruebas superadas | Tokens en la nube | Tokens locales | Ahorro en la nube |
|---|---:|---:|---:|---:|
| Monolito en la nube en solitario | 3 / 3 | 56.977 | 0 | Base |
| Hibrido Penelope con Telemach-1.5B (8/8 slots en local) | 3 / 3 | 4.890 | 2.544 | -91,4 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB en BF16 (pesos de 2,9 GB), en torno a 1,65 GB con GGUF Q8_0 y aproximadamente 1,0 GB con GGUF Q4_K_M.
- GPU de centro de datos y servidor: A100, H100 y similares son compatibles, aunque el modelo esta sobredimensionado para esas tarjetas; se desplegaria con vLLM para atender varias peticiones simultaneas.
- GPU de consumo: cabe con holgura en RTX 4090, RTX 3090 y cualquier GPU con 4 GB o mas de VRAM; tambien es viable en CPU con los GGUF.
- Opciones de despliegue: vLLM (vllm serve LaertesAI/Telemach-1.5B --dtype bfloat16), Ollama con hf.co/LaertesAI/Telemach-1.5B-GGUF:Q8_0 o Q4_K_M, llama.cpp (llama-cli -hf LaertesAI/Telemach-1.5B-GGUF:Q8_0) y LM Studio buscando LaertesAI/Telemach-1.5B-GGUF. El tag text-generation-inference sugiere compatibilidad con TGI, aunque no se documentan detalles.
- Latencia y throughput: no disponible. El autor describe el modelo como rapido y apto para portatiles y GPU de baja VRAM, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ (pass@1) | MBPP+ (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Telemach-1.5B | 1,5B | No disponible | 68,3 % (autor) | 65,1 % (autor) | Apache 2.0 | Hugging Face, GGUF, Ollama, LM Studio |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible | 65,9 % (autor) | 59,8 % (autor) | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | No disponible | aproximadamente 63,4 % (cita del autor) | aproximadamente 56-58 % (cita del autor) | Llama 3.1 Community License | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | No disponible | 64,6 % (cita del autor) | No disponible | Licencia DeepSeek | Hugging Face |
| Codestral-22B-v0.1 | 22B | No disponible | 63,3 % (cita del autor) | No disponible | Licencia Mistral (no Apache) | Hugging Face |

Las cifras de modelos de terceros provienen de la comparacion publicada en la model card y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Sesgos: no se ha publicado documentacion sobre sesgos. Al heredar el prefiltrado y el entrenamiento del modelo base, puede reproducir los sesgos presentes en Qwen2.5-Coder, y no se ha auditado.
- Alucinacion: como todo modelo de decodificacion, puede producir codigo plausible pero incorrecto. El propio autor recomienda usarlo dentro de un arnes con compuertas de prueba; sin verificacion determinista, el riesgo de errores silenciosos es alto.
- Alcance: el autor advierte que no esta disenado para refactorizaciones de arquitectura abiertas sobre repositorios completos, sino para generacion local de funciones y modulos acotados.
- Contexto: no se ha publicado la longitud de la ventana de contexto, lo que impide dimensionar tareas que requieran ficheros extensos o conversaciones largas; el modelo base de la familia Qwen2.5 admite ventanas mayores, pero no se confirma aqui.
- Idiomas: solo se declaran ingles y aleman. No hay garantia de rendimiento en castellano ni en otros idiomas.
- Verificacion de resultados: los benchmarks son declarados por el autor (verified: false) y la comparativa con modelos de terceros procede de su model card, sin replica independiente.
- Licencia: Apache 2.0 permite uso comercial, pero el uso queda supeditado a lo que permita la licencia del modelo base Qwen2.5 (tambien Apache 2.0 en este caso).
- Estado de publicacion: el repositorio se creo el 21 de diciembre de 2026 y se actualizo el 24 del mismo mes, con 235 descargas y 0 likes. Conviene no considerarlo un modelo asentado en el ecosistema hasta contar con evaluaciones independientes.

## Enlaces

- [Hugging Face: LaertesAI/Telemach-1.5B](https://huggingface.co/LaertesAI/Telemach-1.5B)
- [Hugging Face: LaertesAI/Telemach-1.5B-GGUF](https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF)
- [Hugging Face: LaertesAI/Telemach-7B](https://huggingface.co/LaertesAI/Telemach-7B)
- [Hugging Face Spaces: Nostos-0.6B-Tool-Calling-Demo](https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo)
- [GitHub: LaertesAI/Penelope](https://github.com/LaertesAI/Penelope)
- [Imagen de portada](https://huggingface.co/LaertesAI/Telemach-1.5B/resolve/main/assets/telemach-1.5b-hero.png)
- [Modelo base: Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
