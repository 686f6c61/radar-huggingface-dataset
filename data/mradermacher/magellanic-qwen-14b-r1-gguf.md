# mradermacher/Magellanic-Qwen-14B-R1-GGUF

## Resumen

Magellanic-Qwen-14B-R1-GGUF es la version cuantizada en formato GGUF del modelo Magellanic-Qwen-14B-R1, desarrollado originalmente por prithivMLmods y empaquetado para inferencia local por mradermacher. Se trata de un ajuste fino sobre la familia Qwen (14.770.033.664 parametros totales) orientado a razonamiento, matematicas y generacion de codigo, siguiendo el estilo de los modelos R1 de DeepSeek en cuanto a la exposicion del proceso de razonamiento mediante etiquetas think.

El modelo base hereda las capacidades multilingues del Qwen original, aunque la model card declara soporte unicamente para ingles y chino. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para despliegues en produccion donde se requiere trazabilidad del razonamiento.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 5,9 GB hasta Q8_0 de 15,8 GB), lo que permite ejecutarlo en hardware de consumo. El repositorio ocupa 102 GB en total al alojar todas las variantes. Existe tambien una version con cuantizacion imatrix en el repositorio Magellanic-Qwen-14B-R1-i1-GGUF del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen 14B, ajuste R1) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only derivada de Qwen de 14B parametros, sobre la que prithivMLmods aplico un ajuste fino orientado a razonamiento al estilo R1. La nomenclatura R1 y las etiquetas think en las respuestas indican que el modelo fue entrenado para exponer cadenas de razonamiento antes de la respuesta final, un patron habitual en destilaciones y ajustes sobre modelos de razonamiento.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del repositorio cuantizado no incluye estos detalles; unicamente referencia al modelo base prithivMLmods/Magellanic-Qwen-14B-R1. Las cuantizaciones han sido generadas con quantize_version 2 y output_tensor_quantised 1, con conversion desde formato Hugging Face a GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento paso a paso con exposicion del proceso mediante etiquetas think.
- Resolucion de problemas matematicos (tag math en la model card).
- Generacion y comprension de codigo (tag code).
- Razonamiento logico y de sentido comun (tag reasoning).
- Soporte multilingue limitado a ingles y chino segun la model card.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, vision ni audio.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo puede descomponer ejercicios de algebra, calculo o estadistica exponiendo los pasos intermedios gracias a su modo de razonamiento, lo que facilita la verificacion por parte del usuario.
- Generacion de codigo en entornos locales: con cuantizaciones Q4_K_M de 9,1 GB puede ejecutarse en GPUs de consumo para autocompletar funciones, explicar fragmentos o generar tests unitarios en pipelines de desarrollo sin conexion.
- Tutorizacion tecnica en ingles y chino: adecuado para explicar conceptos de programacion o matematicas a estudiantes en estos dos idiomas, con la ventaja de mostrar el razonamiento.
- Prototipado de agentes de razonamiento: la exposicion de la cadena de pensamiento permite integrarlo en flujos donde se necesita auditar como llega el modelo a una conclusion, por ejemplo en validacion de hipotesis.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q2_K (5,9 GB) y Q3_K_S (6,8 GB) permiten inferencia en CPU con llama.cpp u Ollama para tareas de baja latencia no critica.
- Analisis de codigo legacy: el modelo puede resumir y documentar repositorios pequenos o medianos en ingles, aprovechando su entrenamiento en codigo y su capacidad de razonamiento estructurado.
- Generacion de documentacion tecnica bilingue: util para equipos que trabajan en ingles y chino y necesitan traducciones tecnicas con explicacion de terminos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K (5,9 GB): ~7-8 GB VRAM.
  - Q3_K_M (7,4 GB): ~9 GB VRAM.
  - Q4_K_M (9,1 GB): ~11 GB VRAM.
  - Q5_K_M (10,6 GB): ~12-13 GB VRAM.
  - Q6_K (12,2 GB): ~14 GB VRAM.
  - Q8_0 (15,8 GB): ~18 GB VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M y Q5_K_M; RTX 3060/4060 Ti (12 GB) para Q3_K_M y Q4_K_S.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en funcion de la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (via formato original), y cualquier runtime compatible con GGUF. El modelo base tambien admite vLLM y TGI en safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Magellanic-Qwen-14B-R1-GGUF | 14,77B | no disponible | Apache 2.0 | GGUF | Ajuste R1 sobre Qwen 14B, en/zh |
| Qwen2.5-14B-Instruct | 14,7B | 32K (segun version) | Apache 2.0 | safetensors, GGUF | Base generalista, sin modo razonamiento explicito |
| DeepSeek-R1-Distill-Qwen-14B | 14,7B | 128K | MIT | safetensors, GGUF | Destilacion oficial de R1, multilingue |
| Phi-4 (14B) | 14,7B | 16K | MIT | safetensors, GGUF | Enfocado a razonamiento y matematicas, solo ingles |

La comparativa con Qwen2.5-14B-Instruct y DeepSeek-R1-Distill-Qwen-14B se basa en caracteristicas publicas conocidas de esos modelos; los datos de contexto del modelo analizado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados: la model card solo declara ingles y chino; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos, especialmente en matematicas avanzadas o codigo poco comun.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen, puede heredar sesgos del corpus original.
- Contexto no especificado: se desconoce la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Modelo cuantizado: las versiones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- Ausencia de benchmarks: no hay datos publicados que permitan validar el rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original y de Qwen subyacente.
- Modelo de nicho: solo 228 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Magellanic-Qwen-14B-R1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Magellanic-Qwen-14B-R1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Magellanic-Qwen-14B-R1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Magellanic-Qwen-14B-R1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
