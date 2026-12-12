# mradermacher/Veloxy-Qwen4-35B-A9B-GGUF

## Resumen

Veloxy-Qwen4-35B-A9B-GGUF es la versión cuantizada en formato GGUF del modelo zveloxy/Veloxy-Qwen4-35B-A9B, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) derivado de la familia Qwen4. La cuantización la mantiene mradermacher, un autor habitual de conversiones GGUF en Hugging Face, y ofrece una batería de cuantizaciones estáticas (desde Q2_K hasta Q8_0) junto con el proyector multimodal mmproj necesario para el procesamiento de visión.

El modelo base se presenta como un fine-tune "abliterated" y "uncensored" (sin censura), orientado a eliminar los rechazos de contenido del modelo original, con etiquetas que indican soporte vision-language, una técnica de "active-expert-upscaling" y una conversión calificada como "lossless-bf16". Aunque el nombre comercial sugiere 35B de parámetros totales y 9B activos, los pesos en safetensors del repositorio declaran 56.376.690.560 parámetros totales, una discrepancia que conviene tener en cuenta.

Es relevante ahora porque permite ejecutar localmente un modelo MoE multimodal de gran tamano mediante llama.cpp y derivados, con opciones que van desde los 25,7 GB de la cuantización Q2_K hasta los 60,4 GB de Q8_0, lo que lo hace viable en estaciones de trabajo con GPU de gran capacidad y en configuraciones de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), etiquetado qwen4_moe |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre indica 35B |
| Parametros activos | 9B (segun el nombre del modelo); no disponible en detalle por experto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con capacidades multimodales (vision-language), segun las etiquetas qwen4, qwen4_moe y multimodal. La model card menciona una innovacion denominada "active-expert-upscaling", que sugiere una modificacion del enrutamiento o del numero de expertos activos respecto al modelo Qwen4 original, aunque no se detalla el mecanismo. Tambien se etiqueta la conversion como "lossless-bf16", lo que indica que el proceso de fusion o conversion preservo la precision en bf16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo se describe como "abliterated" y "uncensored", lo que implica un proceso de modificacion de pesos orientado a suprimir el comportamiento de rechazo, pero no se aportan detalles tecnicos del procedimiento. Esta cuantizacion concreta es una conversion estatica realizada por mradermacher; existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de vision e imagen (vision-language) mediante el proyector mmproj incluido.
- Razonamiento y respuesta a instrucciones, con comportamiento "uncensored" (sin rechazos de contenido).
- Capacidades multilingues limitadas a ingles y turco segun la model card.
- Soporte de conversacion (tag conversational) y compatibilidad con endpoints.
- No se documenta explicitamente soporte de tool calling, function calling ni modos de agente multi-paso.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno en ingles y turco, desplegado con llama.cpp u Ollama, sin depender de servicios en la nube.
- Analisis de imagenes y documentos escaneados: gracias al proyector mmproj, puede recibir imagenes junto con texto para tareas de descripcion, extraccion o respuesta sobre el contenido visual.
- Experimentacion en investigacion sobre alineacion y censura: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con la version original.
- Prototipado de aplicaciones MoE en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) permiten probar un MoE de gran tamano en estaciones con memoria unificada o multiples GPU.
- Generacion de contenido creativo sin restricciones: util para guionizacion, narrativa o roleplay donde los filtros del modelo base resultan limitantes.
- Evaluacion comparativa de cuantizaciones: el amplio rango de quants (Q2_K a Q8_0) permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Despliegue en entornos con requisitos de soberania de datos: al ser local y con licencia Apache 2.0, puede integrarse en infraestructuras privadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: para Q8_0, una o varias A100 80 GB o H100; para Q4_K_M, una A100 40 GB o dos RTX 4090 (24 GB cada una); para Q3_K_S, una RTX 4090 individual es insuficiente y se requiere memoria unificada o multi-GPU.
- En GPU de consumo: las cuantizaciones mas bajas (Q2_K, Q3_K_S) pueden caber en configuraciones de memoria unificada como Apple Silicon con 32-64 GB o en equipos con 2x RTX 4090; una sola RTX 4090 de 24 GB no es suficiente para ninguna de las cuantizaciones listadas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A9B-GGUF | 56,4B totales / 9B activos | no disponible | Apache 2.0 | GGUF | Multimodal, abliterated, quants estaticos |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B totales / 3B activos | no disponible | no disponible | GGUF | Alternativa abliterated de menor tamano de la familia Qwen3 |
| Modelo base zveloxy/Veloxy-Qwen4-35B-A9B | 56,4B totales / 9B activos | no disponible | Apache 2.0 | safetensors | Version sin cuantizar, referencia de calidad |

## Limitaciones y advertencias

- El nombre del modelo (35B totales, 9B activos) no coincide con los 56,4B parametros declarados en safetensors; conviene verificar el conteo real antes de planificar el despliegue.
- Al ser un modelo "abliterated" y "uncensored", puede generar contenido inapropiado, ofensivo o danino sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Soporte idiomatico limitado a ingles y turco; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso con documentos largos.
- Aunque la licencia es Apache 2.0, el modelo base incorpora tecnicas de modificacion de pesos cuya procedencia y cumplimiento con las condiciones de Qwen4 conviene revisar.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio velocidad/calidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en pipelines automatizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A9B-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A9B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Veloxy-Qwen4-35B-A9B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
