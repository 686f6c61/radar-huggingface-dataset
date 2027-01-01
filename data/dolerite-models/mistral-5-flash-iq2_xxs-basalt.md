# Dolerite-Models/Mistral-5-Flash-IQ2_XXS-Basalt

## Resumen

Mistral 5 Flash IQ2_XXS Basalt es una cuantización empaquetada en un único fichero del modelo mixto de expertos Mistral 5 Flash 422B-A24B (preview), publicada por Dolerite-Models y distribuida en formato propietario `.basalt`. El fichero está pensado para ejecutarse con Dolerite, un motor de inferencia derivado de Basalt y orientado a GPU NVIDIA Blackwell, que combina una tarjeta de 32 GB de VRAM con 96 GB de RAM y lee del SSD las partes que no caben.

El modelo base tiene 422.000 millones de parámetros totales con 24.000 millones activos por token (arquitectura MoE). Esta versión reduce los expertos enrutados a 2 bits mediante el esquema IQ2_XXS refinado por Xylolabs y mantiene las matrices densas en Q5_K, lo que da un fichero de 133,1 GB. Es relevante porque permite servir un MoE de 422B en hardware de consumo de gama alta (RTX 5090) con contexto de hasta 131.072 tokens, algo inviable con los pesos en BF16.

La ficha describe una build experimental, no revisada por humanos según el propio autor, validada únicamente en Linux x64 con RTX 5090 y sin evaluación publicada frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 422.000 millones (modelo base) |
| Parametros activos | 24.000 millones (A24B) |
| Longitud de contexto | 131.072 tokens (`--max-context 131072` en el ejemplo de arranque) |
| Tipos de cuantizacion | Expertos enrutados IQ2_XXS (2 bits); matrices densas Q5_K; KV cache en FP8 opcional |
| Idiomas soportados | No disponible (la model card no lista idiomas; se mencionan pruebas en inglés y portugués) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Un único fichero `.basalt` (`Mistral-5-Flash-IQ2_XXS-Q5K.basalt`) |

Datos adicionales: tamaño del repositorio 133,1 GB (123,9 GiB), SHA-256 `f37542d9225e08716955836c4316711ac1d6431550425e756d224344e715b344`. Biblioteca declarada: `basalt`.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 422B parámetros totales con 24B activos por token. La cuantización no altera la topología: los expertos enrutados provienen del fichero IQ2_XXS de Xylolabs (`NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF`), donde se seleccionaron y refinaron los valores de 2 bits; esta versión conserva esos valores y solo cambia su ordenamiento. Las matrices densas grandes se construyen en Q5_K a partir de los valores BF16 originales de Mistral, sin matriz de importancia. Todo ello se empaqueta en un único fichero `.basalt` con disposición de pesos adaptada al motor Dolerite.

No se dispone de información sobre el proceso de entrenamiento del modelo base (volumen de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento. La model card solo documenta el proceso de cuantización y las decisiones de formato. El motor de inferencia soporta KV cache en FP8 y reserva de memoria configurable (`--ram-reserve-mib`), y expone API compatible con OpenAI y con Anthropic.

## Capacidades

- Generación de texto: escritura de prosa en inglés y portugués, y generación de código (verificado en la model card con tareas autocontenidas).
- Razonamiento y ejecución de tareas agénticas: la prueba comparativa descrita en la model card se basó en un test de agente con llamadas reales a herramientas (tool calls).
- Soporte de tool calling / function calling: se ejercita en la prueba de agente con scripts que validan los resultados.
- Contexto largo: operación declarada hasta 131.072 tokens; en la prueba de lectura de un prompt de 15.062 tokens se midieron 1.401 tokens por segundo.
- Multilingüe parcial: se reportan resultados en inglés y portugués; no hay lista oficial de idiomas.
- Texto únicamente: el fichero no incluye la parte de visión.
- No se documentan modo de razonamiento explícito, capacidades de audio, ni etiquetas think en la información disponible.

## Casos de uso

- Ejecución local de un MoE de 422B en una RTX 5090: el caso de uso principal del fichero. Con 32 GB de VRAM, 96 GB de RAM y un SSD rápido, el motor Dolerite carga los expertos desde disco y sirve el modelo sin clúster ni GPU de 80 GB. Adecuado para investigación en local con presupuestos de hardware reducidos.
- Prototipado de agentes con tool calling: el modelo se ejercitó con éxito en 19 de 20 trabajos "normales" y 7 de 10 "duros" en un test agéntico con herramientas reales; sirve para validar flujos multi-paso antes de migrar a GPU profesionales.
- Análisis de documentos largos: con 131.072 tokens de contexto y KV cache en FP8, cabe procesar codebases medianos, expedientes extensos o informes de auditoría en una sola pasada a 1.400 tokens/s de prefill.
- Generación de código asistida en el IDE o en scripts de CI: el fichero rinde 40 tokens/s escribiendo código, suficiente para generación interactiva aunque lento para batch masivo; resulta útil en cuentas personales o entornos sin API externa.
- Traducción técnica inglés-portugués: el autor reporta 46 tokens/s escribiendo en portugués; utilizable para traducción de documentación o contenido técnica de forma local.
- Evaluación de cuantizaciones y del motor Dolerite: el fichero permite comparar IQ2_XXS frente a otras precisiones (por ejemplo, modelos de menor tamaño en 4 bits) y validar el comportamiento del servidor compatible con OpenAI y Anthropic en entornos de desarrollo.
- Servidores autogestionados con requisitos de soberanía de datos: al no salir el tráfico de la máquina y no requerir claves de API externas, encaja en centros con datos sensibles que no pueden salir a la nube, siempre que acepten un throughput modesto.

## Benchmarks y rendimiento

El autor no publica comparación de calidad contra el modelo original. Sí publica velocidad de generación y una prueba agéntica interna.

Velocidad (una petición, RTX 5090, 96 GB de RAM a 3600 MT/s, media de dos ejecuciones, build anterior al último merge con Basalt upstream):

| Prueba | Tokens por segundo |
|---|---:|
| Escribir código | 40 |
| Escribir prosa en inglés | 43 |
| Escribir en portugués | 46 |
| Leer un prompt de 15.062 tokens | 1.401 |

Calidad en test agéntico con herramientas reales (verificación mediante scripts):

| Modelo en la misma tarjeta | Trabajos duros (de 10) | Trabajos normales (de 20) |
|---|---:|---:|
| Este fichero (IQ2_XXS) | 7 | 19 |
| Mistral 5 Nano, 4 bits | 9 | 20 |

Nota del autor: uno de los tres fallos en trabajos duros se debió a agotamiento de contexto; Mistral 5 Nano, más pequeño, es también mucho más rápido en la misma máquina.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el caso de referencia ocupa una tarjeta de 32 GB (RTX 5090) y necesita ~96 GB de RAM del sistema; las partes que no caben en VRAM se leen desde el SSD. El fichero completo pesa 133,1 GB, por lo que un SSD rápida (NVMe) con al menos ~140 GB libres es imprescindible.
- Memoria del sistema recomendada: 96 GB a 3600 MT/s según la configuración validada; el servidor reserva por defecto 4.096 MiB (`--ram-reserve-mib 4096`).
- GPU recomendadas: el author declara únicamente pruebas en RTX 5090 (Blackwell). El motor está orientado a NVIDIA Blackwell; no hay datos para A100, H100, H200 ni RTX 4090.
- ¿Cabe en GPU de consumo? Sí, en RTX 5090 de 32 GB con el esquema híbrido VRAM/RAM/SSD descrito. Sin ese esquema y sin el motor Dolerite, no computa el fichero.
- Despliegue: exclusivamente con Dolerite, fork de Basalt en la rama `dev` (`git clone -b dev https://github.com/TigreGotico/dolerite; cmake --workflow --preset release`). Ninguna release de Basalt puede ejecutar este fichero. Se descarta uso con llama.cpp, Ollama, vLLM o TGI (no lo soportan). El servidor expone API compatible con OpenAI y con Anthropic.
- Latencia/throughput: 40–46 tokens/s de generación y 1.401 tokens/s de prefill (prompt de 15.062 tokens) en RTX 5090 con 96 GB de RAM a 3600 MT/s.
- Sistema operativo: validado solo en Linux x64.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Calidad en test agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash IQ2_XXS Basalt (este fichero) | 422B / 24B | 131.072 tokens | 7/10 duros y 19/20 normales | Mistral 5 Ecosystem Open-Weight License | Hugging Face, solo con Dolerite (`dev`) |
| Mistral 5 Flash 422B-A24B (base, BF16) | 422B / 24B | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, no ejecutable en 32 GB |
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF | 422B / 24B | No disponible | No disponible | No disponible | GGUF; mismos pesos de expertos que este fichero |
| Mistral 5 Nano (4 bits) | No disponible | No disponible | 9/10 duros y 20/20 normales | No disponible | En la misma tarjeta, más rápido |

Nota: esta ficha no dispone de resultados de MMLU y similares para ningún modelo de la tabla; la comparación se limita a los datos publicados en la model card.

## Limitaciones y advertencias

- Solo texto: el fichero no incluye la parte de visión del modelo base.
- Una sola tarjeta, sin adaptadores: no es compatible con LoRA o adaptadores ni con ejecución multi-GPU según el autor.
- Herramienta experimental: la model card advierte que la han escrito un modelo (Claude Opus 5.6) y código generado, sin revisión humana. El motor Dolerite es una rama `dev` de un fork; ninguna release estable de Basalt soporta el fichero y sus autores no lo soportan.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License solicita una licencia separada a determinadas empresas; hay que leerla antes de uso comercial.
- Riesgo de alucinación: no publicado por el autor; los modelos de 2 bits los expertos suelen perder precisión en tareas de razonamiento y matemáticas, pero no hay evaluación pública que lo cuantifique.
- Precisión reducida: los expertos están en IQ2_XXS (2 bits); en el test propio fallan 3 de 10 trabajos duros frente a 1 de 10 del modelo Nano en 4 bits.
- Rendimiento inferior al modelo original: el autor no ha comparado frente al modelo BF16; el único punto de referencia interno es peor que un modelo más pequeño en 4 bits.
- Requisito de memoria y disco alto: 133,1 GB en disco, 96 GB de RAM y lectura desde SSD durante la generación; la latencia dependerá de la velocidad del SSD, y una configuración con poca RAM puede degradar el rendimiento o fallar.
- Un solo sistema validado: Linux x64 con RTX 5090 y build anterior al último merge con Basalt upstream. Nada más está probado.
- Idiomas no confirmados: no se publica lista de idiomas; solo hay pruebas en inglés y portugués.
- Contexto: 131.072 tokens declarados, pero el propio autor reporta al menos un fallo por agotamiento de contexto en la prueba agéntica.
- Ausencia de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K publicados, lo que dificulta la comparación con modelos alternativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dolerite-Models/Mistral-5-Flash-IQ2_XXS-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fuente de los expertos IQ2_XXS: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF
- Motor Dolerite: https://github.com/TigreGotico/dolerite
- Motor Basalt (upstream): https://github.com/jesdga95/basalt
- Licencia: `LICENSE.md` en el repositorio del modelo
- Imagen de marca de Dolerite: https://huggingface.co/spaces/Dolerite-Models/README/resolve/main/dolerite-mark.png
