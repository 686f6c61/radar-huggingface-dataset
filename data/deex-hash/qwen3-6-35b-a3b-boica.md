# Deex-hash/Qwen3.6-35B-a3b-boica

## Resumen

Deex-hash/Qwen3.6-35B-a3b-boica es un repositorio de pesos publicado en Hugging Face por el usuario Deex-hash el 27 de diciembre de 2026, bajo licencia MIT. Por el identificador se infiere que se trata de una variante o derivado de la familia Qwen3.6 en configuracion de mezcla de expertos (MoE), con unos 35 000 millones de parametros totales y aproximadamente 3 000 millones de parametros activos por token (el sufijo "a3b" es la convencion habitual de Qwen para indicar parametros activos). El sufijo "boica" no tiene explicacion en la informacion disponible y no permite determinar que tipo de ajuste se ha aplicado.

La model card publicada contiene unicamente la declaracion de licencia MIT, sin descripcion tecnica, sin datos de entrenamiento y sin resultados de evaluacion. El repositorio registra cero descargas y cero likes en el momento de la consulta, y no declara idiomas ni pipeline. Por tanto, esta ficha recoge los datos verificables del repositorio y marca como "no disponible" todo aquello que el autor no documenta.

Su relevancia actual es limitada pero real: los modelos MoE con ~3B de parametros activos sobre ~35B totales ofrecen un equilibrio interesante entre calidad de modelo grande y coste de inferencia de modelo pequeno, y la licencia MIT facilita su integracion comercial. Sin embargo, al no existir documentacion ni benchmarks publicados por el autor, cualquier uso en produccion exige una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del identificador; no documentada en la model card |
| Parametros totales | ~35 000 millones (inferido del identificador "35B"; no confirmado por el autor) |
| Parametros activos | ~3 000 millones (inferido del identificador "a3b"; no confirmado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura concreta. El identificador "Qwen3.6-35B-a3b" apunta a un transformer con capas de mezcla de expertos, con enrutamiento disperso que activaria del orden de 3 000 millones de parametros por token sobre un total de unos 35 000 millones. La model card no detalla numero de capas, dimension de las cabezas de atencion, numero de expertos, estrategia de enrutamiento ni si emplea mecanismos adicionales como atencion lineal o atencion hibrida.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de tokens, la composicion del corpus, el uso de datos sinteticos, ni si hubo etapas de ajuste supervisado, RLHF o DPO. Se desconoce igualmente si "boica" corresponde a un ajuste fino, una fusion de pesos, una cuantizacion o una poda. Toda caracterizacion tecnica mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto en castellano y otros idiomas: presumiblemente heredada de la familia Qwen, pero no confirmada en la informacion disponible.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Soporte de tool calling y function calling: no documentado.
- Comportamiento agentico y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision o audio): no documentado.
- Modo de razonamiento explicito con etiquetas think: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el campo de idiomas del repositorio esta vacio.

## Casos de uso

- Evaluacion comparativa de variantes MoE: el repositorio sirve como punto de partida para medir si un derivado de ~35B totales y ~3B activos iguala a modelos densos de 8-14B en tareas de razonamiento, usando un banco de pruebas propio con MMLU, GSM8K y HumanEval.
- Experimentacion academica con ajustes finos: la licencia MIT permite replicar el ajuste y comparar el efecto de "boica" frente al modelo base, siempre que se documenten los resultados en un articulo o informe tecnico.
- Prototipado interno de asistentes conversacionales: con ~3B de parametros activos, el coste por token es bajo, lo que lo hace apto para pruebas de concepto en atencion al cliente donde la latencia importa mas que la precision extrema.
- Generacion de codigo asistida en entornos de desarrollo privados: si el modelo hereda las capacidades de codigo de la familia Qwen, puede integrarse en un servidor de inferencia propio; la licencia MIT elimina fricciones de cumplimiento en uso comercial.
- Clasificacion y extraccion de informacion por lotes: procesamiento de documentos en tareas de etiquetado, resumen o extraccion de entidades, donde el coste por millon de tokens de un MoE con pocos parametros activos resulta competitivo.
- Base para destilacion: un modelo de ~35B totales con bajo coste de activacion es un candidato razonable como profesor para destilar conocimiento hacia modelos de 1-3B ejecutables en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un MoE de ~35B totales exige cargar todos los pesos en memoria; en FP16/BF16 serian del orden de 70 GB, en cuantizacion de 8 bits unos 35 GB y en 4 bits unos 18-20 GB. Estas cifras son estimaciones basadas en el tamano inferido, no en datos del autor.
- GPU recomendadas: para precision completa o 8 bits, GPU de datacenter como A100 80 GB, H100 80 GB o H200; para cuantizacion de 4 bits, configuraciones multi-GPU o GPU de gama alta con 24 GB o mas.
- GPU de consumo: las estimaciones de 4 bits situan el modelo en el limite de una RTX 4090 de 24 GB, supeditado a la implementacion escogida y a la longitud de contexto; en tarjetas de 12-16 GB no cabria sin reducciones adicionales.
- Opciones de despliegue: no confirmadas por el autor. Dada la ausencia de formato de pesos publicado, no se puede afirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI hasta inspeccionar los archivos del repositorio.
- Latencia y throughput: no disponibles. En un MoE con ~3B activos, el throughput por token en decodificacion suele ser notablemente superior al de un denso de 35B, pero no hay mediciones publicadas que lo confirmen para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| Deex-hash/Qwen3.6-35B-a3b-boica | ~35B totales / ~3B activos (inferido) | no disponible | MIT | Minima (solo licencia) |
| Familia Qwen3-MoE oficial (modelo base de referencia) | Segun identificador, no confirmado | no disponible | Segun variante, no disponible | Model card completa en Hugging Face |
| Mixtral 8x7B (referencia de MoE abierto) | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | Completa |
| DeepSeek-V2-Lite (referencia de MoE rapido) | 15,7B totales / ~2,4B activos | 32K | Licencia propia de DeepSeek | Completa |

La comparativa debe tomarse con cautela: los datos de este modelo derivan del identificador y no de documentacion oficial. Frente a un Mixtral 8x7B activa muchisimos menos parametros por token, y frente a un DeepSeek-V2-Lite activa aproximadamente un 25% mas con unos 35B totales en lugar de 15,7B.

## Limitaciones y advertencias

- Documentacion casi inexistente: la model card no describe arquitectura, entrenamiento, idiomas ni uso previsto, por lo que no hay garantias sobre el comportamiento del modelo.
- Cero descargas y cero likes: no existe evidencia externa de que el repositorio haya sido validado por terceros.
- Procedencia no verificada: no se indica que el modelo derive oficialmente de Qwen ni si los pesos son originales, ajustados o modificados; el sufijo "boica" no esta explicado.
- Formato de pesos desconocido: al no especificarse si se publican safetensors, GGUF u otro formato, el despliegue puede requerir conversiones no triviales.
- Riesgo de alucinacion: no existen evaluaciones que lo cuantifiquen; debe asumirse un riesgo equivalente al de modelos no alineados documentalmente.
- Sesgos: no hay informacion sobre datos de entrenamiento, filtros de seguridad ni mitigaciones de sesgo.
- Licencia: MIT permite uso comercial, modificacion y redistribucion sin obligacion de compartir mejoras, pero no incluye garantia ni responsabilidad; conviene conservar el aviso de copyright del autor.
- Ausencia de benchmarks: no se puede afirmar ni negar que el modelo supere a alternativas del mismo tamano; cualquier decision en produccion debe basarse en evaluacion propia.
- Advertencia sobre nombres de modelo: conviene verificar si el autor tiene permiso para usar la marca Qwen en el nombre del repositorio, ya que puede afectar a la distribucion o a la percepcion de oficialidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Deex-hash/Qwen3.6-35B-a3b-boica
- Perfil del autor: https://huggingface.co/Deex-hash
- Model card: unicamente contiene la declaracion de licencia MIT; no incluye otros enlaces, papers ni repositorios.
