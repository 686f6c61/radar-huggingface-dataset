# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF es una cuantizacion en formato GGUF del modelo Smaug-Qwen4-35B-A3B-Uncensored-Dial, publicado por el usuario mradermacher a partir de los pesos originales de abacusai. El nombre indica que se trata de un modelo derivado de la familia Qwen, con una variante "Uncensored" y un ajuste orientado a dialogo, y con una arquitectura de mezcla de expertos (MoE) segun el sufijo A3B, que sugiere aproximadamente 3.000 millones de parametros activos. El repositorio contiene unicamente los ficheros cuantizados, no los pesos originales.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantizacion de un modelo del que no se dispone de model card propia, licencia declarada, idiomas soportados ni resultados de benchmarks. El dato mas fiable disponible es el recuento de parametros reales en safetensors del modelo base, 56.376.690.560, que no coincide con la denominacion comercial "35B" del nombre, lo que sugiere que la etiqueta hace referencia a los parametros activos o a una convencion del autor original. Cualquier evaluacion en produccion deberia hacerse contra la model card del modelo base de abacusai.

El repositorio tiene 26,0 GB de tamano y las etiquetas indican compatibilidad con endpoints, uso de imatrix y un caracter conversacional. No consta pipeline declarado, licencia ni idiomas. Fue creado y actualizado en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A3B del nombre; no confirmado en model card |
| Parametros totales | 56.376.690.560 (dato real en safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones, inferido del sufijo A3B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base en la informacion proporcionada. El nombre sugiere una base Qwen con arquitectura MoE de aproximadamente 3.000 millones de parametros activos y un ajuste posterior orientado a dialogo y a eliminar restricciones de contenido ("Uncensored"), pero estos extremos no estan documentados en la model card del repositorio de cuantizacion.

Lo unico documentado es el proceso de cuantizacion: se trata de cuantizaciones ponderadas con imatrix (matriz de importancia) generadas con la herramienta de conversion a GGUF, con un conjunto amplio de niveles que abarca desde IQ1_S hasta Q6_K. El autor indica que la conversion se realizo desde pesos en formato Hugging Face (convert_type: hf) y que la version de cuantizacion es la 2. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y su nombre incluye "Dial", lo que apunta a un ajuste para dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Modo "uncensored": el nombre indica que el ajuste elimina o reduce las restricciones de rechazo del modelo base; no hay documentacion tecnica que lo respalde.

## Casos de uso

- Prototipado de asistentes conversacionales: al estar disponible en GGUF y con etiqueta conversacional, puede desplegarse en entornos locales para probar flujos de dialogo multi-turno sin depender de APIs externas.
- Investigacion sobre alineacion y seguridad: la variante "Uncensored" permite estudiar el comportamiento de un modelo con restricciones reducidas en tareas de evaluacion de sesgos y rechazos, siempre en entornos controlados.
- Inferencia en hardware de consumo: las cuantizaciones de 1 a 4 bits permiten ejecutar el modelo en GPU consumer o incluso en CPU con llama.cpp, util para experimentacion con recursos limitados.
- Despliegue en pipelines de CI/CD para pruebas de regresion de prompts: el formato GGUF es compatible con servidores de inferencia ligeros y permite automatizar evaluaciones de calidad de respuesta.
- Generacion de texto creativo y roleplay: el ajuste de dialogo y la ausencia de censura lo hacen adecuado para escenarios de escritura creativa donde se requiere libertad de contenido, con las advertencias de seguridad correspondientes.
- Experimentacion con cuantizacion: el repositorio ofrece mas de veinte variantes de cuantizacion, lo que permite comparar calidad frente a tamano y velocidad en un mismo modelo, util para investigacion sobre tecnicas de cuantizacion con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con aproximadamente 56.400 millones de parametros totales, las variantes de 1 bit (IQ1_S, IQ1_M) rondarian los 7-9 GB, las de 2 bits (IQ2, Q2_K) los 14-16 GB, las de 3 bits (IQ3, Q3_K) los 21-24 GB, las de 4 bits (Q4_K, IQ4) los 28-32 GB, las de 5 bits (Q5_K) los 35-40 GB y las de 6 bits (Q6_K) los 42-46 GB. Estimaciones orientativas; no confirmadas por el autor.
- GPU recomendadas: para cuantizaciones de 4 bits en adelante, una RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en VRAM y requeriria offloading parcial; una A100 de 40 GB o 80 GB, o una H100, permiten cargar las variantes de 4-6 bits completas. Las variantes de 1-2 bits pueden caber en GPUs de 16-24 GB.
- Cabe en GPU consumer: si, en las cuantizaciones de 1-3 bits (RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4090 24 GB con offloading), con degradacion de calidad esperable.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles (la etiqueta endpoints_compatible lo indica). vLLM y TGI no soportan GGUF de forma nativa generalizada; requeririan los pesos safetensors originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma familia o tamano con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base de abacusai antes de cualquier uso en produccion.
- Modelo "uncensored": el ajuste elimina o reduce los rechazos del modelo base, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo de lenguaje, no hay garantia de veracidad.
- Idiomas no declarados: no se puede confirmar el soporte de castellano ni de otros idiomas.
- Contexto no documentado: se desconoce la ventana de contexto real, lo que impide planificar casos de uso con documentos largos.
- Parametros totales inconsistentes con el nombre: el nombre indica 35B pero el recuento real en safetensors es de 56.376.690.560; conviene verificar contra la model card del modelo base.
- Artefacto de cuantizacion: este repositorio no es el modelo original; la calidad final depende del proceso de cuantizacion y de la variante elegida. Las cuantizaciones de 1-2 bits degradan notablemente la calidad.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento frente a alternativas.
- Repositorio sin descargas ni likes: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
