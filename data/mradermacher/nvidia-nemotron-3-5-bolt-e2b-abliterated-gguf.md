# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata, por tanto, de una redistribucion derivada: el modelo original pertenece al linaje Nemotron de NVIDIA, pero esta variante concreta ha sido modificada (el sufijo "Abliterated" indica una intervencion sobre el comportamiento del modelo, tipicamente la eliminacion de mecanismos de rechazo) y posteriormente convertida a GGUF para su uso en herramientas de inferencia local.

El repositorio contiene unicamente pesos cuantizados, sin model card tecnica propia: el README se limita a indicar la fuente original (dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated) y la lista de cuantizaciones generadas (x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS). El dato fiable disponible es el recuento de parametros del modelo base en safetensors: 4.628.569.635 parametros, es decir, aproximadamente 4,6 mil millones.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo acumula cero descargas y cero likes en el momento de la consulta, no dispone de licencia declarada ni de idiomas declarados, y su naturaleza "abliterated" implica riesgos adicionales de uso. Es util como referencia para quien rastree variantes GGUF del linaje Nemotron, pero no como base recomendada para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base del linaje Nemotron; arquitectura concreta no declarada en la informacion) |
| Parametros totales | 4.628.569.635 (~4,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo fuente se distribuye en safetensors |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas en el modelo original. El unico dato estructural cierto es el recuento de parametros del checkpoint en safetensors (4.628.569.635), que situa al modelo en la franja de ~4,6 B, compatible con un transformer denso de tamano medio, pero esta afirmacion no puede confirmarse con la informacion proporcionada.

Respecto a la variante concreta, el sufijo "Abliterated" hace referencia a una intervencion de post-entrenamiento orientada a suprimir las respuestas de rechazo del modelo, habitual en modificaciones no oficiales. No se documenta el metodo exacto aplicado, ni el impacto sobre capacidades, ni si se realizo sobre el modelo base de NVIDIA o sobre un fine-tuning intermedio. La conversion a GGUF se ha realizado con quantize_version 2 y output_tensor_quantised 1, con skip_mmproj 1 (lo que sugiere que no se ha preservado un proyector multimodal, si el modelo original lo tuviera).

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional declarada es "conversational".
- Compatibilidad con endpoints: el repositorio incluye la etiqueta "endpoints_compatible", lo que indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Cuantizacion amplia: la disponibilidad de doce variantes (desde Q2_K hasta x-f16) permite ajustar el equilibrio entre calidad y memoria en distintos entornos.
- Capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declara ningun idioma.
- Comportamiento tras la "abliteracion": se espera una reduccion de rechazos, pero no se documenta el alcance ni los efectos secundarios.

## Casos de uso

- Inferencia local en equipos de sobremesa: con ~4,6 B parametros, las variantes Q4_K_M y Q5_K_M caben en GPU de consumo con 8-12 GB de VRAM, lo que permite ejecutar el modelo con llama.cpp u Ollama en un PC convencional.
- Experimentacion con alineacion y rechazo: la variante "abliterated" resulta de interes para investigadores que estudian como la supresion de mecanismos de rechazo afecta a la distribucion de respuestas, siempre en entornos controlados y con revision manual.
- Pruebas de cuantizacion: la disponibilidad de doce niveles permite comparar la degradacion de calidad entre Q2_K y x-f16 sobre el mismo checkpoint, util para calibrar pipelines de cuantizacion propios.
- Prototipado de chatbots conversacionales: la etiqueta "conversational" y el soporte de endpoints compatibles permiten desplegar un servicio de chat basico para validar interfaces antes de invertir en modelos mayores.
- Generacion de texto offline: al ser GGUF, puede ejecutarse sin conexion en portatiles o entornos air-gapped, adecuado para tareas de redaccion asistida no sensibles.
- Evaluacion comparativa interna: sirve como punto de referencia de bajo coste frente a modelos de 7-8 B en pruebas de regresion de pipelines de inferencia (latencia, memoria, calidad percibida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun ~4,6 B parametros y cuantizacion; no confirmada por el autor):
  - Q2_K: ~2 GB
  - Q3_K_M: ~2,5 GB
  - Q4_K_M: ~3 GB
  - Q5_K_M: ~3,5 GB
  - Q6_K: ~4 GB
  - Q8_0: ~5 GB
  - x-f16: ~9,3 GB
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las variantes Q4/Q5; RTX 3060, RTX 4060, RTX 4070 o superiores para un rendimiento comodo; A100/H100 no son necesarias para este tamano y solo tendrian sentido para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas para las cuantizaciones Q2 a Q6; x-f16 requiere ~10 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de Hugging Face (etiqueta endpoints_compatible), y en general cualquier runtime que consuma GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriria conversion previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion fundamentada. Como referencia estructural, el tamano (~4,6 B) lo situa en la franja de modelos densos de 4-5 B, pero no se dispone de datos verificables de este modelo para contrastar parametros, contexto, rendimiento o licencia frente a alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo ni del derivado GGUF, lo que impide determinar si el uso comercial esta permitido. No debe utilizarse en produccion sin aclarar este punto con el autor original.
- Naturaleza "abliterated": la supresion de mecanismos de rechazo puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado, y reduce las salvaguardas de seguridad del modelo original. Requiere filtros externos y supervision humana.
- Model card inexistente: el README no documenta arquitectura, contexto, idiomas ni datos de entrenamiento; cualquier dato de este tipo debe obtenerse del modelo fuente (dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated) o del modelo original de NVIDIA.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas, no puede estimarse su fiabilidad factual.
- Idiomas y contexto desconocidos: no se declara ningun idioma ni longitud de contexto, por lo que el comportamiento multilingue y en contextos largos es incierto.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Cuantizaciones agresivas: Q2_K y Q3_K_S pueden degradar notablemente la coherencia; para uso serio se recomienda Q4_K_M o superior.
- Proyector multimodal omitido: el flag skip_mmproj sugiere que, si el modelo original tenia componentes multimodales, estos no se conservan en este repositorio.
- Trazabilidad: al ser una cadena de derivaciones (NVIDIA -> dragonx2302 -> mradermacher), el linaje exacto y las modificaciones intermedias no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF
- Modelo fuente de la cuantizacion: https://huggingface.co/dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
