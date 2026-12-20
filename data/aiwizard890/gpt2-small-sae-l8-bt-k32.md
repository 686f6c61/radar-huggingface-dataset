# AiWizard890/gpt2-small-sae-l8-bt-k32

## Resumen

`AiWizard890/gpt2-small-sae-l8-bt-k32` es un repositorio de autoencoders dispersos (SAE, *Sparse Autoencoder*) entrenados sobre el modelo GPT-2 small y empaquetados para su uso con la libreria SAELens. No es un modelo de lenguaje generativo, sino una herramienta de interpretabilidad: descompone las activaciones internas de una capa concreta de GPT-2 small en caracteristicas dispersas y mas interpretables.

El repositorio contiene un unico SAE identificado como `blocks.8.hook_resid_pre`, es decir, entrenado sobre la salida residual antes de la capa 8 del transformer. El sufijo `bt-k32` sugiere un SAE de tipo *batch top-k* con k=32, aunque el autor no lo detalla en la model card. El tamano del repositorio es de 0,1 GB, coherente con los pesos de un SAE de dimension oculta moderada.

Su relevancia es acotada pero especifica: sirve para investigadores que quieran analizar las representaciones internas de GPT-2 small con SAELens sin entrenar su propio SAE, o como ejemplo reproducible de un pipeline de interpretabilidad mecanicista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Autoencoder (SAE) sobre activaciones de GPT-2 small, capa 8 (`blocks.8.hook_resid_pre`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; hereda la de GPT-2 small, 1024 tokens, como referencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB, cargable via `sae_lens.SAE.from_pretrained`) |

## Arquitectura y entrenamiento

El artefacto es un *sparse autoencoder* que reconstruye las activaciones residuales pre-capa 8 de GPT-2 small mediante una representacion dispersa de mayor dimension. La nomenclatura `bt-k32` apunta a un entrenamiento con *batch top-k* (seleccion de las k=32 activaciones mas grandes por lote), una variante de *top-k SAE* que impone dispersidad exacta sin penalizacion L1. No se especifican en la informacion disponible el numero de caracteristicas del diccionario, la tasa de expansion, el numero de tokens de entrenamiento ni la composicion del dataset.

No se ha publicado informacion sobre procesos de RLHF, DPO ni sobre innovaciones tecnicas adicionales mas alla del uso de la libreria SAELens. La unica capa cubierta es `blocks.8.hook_resid_pre`; no se incluyen SAEs para otras capas ni para submodulos de atencion o MLP.

## Capacidades

- Extraccion de caracteristicas dispersas de las activaciones residuales de la capa 8 de GPT-2 small.
- Carga directa mediante `SAE.from_pretrained("AiWizard890/gpt2-small-sae-l8-bt-k32", "<sae_id>")` con la libreria SAELens.
- Analisis de interpretabilidad mecanicista: identificacion de caracteristicas monossemanticas, circuitos y direcciones activas durante la inferencia de GPT-2 small.
- No genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.
- No dispone de soporte multilingue propio (depende del modelo base GPT-2 small sobre el que se entrena).
- No es un modelo de agentes ni de multi-step reasoning.

## Casos de uso

- Analisis de interpretabilidad de GPT-2 small: cargar el SAE con SAELens y proyectar activaciones de la capa 8 para identificar que caracteristicas se activan ante prompts concretos, facilitando estudios de mecanismos internos.
- Investigacion academica sobre SAEs: usar este SAE como referencia o linea base al comparar metodos de entrenamiento (top-k, batch top-k, JumpReLU, etc.) sobre la misma capa y modelo.
- Reproduccion de experimentos de interpretabilidad: al estar empaquetado con SAELens, permite reproducir pipelines de extraccion de caracteristicas sin reentrenar el SAE.
- Deteccion de caracteristicas asociadas a sesgos o toxicidad: inspeccionar que caracteristicas del diccionario se activan ante entradas sensibles y estudiar su correlacion con comportamientos del modelo base.
- Educacion y formacion: ejemplo practico y ligero (0,1 GB) para ensenar a estudiantes como funcionan los SAEs y como se integran en SAELens.
- Auditoria de modelos: analizar que representaciones internas de GPT-2 small se activan en dominios concretos (codigo, texto multilingue, etc.) como paso previo a estudios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el SAE (repo de 0,1 GB); se suma la memoria necesaria para ejecutar GPT-2 small (aproximadamente 0,5-1 GB en fp32, menos en fp16).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para analisis puntuales.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y en Apple Silicon via MPS.
- Opciones de despliegue: la libreria SAELens sobre PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del modelo base GPT-2 small y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| AiWizard890/gpt2-small-sae-l8-bt-k32 | SAE (batch top-k, k=32) | GPT-2 small, capa 8 | no disponible | Hugging Face |
| SAEs oficiales de OpenAI / SAELens para GPT-2 small | SAE (top-k, ReLU, etc.) | GPT-2 small, multiples capas | MIT (SAELens) | Hugging Face / SAELens |
| Josephbloom/gpt2-small-res-jb | SAE (JumpReLU) | GPT-2 small, multiples capas | MIT | Hugging Face |

La comparativa detallada con metricas de reconstruccion, dispersidad o interpretabilidad no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un SAE, no un modelo de lenguaje: no debe usarse para generacion de texto ni tareas de NLP.
- Solo cubre la capa 8 (`blocks.8.hook_resid_pre`); no proporciona caracteristicas de otras capas ni de submodulos de atencion o MLP.
- No se especifica la licencia, por lo que el uso comercial queda sin garantia legal hasta que el autor la declare.
- No se documentan el numero de caracteristicas, la tasa de expansion, el dataset de entrenamiento ni las metricas de calidad del SAE (reconstruccion, L0, interpretabilidad), lo que dificulta evaluar su robustez.
- El autor no indica si el SAE ha sido validado frente a SAEs de referencia; su calidad interpretativa es desconocida.
- Al heredar el modelo base GPT-2 small, las caracteristicas extraidas reflejan los sesgos y limitaciones de ese modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AiWizard890/gpt2-small-sae-l8-bt-k32
- Libreria SAELens: https://github.com/decoderesearch/SAELens
- Modelo base GPT-2 small: https://huggingface.co/openai-community/gpt2
