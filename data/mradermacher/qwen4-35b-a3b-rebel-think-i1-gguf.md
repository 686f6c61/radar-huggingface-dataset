# mradermacher/Qwen4-35B-A3B-Rebel-Think-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo richardyoung/Qwen4-35B-A3B-Rebel-Think. Se trata de un derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE), que segun la nomenclatura del nombre declara 35.000 millones de parametros totales con 3.000 millones activos por token. El autor del repositorio aplica cuantizacion con pesos ponderados mediante matriz de importancia (imatrix), una tecnica que reduce la perdida de calidad en precisiones bajas.

El modelo base apunta a un perfil conversacional con modo de razonamiento (el sufijo "Think" sugiere etiquetas think para cadenas de pensamiento). El repositorio incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S e IQ1_M hasta Q6_K, lo que permite desplegarlo en un espectro amplio de hardware, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales.

La relevancia de esta ficha es practica: el repositorio no incluye model card descriptiva, licencia declarada ni idiomas soportados, y el pipeline no esta definido. Los datos disponibles se limitan a los metadatos de Hugging Face y al nombre del modelo, por lo que muchas especificaciones se marcan como no disponibles. El conteo real de parametros almacenados en safetensors (56.376.690.560) no coincide con los 35B que sugiere el nombre, discrepancia que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nomenclatura del nombre; detalles no disponibles |
| Parametros totales | 35B segun nombre; 56.376.690.560 segun safetensors del modelo base |
| Parametros activos | 3B (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Mixture of Experts, con 35.000 millones de parametros totales y 3.000 millones activos por token segun la convencion de nombres de la familia Qwen. No se dispone de informacion sobre el numero de expertos, el enrutador, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. El sufijo "Think" indica que el modelo base incorpora un modo de razonamiento explicito con etiquetas think, orientado a tareas que requieren cadena de pensamiento antes de la respuesta final.

El proceso de cuantizacion aplicado por mradermacher emplea pesos ponderados con matriz de importancia (imatrix), lo que mejora la fidelidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) frente a una cuantizacion uniforme. El repositorio declara quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que indica una conversion desde pesos en formato Hugging Face. No hay informacion sobre RLHF, DPO ni otras fases de alineamiento del modelo base.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational del repositorio.
- Razonamiento multi-paso con etiquetas think, segun el sufijo Think del nombre.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso via API compatible con OpenAI.
- Capacidades de codigo, matematicas, tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo MoE de 35B en GPUs con 12-16 GB de VRAM, usando llama.cpp u Ollama, a costa de cierta perdida de calidad.
- Asistente conversacional local: el tag conversational y el formato GGUF lo hacen adecuado para chatbots en hardware modesto con privacidad de datos.
- Razonamiento con cadena de pensamiento: el modo Think permite resolver problemas de logica o matematicas paso a paso en entornos sin conexion.
- Prototipado rapido con endpoints: la compatibilidad con endpoints permite integrarlo en aplicaciones existentes que consuman APIs tipo OpenAI sin reescribir el cliente.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 niveles distintos, util para medir el impacto de la cuantizacion en la calidad de un MoE.
- Inferencia en servidores con poca VRAM por token: al activar solo 3B parametros por token, el coste computacional por peticion es bajo, adecuado para servicios con muchas peticiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Las variantes IQ1 e IQ2 pueden caber en 8-12 GB; las Q4_K_M y superiores requieren 20-24 GB o mas. El tamano total del repo es de 26 GB, lo que da una idea del peso agregado de todas las variantes.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para cuantizaciones IQ2/IQ3; RTX 4090 (24 GB) para Q4_K_M y Q5; A100 o H100 para Q6_K y para mayor throughput.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas (IQ1, IQ2, IQ3) y medias (Q4) segun VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion via API.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, se espera un throughput superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Think-i1-GGUF | 35B (56,4B en safetensors) | 3B | no disponible | no disponible | GGUF |
| Alternativas de la familia Qwen MoE | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros GGUF de la familia Qwen | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de informacion suficiente para establecer una comparativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base richardyoung/Qwen4-35B-A3B-Rebel-Think antes de usarlo en produccion.
- El conteo de parametros de safetensors (56,4B) no coincide con los 35B del nombre; conviene validar el tamano real antes de dimensionar hardware.
- Las cuantizaciones IQ1 e IQ2 pueden degradar notablemente la calidad y la coherencia, especialmente en tareas de razonamiento.
- No hay informacion sobre sesgos, alucinacion, idiomas ni contexto maximo; se desconoce el comportamiento en dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.
- El pipeline no esta definido, lo que puede complicar la integracion automatica en algunos frameworks.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Think-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
