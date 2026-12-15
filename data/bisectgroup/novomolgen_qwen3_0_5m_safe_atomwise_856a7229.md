# bisectgroup/NovoMolGen_qwen3_0_5m_safe_atomwise_856a7229

## Resumen

NovoMolGen_qwen3_0_5m_safe_atomwise_856a7229 es un checkpoint de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup, orientado a la generacion de moleculas mediante una arquitectura tipo Qwen3 adaptada al dominio de la quimica. El modelo emplea una tokenizacion atomwise (por atomos) y se ha entrenado bajo parameterizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que permite escalar la anchura del modelo sin reajustar hiperparametros.

Con 473.024 parametros totales (aproximadamente 0,5 millones), se trata de un modelo extremadamente pequeno, disenado mas como componente de investigacion o como pieza dentro de pipelines de generacion molecular que como un LLM de proposito general. Su relevancia actual radica en que ejemplifica el uso de tecnicas de escalado muP aplicadas a modelos de dominio cientifico y en que expone un caveat tecnico critico: la escala de lectura de logits debe multiplicarse por 384 / d_model (en este checkpoint, 6) para obtener una temperatura efectiva correcta.

El checkpoint se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) con parameterizacion muP |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales relevantes: d_model = 64, d_base = 384, logit_mult = 384 / 64 = 6. Tamano del repositorio en el Hub: 0.0 GB. Libreria: transformers. Pipeline: text-generation.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Qwen3, adaptada a la generacion de secuencias de atomos (tokenizacion atomwise) en lugar de texto en lenguaje natural. La anchura del modelo es d_model = 64, muy por debajo de la anchura base muP de 384, lo que implica que la lectura de logits debe escalarse por un factor de 6 para mantener la temperatura efectiva coherente con la parameterizacion de entrenamiento.

El entrenamiento se ha realizado bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre distintas anchuras de modelo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

Un detalle critico de implementacion: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que los logits tendrian una temperatura efectiva incorrecta. La carga debe realizarse mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado.

## Capacidades

- Generacion de moleculas representadas como secuencias atomwise.
- Modelado de lenguaje causal sobre vocabulario quimico (no texto natural).
- Compatibilidad con transformers y text-generation-inference.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (el dominio es quimico, no linguistico).
- No se documenta modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear secuencias atomwise que representan moleculas validas, utilizables como punto de partida en campanas de cribado virtual o generacion de librerias quimicas.
- Filtrado y priorizacion en pipelines de quimica computacional: al ser un modelo de ~0,5M de parametros, puede ejecutarse en CPU o GPU de gama baja para puntuar o generar rapidamente grandes volumenes de candidatos antes de pasar a metodos mas costosos (DFT, docking).
- Investigacion sobre escalado muP en dominios cientificos: el checkpoint sirve como caso de estudio reproducible para validar la transferencia de hiperparametros entre anchuras (d_model = 64 frente a d_base = 384).
- Componente de modelos mayores en destilacion o inicializacion: su tamano reducido lo hace adecuado como inicializacion o como modelo auxiliar en arquitecturas jerarquicas de generacion molecular.
- Experimentacion educativa y prototipado: permite probar pipelines de generacion molecular con requisitos de hardware minimos, ideal para entornos de docencia o pruebas de concepto.
- Benchmarking de tecnicas de tokenizacion atomwise: al estar entrenado con tokenizacion por atomos, puede usarse para comparar representaciones (SMILES, SELFIES, atomwise) en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (473.024 parametros), y aun menor en fp16/bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (con load_novomolgen para el escalado muP), text-generation-inference (tag text-generation-inference), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~0,5M de parametros de dominio quimico con licencia Apache 2.0; no se han encontrado en la informacion disponible alternativas equivalentes con las que comparar parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Caveat critico de inferencia: no muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 6 para d_model = 64), o la temperatura efectiva sera incorrecta. Usar siempre load_novomolgen.
- Tamano extremadamente reducido (473.024 parametros): la calidad y coherencia de las moleculas generadas sera limitada en comparacion con modelos de mayor escala.
- No se documentan datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que dificulta evaluar sesgos y cobertura quimica.
- No se documenta longitud de contexto ni tipos de cuantizacion, lo que limita la planificacion de despliegue en produccion.
- No se documenta soporte multilingue ni de lenguaje natural; el modelo es de dominio quimico.
- Riesgo de alucinacion: como modelo generativo, puede producir secuencias atomicas quimicamente invalidas; se recomienda validacion con herramientas de quimica (RDKit u equivalentes) antes de uso real.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recien publicado o de uso interno; no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_safe_atomwise_856a7229
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
