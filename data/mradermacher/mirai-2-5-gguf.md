# mradermacher/MiRAI-2.5-GGUF

## Resumen

MiRAI-2.5-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo MiRAI-2.5, publicado originalmente por K-Ai-Official y convertido por el usuario mradermacher. El modelo base cuenta con 7.248.023.552 parametros (aproximadamente 7.250 millones, es decir, un modelo de escala 7B), lo que lo situa en la categoria de modelos compactos aptos para inferencia en hardware de consumo. La conversion a GGUF permite su despliegue con llama.cpp y derivados como Ollama, reduciendo los requisitos de VRAM frente a los pesos originales en safetensors.

La relevancia de esta ficha radica en que el repositorio ofrece un abanico amplio de cuantizaciones (desde Q2_K hasta F16, incluyendo variantes IQ4_XS y Q4_K_M), lo que facilita ajustar el equilibrio entre calidad y consumo de memoria. Sin embargo, la informacion publica disponible es muy limitada: no se detallan la licencia, los idiomas soportados, la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks. El repositorio se marca como "conversational" y "endpoints_compatible", lo que sugiere un uso orientado a dialogos, pero sin documentacion adicional que lo confirme.

Esta ficha se limita a documentar lo que consta en la informacion disponible y marca explicitamente como "no disponible" todo aquello que no se ha publicado. No se debe asumir ninguna capacidad, licencia o rendimiento que no aparezca en las fuentes citadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.248.023.552 (aprox. 7,25B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas), safetensors en el modelo base |
| Tamano del repo | 29,1 GB |
| Pipeline | no disponible |
| Etiquetas | gguf, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base MiRAI-2.5 en la documentacion disponible. El recuento de parametros (7.248.023.552) es coherente con un transformer denso de escala 7B, pero no se confirma el tipo de arquitectura (transformer, MoE, SSM o hibrida). Tampoco constan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Respecto al proceso de cuantizacion, la model card del repositorio GGUF indica los metadatos del pipeline de conversion: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversion se realizo a partir de pesos en formato Hugging Face. Las cuantizaciones generadas incluyen metodos K-quant (Q2_K a Q6_K), IQ4_XS y Q8_0, ademas de F16. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como "conversational", lo que indica un uso previsto para dialogos multi-turno, aunque no se detallan capacidades especificas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede servirse mediante APIs compatibles con el formato estandar de Hugging Face.
- Razonamiento, codigo y matematicas: no disponible en la informacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Despliegue en llama.cpp y derivados: confirmado por el formato GGUF y la variedad de cuantizaciones.

## Casos de uso

- Despliegue local en equipos de desarrollo: al tratarse de un modelo de 7B en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, permitiendo prototipar asistentes conversacionales sin depender de servicios en la nube. La cuantizacion Q4_K_M ofrece un equilibrio razonable entre calidad y memoria para este escenario.
- Experimentacion con cuantizaciones: el repositorio incluye 12 variantes de cuantizacion, lo que permite comparar la degradacion de calidad entre Q2_K y F16 en un mismo modelo y elegir la mas adecuada para un presupuesto de VRAM concreto.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede exponerse mediante servidores de inferencia estandar, util para entornos de prueba internos.
- Chatbot de proposito general en entornos controlados: dado el etiquetado "conversational", puede emplearse como base para asistentes de dialogo en fases de evaluacion, siempre que se valide su comportamiento y se resuelva la licencia.
- Evaluacion comparativa de modelos 7B: sirve como punto de referencia adicional en pruebas internas de calidad conversacional frente a otros modelos de tamano similar.
- Educacion e investigacion: util para estudiar el impacto de la cuantizacion en modelos de 7B y para practicas de despliegue local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximaciones segun cuantizacion y recuento de parametros de 7,25B; no confirmadas por el autor):
  - F16: aproximadamente 14-15 GB.
  - Q8_0: aproximadamente 8 GB.
  - Q6_K: aproximadamente 6 GB.
  - Q5_K_M / Q5_K_S: aproximadamente 5-5,5 GB.
  - Q4_K_M / Q4_K_S: aproximadamente 4-4,5 GB.
  - IQ4_XS: aproximadamente 4 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: aproximadamente 3-3,5 GB.
  - Q2_K: aproximadamente 2,5-3 GB.
- GPU recomendadas: no disponibles en la informacion publicada. Por tamano, una GPU con 8 GB o mas permite ejecutar cuantizaciones Q4 y Q5; una RTX 4090 (24 GB) permite F16 y Q8_0 con holgura.
- Cabe en GPU de consumo: si, en modelos con 6-8 GB o mas de VRAM para cuantizaciones Q4/Q5; las variantes Q2_K y Q3 pueden caber en GPUs de 4 GB, con degradacion de calidad esperable.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento, licencia ni contexto del modelo MiRAI-2.5 que permitan una comparacion rigurosa con alternativas. Se indica "no disponible" para evitar inferencias sin respaldo.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiRAI-2.5-GGUF | 7,25B | no disponible | no disponible | GGUF |
| Alternativas de escala 7B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta publicada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor original (K-Ai-Official) antes de cualquier despliegue en produccion.
- No se declaran los idiomas soportados, por lo que el rendimiento en castellano es desconocido y debe validarse empiricamente.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que impide evaluar riesgos de sesgo o toxicidad.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no hay evaluaciones publicadas que lo cuantifiquen.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se confirma compatibilidad con servidores de inferencia de alto rendimiento (vLLM, TGI); el uso previsto es llama.cpp y derivados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiRAI-2.5-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/MiRAI-2.5
