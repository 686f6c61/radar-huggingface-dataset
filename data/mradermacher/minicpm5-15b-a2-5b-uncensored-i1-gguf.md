# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo mondk/MiniCPM5-15B-A2.5B-Uncensored, publicada por mradermacher. Se trata de una variante "abliterated" y sin censura del modelo MiniCPM5 de 15 mil millones de parametros totales con 2,5 mil millones de parametros activos, lo que indica una arquitectura de mezcla de expertos (MoE). El modelo base deriva de la familia MiniCPM5 y ha sido modificado para eliminar los mecanismos de rechazo y alineacion de seguridad.

La relevancia de esta publicacion es practica: mradermacher genera cuantizaciones con imatrix (importance matrix) que permiten ejecutar un modelo MoE de 15B en hardware de consumo con perdida de calidad controlada. El repositorio incluye multiples niveles de cuantizacion desde Q2_K hasta Q5_K_M, ademas de variantes IQ, lo que facilita el despliegue en llama.cpp y Ollama.

El modelo esta etiquetado unicamente para ingles, con licencia Apache 2.0, y su tamano de repositorio es de 26,9 GB. La fecha de creacion indicada es diciembre de 2026, lo que sugiere que los metadatos pueden ser inconsistentes o corresponder a un entorno de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2,5 mil millones (aprox., segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XXS, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XS, IQ3_S, small-IQ4_NL |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 15 mil millones de parametros totales y aproximadamente 2,5 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La variante "Uncensored" ha sido sometida a un proceso de abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas a comportamientos de rechazo, eliminando las negativas del modelo a responder ciertas peticiones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La cuantizacion de mradermacher emplea una importance matrix (imatrix) generada a partir de un corpus de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. El repositorio incluye tanto cuantizaciones i1 (imatrix) como una version estatica en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones sin los filtros de seguridad habituales (variante abliterated).
- Capacidad de ejecucion eficiente gracias a su naturaleza MoE con 2,5B parametros activos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de texto creativo sin restricciones: la variante abliterated permite explorar narrativa y ficcion sin los rechazos tipicos de modelos alineados, adecuada para escritura de ficcion adulta o escenarios controvertidos.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos sin censura y comparar con sus contrapartes alineadas en tareas de evaluacion de sesgos y rechazos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (8,7 GB) e IQ3_M (6,8 GB) permiten ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM mediante llama.cpp.
- Prototipado rapido de chatbots: al ser un modelo MoE con 2,5B activos, ofrece latencia baja en CPU y GPU, adecuado para entornos de desarrollo y pruebas.
- Generacion de codigo asistida: aunque no se documenta soporte especifico, el modelo puede emplearse para autocompletado y explicacion de codigo en ingles.
- Experimentacion con cuantizaciones: el repositorio incluye el archivo imatrix y multiples niveles de cuantizacion, lo que permite comparar calidad y rendimiento entre formatos para investigacion de tecnicas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,7 GB (i1-Q2_K) y 8,7 GB (i1-Q4_K_S); las cuantizaciones superiores (Q5_K_M, Q6_K) requieren mas espacio no detallado en la informacion.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones medias; A100 o H100 para el modelo sin cuantizar o cuantizaciones altas.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones IQ3_M o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con 2,5B activos, se espera un throughput superior al de un modelo denso de 15B, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF | 15B | 2,5B | no disponible | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B-Uncensored (base) | 15B | 2,5B | no disponible | Apache 2.0 | safetensors |
| MiniCPM5-15B-A2.5B-Uncensored-GGUF (estatico) | 15B | 2,5B | no disponible | Apache 2.0 | GGUF |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, lo que puede producir contenido ofensivo, ilegal o danino; no es adecuado para aplicaciones de produccion orientadas al publico general sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos de este tamano y en variantes sin alineacion.
- Soporte limitado al ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el contenido generado.
- Los metadatos indican fecha de creacion en diciembre de 2026 y cero descargas, lo que sugiere que el repositorio puede ser reciente o de verificacion limitada; conviene validar la calidad de las cuantizaciones antes de usarlas en produccion.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre su composicion de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/mondk/MiniCPM5-15B-A2.5B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
