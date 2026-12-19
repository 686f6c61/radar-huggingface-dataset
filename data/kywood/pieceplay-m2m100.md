# kywood/pieceplay-m2m100

## Resumen

kywood/pieceplay-m2m100 es una compilacion cuantizada a 4 bits en formato ONNX del modelo de traduccion automatica facebook/m2m100_418M de Meta AI, orientada a la traduccion de subtitulos en dispositivos moviles sin conexion. El modelo traduce exclusivamente desde ingles hacia diez idiomas de salida (coreano, indonesio, vietnamita, espanol, portugues, hindi, tailandes, japones, chino e ingles) y reduce el peso total a unos 235 MB frente a los aproximadamente 1,9 GB de los pesos originales en fp32.

La compilacion aplica tres tecnicas de reduccion: cuantizacion simetrica de pesos a 4 bits con bloques de 128 (operadores MatMulNBits y GatherBlockQuantized de ONNX Runtime), una unica matriz de embeddings compartida entre codificador, decodificador y capa de salida almacenada como dato externo ONNX, y una poda del vocabulario compartido de 128.104 a 54.676 tokens basada en frecuencias del corpus OPUS OpenSubtitles v2018. El resultado es un modelo de 418 millones de parametros, licencia MIT, pensado especificamente para lineas cortas de subtitulo y no para documentos largos.

Su relevancia practica reside en que demuestra un flujo completo de despliegue on-device de traduccion neuronal: en un Snapdragon 888 (SM8350) en CPU procesa una linea de subtitulo en unos 0,59 s con unos 360 MB de memoria adicional y 4,8 s de carga inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) exportado a ONNX |
| Parametros totales | 418 millones (modelo base facebook/m2m100_418M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits simetrica por bloques de 128 (MatMulNBits, GatherBlockQuantized) |
| Idiomas soportados | Entrada: en. Salida: ko, id, vi, es, pt, hi, th, ja, zh, en |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) con datos externos ONNX (shared_embed_q4.bin, shared_embed_q4_scales.bin) |

## Arquitectura y entrenamiento

El modelo subyacente es facebook/m2m100_418M (Fan et al., *Beyond English-Centric Multilingual Machine Translation*, 2020), un transformer encoder-decoder multilingue entrenado por Meta AI con un vocabulario compartido entre idiomas. Esta compilacion no reentrena el modelo: parte de los pesos publicados con licencia MIT y los transforma mediante exportacion con Optimum (`text2text-generation-with-past`, opset 17), fusionando los dos decodificadores en un unico grafo `decoder_merged.onnx` que admite inferencia con y sin past key values.

Las innovaciones tecnicas de esta compilacion son de eficiencia, no de arquitectura: cuantizacion de pesos a 4 bits con bloques de 128 y escala simetrica usando operadores contrib de ONNX Runtime (requiere ONNX Runtime 1.23 o superior); almacenamiento unico del embedding cuantizado como dato externo compartido por codificador, decodificador y capa de salida; y poda del vocabulario de 128.104 a 54.676 tokens, seleccionando los tokens usados por la entrada en ingles y los diez idiomas de salida segun conteos del corpus publico OPUS OpenSubtitles v2018 (primeras 1,4 millones de lineas por idioma). No se menciona entrenamiento adicional, RLHF ni DPO en la informacion disponible.

## Capacidades

- Traduccion automatica de texto desde ingles hacia diez idiomas: coreano, indonesio, vietnamita, espanol, portugues, hindi, tailandes, japones, chino e ingles.
- Traduccion de lineas cortas de subtitulo, que es el uso para el que fue ajustado y evaluado.
- Inferencia completamente offline en dispositivos con CPU, sin dependencia de servicios en la nube.
- Ejecucion mediante ONNX Runtime 1.23 o superior con decodificacion autoregresiva paso a paso usando past key values.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: la tarea del modelo es unicamente text2text de traduccion.
- No hay capacidades de vision, audio, modo thinking ni generacion de codigo documentadas.
- El modelo no se carga directamente con `transformers.pipeline`: requiere un runner propio que tokenice con SentencePiece usando `source_pieces.tsv` y mapee con `vocab.tsv`.

## Casos de uso

- Traduccion de subtitulos on-device en aplicaciones moviles: es el caso principal, implementado en la app Android PiecePlay; el modelo procesa lineas cortas en unos 0,59 s por linea en un Snapdragon 888 en CPU, con unos 360 MB de memoria adicional.
- Traduccion offline en entornos sin conectividad: al ejecutarse con ONNX Runtime en CPU y ocupar 235 MB, es adecuado para dispositivos o escenarios con red intermitente o restricciones de privacidad donde no se quiere enviar texto a servidores externos.
- Localizacion de contenido audiovisual hacia mercados asiaticos y latinoamericanos: la entrada en ingles cubre la generacion de subtitulos en coreano, japones, chino, indonesio, vietnamita, tailandes, hindi, espanol y portugues desde un unico modelo.
- Traduccion de interfaces y cadenas cortas de aplicacion: frases cortas de UI o notificaciones encajan en el perfil de longitud para el que el modelo esta ajustado.
- Pipeline de preproduccion de subtitulos con revision humana: dado que la fidelidad frente al modelo fp32 es de 5 de 10 frases identicas en ingles-coreano con similitud de caracteres 0,926, es util como primera pasada que un revisor corrige despues.
- Integracion en herramientas de escritorio o embebidas basadas en ONNX Runtime: los seis ficheros del directorio `m2m100-q4-multi/` pueden empaquetarse en cualquier runtime compatible con ONNX Runtime 1.23 o superior sin dependencias de Python en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (BLEU u otros) en la informacion disponible. La model card indica explicitamente que no se han medido puntuaciones de benchmark. Las unicas metricas publicadas son de eficiencia y fidelidad:

| Metrica | Resultado |
|---|---|
| Velocidad en movil (Snapdragon 888 / SM8350, CPU) | aproximadamente 0,59 s por linea de subtitulo |
| Memoria adicional en carga | aproximadamente +360 MB |
| Tiempo de apertura del modelo en ese movil | 4,8 s |
| Acuerdo con el modelo fp32 original (PC, decodificacion greedy, en-coreano) | 5 de 10 frases identicas, similitud de caracteres 0,926 |
| Tamano total del modelo | aproximadamente 235 MB (frente a aproximadamente 1,9 GB en fp32) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 360 MB adicionales en carga segun la medicion en movil; el conjunto de ficheros pesa unos 235 MB en disco.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo esta disenado para CPU en dispositivos moviles (medido en Snapdragon 888).
- Cabe en GPU de consumo: si, dado el tamano de 235 MB, aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: ONNX Runtime 1.23 o superior (unico runtime soportado por el uso de operadores contrib MatMulNBits y GatherBlockQuantized). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 0,59 s por linea de subtitulo en Snapdragon 888 en CPU; no hay datos de throughput en lote ni en otras plataformas.
- Requisito de integracion: los seis ficheros (`encoder.onnx`, `decoder_merged.onnx`, `shared_embed_q4.bin`, `shared_embed_q4_scales.bin`, `vocab.tsv`, `source_pieces.tsv`) deben mantenerse juntos en una misma carpeta porque los grafos leen los datos externos por ruta relativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| kywood/pieceplay-m2m100 | 418 M (4 bits) | no disponible | en como entrada; 10 idiomas de salida | MIT | ONNX cuantizado (~235 MB) | Hugging Face, 0 descargas |
| facebook/m2m100_418M | 418 M | no disponible | multilingue completo (vocabulario de 128.104 tokens) | MIT | PyTorch safetensors (~1,9 GB en fp32) | Hugging Face, modelo base oficial |
| facebook/nllb-200-distilled-600M | 600 M | no disponible | 200 idiomas | no disponible en la informacion proporcionada | PyTorch | Hugging Face |

La diferencia clave frente al modelo base es el tamano (235 MB frente a aproximadamente 1,9 GB) y la especializacion: esta compilacion solo acepta ingles como entrada y ha podado los idiomas de M2M100 fuera de los diez seleccionados, por lo que no puede usarse como sustituto general de facebook/m2m100_418M.

## Limitaciones y advertencias

- Solo acepta ingles como idioma de entrada; los demas idiomas de M2M100 fueron eliminados con la poda de vocabulario y no funcionan en esta compilacion.
- Calidad degradada frente al modelo fp32: en la prueba ingles-coreano, 5 de 10 frases son identicas y la similitud de caracteres es 0,926, con diferencias principalmente en finales de frase y orden de palabras.
- Jerga y lineas cortas informales pueden traducirse mal; la model card cita como ejemplo que "You're a jerk, Tom." no sale correctamente.
- Disenado y probado principalmente con lineas cortas de subtitulo; no esta pensado para documentos largos.
- No se han medido puntuaciones BLEU ni otros benchmarks, por lo que no hay garantia cuantitativa de calidad por par de idiomas.
- Requiere ONNX Runtime 1.23 o superior por el uso de operadores contrib; no funciona con versiones anteriores.
- No se carga con `transformers.pipeline`; exige un runner propio con tokenizacion SentencePiece desde `source_pieces.tsv` y mapeo con `vocab.tsv`.
- Los seis ficheros deben mantenerse juntos en una misma carpeta por la dependencia de datos externos ONNX.
- Licencia MIT: uso comercial permitido, pero la model card pide acreditar el modelo original facebook/m2m100_418M.
- Riesgo de alucinacion en traduccion: no se documenta una evaluacion especifica de fidelidad semantica mas alla de la similitud de caracteres frente a fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kywood/pieceplay-m2m100
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Paper del modelo base: Fan et al., *Beyond English-Centric Multilingual Machine Translation*, 2020 (enlazado desde la model card)
- Corpus de referencia para la poda de vocabulario: OPUS OpenSubtitles v2018 (no incluido en el repositorio)
- Aplicacion que lo usa: PiecePlay (app Android de traduccion de subtitulos on-device, mencionada en la model card)
