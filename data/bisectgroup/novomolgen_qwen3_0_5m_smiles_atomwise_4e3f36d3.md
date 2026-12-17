# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_4e3f36d3

## Resumen

NovoMolGen `qwen3_0_5m_smiles_atomwise_4e3f36d3` es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, publicado por el grupo bisectgroup. Su proposito es la generacion de moleculas representadas como cadenas SMILES, tarea conocida como molecular generation, dentro del dominio de la quimica computacional.

El modelo se construye sobre una arquitectura tipo Qwen3 (transformer causal, `text-generation`) y se ha entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. El checkpoint tiene un `d_model = 64` y un total de 473.024 parametros de pesos completos segun los metadatos del Hub, lo que lo situa en la categoria de modelos extremadamente pequenos, orientados a experimentacion y prototipado mas que a produccion.

Su relevancia actual es acotada pero especifica: sirve como ejemplo reproducible de entrenamiento muP en dominios cientificos, y su licencia Apache 2.0 permite reutilizacion comercial. Con 52 descargas y 0 likes en el Hub, se trata de un artefacto de investigacion de nicho, no de un modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (`text-generation`) |
| Parametros totales | 473.024 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / quimica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only adaptado a la generacion de secuencias SMILES. El checkpoint pertenece a la familia NovoMolGen y se ha entrenado bajo parametrizacion muP con anchura base `d_base = 384`. Para este checkpoint concreto, `d_model = 64`, lo que implica un multiplicador de lectura (`logit_mult`) de `384 / 64 = 6`.

Esta parametrizacion muP es el detalle tecnico mas relevante: la model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, porque los logits a anchuras distintas de `d_model = 384` tendrian una temperatura efectiva incorrecta. El uso previsto es cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de SMILES, orientada a la generacion de moleculas.
- Modelado de lenguaje causal autoregresivo sobre cadenas SMILES.
- Compatible con `transformers` y con `text-generation-inference` (tags del Hub).
- Compatible con endpoints (`endpoints_compatible`).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue ni modo de razonamiento (thinking mode).
- No se ha documentado soporte de vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas en quimica computacional: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, siempre que se cargue con `load_novomolgen` para respetar el escalado muP.
- Prototipado de pipelines de descubrimiento de farmacos: al ser un checkpoint de 473.024 parametros, permite iterar rapidamente en entornos de investigacion con recursos limitados.
- Experimentacion con parametrizacion muP: sirve como caso de estudio reproducible para validar tecnicas de escalado de logits en modelos de dominio cientifico.
- Fine-tuning sobre datasets quimicos propios: la licencia Apache 2.0 y el formato safetensors facilitan adaptar el checkpoint a conjuntos de moleculas especificos.
- Integracion en servicios de generacion via text-generation-inference: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint de generacion de texto.
- Educacion y demostraciones de modelos de lenguaje en dominios cientificos: su tamano reducido permite ejecutarlo en CPU o en GPU consumer para ilustrar el funcionamiento de un LM quimico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 473.024 parametros; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), `text-generation-inference` y endpoints compatibles. No se ha documentado soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Por categoria (generacion de moleculas con SMILES) existen alternativas como ChemGPT o MolGPT, pero no se han aportado datos que permitan una comparativa rigurosa de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin el multiplicador muP (`logit_mult = 6` para `d_model = 64`) produce logits con temperatura efectiva incorrecta.
- Tamano muy reducido (473.024 parametros): la calidad y coherencia de las moleculas generadas sera limitada en comparacion con modelos quimicos de mayor escala.
- No se ha documentado la validez quimica de las moleculas generadas ni metricas como validez, unicidad o novedad.
- No se ha documentado la longitud de contexto, lo que limita el diseno de prompts largos.
- No se ha documentado el conjunto de idiomas ni el comportamiento fuera del dominio SMILES.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion.
- Modelo de nicho con 52 descargas y 0 likes: no hay evidencia de adopcion ni de soporte activo.
- No se ha documentado el proceso de entrenamiento (datos, tokens, RLHF/DPO), lo que dificulta evaluar sesgos y riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_4e3f36d3
