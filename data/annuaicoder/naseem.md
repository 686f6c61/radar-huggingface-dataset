# annuaicoder/Naseem

## Resumen

Naseem es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct orientado a educacion e investigacion sobre mieloma multiple, hematologia y oncologia. Lo publica el usuario annuaicoder en Hugging Face y esta disenado para tareas conversacionales de preguntas y respuestas con extraccion de evidencia: recibe una pregunta y dos pasajes cortos de texto y devuelve una cita literal con el numero de fuente correspondiente, o bien la respuesta "Insufficient evidence." cuando los pasajes no sustentan la respuesta.

El modelo se distribuye en dos formatos: safetensors nativos en BF16 (cuatro shards) y un GGUF cuantizado en Q5_0 de 4,88 GiB, ademas de un Modelfile para Ollama. Incluye un script (`evidence.py`) que implementa un selector de evidencia que puntua cada pasaje y el caso "ninguno", invirtiendo el orden de los pasajes para reducir sesgos de posicion. Sobre 272 prompts de evaluacion, el selector con vLLM mejoro de 192 a 236 coincidencias exactas respecto al modelo base.

Es relevante como ejemplo de ajuste fino de dominio medico con enfasis en la abstención controlada y la trazabilidad de citas, un patron util para aplicaciones de soporte documental en entornos clinicos o regulatorios donde la verificabilidad importa mas que la fluidez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, fine-tune de Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (heredados del modelo base; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (GGUF); BF16 (safetensors nativos) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, cuatro shards), GGUF (Q5_0) |

Tamano del repositorio: 20,5 GB (incluye todas las variantes de pesos y archivos auxiliares).

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El ajuste fino se realizo con LoRA segun las etiquetas de la ficha, aunque la version publicada no requiere un adaptador LoRA separado: los pesos fusionados se distribuyen directamente en BF16 y GGUF. Los detalles del dataset de entrenamiento, el numero de tokens utilizados y la composicion concreta de los datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable no reside en la arquitectura sino en el flujo de inferencia para extraccion de evidencia: el script `evidence.py` implementa un selector que puntua tres opciones (primer pasaje, segundo pasaje, ninguno), ejecuta la evaluacion en ambos ordenes de pasajes, alinea las puntuaciones con sus fuentes originales y suma las dos puntuaciones por opcion. Un empate resuelve a favor de la abstención. Este mecanismo consigue que la cita sea literal pero no garantiza que responda a todas las partes de la pregunta compuesta. La model card indica que la generacion directa con vLLM acerto tres citas soportadas menos que el modelo base, mientras que el selector con vLLM acerto dos mas y se abstuvo correctamente 42 veces mas.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas de mieloma multiple, hematologia y oncologia.
- Respuesta a preguntas con extraccion de evidencia: cita literal de un pasaje acompanada de su numero de fuente (por ejemplo, `[1]`).
- Deteccion de evidencia insuficiente: devuelve "Insufficient evidence." cuando los pasajes no sustentan la respuesta.
- Explicacion de terminos medicos en lenguaje general.
- Modo selector de evidencia (via `evidence.py`) con doble pasada y orden invertido.
- Formato chat compatible con plantilla de Qwen2.5-Instruct.
- Compatible con vLLM, llama-cpp-python 0.3.38, Ollama y text-generation-inference.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No soporta busqueda de fuentes, verificacion de fiabilidad externa ni interpretacion de imagenes (explicitamente excluido en la model card).

## Casos de uso

- **Soporte documental en consulta clinica**: dado un fragmento de guia o articulo y una pregunta concreta sobre mieloma multiple, el modelo devuelve la frase exacta con su referencia, lo que permite al profesional verificar la fuente sin releer el documento completo.
- **Formacion medica asistida**: el modelo explica terminos como MGUS en lenguaje divulgativo, util para materiales de educacion de pacientes o residentes.
- **Tuberias de extraccion de evidencia en investigacion**: el selector `evidence.py` puede integrarse en scripts de revision sistematica para cribar pares de pasajes y descartar los que no sustancian la pregunta, reduciendo la carga de revision manual.
- **Verificacion de resumenes de literatura**: al confrontar afirmaciones de un resumen con dos candidatos extraidos del texto original, el modelo actua como comprobador de respaldo citando o absteniendose.
- **Generacion de conjuntos de evaluacion con abstención**: el comportamiento conservador ("Insufficient evidence.") resulta util para construir banco de pruebas sobre deteccion de alucinaciones en modelos medicos.
- **Despliegue local en portatiles o workstations**: la variante Q5_0 de 4,88 GiB via Ollama permite pruebas offline en equipos sin GPU dedicada, util para prototipado en entornos hospitalarios con restricciones de red.
- **Integracion en sistemas de ayuda al codigo de facturacion clinica**: con prompts bien acotados, puede extraer citas de protocolos para justificar codigos o criterios de inclusion, siempre con verificacion humana.

## Benchmarks y rendimiento

La model card publica la evaluacion del selector sobre 272 prompts mantenidos fuera del entrenamiento (136 con respuesta soportada y 136 sin evidencia). La tabla compara el modelo base (Qwen2.5-7B-Instruct) con Naseem, en formato `base -> Naseem`, con cuatro metodos de evaluacion:

| Metodo | Soportadas / 136 | Sin evidencia / 136 | Total / 272 | Las cuatro / 68 |
|---|---:|---:|---:|---:|
| GGUF directo | 112 -> 113 | 71 -> 109 | 183 -> 222 | 17 -> 35 |
| GGUF dos ordenes | 102 -> 112 | 86 -> 124 | 188 -> 236 | 32 -> 50 |
| GGUF reintento | 122 -> 123 | 58 -> 98 | 180 -> 221 | 26 -> 43 |
| vLLM directo | 117 -> 114 | 72 -> 110 | 189 -> 224 | 21 -> 34 |
| vLLM dos ordenes | 110 -> 112 | 82 -> 124 | 192 -> 236 | 32 -> 50 |

Observaciones de la model card:
- Con vLLM directo Naseem acerto 3 citas soportadas menos que el base, pero se abstuvo correctamente 38 veces mas.
- Con vLLM en modo selector acerto 2 citas soportadas mas y se abstuvo correctamente 42 veces mas.
- El selector con GGUF en dos ordenes alcanza 236/272, el mejor resultado total.
- Repeticion con vLLM directo: coincidencia de 543 de 544 respuestas entre ambos checkpoints; un caso adicional de abstención correcta (pregunta 38 del conjunto de 40) eleva el resultado a 225/272 frente a 224/272 iniciales.

No se publican resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - GGUF Q5_0: aproximadamente 4,88 GiB de pesos, unos 6-7 GB de VRAM con overhead de contexto para un contexto moderado (estimacion orientativa, no publicada en la ficha).
  - BF16 safetensors: en torno a 14-15 GB para pesos, mas overhead; requiere aproximadamente 16-18 GB de VRAM (estimacion orientativa).
- **GPU recomendadas**:
  - BF16: NVIDIA A100 40 GB, H100 80 GB, L40S 48 GB, o RTX 4090 24 GB en regimen ajustado.
  - Q5_0: RTX 3060 12 GB, RTX 4070, RTX 3090/4090, o incluso GPUs integradas con suficiente memoria compartida.
- **GPU de consumo**: si cabe en GPU de consumo en formato Q5_0 (RTX 4060 Ti 16 GB, RTX 3090, RTX 4090 con margen amplio). En BF16 cabe en RTX 4090 24 GB con contexto corto.
- **Opciones de despliegue**: vLLM (soportado y evaluado), llama-cpp-python 0.3.38 via `evidence.py`, Ollama (con Modelfile o `ollama run hf.co/annuaicoder/Naseem`), text-generation-inference (etiqueta `text-generation-inference` en la ficha), transformers.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Almacenamiento**: repo de 20,5 GB por incluir todas las variantes de pesos; solo la variante GGUF Q5_0 ocupa 4,88 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponible en |
|---|---|---|---|---|---|
| Naseem | 7B (base) | no disponible | Mieloma multiple, extraccion de evidencia | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-7B-Instruct (base) | 7B | 128K (segun ficha original, no confirmado aqui) | Proposito general | Apache 2.0 | Hugging Face, Ollama |
| Meditron-7B | 7B | 4K-8K (no confirmado) | Medicina general | Llama license (no comercial / condiciones) | Hugging Face |
| BioMistral-7B | 7B | 4K (no confirmado) | Biomedicina | Apache 2.0 / CC (segun version) | Hugging Face |

Notas: los datos de Meditron-7B y BioMistral-7B se incluyen como referencia orientativa de la categoria; la informacion proporcionada no detalla caracteristicas de estos modelos, por lo que los valores deben verificarse en sus fichas oficiales. Naseem se diferencia por una especializacion muy estrecha (mieloma multiple) y por el mecanismo de abstención y cita literal.

## Limitaciones y advertencias

- **Uso no clinico**: la model card indica explicitamente que es solo para educacion e investigacion; no debe usarse para diagnostico individual, triaje, prescripcion ni decisiones de tratamiento.
- **Alucinacion**: el modelo puede omitir calificativos importantes o inventar detalles. Cada cita debe verificarse manualmente.
- **Sesgos**: no se documentan sesgos especificos; al heredar de Qwen2.5-7B-Instruct pueden persistir sesgos de entrenamiento del modelo base en temas medicos.
- **Idioma**: unicamente soporta ingles, aunque se puede plantear con prompts en castellano, el rendimiento no esta evaluado.
- **Fuga de datos privados**: la model card advierte de no introducir informacion sanitaria privada en los prompts.
- **Cobertura del selector**: la evaluacion se realizo sobre prompts con dos pasajes; la eficacia con mas fuentes o con pasajes largos no ha sido validada.
- **Selector de evidencia**: la cita es literal pero no garantiza que responda a todas las partes de una pregunta compuesta; la model card ilustra un fallo con la pregunta sobre fechas del periodo de comentarios publicos del glosario de mieloma.
- **Contexto**: no se especifica la ventana de contexto del modelo; para pasajes largos debe verificarse manualmente el comportamiento.
- **Disponibilidad**: el modelo tiene 0 descargas y 0 me gusta en la fecha de creacion, por lo que no hay comunidad que lo haya validado fuera del autor.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones por parte del autor, pero el uso clinico sigue siendo responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/annuaicoder/Naseem
- Descarga GGUF Q5_0: https://huggingface.co/annuaicoder/Naseem/resolve/main/Naseem-Q5_0.gguf?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Revision concreta del base usada: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Documentacion de integracion Hub-Ollama: https://huggingface.co/docs/hub/ollama
- Issue conocido de Ollama al descargar metadata: https://github.com/ollama/ollama/issues/20912
- Archivos incluidos en el repo (Modelfile, evidence.py, SHA256SUMS): accesibles desde la pagina principal del modelo en Hugging Face.
