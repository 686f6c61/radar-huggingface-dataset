# mradermacher/Max-1-phantasma-v2-i1-GGUF

## Resumen

Max-1-phantasma-v2-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo MaximusAILabs/Max-1-phantasma-v2, publicada por el usuario mradermacher. No se trata de un modelo original, sino de una redistribucion optimizada para inferencia local mediante llama.cpp y herramientas compatibles con GGUF. El repositorio incluye cuantizaciones ponderadas (weighted/imatrix) generadas con la herramienta de cuantizacion de mradermacher, lo que en teoria mejora la calidad respecto a cuantizaciones estaticas.

El modelo base, Max-1-phantasma-v2, esta desarrollado por MaximusAILabs, aunque la informacion disponible no detalla su arquitectura, tamano real ni proceso de entrenamiento. El dato de parametros totales registrado en safetensors (899.013) es incoherente con un modelo de lenguaje utilizable y probablemente corresponde a un error de metadatos o a un modelo de escala muy reducida; no debe interpretarse como un modelo de 899 millones de parametros. El tamano del repositorio (0.0 GB) sugiere que los pesos no estan efectivamente alojados o que el repo esta vacio o en construccion.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantizacion sin documentacion tecnica verificable. Para desarrolladores e investigadores, la utilidad practica depende de la existencia y calidad del modelo base, del que no se aportan especificaciones. Se recomienda precaucion antes de integrarlo en cualquier pipeline de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 899.013 (dato de safetensors; posible error de metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors segun metadatos |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Max-1-phantasma-v2. La model card del repositorio de cuantizacion unicamente indica que se trata de cuantizaciones ponderadas (weighted/imatrix) del modelo original, generadas con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se especifica si el modelo base es un transformer denso, un MoE o una arquitectura hibrida, ni se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La unica innovacion tecnica documentada es el uso de cuantizaciones ponderadas por imatrix, que ajustan la cuantizacion de cada tensor segun su importancia estadistica, preservando mejor la calidad en niveles bajos de bits (IQ2, IQ3). El resto de caracteristicas arquitectonicas queda sin documentar.

## Capacidades

- Generacion de texto: no confirmada explicitamente, pero esperable en un modelo de lenguaje; sin datos verificables.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia local en equipos con recursos limitados: las cuantizaciones IQ2 e IQ3 permiten, en teoria, ejecutar el modelo con poca VRAM o en CPU mediante llama.cpp, aunque se desconoce el tamano real y por tanto la viabilidad.
- Evaluacion comparativa de cuantizaciones: util para estudiar la degradacion de calidad entre Q2_K, Q4_K_M y Q6_K sobre un mismo modelo base, si el modelo base es funcional.
- Prototipado rapido en entornos sin GPU: el formato GGUF es compatible con llama.cpp y Ollama, lo que facilita pruebas en portatiles.
- Despliegue en edge devices: las variantes de menor cuantizacion (IQ1, IQ2) podrian caber en dispositivos con memoria muy limitada, siempre que el modelo base sea de escala reducida.
- Investigacion sobre cuantizacion ponderada: el repositorio sirve como ejemplo de la metodologia de mradermacher para generar quants con imatrix.
- Integracion en pipelines de generacion de texto offline: si el modelo base funciona, puede usarse para tareas de generacion sin conexion, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano real del modelo base, que no se puede determinar con los metadatos aportados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; si el modelo base es de escala pequena, las cuantizaciones IQ2/IQ3 podrian caber en GPUs con 4-8 GB de VRAM, pero es una suposicion no verificada.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables de MaximusAILabs o de otros autores con caracteristicas equiparables.

## Limitaciones y advertencias

- Modelo base sin documentacion: se desconoce arquitectura, tamano, contexto y datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Metadatos incoherentes: el recuento de parametros (899.013) y el tamano del repo (0.0 GB) no son consistentes con un modelo de lenguaje desplegable; posible error o repo incompleto.
- Licencia no especificada: no se puede confirmar el uso comercial; verificar la licencia del modelo base en MaximusAILabs/Max-1-phantasma-v2 antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de alineacion no se puede estimar su magnitud.
- Sesgos: no documentados.
- Idiomas: no declarados; el rendimiento fuera del ingles es incierto.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- Repositorio sin descargas ni likes: indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Max-1-phantasma-v2-i1-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v2
- Perfil del autor: https://huggingface.co/mradermacher
- GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
