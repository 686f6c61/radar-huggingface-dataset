# mradermacher/StreamAPD-8B-GGUF

## Resumen

StreamAPD-8B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo StreamAPD-8B, publicada por el usuario mradermacher. El repositorio no contiene un modelo entrenado desde cero, sino una conversion estatica del modelo base alojado en Alexislhb/StreamAPD-8B, pensada para su uso con motores de inferencia que consumen GGUF (llama.cpp, Ollama, entre otros). El autor de la cuantizacion no aporta model card descriptiva: el README solo incluye metadatos tecnicos del proceso de conversion.

El dato mas relevante es la discrepancia entre el nombre del repositorio y el recuento real de parametros. Aunque la denominacion comercial indica "8B", los tensores en safetensors suman 576.388.336 parametros (aproximadamente 0,58 mil millones), lo que sugiere que el sufijo 8B no corresponde al tamano real del modelo o que el nombre hace referencia a otra caracteristica (por ejemplo, un identificador de version o de dataset). El tamano total del repositorio es de 1,9 GB, coherente con un modelo de ese orden y con el conjunto de cuantizaciones incluidas.

No se dispone de informacion sobre arquitectura, contexto, licencia, idiomas ni datos de entrenamiento en la informacion proporcionada. Cualquier evaluacion de idoneidad para produccion debe partir de la model card del modelo base (Alexislhb/StreamAPD-8B), que no forma parte de los datos facilitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 576.388.336 (segun safetensors; el nombre indica "8B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en los datos proporcionados. El repositorio es exclusivamente una publicacion de cuantizaciones: los metadatos del README indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma una conversion desde pesos en formato Hugging Face hacia GGUF mediante el flujo estandar de cuantizacion estatica.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones arquitectonicas (atencion lineal, decodificacion especulativa, modos de razonamiento). Toda esta informacion deberia consultarse en la model card del modelo original Alexislhb/StreamAPD-8B.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- El formato GGUF permite inferencia local en CPU y GPU mediante llama.cpp y derivados, pero las capacidades funcionales (generacion, codigo, matematicas, vision, tool calling, agentes, multilingue) dependen enteramente del modelo base y no estan descritas aqui.
- No se confirma soporte de function calling, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en CPU con llama.cpp, util para prototipos y pruebas offline.
- Pruebas de integracion en pipelines de CI: al ser un artefacto GGUF pequeno (repo de 1,9 GB con todas las variantes), se puede versionar y descargar rapido en entornos de test.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (desde x-f16 hasta Q2_K e IQ4_XS), lo que facilita medir la degradacion de calidad frente al coste de memoria en un mismo modelo.
- Experimentacion con Ollama o llama.cpp: las variantes Q4_K_M y Q5_K_M son las habituales para cargar el modelo en herramientas de escritorio con gestion sencilla de modelos.
- Uso educativo y de investigacion sobre cuantizacion: sirve como caso practico para estudiar el efecto de tecnicas como IQ4_XS (cuantizacion con importancia) frente a las K-quants clasicas.
- Integracion en aplicaciones de inferencia embebida: con menos de 600 millones de parametros reales, el modelo en Q4 puede caber en dispositivos con pocos recursos, aunque la idoneidad depende de la calidad del modelo base, no verificada aqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable porque el recuento real de parametros (0,58 B) no coincide con el nombre "8B". Como referencia orientativa para 0,58 B: x-f16 en torno a 1,2 GB, Q8_0 en torno a 0,6 GB, Q4_K_M en torno a 0,4 GB. Si el modelo base fuese realmente de 8 B, las cifras serian aproximadamente 16 GB (f16), 8,5 GB (Q8_0) y 4,5-5 GB (Q4_K_M).
- GPU recomendadas: no disponible. Para el escenario de 8 B, una RTX 4090 (24 GB) o A100 40 GB cubririan f16 y Q8_0; para el escenario de 0,58 B, cualquier GPU consumer con 4 GB o mas es suficiente.
- Cabe en GPU consumer: probablemente si en ambos escenarios con cuantizaciones Q4/Q5, aunque no se puede confirmar sin la arquitectura real.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base (arquitectura, contexto, licencia, rendimiento) para establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La discrepancia entre el nombre "8B" y los 576 millones de parametros reales debe resolverse antes de cualquier uso en produccion; puede tratarse de un error de nomenclatura o de un dato de safetensors incompleto.
- La licencia no esta indicada en el repositorio de cuantizaciones. Es imprescindible verificar la licencia del modelo base (Alexislhb/StreamAPD-8B) antes de un uso comercial.
- No hay model card descriptiva: se desconocen sesgos, riesgos de alucinacion, idiomas soportados y limitaciones de contexto.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se garantiza que las cuantizaciones hayan sido validadas con pruebas de perplexity o benchmarks; el autor no las publica.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/StreamAPD-8B-GGUF
- Modelo base: https://huggingface.co/Alexislhb/StreamAPD-8B
