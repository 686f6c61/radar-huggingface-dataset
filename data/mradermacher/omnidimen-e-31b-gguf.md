# mradermacher/OmniDimen-e-31B-GGUF

## Resumen

OmniDimen-e-31B es un modelo de lenguaje de aproximadamente 30.700 millones de parametros, publicado originalmente por OmniDimen bajo licencia MIT. La version aqui descrita es una cuantizacion GGUF estatica realizada por mradermacher, un conocido generador de cuantizaciones de la comunidad, que permite ejecutar el modelo en hardware mas modesto y en entornos de inferencia basados en llama.cpp. El modelo base esta etiquetado con los idiomas chino e ingles y con la tarea de conversacion.

La relevancia de esta ficha reside en que la cuantizacion es la via practica para desplegar un modelo de 31B en GPUs de consumo y en servidores sin acceso a pesos completos en bf16. El repositorio incluye una amplia gama de cuantizaciones (desde Q2_K hasta Q8_0) y ficheros multimodales `mmproj`, lo que sugiere que el modelo base tiene capacidades de vision, si bien la informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento.

No se dispone de informacion publicada sobre la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks en la informacion proporcionada. Por tanto, las secciones tecnicas que dependen de esos datos se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el campo `library_name: transformers`) |
| Parametros totales | 30.697.345.596 (aprox. 30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales en safetensors en el modelo base |
| Tamano del repo | 213,9 GB |
| Modelo base | OmniDimen/OmniDimen-e-31B |
| Cuantizaciones ponderadas / imatrix | disponibles en mradermacher/OmniDimen-e-31B-i1-GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El campo `library_name: transformers` y la presencia de ficheros `mmproj` indican que se trata de un modelo transformer con capacidad multimodal (proyeccion de vision), pero no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos u otra variante. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto a la cuantizacion, mradermacher genera cuantizaciones estaticas (sin imatrix) mediante llama.cpp, con `quantize_version: 2` y `output_tensor_quantised: 1`, y convierte los pesos desde el formato Hugging Face (`convert_type: hf`). Los ficheros `mmproj` (Q8_0 y f16) son suplementos multimodales necesarios para habilitar la proyeccion de vision en llama.cpp. Las cuantizaciones ponderadas con imatrix, que suelen ofrecer mejor calidad por tamano, estan en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en chino e ingles, segun las etiquetas del modelo.
- Capacidad multimodal inferida por la presencia de ficheros `mmproj` (proyeccion de vision), aunque no se detalla su alcance.
- Compatibilidad con `endpoints_compatible` y con el ecosistema transformers/llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de codigo y matematicas: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: usando la cuantizacion Q4_K_M (18,8 GB) el modelo puede cargarse en GPUs con 24 GB de VRAM, lo que permite prototipar asistentes conversacionales sin infraestructura en la nube.
- Servicio de chat multilingue zh/en: el modelo esta etiquetado para chino e ingles, por lo que es adecuado para productos que atiendan a ambos mercados con un unico modelo.
- Procesamiento de documentos con imagenes: los ficheros `mmproj` permiten habilitar entrada visual en llama.cpp, util para extraer informacion de capturas, formularios o graficos.
- Inferencia en CPU o entornos sin GPU dedicada: las cuantizaciones Q2_K (12,0 GB) y Q3_K_S (13,9 GB) reducen el requisito de memoria y permiten ejecucion en servidores con RAM suficiente mediante llama.cpp.
- Integracion en pipelines de CI/CD o herramientas de desarrollo: al ser compatible con endpoints y con llama.cpp, puede exponerse como API local para pruebas automatizadas de prompts y regresiones.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece desde Q2_K hasta Q8_0, lo que facilita medir el impacto de la cuantizacion en la calidad de las respuestas para un caso de uso concreto.
- Fine-tuning o investigacion sobre el modelo base: al estar bajo licencia MIT, se puede usar el modelo original en safetensors como punto de partida para ajuste fino y experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 12,0 GB
  - Q3_K_S: 13,9 GB
  - Q3_K_M: 15,4 GB
  - Q3_K_L: 16,7 GB
  - IQ4_XS: 17,0 GB
  - Q4_K_S: 17,9 GB
  - Q4_K_M: 18,8 GB
  - Q5_K_S: 21,4 GB
  - Q5_K_M: 21,9 GB
  - Q6_K: 25,3 GB
  - Q8_0: 32,7 GB
  - mmproj-Q8_0: 0,9 GB; mmproj-f16: 1,3 GB (adicionales para vision)
- GPU recomendadas: no disponibles de forma especifica; por tamano, una RTX 4090 (24 GB) puede ejecutar hasta Q5_K_M con margen limitado para contexto, y Q4_K_M con holgura. Para Q6_K y Q8_0 se requieren GPUs de 32 GB o mas (A100 40 GB, H100, RTX A6000).
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q3 a Q5; las Q2_K y Q3_K_S permiten incluso GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~30B cuantizados en GGUF, pero sin benchmarks publicados no es posible establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| OmniDimen-e-31B (esta ficha) | ~30,7B | no disponible | MIT | GGUF / safetensors |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion sobre arquitectura, contexto, entrenamiento y benchmarks no esta publicada en la model card, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos web en chino e ingles, pueden aparecer sesgos linguisticos y culturales.
- Limitaciones de idioma: solo se declaran chino e ingles; el rendimiento en castellano no esta verificado.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los terminos del modelo original y de los datos de entrenamiento antes de desplegarlo en produccion.
- El repositorio GGUF es una cuantizacion de la comunidad; no es el artefacto oficial del autor del modelo y puede contener diferencias respecto a los pesos originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OmniDimen-e-31B-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e-31B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/OmniDimen-e-31B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OmniDimen-e-31B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
