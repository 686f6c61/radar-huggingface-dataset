# mradermacher/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-i1-GGUF

## Resumen

Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo LeVraiCNL/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored, publicada por mradermacher. Se trata de una variante del modelo Qwen3.5/3.6 MoE de 35B parametros totales con aproximadamente 3B parametros activos (segun el nombre A3B), sometida a un proceso de "abliteration" parcial y a un ajuste de estilo, con el objetivo declarado de reducir los rechazos del modelo base (uncensored).

El modelo base parte de la familia Qwen3, una arquitectura transformer con mezcla de expertos (MoE) segun el tag qwen3_5_moe. El autor del cuantizado solo distribuye los pesos en formato GGUF con cuantizaciones de tipo imatrix (denominadas i1), pensadas para preservar la calidad en tamanos reducidos. El repositorio ocupa 371 GB e incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE de gran tamano con pocos parametros activos, una modificacion de alineacion (abliteration parcial) que altera el comportamiento de rechazo, y una distribucion exclusivamente en GGUF optimizada para inferencia local. Es un modelo experimental, orientado a usuarios que necesitan ejecutar un MoE de 35B en hardware de consumo o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), tag qwen3_5_moe |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repo de 371 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen3, con 34,66B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El tag qwen3_5_moe indica la variante de arquitectura MoE empleada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base, ya que la model card del cuantizado no los detalla.

Sobre el modelo base se aplicaron dos modificaciones: un ajuste de estilo (StyleTune) y un proceso de abliteration parcial, que elimina o atenua direcciones del espacio de activaciones asociadas al rechazo de peticiones. El resultado se etiqueta como "uncensored" y "experimental". El cuantizado de mradermacher usa cuantizacion con matriz de importancia (imatrix) generada a partir del modelo original, lo que permite conservar mejor la calidad en niveles bajos (IQ1 a IQ3) a costa de un mayor tiempo de cuantizacion. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredadas del modelo Qwen3 base.
- Capacidad multimodal: el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico.
- Comportamiento "uncensored": la abliteration parcial reduce los rechazos ante peticiones que el modelo base declinaria; el grado exacto de supresion no esta documentado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque es esperable en la familia Qwen3.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles (en); no se confirman otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en equipos de consumo: gracias a los aproximadamente 3B parametros activos y a las cuantizaciones desde IQ1_S (7,6 GB) hasta Q6_K, es posible ejecutar el modelo en GPUs con 12-24 GB de VRAM usando llama.cpp u Ollama, algo inviable con un modelo denso de 35B.
- Experimentacion con alineacion y seguridad: la abliteration parcial permite estudiar como cambia la tasa de rechazo y la calidad conversacional al eliminar direcciones de rechazo, util para investigación en interpretabilidad y seguridad de LLMs.
- Generacion de texto creativo sin filtros restrictivos: el caracter uncensored resulta adecuado para escritura de ficcion, guiones o roleplay donde el modelo base rechazaria contenido sensible.
- Prototipado de asistentes conversacionales en ingles: el modelo esta orientado a conversacion y puede desplegarse en servidores modestos con llama.cpp o vLLM (soporte GGUF limitado) para pruebas de concepto.
- Analisis de imagenes en local: si se dispone de los ficheros mmproj del repositorio estatico, puede emplearse para tareas de vision en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte niveles i1, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Fine-tuning experimental sobre pesos GGUF: no recomendado como caso principal, pero el modelo puede servir como referencia para estudiar la degradacion de un MoE cuantizado frente al original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~7,6 GB; IQ2_M ~11,8 GB; IQ3_M ~15,5 GB; IQ4_XS ~18,8 GB; Q4_K_M en torno a 20-21 GB (estimado por el tamano de los ficheros cercanos); Q6_K por encima de 28 GB (no listado en el fragmento disponible).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones IQ3/IQ4; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para cuantizaciones altas y mayor throughput.
- Cabe en GPU de consumo: si, desde IQ1_S en GPUs de 8 GB (con riesgo de desbordamiento por contexto) hasta Q4_K_M en 24 GB; las cuantizaciones IQ2 e IQ3 son las mas adecuadas para 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI tienen soporte GGUF limitado o experimental.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con ~3B activos, el throughput esperado por token es considerablemente mayor que el de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (i1-GGUF) | 34,66B / ~3B | no disponible | apache-2.0 | GGUF | Abliteration parcial, uncensored, solo ingles declarado |
| Qwen3-30B-A3B (referencia de familia) | ~30B / ~3B | no disponible | apache-2.0 | safetensors, GGUF | Modelo base de la familia, alineado y con rechazos |
| Mixtral 8x7B | 46,7B / ~12,9B | 32K | apache-2.0 | safetensors, GGUF | MoE mas antiguo y con mas parametros activos |
| Llama 3.1 8B | 8B denso | 128K | Llama 3.1 Community | safetensors, GGUF | Menor capacidad pero mucho mas ligero |

La comparacion con Qwen3-30B-A3B es la mas directa por arquitectura y licencia; las diferencias principales son la modificacion de alineacion y el formato exclusivamente GGUF. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta como experimental y no documenta el proceso de abliteration ni su impacto en la calidad.
- Abliteration parcial: puede degradar el razonamiento, aumentar la incoherencia y eliminar salvaguardas; no es apto para produccion sin evaluacion propia.
- Riesgo de alucinacion: inherente a los LLM y potencialmente agravado por la modificacion de alineacion y por cuantizaciones muy bajas (IQ1, IQ2).
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar cargas de contexto largo.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3 y las modificaciones del autor pueden tener condiciones adicionales no reflejadas en la model card; conviene verificar el repositorio original.
- Cuantizaciones extremas: IQ1_S e IQ1_M se describen como "for the desperate" y "mostly desperate"; su calidad es baja y no deberian usarse en produccion.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; sin ellos no hay capacidad multimodal.
- Sin datos de benchmarks ni de throughput: no es posible comparar su rendimiento real con el modelo base sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/LeVraiCNL/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
