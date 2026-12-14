# mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, publicado por el usuario mradermacher. El modelo base, desarrollado por master-is-six, es un transformer de tipo mezcla de expertos (MoE) orientado a desarrollo web, frontend y graficos 3D con Three.js, con capacidades multimodales (vision-lenguaje) y un post-entrenamiento orientado a eliminar rechazos (abliteration), de ahi la etiqueta "uncensored".

El repositorio contiene exclusivamente los pesos cuantizados con la herramienta de llama.cpp, usando cuantizaciones ponderadas con fichero imatrix (etiquetadas como i1) para preservar la calidad en tasas de bits bajas. El modelo base declara 35B de parametros nominales, aunque los metadatos del Hub reportan 55.518.065.792 parametros totales en los pesos. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

La relevancia de esta ficha es doble: por un lado, permite ejecutar en hardware de consumo un modelo MoE de gran tamano mediante cuantizacion; por otro, ilustra el ecosistema de variantes "abliterated" que eliminan el alineamiento de seguridad, con las implicaciones eticas y legales que ello conlleva. No se dispone de informacion sobre la longitud de contexto, el numero de parametros activos ni los datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (vision-lenguaje); detalles no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nominal 35B segun el nombre |
| Parametros activos | no disponible (etiqueta A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); fichero imatrix incluido |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer con arquitectura de mezcla de expertos (MoE), etiquetado como qwen4_moe, y que es multimodal (vlm). El nombre sugiere una variante de la familia Qwen4 con 35B de parametros totales y aproximadamente 3B activos (sufijo A3B), aunque este dato no aparece confirmado en la documentacion. El repositorio cuantizado no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El rasgo tecnico mas destacable es el post-entrenamiento "abliterated": segun las etiquetas, el modelo ha sido modificado para eliminar los mecanismos de rechazo (zero-refusal, dual-mode-uncensored), lo que implica que no aplica filtros de seguridad en sus respuestas. La cuantizacion i1 utiliza un fichero imatrix generado a partir de datos de calibracion, lo que mejora la fidelidad respecto a cuantizaciones estaticas del mismo tamano. No se dispone de informacion sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo orientada a desarrollo web y frontend (HTML, CSS, JavaScript).
- Generacion de escenas y codigo para Three.js y graficos 3D.
- Capacidades multimodales de vision-lenguaje (procesamiento de imagenes junto a texto).
- Modo "uncensored" sin rechazos: responde a peticiones que modelos alineados rechazarian.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun la model card; el rendimiento real en castellano no esta documentado.

## Casos de uso

- Generacion de interfaces web: el modelo puede producir maquetas HTML/CSS y componentes de frontend a partir de descripciones en lenguaje natural, aprovechando su especializacion declarada en web-dev y frontend.
- Prototipado de escenas 3D con Three.js: dado su entrenamiento orientado a threejs, puede generar codigo de escenas, materiales y animaciones para aplicaciones web interactivas.
- Analisis de capturas de interfaz: al ser un modelo de vision-lenguaje, puede recibir una imagen de una UI y describirla o generar el codigo equivalente, util para tareas de reingenieria de diseno.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin filtros y para evaluar tecnicas de red-teaming en entornos controlados.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (36,1 GB) o i1-IQ3_M (27,8 GB) permiten ejecutar el modelo con llama.cpp en equipos con suficiente RAM o VRAM, sin depender de APIs externas.
- Generacion de contenido creativo sin restricciones: para escritura de ficcion, guiones o contenido que los modelos alineados suelen rechazar, siempre que el uso cumpla la legalidad aplicable.
- Asistencia en desarrollo con contexto largo: si el modelo base soporta ventanas amplias (no confirmado), podria usarse para revisar repositorios de codigo o documentacion extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: desde 19,9 GB (i1-IQ1_S) hasta 51,1 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 36,1 GB y la i1-Q4_K_S 34,8 GB.
- Al ser un modelo MoE con aproximadamente 3B parametros activos (segun el nombre, sin confirmar), el throughput puede ser superior al de un modelo denso del mismo tamano total, aunque no hay cifras publicadas.
- GPU recomendadas: no hay datos oficiales; por tamano, una RTX 4090 (24 GB) solo admite las cuantizaciones mas bajas (IQ1/IQ2, 20-24 GB) y con riesgo de desbordamiento a RAM. Para cuantizaciones Q4-Q5 se necesitan GPUs de 40-80 GB (A100 40/80 GB, H100) o configuraciones multi-GPU.
- En consumer GPU: posible con las cuantizaciones IQ1/IQ2 en GPUs de 24 GB, y con Q3-Q4 si se combina VRAM y RAM del sistema mediante offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj para vision estan en el repositorio estatico (mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de variantes comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otras variantes del mismo modelo base:

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-i1-GGUF (este) | 55.518.065.792 (metadatos) | GGUF i1 (imatrix) | no disponible | apache-2.0 | Hugging Face |
| Web-Qwen4-35B-A3B-Uncensored-GGUF | mismo base | GGUF estatico | no disponible | apache-2.0 | Hugging Face |
| Web-Qwen4-35B-A3B-Uncensored (original) | mismo base | safetensors (presumiblemente) | no disponible | apache-2.0 | Hugging Face |

No se conocen alternativas de otros autores con caracteristicas equivalentes (MoE multimodal especializado en frontend y sin alineamiento) en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que cuantifiquen su fiabilidad; los modelos abliterated suelen degradar capacidades de instruccion y coherencia.
- Idiomas: solo se declaran en y zh; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Contexto: se desconoce la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "very low quality" en algunas.
- El repositorio pesa 678 GB en total; descargar solo los ficheros necesarios.
- Fecha de creacion inusual (2026-12-07) en los metadatos: conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- No hay informacion sobre sesgos especificos, pero al derivar de un modelo entrenado principalmente en ingles y chino, es esperable un sesgo cultural y linguistico hacia esos idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
