# mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Unbound, publicada por el usuario mradermacher. Se trata de una conversion de pesos realizada con la herramienta imatrix (quantize_version 2), que genera una bateria amplia de niveles de cuantizacion (desde IQ1_S hasta Q6_K) para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y derivados.

El modelo base, alojado en el repositorio nokeepai/Qwen4-35B-A3B-Unbound, presenta una nomenclatura que sugiere una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, si bien esta informacion no aparece confirmada en la documentacion disponible. La informacion proporcionada no incluye detalles sobre el entrenamiento, la licencia ni los idiomas soportados.

La relevancia de esta publicacion es practica: ofrece variantes cuantizadas listas para consumir en pipelines de inferencia local. No obstante, el repositorio cuenta con cero descargas y cero likes en el momento de la consulta, y el tamano total del repo (0,4 GB) resulta llamativamente pequeno para un modelo de esa supuesta magnitud, lo que conviene verificar antes de su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A3B sugiere MoE, sin confirmar) |
| Parametros totales | 97.310.637 (dato real reportado en safetensors; discrepante con el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos en formato HF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La nomenclatura "35B-A3B" es habitual en modelos Mixture of Experts que declaran parametros totales y parametros activos, pero no se confirma en la model card. Tampoco se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica disponible se refiere al proceso de cuantizacion: se han generado pesos GGUF con quantize_version 2 e imatrix (output_tensor_quantised: 1, convert_type: hf), empleando una matriz de importancia ponderada para mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye 24 variantes de cuantizacion, desde IQ1_S hasta Q6_K.

## Capacidades

- Generacion de texto: no confirmada en la informacion disponible.
- Razonamiento y matematicas: no confirmado.
- Generacion de codigo: no confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: las variantes Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 24 GB de VRAM o menos, segun el tamano real de los pesos, mediante llama.cpp.
- Prototipado rapido en CPU: las cuantizaciones IQ2 e IQ3 reducen el espacio en disco y permiten pruebas en equipos sin GPU dedicada, a costa de una perdida de calidad que debe evaluarse.
- Integracion en aplicaciones de escritorio: el formato GGUF es compatible con Ollama, LM Studio y llama-cpp-python, lo que facilita su inclusion en herramientas locales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece una matriz amplia de niveles que permite medir el impacto de la cuantizacion en la calidad de salida para un mismo modelo base.
- Investigacion sobre tecnicas imatrix: util para estudiar como afecta la matriz de importancia a las cuantizaciones de muy baja precision (IQ1, IQ2).
- Distribucion de modelos en entornos con ancho de banda limitado: el tamano reducido del repo (0,4 GB) sugiere pesos muy comprimidos, adecuados para transferencias rapidas, aunque conviene validar la integridad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el dato de parametros totales (97,3 millones) no concuerda con el nombre del modelo (35B). Si el modelo real tuviera 35.000 millones de parametros, una cuantizacion Q4_K_M requeriria del orden de 20-22 GB de VRAM, pero este calculo es especulativo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-i1-GGUF | 97,3 M reportados (discrepante) | no disponible | no disponible | GGUF | Hugging Face |
| Alternativas de la familia Qwen MoE | no disponible | no disponible | no disponible | safetensors / GGUF | no disponible |
| Otras cuantizaciones GGUF de modelos 30B-35B | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos alternativos.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el campo safetensors reporta 97.310.637 parametros, muy lejos de los 35.000 millones que sugiere el nombre del modelo. Es imprescindible verificar el contenido real del repositorio antes de usarlo.
- Tamano del repo (0,4 GB) incompatible con un modelo de 35B en cualquier cuantizacion razonable, lo que apunta a un posible repositorio incompleto o a un modelo de menor escala.
- Licencia no especificada: no puede garantizarse el uso comercial sin consultar el repositorio original.
- Idiomas soportados no documentados.
- Riesgo de sesgos y alucinaciones: no evaluado por falta de informacion.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad de salida y no se recomiendan en produccion.
- El modelo base pertenece a un autor (nokeepai) cuya documentacion no se ha podido verificar en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
