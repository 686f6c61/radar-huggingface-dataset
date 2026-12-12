# mradermacher/campusvoice-rt-s3-0.6b-v4-GGUF

## Resumen

campusvoice-rt-s3-0.6b-v4-GGUF es una cuantizacion estatica en formato GGUF del modelo base ekgP115/campusvoice-rt-s3-0.6b-v4, publicada por el usuario mradermacher, conocido en Hugging Face por distribuir versiones cuantizadas de modelos abiertos. El modelo base es un transformer de aproximadamente 187,7 millones de parametros reales (segun los safetensors del repositorio), orientado al idioma coreano y distribuido bajo licencia Apache 2.0. El nombre sugiere un uso en entornos de voz o conversacionales en campus, aunque la model card no aporta detalles sobre el entrenamiento.

La relevancia de esta ficha es practica: permite ejecutar un modelo pequeno en coreano con llama.cpp u otras herramientas compatibles con GGUF, sin necesidad de GPU de gama alta. El repositorio incluye unicamente los ficheros de cuantizacion (no hay pesos originales en safetensors), y el autor indica que no se han generado cuantizaciones ponderadas con imatrix.

La informacion disponible es muy limitada: la model card del cuantizador es generica y no se ha publicado documentacion del modelo base en la busqueda realizada. Por tanto, muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (deducido del pipeline transformers; detalles no disponibles) |
| Parametros totales | 187.720.192 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun la model card del cuantizador); ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de que se distribuye con la libreria transformers y que el cuantizador lo procesa como un modelo de texto con un componente multimodal (los ficheros mmproj sugieren soporte de vision o audio, aunque no se especifica cual). El tamano de 187,7 millones de parametros es coherente con un modelo pequeno de tipo encoder-decoder o decoder-only compacto, pero no se confirma.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador no incluye esta informacion y la busqueda web no ha localizado la model card del modelo base.

## Capacidades

- Generacion de texto en coreano (unico idioma declarado).
- Posible soporte multimodal: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que sugiere capacidad de procesar imagenes o audio, aunque no se detalla en la informacion disponible.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma modo thinking ni capacidades de agente.
- Capacidades multilingues: limitadas al coreano segun la etiqueta de idioma.

## Casos de uso

- Despliegue local en coreano: al ser un modelo de 0,6 GB en cuantizacion Q4, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, adecuado para prototipos de generacion de texto en coreano.
- Asistentes conversacionales de bajo coste: su tamano reducido permite integrarlo en aplicaciones de chat con latencia baja en CPU, aunque la calidad no esta documentada.
- Procesamiento por lotes en servidores sin GPU: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar inferencia en entornos con poca memoria.
- Experimentacion academica: util para comparar tecnicas de cuantizacion en modelos pequenos en coreano.
- Filtrado o clasificacion de texto coreano: si el modelo base fue entrenado para ello (no confirmado), podria usarse en pipelines de preprocesamiento.
- Pruebas de integracion con llama.cpp: sirve como modelo de referencia para validar pipelines de inferencia GGUF antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4-0,6 GB para cuantizaciones Q4-Q5; alrededor de 1,2 GB para f16 (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, etc.) e incluso en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio es de transformers pero los ficheros son GGUF.
- Latencia y throughput: no disponibles; por el tamano, se espera alta velocidad en CPU (decenas de tokens por segundo en hardware moderno), pero no hay datos oficiales.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (pequenos, en coreano, con cuantizacion GGUF) con datos verificables.

## Limitaciones y advertencias

- Informacion muy escasa: la model card del cuantizador no describe el modelo base, sus datos de entrenamiento ni sus limitaciones.
- Riesgo de alucinacion: inherente a modelos de generacion de texto; no cuantificado.
- Sesgos: no documentados; al estar entrenado probablemente con datos coreanos, puede reflejar sesgos de esa fuente.
- Idioma: solo se declara coreano; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original.
- Cuantizaciones estaticas: el autor indica que no hay cuantizaciones ponderadas con imatrix, lo que puede reducir la calidad frente a versiones optimizadas.
- Los ficheros mmproj sugieren multimodalidad, pero no se confirma su funcionamiento ni calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/campusvoice-rt-s3-0.6b-v4-GGUF
- Modelo base: https://huggingface.co/ekgP115/campusvoice-rt-s3-0.6b-v4
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#campusvoice-rt-s3-0.6b-v4-GGUF
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
