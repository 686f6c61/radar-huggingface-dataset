# mradermacher/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

Qwen3.8-Flash-Next-OBLITERATED-BF16-v1-i1-GGUF es una cuantizacion GGUF con imatrix realizada por mradermacher a partir del modelo OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1, que a su vez deriva del Qwen3.8-Flash-Next de Qwen. Se trata de una variante "abliterated" (tambien etiquetada como "obliterated"), es decir, un modelo al que se le han eliminado o atenuado los mecanismos de rechazo aprendidos durante el ajuste por preferencias, conservando la arquitectura y los pesos base en BF16 antes de la cuantizacion.

El modelo cuenta con 179.551.050.368 parametros totales segun los datos de safetensors, lo que lo situa en la categoria de modelos de gran escala (aproximadamente 180.000 millones de parametros). La model card indica que se trata de un modelo de vision, ya que menciona que los ficheros mmproj, si existen, estarian en el repositorio de cuantizaciones estaticas. El repositorio ocupa 2293,6 GB, coherente con un modelo denso de este tamano en BF16 junto con las multiples variantes cuantizadas.

La relevancia de esta ficha radica en que ofrece un formato GGUF listo para inferencia local con llama.cpp y derivados, con un amplio abanico de cuantizaciones que van desde IQ1_S (73,5 GB) hasta Q6_K, lo que permite desplegar un modelo de ~180B en hardware de gama alta o en configuraciones multi-GPU. La licencia es qwen-community-1.0, con enlace al LICENSE del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next; transformer segun tags de transformers) |
| Parametros totales | 179.551.050.368 |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K, IQ2_M, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, IQ4_NL (small), Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles, segun model card) |
| Licencia | qwen-community-1.0 (license: other, license_link a Qwen) |
| Formato de pesos | GGUF (imatrix/i1); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-Flash-Next. Los tags de Hugging Face indican library_name transformers y la presencia de pesos en safetensors en el modelo base (dato real de parametros: 179.551.050.368). El proceso de "obliteration" o "abliteration" consiste en modificar los pesos del modelo para eliminar la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se especifica en la model card la tecnica exacta empleada, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales tras la abliteration.

La model card del repositorio GGUF es una plantilla estandar de mradermacher para cuantizaciones: indica que se han generado cuantizaciones ponderadas con imatrix (i1), que las cuantizaciones estaticas estan en un repositorio separado y que, al ser un modelo de vision, los ficheros mmproj se encontrarian en el repositorio estatico. No se aportan detalles sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto conversacional: el tag conversational y la pipeline de transformers sugieren uso en dialogos multi-turno.
- Capacidades de vision: la model card indica explicitamente "This is a vision model", por lo que el modelo base admite entrada de imagenes (los mmproj estarian en el repositorio estatico).
- Modelo "abliterated"/"obliterated": se espera que no aplique los rechazos habituales del modelo original, lo que cambia el perfil de respuestas.
- Soporte multilingue: la model card solo declara el idioma en (ingles); no se confirman otros idiomas.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo en un modelo de ~180B, comparando respuestas con el modelo base original en entornos controlados.
- Generacion de texto creativo sin filtros: util para experimentacion literaria o de guiones donde se quiere explorar el espacio de respuestas sin los sesgos de rechazo del modelo alineado, siempre con revision humana.
- Procesamiento de documentos con imagenes: al ser un modelo de vision, puede emplearse para extraer y describir contenido de capturas, diagramas o documentos escaneados, usando los ficheros mmproj del repositorio estatico.
- Despliegue local con llama.cpp: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en estaciones de trabajo con varias GPU, para pruebas de inferencia sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro amplio de cuantizaciones (de IQ1_S a Q6_K) que permite medir la degradacion de calidad frente al coste de VRAM en un modelo grande.
- Fine-tuning o destilacion sobre respuestas: las salidas del modelo pueden servir como datos sinteticos para entrenar modelos mas pequenos, con la advertencia de revisar la licencia y el contenido generado.
- Chat conversacional en ingles: uso como asistente de texto en ingles gracias al tag conversational, con las cautelas propias de un modelo sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el fichero GGUF elegido. Las cuantizaciones mas bajas ocupan aproximadamente 73,5 GB (IQ1_S), 75,4 GB (IQ1_M), 78,6 GB (IQ2_XXS), 81,2 GB (IQ2_XS), 82,8 GB (Q2_K), 88,9 GB (IQ3_XXS), 92,0 GB (IQ3_M), 100,6 GB (Q3_K_L), 101,4 GB (IQ4_XS). Las cuantizaciones mayores (Q4_K_M, Q5_K_M, Q6_K) no tienen tamano listado en el fragmento disponible, pero seran superiores.
- GPU recomendadas: para las cuantizaciones de ~73-100 GB se requiere multi-GPU (por ejemplo, 2x A100 80GB, 2x H100 80GB, o combinaciones de 4x RTX 4090 24GB con offload). No cabe en una unica GPU consumer.
- Cabe en consumer GPU: no para el modelo completo; solo mediante offloading parcial a RAM/CPU con llama.cpp, a costa de latencia muy alta.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM/TGI no soportan directamente GGUF de este tipo sin conversion a safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-OBLITERATED-BF16-v1-i1-GGUF (este) | ~179,5B | no disponible | GGUF (i1) | qwen-community-1.0 | Abliterated, vision, cuantizaciones de 73,5 GB en adelante |
| Qwen3.8-Flash-Next (modelo base original) | ~179,5B | no disponible | safetensors BF16 | qwen-community-1.0 | Modelo alineado de referencia, con rechazos |
| OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1 | ~179,5B | no disponible | safetensors BF16 | qwen-community-1.0 | Version abliterated sin cuantizar |
| Cuantizaciones estaticas de mradermacher (repositorio -GGUF) | ~179,5B | no disponible | GGUF estatico | qwen-community-1.0 | Incluye mmproj para vision |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido danino, ofensivo o inseguro; no es apto para produccion sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para esta variante; la modificacion de pesos puede degradar capacidades respecto al modelo original.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin confirmacion.
- Licencia qwen-community-1.0: es necesario revisar el LICENSE enlazado (Qwen/Qwen3.8-Flash-Next) para conocer las restricciones de uso comercial, que pueden incluir condiciones especificas de la comunidad Qwen.
- Las cuantizaciones de muy baja calidad (IQ1_S, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; la propia model card advierte "very low quality" o "for the desperate".
- Los ficheros mmproj para vision no estan en este repositorio, sino en el de cuantizaciones estaticas; hay que descargarlos aparte para usar la entrada de imagenes.
- El repositorio ocupa 2293,6 GB; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1-i1-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1
- Cuantizaciones estaticas de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.8-Flash-Next-OBLITERATED-BF16-v1-i1-GGUF
- Licencia del modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
