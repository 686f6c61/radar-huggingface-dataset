# francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed455

## Resumen

`rus-cyrl-100mb-100mb-bottomsplit_seed455` es un ajuste fino (SFT) del modelo base `goldfish-models/rus_cyrl_100mb`, publicado por el usuario `francesca9805`. El modelo base pertenece a la familia Goldfish, un conjunto de modelos pequenos entrenados por separado para distintos idiomas y sistemas de escritura, con el objetivo de estudiar el comportamiento de modelos de lenguaje en regimenes de bajos recursos y multilingues. En este caso, el identificador sugiere un corpus de aproximadamente 100 MB de texto en ruso escrito en alfabeto cirilico.

El ajuste se ha realizado con TRL 0.23.0 sobre Transformers 4.56.2 y PyTorch 2.11.0, empleando el metodo de supervised fine-tuning. El resultado es un modelo de 124.770.816 parametros (unos 125 millones) con arquitectura GPT-2, empaquetado en safetensors y con un tamano de repositorio de 1,5 GB. Por su escala, es un modelo de investigacion mas que un sistema de produccion: sirve para experimentar con tokenizadores, tecnicas de ajuste y evaluacion de modelos pequenos en lenguas no inglesas.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (solo la plantilla autogenerada por TRL), sin licencia declarada de forma explicita y sin datos de benchmarks. Aun asi, documentarlo permite entender el ecosistema Goldfish y las practicas de ajuste fino con TRL en modelos de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via llama.cpp/GGUF no confirmada) |
| Idiomas soportados | no disponible (el identificador sugiere ruso en cirilico) |
| Licencia | no disponible (la model card indica "licence: license" sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-2 del modelo base `goldfish-models/rus_cyrl_100mb`: un transformer decoder-only con atencion causal, pensado para generacion de texto autoregresiva. Con 124,77 millones de parametros, se situa en la misma liga que GPT-2 small (124 M), lo que implica una huella de memoria reducida y una velocidad de inferencia alta en hardware modesto, a costa de una capacidad limitada de razonamiento y de conocimiento factual.

El entrenamiento consistio en un ajuste fino supervisado (SFT) mediante TRL, segun la model card. No se documentan el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si hubo etapas de RLHF o DPO. La referencia a Weights & Biases en la model card apunta a una ejecucion concreta del autor, pero no se aportan metricas de perdida ni curvas de evaluacion en el texto disponible. Tampoco se detalla ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en el idioma y sistema de escritura del modelo base (presumiblemente ruso en cirilico).
- Ajuste fino supervisado orientado a seguir instrucciones simples, segun el pipeline SFT de TRL.
- Compatibilidad con `transformers` y con el pipeline `text-generation`, incluyendo el formato de chat con roles (`user`) que muestra la model card.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles (tags del repositorio).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el identificador sugiere especializacion en un unico idioma/escritura.

## Casos de uso

- Investigacion sobre tokenizadores y modelos pequenos: el modelo sirve como punto de partida para estudiar como afecta el ajuste fino SFT a un modelo base de 125 M en un idioma concreto, comparando con el checkpoint original de Goldfish.
- Experimentos de bajo coste en generacion de texto: al caber en una GPU de consumo, permite iterar rapidamente en prompts y decodificacion sin incurrir en costes de infraestructura.
- Evaluacion de tecnicas de SFT con TRL: util para reproducir y comparar configuraciones de entrenamiento (learning rate, epochs, seeds) sobre un modelo base documentado.
- Prototipado de asistentes conversacionales simples en ruso: el formato de chat de la model card permite probar respuestas de un turno, aunque la calidad esperable es limitada por el tamano.
- Docencia y formacion: ejemplo practico de pipeline completo (modelo base, SFT, publicacion en Hugging Face, integracion con W&B) para cursos de ajuste fino.
- Pruebas de integracion con TGI y endpoints compatibles: sirve para validar despliegues ligeros de modelos de 125 M en infraestructura de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 500 MB solo para pesos (124,77 M x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en FP16/BF16: aproximadamente 250 MB para pesos; en cuantizacion de 8 bits, unos 125 MB; en 4 bits, unos 65 MB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), text-generation-inference (declarado en tags), y potencialmente llama.cpp/Ollama si se genera una conversion a GGUF (no confirmada).
- Latencia y throughput: no disponibles; por el tamano, se espera una latencia muy baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed455 | 124,77 M | no disponible | no disponible | Hugging Face (0 descargas) |
| goldfish-models/rus_cyrl_100mb (modelo base) | ~125 M (estimado) | no disponible | no disponible en esta ficha | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente replicado |
| Modelos Goldfish de otros idiomas/escrituras | ~125 M (estimado) | no disponible | no disponible en esta ficha | Hugging Face |

La comparacion se limita a modelos de la misma escala; no se dispone de datos de rendimiento para establecer diferencias cualitativas.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento superior al modelo base.
- Model card minima: la informacion se limita a la plantilla autogenerada por TRL; no hay datos de dataset, hiperparametros ni evaluacion.
- Licencia ambigua: la model card indica "licence: license" sin especificar terminos; no se puede confirmar el uso comercial. Conviene contactar con el autor o consultar la licencia del modelo base Goldfish.
- Riesgo de alucinacion: elevado en un modelo de 125 M, especialmente en tareas factuales o de razonamiento multi-paso.
- Sesgos: no documentados; al entrenarse sobre un corpus de un idioma y escritura concretos, puede reflejar sesgos del corpus original.
- Limitaciones de contexto e idioma: no se especifica la ventana de contexto ni los idiomas cubiertos; el identificador sugiere uso restringido al ruso en cirilico.
- Uso en produccion: no recomendado sin una evaluacion previa exhaustiva; es un artefacto de investigacion con cero adopcion registrada.
- Fecha de creacion futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed455
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Ejecucion de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/nndlew0h
- Repositorio TRL: https://github.com/huggingface/trl
