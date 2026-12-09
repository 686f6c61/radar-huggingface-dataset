# aramiskessler/meddroid-v9-v6-hallmark-lora

## Resumen

meddroid-v9-v6-hallmark-lora es un adaptador LoRA (PEFT) publicado por el usuario aramiskessler sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version cuantizada en 4 bits del modelo medico MedGemma de Google (familia Gemma 3, 4B parametros, multimodal imagen-texto). El adaptador se ha entrenado con SFT y GRPO (Group Relative Policy Optimization), tecnicas habituales para ajuste supervisado y refinamiento por preferencias, usando las librerias TRL y Unsloth sobre Transformers. El repositorio tiene un tamano de 0,1 GB, coherente con un adaptador LoRA de rango bajo y no con un modelo completo.

El modelo resuelve el problema de especializar un LLM medico de proposito general en un dominio o tarea concreta (el nombre "meddroid" sugiere un asistente medico) manteniendo el coste de entrenamiento y despliegue bajo: solo se distribuyen los pesos del adaptador, que se cargan sobre el modelo base cuantizado. Es relevante porque demuestra el flujo actual de personalizacion de modelos medicos abiertos con tecnicas de RL ligero (GRPO) y herramientas de bajo coste (Unsloth), aunque la model card del autor esta practicamente vacia y no documenta datos, hiperparametros ni evaluacion.

La informacion publica disponible es muy limitada: no hay licencia declarada, no se especifican idiomas, no hay benchmarks y la model card conserva las plantillas sin rellenar. Cualquier uso en produccion exige validacion independiente y revision de la licencia del modelo base (MedGemma), que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only multimodal Gemma 3 (MedGemma 4B) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no documentada en la card) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se monta sobre MedGemma 4B IT, un modelo de la familia Gemma 3 de Google orientado a dominios medicos y con capacidad multimodal (texto e imagen). La variante empleada como base es la version "unsloth" cuantizada en 4 bits con bitsandbytes, pensada para entrenamiento e inferencia con requisitos de VRAM reducidos. El adaptador en si es un LoRA de rango bajo que modifica las proyecciones del transformer; no se ha publicado el rango, el alpha ni que modulos se adaptaron.

El entrenamiento combina SFT (supervised fine-tuning) y GRPO, un algoritmo de optimizacion por preferencias sin modelo critico separado que estima ventajas relativas dentro de grupos de respuestas generadas. Las etiquetas del repositorio confirman el uso de TRL y Unsloth, pero la model card no documenta el dataset, el numero de tokens, la composicion de los datos, los hiperparametros ni el regimen de precision (fp16/bf16). Tampoco hay informacion sobre evaluacion clinica, validacion por expertos o filtrado de datos. Todo ello impide reproducir el entrenamiento o auditar su calidad.

## Capacidades

- Generacion de texto conversacional en dominio medico, heredada del modelo base MedGemma 4B IT.
- Potencial capacidad de vision (imagenes medicas) por el modelo base multimodal, aunque la card no lo confirma para el adaptador.
- Razonamiento y respuesta a preguntas de tipo clinico, presumiblemente reforzado con GRPO, sin evidencia documentada.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente de triaje clinico experimental: el adaptador puede desplegarse sobre MedGemma 4B para generar preguntas de anamnesis y orientaciones iniciales en un entorno de investigacion, con supervision medica obligatoria.
- Resumen de notas clinicas: dado el enfoque medico del modelo base, podria emplearse para condensar historiales o informes, aunque requiere validacion previa con datos reales y revision de la licencia.
- Educacion medica y simulacion: generacion de casos clinicos sinteticos y preguntas de autoevaluacion para estudiantes, aprovechando el ajuste SFT sobre el dominio.
- Prototipado rapido de aplicaciones sanitarias: al ser un adaptador de 0,1 GB sobre una base de 4B en 4 bits, permite experimentar en una unica GPU de consumo con Ollama o llama.cpp (si se convierte el adaptador a GGUF).
- Investigacion en RL para dominio medico: sirve como ejemplo reproducible del flujo SFT + GRPO con TRL y Unsloth para estudiar tecnicas de alineacion en modelos pequenos.
- Clasificacion y extraccion de informacion de textos medicos: fine-tuning adicional o uso zero-shot para etiquetar entidades clinicas, siempre con evaluacion independiente.
- Analisis de imagenes medicas asistido: si el adaptador conserva la torre de vision del base, podria explorarse en tareas de descripcion de radiografias, con advertencia explicita de que no es un dispositivo medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; con overhead de activaciones y contexto, se estiman 4-6 GB de VRAM para inferencia.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando la base cuantizada en 4 bits.
- Opciones de despliegue: transformers + peft (carga del adaptador), Unsloth para inferencia acelerada, vLLM o TGI si se fusiona el adaptador con la base, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meddroid-v9-v6-hallmark-lora | 4B (base) + LoRA | No disponible | Adaptador medico | No disponible | Hugging Face, 0 descargas |
| MedGemma 4B IT (base) | 4B | No disponible en esta ficha | Modelo medico multimodal | Terminos de Google (Gemma) | Hugging Face |
| Meditron 7B | 7B | 4K-8K segun variante | LLM medico | Llama 2 (uso condicionado) | Hugging Face |
| BioMistral 7B | 7B | 8K | LLM biomedico | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento del adaptador que permitan contrastarlo con estas alternativas, y la licencia del modelo base condiciona mas que la del propio adaptador.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, evaluacion, sesgos ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, hereda las restricciones de la licencia de MedGemma/Gemma.
- Riesgo elevado de alucinacion clinica: es un modelo de 4B ajustado sin validacion publicada; no debe usarse para decisiones medicas.
- Sin benchmarks ni validacion por expertos: imposible estimar su calidad frente al modelo base.
- Idiomas no declarados: el rendimiento en castellano es incierto.
- Cero descargas y cero likes: no hay evidencia de uso ni de comunidad que lo respalde.
- El adaptador requiere cargar el modelo base cuantizado en 4 bits, lo que anade perdida de precision respecto a pesos completos.
- Fecha de creacion futura (2026) en los metadatos, posiblemente un error del repositorio; conviene verificar procedencia.
- No es un producto sanitario: cualquier aplicacion real requiere certificacion, supervision medica y evaluacion de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aramiskessler/meddroid-v9-v6-hallmark-lora
- Modelo base en Hugging Face: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Referencia de impacto ambiental citada en la card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la card: https://arxiv.org/abs/1910.09700
