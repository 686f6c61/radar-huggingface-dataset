# LORE-AILabs/Muse-Glimmer-1.5-30B-EXL3-INT8-3.7bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-INT8-3.7bpw es una cuantizacion mixta EXL3 e INT8 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por LORE-AILabs. Su objetivo es hacer caber un modelo de 30 mil millones de parametros en GPUs de 16 GB de VRAM, algo que la version previa EXL3-INT8 de 4 bpw no lograba: aquella ocupa 18,30 GB solo en pesos, mientras que esta conversion reduce el total a 13,925 GB (3,733 bpw efectivos medidos sobre las 52 capas, el cabezal de salida y el modulo de vision).

La ficha es relevante porque documenta una cuantizacion de tres bits y medio por peso con desglose interno distinto por tipo de proyeccion (atencion a 4 bits, MLP a 3 bits, cabezal de salida a 6 bits y embeddings en INT8) validada mediante una GPU Radeon RX 9070 XT de 16 GB con el motor Shelf. El autor advierte de forma explicita de que no esta verificado el comportamiento en contextos largos, la entrada de vision ni el mecanismo de parada necesario para uso conversacional.

El peso de esta publicacion no es el modelo base, sino la receta de cuantizacion y las mediciones de rendimiento asociadas a hardware RDNA4. El modelo no ha recibido ninguna modificacion funcional: el autor afirma que es una conversion pura de Glimmer 1.5 sin censura ni ajustes de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer 1.5; tipo exacto no disponible) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (sin documentar en la model card) |
| Tipos de cuantizacion | EXL3 mixto (atencion 4 bits, MLP 3 bits) + INT8 en embeddings + 6 bits en cabezal de salida; 3,733 bpw reales almacenados, 3,176 bpw promedio en proyecciones del cuerpo |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0, con Meta Muse Glimmer Usage Policy adicional |
| Formato de pesos | Shelf (safetensors; formato propietario de Shelf, no compatible con Transformers, vLLM ni ExLlamaV3 upstream) |

## Arquitectura y entrenamiento

El modelo deriva de meta-models/Muse-Glimmer-1.5-30B, del que la model card no detalla arquitectura interna ni datos de entrenamiento. Lo que si se documenta es la composicion de la cuantizacion, que actua de forma heterogenea sobre las 52 capas del modelo: las proyecciones de atencion se almacenan en 4 bits y las del MLP en 3 bits, con un promedio de 3,176 bpw en el cuerpo; los embeddings pasan a INT8 y el cabezal de salida a 6 bits. El resultado agregado es 3,733 bpw y 13,925 GB en disco.

La conversion se realizo con el cuantizador incluido en Shelf sobre Windows con PyTorch para ROCm, ejecutando 36 fuentes de extension de cuantizacion regular. El autor indica que paso tanto una inspeccion exhaustiva independiente como el script de validacion oficial, y que el ciclo completo de conversion, primera inferencia, auditoria, correccion y reanudacion llevo aproximadamente 4 horas y 21 minutos. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de atencion del modelo base.

## Capacidades

- Generacion de texto y completado autoregresivo mediante el motor Shelf.
- Capacidad de vision presumible por integrarse el modulo correspondiente en la cuantizacion, pero no verificada: el autor la lista expresamente como pendiente de prueba.
- Soporte de tool calling y function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Multilinguismo: los idiomas no estan declarados en la ficha de Hugging Face ni en la model card.
- Modo conversacional: limitado o no verificado; la model card advierte de que, en completado puro, al final de la respuesta pueden aparecer marcadores de rol que requieren procesamiento de parada.
- Uso orientado a lecturas de entrada largas: el autor senala que el perfil de rendimiento favorece prompts extensos (prefill alto en relacion con decode).

## Casos de uso

- Inferencia local en GPUs Radeon de 16 GB: es el escenario disenado y la unica configuracion verificada por el autor (RX 9070 XT). El modelo cabe con mas de 3 GB de margen frente al limite de 16 GB.
- Procesamiento de documentos extensos en local: con 2,8 K tokens por segundo en prefill a 2K y 4K de entrada, resulta adecuado para leer bloques largos y devolver resumenes o extracciones, aunque la longitud de contexto real no esta documentada.
- Cumplimiento de tareas de completado batch no interactivas: dado que el decode ronda los 37,6 t/s, es viable para generaciones cortas en pipeline (clasificacion, extraccion de campos, reescritura) donde no se exige baja latencia por token.
- Evaluacion de cuantizaciones EXL3 de baja precision en RDNA4: sirve como referencia reproducible de la receta de mezcla 4 bit/3 bit sobre un modelo de 30B.
- Despliegue en estaciones de trabajo Windows con ROCm: la cadena Shelf sobre Windows es la unica probada, lo que lo hace interesante para entornos sin acceso a GPU NVIDIA.
- Reduccion de huella de memoria de un 30B para contenedores o entornos con VRAM limitada: la estrategia de embeddings en INT8 y cabezal en 6 bits reduce el total a 13,925 GB frente a los 18,30 GB de la variante 4 bpw.
- Banco de pruebas de precision de cuantizacion: el desglose por capas permite repetir la conversion con otros ratios de bits sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si existen mediciones de rendimiento de inferencia recogidas por el autor:

| Metrica | Valor | Entorno |
|---|---|---|
| Prefill 2K | 2.795,91 t/s | RX 9070 XT 16 GB, Shelf, Windows |
| Prefill 4K | 2.764,58 t/s | RX 9070 XT 16 GB, Shelf, Windows |
| Decode | ~37,6 t/s | RX 9070 XT 16 GB, Shelf, Windows |
| Decode (variante comparativa) | 37,88 a 37,91 t/s | 604 tokens de entrada, 64 generados, row16 |
| Pico de VRAM observada | 13,695 GiB a 12,372 GiB | Con embeddings en host RAM y arena 12 frente a 10,67 GiB |

Conviene tener en cuenta que los datos proceden de una compilacion de validacion personalizada para Windows (embeddings de entrada en RAM de host, expansion intermedia en K3, down projection en una banda) cuyo binario no se distribuye; el autor advierte que no son valores reproducibles en Shelf estandar.

## Requisitos de hardware

- VRAM: el repo ocupa 13,9 GB; las mediciones del autor arrojan un pico de 13,695 GiB con el modelo en GPU y embeddings en RAM de host, y 12,372 GiB con el ajuste de arena reducido a 10,67 GiB.
- GPU verificada: AMD Radeon RX 9070 XT de 16 GB (RDNA4), bajo Rochm en Windows.
- GPUs NVIDIA: no verificadas; el formato Shelf no lo leen Transformers, vLLM ni ExLlamaV3 upstream.
- Compatibilidad con consumer GPU: si, pero exclusivamente con Shelf; otras GPUs de 16 GB no constan como probadas.
- Opciones de despliegue: motor Shelf; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Throughput estimado: prefill 2,8 K t/s y decode 37,6 t/s en RX 9070 XT. El autor senala que el decode no es rapido y que el uso recomendado son entradas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Huella en disco | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| LORE-AILabs/Muse-Glimmer-1.5-30B-EXL3-INT8-3.7bpw | 30B | Shelf EXL3 mixto 3,733 bpw | 13,925 GB | Solo Shelf | Apache 2.0 |
| kusuriya-labs/Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw | 30B | EXL3-INT8 4 bpw | 18,30 GB | Shelf / ExLlamaV3 | no disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B | Safetensors sin cuantizar | no disponible | Transformers, vLLM y otros | Apache 2.0 |

La comparativa realista con modelos de otras familias (por ejemplo, alternativas de 30B en formato GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: solo funciona con Shelf; no se carga en Transformers, vLLM ni ExLlamaV3 upstream, lo que limita su portabilidad y el uso en pipelines estandar.
- Estado de verificacion: el autor no ha probado contextos largos, entradas de vision ni el manejo de marcadores de parada conversacionales. El uso en chat requiere postprocesado para cortar los marcadores de rol que aparecen tras la respuesta.
- Los datos de rendimiento provienen de un build personalizado de Windows que no se distribuye; no son reproducibles con Shelf estandar.
- Alcance del recuento de parametros sin verificar: el identificador indica 30B, pero la cifra no esta confirmada.
- La cuantizacion a 3,733 bpw introduce perdida de precision respecto al modelo base, especialmente en las proyecciones MLP a 3 bits; no hay evidencia publicada del impacto en calidad.
- Idiomas soportados no declarados: no hay garantia de un rendimiento multilingue homogeneo.
- Licencia Apache 2.0 con la Meta Muse Glimmer Usage Policy adjunta: antes de un uso comercial en produccion hay que revisar las restricciones adicionales de dicha politica, que no se transcriben en la ficha de Hugging Face.
- Autor y descargas: la model card esta en japones y el repo registra 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- Google: sin sesgos documentados en la informacion disponible; el autor afirma que el modelo no ha sido modificado respecto al original, por lo que los sesgos del base se heredan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LORE-AILabs/Muse-Glimmer-1.5-30B-EXL3-INT8-3.7bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversion previa EXL3-INT8 4 bpw: https://huggingface.co/kusuriya-labs/Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw
- Motor de inferencia Shelf: https://huggingface.co/kusuriya-labs/shelf
- Archivos adjuntos en el repo: LICENSE (Apache 2.0), USAGE_POLICY.md, SOURCE_MODEL_CARD.md
