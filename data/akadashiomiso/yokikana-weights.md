# AkadashiOmiso/yokiKana-weights

## Resumen

yokiKana-weights es el repositorio de pesos asociado a yokiKana, un IME (método de entrada) para japones en Windows desarrollado por AkadashiOmiso. No se trata de un modelo fundacional unico, sino de un paquete de artefactos heterogeneos que el IME descarga por separado para no inflar el zip de distribucion: modelos de lenguaje de caracteres, redes convolucionales en ONNX, dos LLM cuantizados en GGUF y un diccionario morfologico de Sudachi. El repositorio tiene 61 descargas y ningun like, lo que indica un proyecto de nicho en fase temprana.

El componente mas pesado en cuanto a parametros es el motor de conversion kana-kanji Shonagon, con modelos de lenguaje de caracteres (charlm5 y charlm7) y varias CNN (cnn6, cnn10a, cnn10h, jnn11b) exportadas a ONNX. El segundo bloque, Chunagon, es un corrector de errores tipograficos que reutiliza LLM japoneses de terceros (sarashina2.2-3b y sarashina2.2-1b de sbintuitions) cuantizados a Q8_0 con llama.cpp, mas el diccionario SudachiDict core para segmentacion.

El dato de parametros totales registrado en safetensors (1.407.538.944) corresponde al conjunto de pesos del repositorio, no a un unico transformer. La relevancia de este modelo es practica: documenta como un IME japones moderno combina modelos de lenguaje de caracteres, CNN para conversion y un LLM pequeno para correccion, todo empaquetado con verificacion SHA256 por fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: language models de caracteres (charlm5, charlm7), CNN (cnn6, cnn10a, cnn10h, jnn11b) y LLM transformer decoder-only cuantizados (sarashina2.2-3b / 1b) |
| Parametros totales | 1.407.538.944 (conjunto del repo segun safetensors); los LLM incluidos son de 3B y 1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 para los GGUF de Chunagon; los modelos Shonagon se distribuyen en binario propio y ONNX |
| Idiomas soportados | japones (ja) |
| Licencia | mixta (mixed): pesos Shonagon propios de yokiKana; sarashina2.2 MIT; SudachiDict Apache-2.0 |
| Formato de pesos | binario propio (.bin), ONNX, GGUF, diccionario Sudachi (.dic) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias de artefactos. La primera, Shonagon, es el motor de conversion del IME e incluye dos modelos de lenguaje de caracteres (charlm5-full-m5-c.bin, orientado a japones clasico, y charlm7-modern-m5-c.bin, orientado a japones moderno) junto con cuatro CNN (cnn6, cnn10a, cnn10h, jnn11b) exportadas a ONNX con sus embeddings. Los pesos Shonagon fueron entrenados especificamente para yokiKana, segun la model card, bajo las mismas condiciones de uso que el zip distribuido.

La segunda familia, Chunagon, es el corrector de errores tipograficos: emplea sarashina2.2-3b y sarashina2.2-1b de sbintuitions, cuantizados a Q8_0 con llama.cpp, y se apoya en SudachiDict core (version 20260723.1) para la segmentacion morfologica de palabras. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en los modelos Shonagon. Los sarashina2.2 son modelos de terceros cuyo detalle de entrenamiento corresponde a su model card original.

## Capacidades

- Conversion kana-kanji para entrada de texto japones, con modelos separados para registro clasico y moderno.
- Modelado de lenguaje de caracteres para desambiguacion de lecturas y candidatos de conversion.
- Correccion de errores tipograficos en japones mediante el bloque Chunagon.
- Segmentacion morfologica de palabras en japones con SudachiDict core.
- Inferencia ONNX para las CNN del motor de conversion.
- Inferencia GGUF via llama.cpp para los LLM de correccion.
- Verificacion de integridad de pesos mediante SHA256 y revision declarados en weights.json.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Entrada de texto japones en Windows: yokiKana usa los pesos Shonagon para convertir la secuencia de kana introducida por el usuario en kanji y candidatos, con modelos separados para estilo clasico y moderno segun el registro del texto.
- Correccion ortografica en tiempo de escritura: el bloque Chunagon carga el GGUF de sarashina2.2 y detecta errores tipograficos antes de confirmar la entrada, usando Sudachi para separar palabras y evitar falsos positivos.
- Desambiguacion de lecturas homofonas: las CNN y los language models de caracteres puntuan candidatos de conversion, lo que permite ordenar alternativas cuando varias lecturas comparten la misma pronunciacion.
- Distribucion ligera de un IME: el patron de separar pesos del instalador y descargarlos bajo demanda con SHA256 permite reducir el tamano del paquete inicial, reutilizable por otros proyectos de IME que necesiten el mismo esquema.
- Investigacion sobre IME neuronal en japones: el repositorio sirve como referencia de como combinar modelos de caracteres, CNN y un LLM pequeno cuantizado en un pipeline de conversion.
- Despliegue local de un corrector japones: el GGUF Q8_0 de sarashina2.2-1b puede ejecutarse en llama.cpp en equipos de escritorio sin GPU dedicada para tareas de correccion y normalizacion de texto japones.
- Segmentacion morfologica reutilizable: el diccionario SudachiDict core incluido puede emplearse en otros pipelines de procesamiento de japones que necesiten tokenizacion de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el conjunto completo; el GGUF Q8_0 de sarashina2.2-3b requiere aproximadamente 3,5-4 GB solo para pesos y el de 1B en torno a 1,2-1,5 GB, con overhead adicional de contexto.
- GPU recomendadas: no especificadas por el autor. Para el bloque Chunagon, cualquier GPU con 6-8 GB de VRAM permite cargar el modelo de 3B en Q8_0; el de 1B cabe en GPUs de 4 GB.
- Cabe en GPU consumer: si, al menos el corrector de 1B en Q8_0; el de 3B en Q8_0 es viable en tarjetas de 8 GB o superiores. Las CNN ONNX de Shonagon son ligeras y pueden ejecutarse en CPU.
- Opciones de despliegue: llama.cpp para los GGUF, ONNX Runtime para las CNN, y el runtime propio del IME yokiKana para los .bin de Shonagon.
- Latencia y throughput: no disponibles. En un IME la latencia por pulsacion es critica, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| yokiKana-weights | 1,4B en conjunto; LLM de 1B y 3B incluidos | no disponible | mixta | Pesos de IME japones (conversion + correccion) |
| sbintuitions/sarashina2.2-1b | 1B | no disponible | MIT | LLM japones generalista |
| sbintuitions/sarashina2.2-3b | 3B | no disponible | MIT | LLM japones generalista |
| SudachiDict core | no aplica | no aplica | Apache-2.0 | Diccionario morfologico japones |

La comparativa directa no es posible porque yokiKana-weights no es un modelo unico sino un paquete de artefactos; sus componentes LLM son precisamente versiones cuantizadas de sarashina2.2, por lo que la comparacion relevante es entre el original y el Q8_0 incluido aqui.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: requiere el runtime de yokiKana o integrar manualmente cada artefacto (ONNX, GGUF, diccionario) en un pipeline propio.
- Los pesos Shonagon no tienen model card tecnica independiente; se desconoce el dataset, el numero de tokens y el proceso de entrenamiento.
- Licencia mixta: los pesos Shonagon son propios de yokiKana y su uso comercial depende de los terminos enlazados en el repositorio de releases; los LLM sarashina2.2 son MIT y SudachiDict Apache-2.0, pero la combinacion debe revisarse caso por caso.
- Solo soporta japones; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion en el bloque Chunagon al tratarse de un LLM generativo aplicado a correccion: puede proponer correcciones erroneas en texto especializado o nombres propios.
- No se documentan longitudes de contexto, lo que impide planificar su uso en entradas largas.
- Proyecto con muy poca traccion (61 descargas, 0 likes) y sin benchmarks publicos; la madurez y el mantenimiento a largo plazo no estan garantizados.
- Los nombres de fichero son fijos y los cambios de contenido se gestionan por revision y SHA256, lo que exige respetar weights.json para no romper la integridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AkadashiOmiso/yokiKana-weights
- Releases de yokiKana (licencia y distribucion): https://github.com/AkadashiOmiso/yokiKana-releases
- sarashina2.2-3b: https://huggingface.co/sbintuitions/sarashina2.2-3b
- sarashina2.2-1b: https://huggingface.co/sbintuitions/sarashina2.2-1b
- SudachiDict: https://github.com/WorksApplications/SudachiDict
