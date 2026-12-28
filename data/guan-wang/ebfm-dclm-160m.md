# guan-wang/EBFM-DCLM-160M

## Resumen

EBFM-DCLM-160M (denominado EBFM-DCLM-135M en la model card del autor) es un modelo de lenguaje de tipo energy-based (EBFM, energy-based foundation model) desarrollado por guan-wang dentro del proyecto OpenEBFM, mantenido por el laboratorio datamllab. Se publica como exportación compatible con Hugging Face Transformers de un checkpoint de preentrenamiento, con tarea declarada `fill-mask` y arquitectura personalizada (variante d12) implementada mediante código remoto (`trust_remote_code=True`).

El modelo cubre la escala de 135 millones de parámetros (el Hub reporta 135.390.720 pesos) y fue entrenado sobre el dataset DCLM. La arquitectura emplea 12 bloques transformer con dimensión de embedding de 768, 6 cabezas de atención, vocabulario de 32.768 tokens y una longitud de contexto de 2.048 tokens. Su relevancia radica en que propone un paradigma alternativo a los modelos autorregresivos convencionales: modelos energéticos escalables como foundation learners, según el informe técnico asociado (arXiv:2610.33005, "OpenESM: Energy-Steered Models Are Scalable Foundation Learners").

La licencia MIT y el formato estándar safetensors facilitan su evaluación, aunque el uso de código personalizado introduce requisitos adicionales de revisión de seguridad y de dependencias (torch, transformers, tiktoken).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado OpenEBFM (variante d12), modelo de lenguaje basado en energia |
| Parametros totales | 135.390.720 (escala declarada: 135M; el repositorio se titula 160M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el vocabulario tiktoken de 32.768 tokens sugiere cobertura multilingue, pero no se especifica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con código remoto `modeling_ebfm.py` y `configuration_ebfm.py` |

Detalles adicionales de configuracion: 12 bloques transformer, dimension de embedding 768, 6 cabezas de atencion, tamano de vocabulario 32.768, tamano del repositorio 1,8 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer personalizada denominada OpenEBFM, implementada en el repositorio `datamllab/openebfm`. La variante d12 consta de 12 bloques transformer con dimension de embedding de 768 y 6 cabezas de atencion. A diferencia de los modelos autorregresivos convencionales, se presenta como un modelo de lenguaje basado en energia (energy-based language model), con una cabecera de tipo `fill-mask` y un diccionario de metricas propio (`token_bytes.pt`) empleado por OpenEBFM. La implementacion no es nativa de Transformers: requiere cargar codigo remoto con `trust_remote_code=True` y revisar la implementacion de `modeling_ebfm.py` y `configuration_ebfm.py`.

El entrenamiento corresponde a la etapa de preentrenamiento sobre el dataset DCLM (DataComp-LM). No se dispone en la informacion proporcionada de datos sobre el numero de tokens vistos, la composicion exacta del dataset, ni si se aplicaron etapas de ajuste como RLHF o DPO. El informe tecnico asociado es "OpenESM: Energy-Steered Models Are Scalable Foundation Learners" (Pu et al., arXiv:2610.33005), que describe el marco de modelos energéticos escalables; no se detallan en la model card innovaciones concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Relleno de mascaras (fill-mask): tarea principal declarada en el pipeline del Hub, con salida de logits por posicion.
- Modelado de lenguaje enmascarado mediante formulacion energetica, orientado a puntuar y completar secuencias.
- Generacion de representaciones contextuales a partir de secuencias de hasta 2.048 tokens.
- Compatibilidad con el ecosistema Transformers mediante `AutoModelForMaskedLM` y `AutoTokenizer` con codigo remoto.
- Soporte de tokenizacion propia basada en tiktoken (vocabulario de 32.768 tokens) con serializacion en `tokenizer.pkl`.
- Capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling, function calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Evaluacion de modelos energeticos en investigacion: permite reproducir y analizar el comportamiento de un modelo EBFM de 135M entrenado sobre DCLM como linea base para comparar con transformers autorregresivos de tamano similar.
- Relleno de texto enmascarado (cloze) para tareas de comprension: el modelo puntua y completa huecos en secuencias de hasta 2.048 tokens, util para evaluacion de conocimiento y probing.
- Puntuacion de secuencias: los logits de la cabecera de tipo fill-mask permiten derivar puntuaciones de verosimilitud o energia para ranking de candidatos en tareas de seleccion.
- Investigacion sobre mecanismos de energia en NLP: sirve como punto de partida para estudiar como se comporta la formulacion energetica frente a softmax convencional en escala pequena.
- Experimentos de destilacion o inicializacion: un checkpoint de preentrenamiento de 135M con licencia MIT puede servir como init para ajustes posteriores en tareas especificas de dominio.
- Docencia y pruebas de reproducibilidad: su tamano y licencia abierta permiten ejecutar el modelo en GPU de consumo para ilustrar el pipeline de modelos con codigo remoto en Transformers.
- Benchmarking de implementaciones: el repositorio incluye `token_bytes.pt` y utilidades de OpenEBFM para medir metricas basadas en bytes por token, util para evaluar el comportamiento del tokenizador frente a otros vocabularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos reportan 135.390.720 parametros; en float32 ocupan aproximadamente 542 MB, en float16/bfloat16 unos 271 MB. El tamano del repositorio es de 1,8 GB, lo que incluye pesos, tokenizer y ficheros auxiliares.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede cargar el modelo en precision media; tarjetas como RTX 3060, RTX 4090, A10, A100 o H100 son suficientes y sobradas para un modelo de esta escala.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (GTX 1660 en adelante, RTX 20xx/30xx/40xx) y tambien en CPU para inferencia puntual.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (flujo documentado); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura personalizada en la informacion disponible. El soporte de tiktoken y codigo remoto sugiere que la via principal es Python con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-DCLM-160M (este) | 135.390.720 | 2.048 | Transformer personalizado OpenEBFM (energy-based) | MIT | Hugging Face, codigo remoto |
| GPT-2 small | ~124M | 1.024 | Transformer autorregresivo | MIT | Hugging Face |
| BERT base | ~110M | 512 | Transformer encoder bidireccional | Apache 2.0 | Hugging Face |
| RoBERTa base | ~125M | 512 | Transformer encoder bidireccional | MIT | Hugging Face |

La comparativa se limita a referencias de escala similar porque no se dispone de resultados de benchmark publicados para EBFM-DCLM-160M que permitan contrastar rendimiento numerico. Frente a GPT-2 small, el modelo ofrece contexto doble (2.048 frente a 1.024) y un enfoque energetico en lugar de autorregresivo; frente a BERT y RoBERTa, la ventana de contexto es cuatro veces mayor, a costa de requerir codigo remoto y de estar menos soportado por herramientas de despliegue estandar.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: la carga ejecuta codigo Python del repositorio (`modeling_ebfm.py`, `configuration_ebfm.py`), lo que implica revisar y auditar el codigo antes de usarlo en produccion.
- Soporte limitado de ecosistema: al ser una arquitectura personalizada fuera de Transformers nativo, herramientas como vLLM, TGI, llama.cpp u Ollama no estan confirmadas y pueden no funcionar sin adaptaciones.
- Discrepancia de nomenclatura: el repositorio se llama EBFM-DCLM-160M mientras que la model card lo denomina EBFM-DCLM-135M y el Hub reporta 135.390.720 parametros; conviene verificar la configuracion exacta en `config.json`.
- Contexto corto (2.048 tokens): inadecuado para tareas que requieran ventanas largas.
- Idiomas no declarados: no se especifica cobertura ni calidad multilingue, por lo que no se recomienda su uso en tareas multilingues sin evaluacion previa.
- Etapa de preentrenamiento unicamente: no se documentan ajustes de instrucciones, RLHF ni DPO, por lo que no se espera un comportamiento de asistente ni de chat.
- Riesgo de alucinacion y sesgos no evaluados: no se publican analisis de sesgo ni evaluaciones de seguridad en la informacion disponible.
- Tarea principal `fill-mask`: no esta documentado un modo de generacion autorregresiva, por lo que no debe asumirse capacidad de generacion libre de texto.
- Licencia MIT: permite uso comercial y modificacion, pero la ausencia de garantias y la responsabilidad sobre la ejecucion de codigo remoto recaen en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFM-DCLM-160M
- Repositorio OpenEBFM: https://github.com/datamllab/openebfm
- Informe tecnico (arXiv:2610.33005): https://huggingface.co/papers/2610.33005
