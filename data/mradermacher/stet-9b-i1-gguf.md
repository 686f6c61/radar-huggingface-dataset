# mradermacher/stet-9b-i1-GGUF

## Resumen
stet-9b-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo stet-9b, desarrollado originalmente por strangelab. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parametros, afinado mediante DPO y LoRA sobre una base de la familia Qwen3.5 (etiqueta qwen3.5-9b en la model card), y orientado especificamente a tareas de reescritura de texto, correccion de estilo, edicion de prosa y verificacion factual. La version aqui descrita ha sido generada por mradermacher aplicando cuantizacion con imatrix (metodo i1) para producir una amplia gama de niveles de compresion.

El modelo resuelve un problema concreto y poco cubierto por los asistentes genericos: reescribir o editar un texto preservando fielmente los hechos y el significado del original, evitando el estilo "slop" y con un mecanismo de auto-verificacion y reparacion. Esto lo hace relevante para flujos de copyediting, proofreading y redaccion tecnica donde la fidelidad a la fuente es critica.

La relevancia practica de esta ficha radica en que la distribucion GGUF permite ejecutar el modelo en hardware de consumo y en entornos de inferencia locales (llama.cpp, Ollama, etc.), algo imposible con los pesos originales en safetensors de 112 GB. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, segun etiquetas de la model card) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento
La model card del repositorio cuantizado no describe la arquitectura interna mas alla de las etiquetas, que apuntan a una base Qwen3.5-9B y a un proceso de ajuste mediante DPO (Direct Preference Optimization) y LoRA/PEFT. El modelo original stet-9b (strangelab/stet-9b) es el resultado de ese afinado, y esta distribucion aplica unicamente cuantizacion sobre el, sin reentrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de preferencias en la informacion proporcionada.

La innovacion tecnica destacable, segun las etiquetas de la model card, es el enfoque "verify-and-repair" y "self-verification" junto con "source-faithful" y "fact-preservation": el modelo estaria entrenado para reescribir textos manteniendo la fidelidad a la fuente y para autoverificar y corregir sus propias salidas. Las cuantizaciones de este repositorio se han generado con imatrix (fichero stet-9b.imatrix.gguf incluido), lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes.

## Capacidades
- Reescritura y parafraseo de textos preservando el contenido factual del original.
- Copyediting y proofreading en ingles: correccion de estilo, cadencia y prosa.
- Redaccion tecnica y asistencia de escritura en ingles.
- Mecanismo de auto-verificacion y reparacion ("verify-and-repair") orientado a evitar introducir hechos no presentes en la fuente.
- Modo conversacional (etiqueta conversational) con soporte para uso via vLLM en los pesos originales.
- Enfoque "anti-slop": entrenado para evitar muletillas y relleno generico en la prosa.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Edicion de articulos y notas de prensa: el modelo reescribe borradores manteniendo los hechos intactos, lo que reduce el riesgo de introducir datos erroneos en textos periodisticos o corporativos.
- Correccion de estilo en documentacion tecnica: puede pulir manuales y guias en ingles preservando terminos y especificaciones exactas, gracias a su enfoque source-faithful.
- Localizacion de contenido editorial: como paso de reescritura y pulido de textos en ingles antes de su publicacion, con verificacion de que no se alteran cifras ni nombres.
- Asistencia a correctores profesionales: integrado en un flujo de proofreading, genera propuestas de reescritura que el humano revisa, reduciendo el tiempo de edicion linea a linea.
- Reescritura de resumenes ejecutivos: condensa o reformula informes manteniendo la trazabilidad de los datos originales, adecuado por su orientacion a la preservacion factual.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gran capacidad, para tareas de edicion en local sin enviar textos a la nube.
- Pipelines de generacion de contenido con verificacion: combinado con validadores automaticos, el modelo puede encadenarse para reescribir y luego autoverificar la fidelidad de la salida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: desde unos 3,0 GB para i1-IQ1_S hasta unos 7,5 GB para i1-Q6_K; la opcion i1-Q4_K_M ocupa 5,8 GB y se marca como recomendada por el autor de las cuantizaciones.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060/4060, RTX 3070/4070, RTX 4090) puede ejecutar las cuantizaciones Q4 y Q5; para Q6_K se recomienda 8-10 GB. En A100/H100 cabe con holgura y permite mayor paralelismo.
- Cabe en GPU consumer: si, practicamente todas las cuantizaciones desde IQ2 hasta Q6.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; los pesos originales (no cuantizados) soportan vLLM y transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| stet-9b-i1-GGUF (este) | 8,95 B | no disponible | Reescritura fiel y edicion | Apache 2.0 | GGUF |
| Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista | no disponible | safetensors/GGUF |
| Alternativas de edicion de texto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables directos de la misma categoria en la informacion proporcionada; la comparativa se limita a la relacion con su base Qwen3.5-9B.

## Limitaciones y advertencias
- Idioma: el modelo esta orientado al ingles segun la model card; su rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: aunque el modelo se entrena para preservar hechos, ningun mecanismo de verificacion elimina por completo el riesgo de introducir o alterar informacion; requiere revision humana en contextos criticos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar el procesamiento de documentos largos.
- Cuantizaciones extremas: las variantes IQ1 e IQ2 se marcan como de baja calidad ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base strangelab/stet-9b y de la base Qwen3.5 subyacente.
- Este repositorio es una cuantizacion de terceros (mradermacher), no el modelo oficial; para resultados de referencia deben usarse los pesos originales.

## Enlaces
- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/stet-9b-i1-GGUF
- Modelo base: https://huggingface.co/strangelab/stet-9b
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/stet-9b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#stet-9b-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
