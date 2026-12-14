# LckyLke/ProofPFN

## Resumen

ProofPFN es un modelo de prediccion de enlaces (link prediction) en grafos de conocimiento que funciona como un prior de red neuronal (PFN, *prior-fitted network*): no requiere reentrenamiento ni ajuste fino para operar sobre un grafo nuevo. Se le suministra un conjunto de tripletas observadas (cabeza, relacion, cola) y una consulta del tipo `(cabeza, relacion, ?)`, y devuelve una puntuacion por cada entidad candidata. El modelo lo publica el usuario LckyLke bajo el identificador `LckyLke/ProofPFN` y esta construido sobre la arquitectura ULTRA, integrada en la libreria DICE Embeddings del grupo DICE de la Universidad de Paderborn.

La relevancia del modelo reside en su caracter *in-context*: al estilo de los modelos fundacionales para grafos, aprende a resolver tareas de ranking a partir de grafos sinteticos y subgrafos reales, de modo que puede aplicarse a dominios nuevos sin coste de entrenamiento. Se distribuye como 33 checkpoints (11 variantes x 3 semillas) en formato `.pt` de PyTorch, con pesos EMA tras 24.000 actualizaciones AdamW.

La informacion disponible es limitada: no se publican parametros totales, longitud de contexto, licencia ni idiomas. La model card se centra en el protocolo de uso, la seleccion de checkpoint y la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ULTRA (prior-fitted network sobre graph neural network; reconstruida por el loader de DICE Embeddings) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el "contexto" es el grafo de tripletas observadas, sin limite documentado) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo sobre IDs de entidades y relaciones, no sobre texto) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, formato `proofpfn-checkpoint-v1`); ZIP con los 33 checkpoints y manifiesto JSON |
| Libreria | dicee (DICE Embeddings, revision `48dd52e2`) |
| Entorno | Python 3.11 o 3.12 |
| Variantes | 11 (prefijos ULTRA, CountULTRA, PCUltra, PCUltra-N, PCUltra-HT) x 3 semillas (42, 43, 44) |
| Entrenamiento | 24.000 actualizaciones AdamW, pesos EMA |

## Arquitectura y entrenamiento

ProofPFN emplea la arquitectura ULTRA, un esquema de *prior-fitted network* para grafos de conocimiento: la red aprende, a partir de muchos grafos de entrenamiento, a resolver la tarea de ranking de enlaces de forma inductiva sobre un grafo de entrada arbitrario. El modelo no almacena embeddings de entidades concretas; en su lugar, `set_graph` fija el grafo observado y `forward_k_vs_all` puntua todas las entidades candidatas para una consulta dada. El loader de DICE Embeddings reconstruye la arquitectura ULTRA y las opciones de grafo directamente desde el checkpoint.

El entrenamiento combina grafos sinteticos y subgrafos reales. Las variantes `-S` usan solo grafos sinteticos, las `-R` solo subgrafos reales (extraidos de los splits de entrenamiento de FB15k-237, WN18RR y CoDEx-M) y las `-M` una mezcla 50/50. Los prefijos controlan el grafo de relaciones: `ULTRA` usa aristas binarias, `CountULTRA` conteos normalizados y `PCUltra` conteos normalizados con pares de entidades compartidos en direccion directa e inversa. Existen ademas dos variantes sinteticas adicionales: `PCUltra-N` (rewiring que preserva el grado) y `PCUltra-HT` (muestreo de una respuesta correcta por consulta). Cada checkpoint contiene pesos EMA tras 24.000 actualizaciones AdamW y se acompania de un manifiesto con hashes de fichero, modelo y exportacion de entrenamiento.

## Capacidades

- Prediccion de enlaces en grafos de conocimiento mediante ranking de entidades candidatas para consultas `(cabeza, relacion, ?)`.
- Operacion *in-context*: no requiere ajuste fino ni reentrenamiento sobre el grafo objetivo; basta con fijar el grafo con `set_graph`.
- Ranking filtrado de cabeza y cola segun el protocolo de evaluacion documentado.
- Generalizacion a grafos nuevos y dominios no vistos, gracias al entrenamiento sobre grafos sinteticos y subgrafos reales.
- Seleccion de variante segun el regimen (solo sintetico, solo real o mixto) y el tipo de grafo de relaciones.
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling: es un modelo especializado en grafos.
- Capacidades multilingues: no aplica (opera sobre IDs, no sobre lenguaje natural).

## Casos de uso

- Completado de grafos de conocimiento corporativos: dado un grafo interno de entidades y relaciones, el modelo puntua enlaces plausibles para enriquecerlo sin entrenar un modelo propio, usando una variante `-M` o `-S` si no debe haber exposicion previa a tripletas reales.
- Prediccion de enlaces en investigacion academica: evaluacion sobre FB15k-237, WN18RR o CoDEx-M empleando variantes solo sinteticas (`-S`) para evitar fuga de informacion de los splits de entrenamiento.
- Sistemas de recomendacion basados en grafo: modelado de relaciones usuario-item-categoria como tripletas y ranking de items candidatos para un usuario y una relacion dados.
- Desambiguacion y enlazado de entidades: puntuar candidatos para una relacion de tipo "es_del_tipo" o "ubicado_en" a partir de un grafo observado.
- Deteccion de relaciones faltantes en datos cientificos o biomedicos: consultas `(entidad, relacion, ?)` sobre grafos de interacciones para priorizar hipotesis a validar.
- Prototipado rapido de pipelines de link prediction: integracion via DICE Embeddings en un script de Python para comparar variantes y semillas sin reentrenar.
- Auditoria de grafos existentes: ranking de enlaces de baja puntuacion como candidatos a revisar o eliminar en un proceso de curacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al protocolo de evaluacion (`benchmarks/proofpfn/PROTOCOL.md`) para el ranking filtrado de cabeza y cola, pero no incluye cifras de MRR, Hits@K ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el numero de parametros ni el tamano de los checkpoints en GB).
- GPU recomendadas: no disponible; al ser un modelo PyTorch de grafos, se espera que quepa en GPU de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si, sin confirmacion documentada.
- Opciones de despliegue: carga mediante `dicee.synthetic_kg.checkpoint.load_model` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ProofPFN | PFN sobre ULTRA para link prediction | no disponible | no disponible | no disponible | 33 checkpoints, 11 variantes, 3 semillas |
| ULTRA | PFN para link prediction | no disponible | no disponible | no disponible | Arquitectura base sobre la que se construye ProofPFN |
| Modelos KGE clasicos (TransE, RotatE, ComplEx) | Embeddings de entidades | dependen del grafo | no aplica | generalmente abierta | Requieren entrenamiento por grafo; no inductivos |

No se dispone de datos numericos para comparar rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son senales de ranking sin calibracion probabilistica; no deben interpretarse como probabilidades.
- Debe mantenerse fuera del grafo de inferencia cualquier respuesta reservada (*held-out*) para evitar fuga de informacion en evaluacion.
- Las variantes `-R` y `-M` incluyen subgrafos reales de FB15k-237, WN18RR y CoDEx-M; para evaluar en esos datasets o grafos solapados debe usarse una variante solo sintetica (`-S`).
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos, pero al entrenar sobre subgrafos reales puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero puede producir rankings plausibles pero incorrectos; requiere validacion humana.
- No soporta texto, vision, audio ni tool calling; su ambito es exclusivamente la prediccion de enlaces en grafos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- La fecha de creacion indicada (2026-12-14) es posterior a la redaccion de esta ficha y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LckyLke/ProofPFN
- Checkpoint PCUltra-M, semilla 42: https://huggingface.co/LckyLke/ProofPFN/resolve/v1/PCUltra-M-42.pt
- ZIP con los 33 checkpoints: https://huggingface.co/LckyLke/ProofPFN/resolve/v1/proofpfn-v1.zip
- Checksums SHA-256: https://huggingface.co/LckyLke/ProofPFN/resolve/v1/SHA256SUMS
- Manifiesto de checkpoints: https://huggingface.co/LckyLke/ProofPFN/blob/v1/checkpoints.json
- DICE Embeddings (revision fijada): https://github.com/dice-group/dice-embeddings/tree/48dd52e2de283b73b2daf35f6fdd1d57e24a690c
- Guia de entrenamiento: https://github.com/dice-group/dice-embeddings/blob/48dd52e2de283b73b2daf35f6fdd1d57e24a690c/docs/proofpfn.md
- Protocolo de evaluacion: https://github.com/dice-group/dice-embeddings/blob/48dd52e2de283b73b2daf35f6fdd1d57e24a690c/benchmarks/proofpfn/PROTOCOL.md
