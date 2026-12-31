# mradermacher/Kimina-Prover-72B-GGUF

## Resumen

Kimina-Prover-72B-GGUF es la version cuantizada en formato GGUF del modelo proyecto-numina/Kimina-Prover-72B, una variante de 72,7 mil millones de parametros orientada a la demostracion automatica de teoremas. La cuantizacion ha sido realizada por mradermacher, un autor habitual de repositorios GGUF en Hugging Face, y esta pensada para facilitar la inferencia local con herramientas como llama.cpp, Ollama o LM Studio.

El modelo base pertenece al proyecto Numina, orientado a razonamiento matematico y demostracion formal. La ficha del repositorio indica que trabaja en ingles, con un total de 72.706.203.648 parametros en los pesos originales y un repositorio que ocupa 520,4 GB al incluir todas las variantes de cuantizacion. La licencia del modelo base no aparece indicada en la informacion disponible.

La relevancia de esta publicacion radica en que ofrece cuantizaciones desde Q2_K (29,9 GB) hasta Q8_0 (77,4 GB), lo que permite desplegar un modelo de 72B en configuraciones de hardware muy distintas, desde estaciones con una GPU de 24 GB usando cuantizaciones agresivas hasta servidores con varias GPU para las variantes de mayor calidad. El repositorio se actualizo el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun metadatos de transformers) |
| Parametros totales | 72.706.203.648 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato de transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base project-numina/Kimina-Prover-72B, ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Los metadatos del Hub lo etiquetan con la libreria transformers y el tag "conversational", lo que indica que acepta entradas en formato conversacional. El proposito declarado del modelo base es la demostracion de teoremas (prover), segun el nombre del proyecto y del modelo.

La parte especifica de este repositorio es la cuantizacion: mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) a partir de los pesos en formato Hugging Face. Para cuantizaciones ponderadas con imatrix, el autor remite a un repositorio separado (Kimina-Prover-72B-i1-GGUF). Las variantes Q5_K_S, Q5_K_M, Q6_K y Q8_0 se distribuyen en dos partes (part1of2 y part2of2) por su tamano.

## Capacidades

- Demostracion de teoremas y razonamiento matematico formal, segun la orientacion del modelo base Kimina-Prover.
- Generacion de texto en formato conversacional (tag "conversational").
- Inferencia local en formato GGUF con herramientas compatibles (llama.cpp, Ollama, LM Studio).
- Soporte de cuantizaciones de distinta precision para ajustar el equilibrio entre calidad y memoria.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Demostracion automatica de teoremas: el modelo se usaria para generar demostraciones formales a partir de enunciados matematicos, aprovechando su orientacion especifica de "prover" y el formato conversacional para iterar sobre intentos fallidos.
- Asistencia a investigadores en matematicas: integrado como servicio local (por ejemplo con Ollama) para proponer pasos intermedios de demostraciones en entornos sin acceso a la nube, usando cuantizaciones Q4_K_M o Q5_K_M en estaciones de trabajo.
- Verificacion de resultados matematicos en pipelines: el modelo puede generar borradores de demostraciones que despues se validan con un verificador formal externo, ya que su dominio declarado es la demostracion de teoremas.
- Entornos con restricciones de conectividad: al ser GGUF y ejecutable en local con llama.cpp, resulta adecuado para laboratorios o instituciones que no pueden enviar datos a APIs externas.
- Educacion y formacion: uso como asistente de resolucion de problemas matematicos en ingles, con despliegue en aulas mediante servidores con una o varias GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes desde 29,9 GB hasta 77,4 GB, lo que permite medir el impacto de la cuantizacion en la calidad de las demostraciones generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): aproximadamente 30 GB con Q2_K, 38-40 GB con Q3_K_M/Q3_K_L, 40-48 GB con IQ4_XS/Q4_K_S/Q4_K_M, 51-55 GB con Q5_K_S/Q5_K_M, 64 GB con Q6_K y 77 GB con Q8_0.
- GPU recomendadas: para Q4_K_M o superiores, una o varias GPU con 48-80 GB (A100 80GB, H100 80GB); para Q2_K a Q3_K, configuraciones de 40-48 GB (A100 40GB, A6000) o reparto entre varias GPU de 24 GB.
- GPU de consumo: el modelo completo no cabe en una unica GPU de 24 GB (RTX 4090/Al 3090) ni siquiera en Q2_K (29,9 GB); requiere reparto entre dos GPU de 24 GB o descarga a RAM del sistema (offload), con la penalizacion de velocidad correspondiente.
- Opciones de despliegue: llama.cpp y servidores derivados (llama-server), Ollama, LM Studio; las variantes GGUF de 72B tambien pueden servirse con vLLM en configuraciones especificas de soporte GGUF, aunque no se detalla en la informacion disponible. Las variantes Q5 y superiores estan divididas en dos partes (part1of2/part2of2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Kimina-Prover-72B-GGUF | 72,7B | no disponible | no disponible | no disponible | GGUF, 11 variantes, en HF |
| project-numina/Kimina-Prover-72B (base) | 72,7B | no disponible | no disponible | no disponible | Pesos originales en HF |
| mradermacher/Kimina-Prover-72B-i1-GGUF | 72,7B | no disponible | no disponible | no disponible | GGUF con cuantizaciones imatrix, en HF |

No se dispone de datos de benchmarks ni de licencia que permitan una comparacion cuantitativa con otros modelos de demostracion de teoremas o de 72B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la informacion disponible; en modelos orientados a demostracion de teoremas, las demostraciones generadas deben validarse con un verificador formal externo.
- Limitaciones de idioma: el modelo declara unicamente ingles; no hay informacion sobre su comportamiento en castellano u otros idiomas.
- Longitud de contexto desconocida, lo que impide planificar casos que requieran documentos extensos.
- Licencia no indicada: antes de cualquier uso comercial o en produccion es necesario consultar la ficha del modelo base (project-numina/Kimina-Prover-72B), que tampoco la detalla en la informacion recibida.
- Repositorio de 520,4 GB: descargar todo el repositorio es impractical en la mayoria de entornos; conviene descargar solo el archivo GGUF concreto que se necesite.
- Las variantes Q5_K_S, Q5_K_M, Q6_K y Q8_0 estan divididas en dos partes que deben concatenarse antes de usarse.
- La cuantizacion Q2_K y Q3_K_M se marcan en la model card con notas de calidad ("lower quality" en Q3_K_M), por lo que conviene validar el impacto en la calidad de las demostraciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kimina-Prover-72B-GGUF
- Modelo base: https://huggingface.co/project-numina/Kimina-Prover-72B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Kimina-Prover-72B-i1-GGUF
- Pagina de resumen del modelo en el sitio del autor: https://hf.tst.eu/model#Kimina-Prover-72B-GGUF
- FAQ y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
