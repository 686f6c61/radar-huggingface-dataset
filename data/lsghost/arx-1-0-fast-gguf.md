# LSGHOST/Arx-1.0-Fast-GGUF

## Resumen

Arx-1.0-Fast-GGUF es la distribucion en formato GGUF del modelo ARX 1.0 Fast, publicada por el usuario LSGHOST en Hugging Face. Segun la model card, el modelo fue creado por Lucas Simioni Schiavan y la conversion a GGUF la genero la herramienta Alpha AI Factory. El repositorio pesa 4,6 GB e incluye pesos cuantizados Q4_K_M (formato preferente para CPU) y F16 como alternativa, lo que lo hace utilizable con llama.cpp y llama-cpp-python en equipos sin GPU dedicada.

La model card declara que los pesos originales en safetensors usan un tipo interno `arx10fast` con clase `Arx10FastForCausalLM`, mientras que la conversion GGUF se realizo sobre una arquitectura base `Qwen3_5ForConditionalGeneration` (`qwen3_5`). Esta discrepancia entre el tipo declarado y la arquitectura de conversion es un dato relevante para quien vaya a integrarlo: conviene verificar la compatibilidad real antes de desplegarlo.

La informacion publica es muy escasa: no se detallan parametros, contexto de entrenamiento, composicion del dataset ni resultados de benchmarks. El modelo esta etiquetado con licencia Apache 2.0 y declarado para portugues (`language: pt`), aunque la model card esta redactada en portugues. Con 13 descargas y 0 likes en el momento de la consulta, se trata de una publicacion de nicho con trazabilidad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo interno `arx10fast`; base de conversion GGUF `qwen3_5`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `n_ctx=8192`) |
| Tipos de cuantizacion | Q4_K_M (preferente), F16 |
| Idiomas soportados | portugues (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio con safetensors y GGUF) |

## Arquitectura y entrenamiento

La model card indica que el modelo original en safetensors utiliza un tipo interno `arx10fast` y la clase `Arx10FastForCausalLM`, lo que sugiere un transformer causal con cabeza de generacion de lenguaje. Para la conversion a GGUF se empleo como base la arquitectura `Qwen3_5ForConditionalGeneration` (`qwen3_5`), lo que implica que el grafo de inferencia en llama.cpp sigue el esquema de Qwen 3.5. No se especifica si el modelo usa atencion completa o alguna variante eficiente, ni si incorpora componentes MoE.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card unicamente describe el proceso de conversion y el uso basico con llama.cpp; no documenta el pipeline de entrenamiento. La etiqueta `alpha-ai-factory` apunta a que la publicacion se genero de forma automatizada por esa herramienta.

## Capacidades

- Generacion de texto autoregresiva en portugues, segun el campo `language: pt` de la model card.
- Inferencia en CPU mediante llama.cpp y llama-cpp-python, gracias a los pesos GGUF Q4_K_M y F16.
- Ejecucion local sin dependencia de servicios en la nube, con un repositorio de 4,6 GB.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del portugues declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Prototipado local en CPU: cargar el GGUF Q4_K_M con llama-cpp-python para probar generacion de texto en un portatil sin GPU, usando el ejemplo de la model card con `n_ctx=8192`.
- Experimentacion con llama.cpp: integrar el modelo en un pipeline de pruebas de llama.cpp para validar la compatibilidad de la arquitectura `qwen3_5` con distintas versiones del runtime.
- Generacion de texto en portugues para tareas de relleno o borrador: el modelo esta declarado para ese idioma, por lo que puede servir para generar texto auxiliar en aplicaciones de habla portuguesa.
- Despliegue en entornos con recursos limitados: el formato Q4_K_M reduce el peso a aproximadamente 4,6 GB en disco, lo que permite ejecutarlo en maquinas modestas frente a alternativas en F16.
- Evaluacion comparativa de cuantizaciones: usar los ficheros Q4_K_M y F16 del mismo repositorio para medir la perdida de calidad y el throughput entre ambas variantes.
- Base para fine-tuning o experimentacion academica: al estar bajo Apache 2.0, puede usarse como punto de partida en investigacion sobre modelos pequenos en portugues, siempre verificando antes la arquitectura real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 4,6 GB y el fichero Q4_K_M esta pensado para CPU, por lo que la huella en RAM ronda el tamano del fichero mas el contexto.
- GPU recomendadas: no disponible; el modelo esta orientado a inferencia en CPU segun la model card.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, pero no hay confirmacion oficial de parametros ni de requisitos de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`) y llama-cpp-python; no se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican parametros, contexto de entrenamiento ni composicion del dataset, lo que impide evaluar el modelo con rigor.
- Discrepancia de arquitectura: el tipo interno declarado (`arx10fast`) no coincide con la base de conversion (`qwen3_5`); conviene verificar que los pesos cargan correctamente en la version de llama.cpp que se use.
- Riesgo de alucinacion: no hay evaluaciones publicadas que permitan estimarlo.
- Cobertura idiomatica limitada: solo se declara portugues; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero al no haber documentacion sobre los datos de entrenamiento no puede descartarse la presencia de contenido con restricciones adicionales.
- Modelo de nicho: 13 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni comunidad documentada.
- La model card indica "Instrucoes privadas: True", lo que sugiere instrucciones no publicas en el proceso de creacion; esto reduce la reproducibilidad.
- No apto para produccion sin una evaluacion previa propia: no hay benchmarks, ni pruebas de robustez, ni garantias de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LSGHOST/Arx-1.0-Fast-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
