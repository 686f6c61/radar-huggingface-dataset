# khronnuz/Ling-3.0-flash-exl3

## Resumen

Ling-3.0-flash-exl3 es una cuantización EXL3 del modelo inclusionAI/Ling-3.0-flash, publicada por el usuario khronnuz. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a inferencia eficiente con ExLlamaV3, que reduce el espacio ocupado y acelera la ejecución en GPU manteniendo la fidelidad respecto a la versión original en BF16. El repositorio ocupa 121,4 GB e incluye dos packs de cuantización en ramas separadas, uno de 3,03 bpw y otro de 4,03 bpw.

El modelo base pertenece a la familia Ling de inclusionAI y emplea la arquitectura bailing_hybrid, que combina atención y expertos compartidos con un esquema de mezcla de expertos. La model card del derivado no detalla el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento, por lo que esos datos deben consultarse en el repositorio del modelo original. La licencia declarada es MIT, heredada del modelo base.

La relevancia de esta publicación es práctica: permite ejecutar Ling-3.0-flash en entornos con memoria limitada mediante ExLlamaV3 y TabbyAPI, a cambio de aplicar un parche de arquitectura que aún no forma parte de la versión estándar de ExLlamaV3. Es una pieza útil para quienes ya trabajan con el modelo base y necesitan desplegarlo con cuantización de 3 o 4 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (modelo base), cuantizado con EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es de tipo MoE, pero la model card no da cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,03 bpw y 4,03 bpw; atención y expertos compartidos en 5 y 6 bits respectivamente; cabeza de salida en 8 bits; MTP en 8 bits |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés, portugués, chino y Python |
| Licencia | MIT |
| Formato de pesos | EXL3 (packs de ExLlamaV3, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash emplea la arquitectura bailing_hybrid, que según la etiqueta del repositorio combina mecanismos de atención con expertos compartidos en un esquema de mezcla de expertos. La model card del derivado no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica la innovación técnica concreta del modelo base más allá de la etiqueta de arquitectura.

La contribución de este repositorio es la cuantización. Los packs se generaron con ExLlamaV3 (conversor 1.5.1) usando los pesos originales, codebook `mul1`, escalas de salida en modo `always` y una self-trace de 250×2048 generada con una conversión de 8 bpw. La asignación serializada de bits es de 3,03 y 4,03 bpw, ligeramente por encima de las tasas solicitadas de 3,0 y 4,0 bpw. El pack de 3,03 bpw usa decodificador de 3 bits, atención y expertos compartidos de 5 bits y cabeza de salida de 8 bits; el de 4,03 bpw sube el decodificador a 4 bits y la atención a 6 bits. La cabeza MTP es de 8 bits y no está calibrada. Es importante señalar que ExLlamaV3 estándar y TabbyAPI no cargan estos packs: requieren el parche de arquitectura Ling-3.0-flash propuesto en el PR #419 de ExLlamaV3, probado en la revisión `a7b0515` (v1.5.1-61-ga7b0515).

## Capacidades

- Generación de texto: el pipeline declarado es text-generation, por lo que el modelo está orientado a producir texto a partir de prompts.
- Razonamiento con modo thinking: la model card recomienda thinking activado por defecto, con temperatura 0,6, top_p 0,95 y top_k 20.
- Soporte multilingüe parcial: la evaluación KL incluye documentos en inglés, portugués y chino, además de código Python, lo que sugiere cobertura de esos idiomas, aunque no se declara una lista oficial.
- Generación de código: la presencia de Python en la evaluación de fidelidad indica capacidad para código, pero no hay benchmarks que la cuantifiquen.
- Mezcla de expertos: el modelo base usa arquitectura MoE con expertos compartidos, lo que en teoría permite activar solo una fracción de los parámetros por token.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de gama alta con memoria ajustada: el pack de 3,03 bpw permite cargar Ling-3.0-flash en una GPU donde la versión BF16 no cabría, manteniendo una divergencia KL media de 0,040 nats frente al original. Adecuado para prototipos y pruebas de concepto.
- Servicio de generación de texto con TabbyAPI: una vez aplicado el parche de ExLlamaV3, el pack de 4,03 bpw puede servirse mediante la API compatible con OpenAI de TabbyAPI para aplicaciones de chat o completado.
- Evaluación comparativa de cuantizaciones: los datos de KL por posición y por documento permiten a un equipo de infraestructura decidir entre 3,03 y 4,03 bpw según su tolerancia a la pérdida de fidelidad, con un control de 8 bpw como referencia.
- Procesamiento de documentos multilingües: dado que la evaluación cubre inglés, portugués y chino, el modelo puede emplearse en tareas de resumen o extracción sobre corpus en esos idiomas, siempre que se valide la calidad real con pruebas propias.
- Asistencia de código en local: el pack de 4,03 bpw, con mayor fidelidad (KL media de 0,0148 nats), es la opción razonable para autocompletado o generación de código Python en un entorno controlado sin depender de APIs externas.
- Investigación sobre cuantización EXL3: el repositorio documenta de forma reproducible el proceso de conversión, la self-trace y la metodología de evaluación KL, lo que lo convierte en un caso de estudio para quienes diseñan sus propias cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una evaluación de divergencia KL con teacher forcing sobre ocho documentos (dos en inglés, dos en portugués, dos en chino y dos en Python), con 1.025 tokens de entrada por documento, 256 posiciones de warmup y 768 posiciones puntuadas, lo que suma 6.144 posiciones por candidato. La KL se calcula en nats y se normaliza sobre 157.184 columnas de la cabeza de salida.

| Candidato | KL media (nats) |
|---|---:|
| 3,03 bpw / H8 | 0,04015158961282057 |
| 4,03 bpw / H8 | 0,014791435550705148 |
| Control 8 bpw | 0,0029975456714980728 |

La aceptación independiente verificó las capturas almacenadas y recalculó las comparaciones principales y los controles de fila errónea en NumPy FP64. La repetición dentro del mismo backend fue exacta para el original y los tres candidatos. El autor advierte que la comparación entre BF16 original y ejecución EXL3 en FP16/mixta incluye diferencias de backend y precisión, por lo que la KL no es error puro de cuantización de pesos. Son resultados de ventana corta sobre ocho documentos, no benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 121,4 GB, pero cada pack se descarga por separado. El pack de 3,03 bpw debería ocupar aproximadamente la mitad que el de 4,03 bpw, aunque la model card no publica el tamaño exacto de cada rama.
- GPU recomendadas: no disponible en la información proporcionada. Por el volumen de pesos, se necesita una GPU con suficiente memoria para el pack elegido más el contexto; una RTX 4090 de 24 GB probablemente no sea suficiente para el pack de 4,03 bpw si el modelo base es grande, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible; depende del tamaño real del modelo base, que no se especifica.
- Opciones de despliegue: ExLlamaV3 con el parche del PR #419 y TabbyAPI sobre ese fork. ExLlamaV3 estándar y TabbyAPI sin parche no cargan estos packs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| khronnuz/Ling-3.0-flash-exl3 | no disponible | no disponible | MIT | EXL3 | Cuantización de 3,03 y 4,03 bpw con parche de arquitectura |
| inclusionAI/Ling-3.0-flash | no disponible | no disponible | MIT | safetensors (presumiblemente) | Modelo base en BF16, sin cuantizar |
| Otras cuantizaciones del mismo base | no disponible | no disponible | MIT | no disponible | No se han encontrado en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Requiere un fork parcheado de ExLlamaV3: los packs no cargan en ExLlamaV3 estándar ni en TabbyAPI sin el PR #419. Esto añade fricción operativa y riesgo de incompatibilidad con futuras versiones.
- Fidelidad limitada: la KL media de 0,040 nats en el pack de 3,03 bpw es más de diez veces superior a la del control de 8 bpw (0,0030 nats), lo que implica una degradación medible en la distribución de salida.
- Evaluación restringida: los datos de KL provienen de ocho documentos y ventanas de 1.025 tokens; no cubren contextos largos, tool calling ni tareas de razonamiento complejo.
- MTP sin calibrar: la cabeza de predicción multi-token está en 8 bits y no se calibró, lo que puede afectar a la decodificación especulativa.
- Sesgos y alucinaciones: no hay información sobre sesgos del modelo base ni sobre tasas de alucinación. Al ser un derivado cuantizado, hereda los del original y añade el error de cuantización.
- Idiomas: no se declara una lista oficial de idiomas soportados; la cobertura multilingüe solo está sugerida por la evaluación KL.
- Licencia: MIT declarada por el modelo base, pero el repositorio original no incluye un archivo LICENSE separado. El autor del derivado mantiene la licencia declarada sin añadir uno. Conviene verificar los términos antes de un uso comercial.
- Uso comercial: la licencia MIT lo permite en principio, pero la dependencia de un fork no oficial de ExLlamaV3 debe evaluarse para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khronnuz/Ling-3.0-flash-exl3
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- PR de ExLlamaV3 con el parche de arquitectura: https://github.com/turboderp-org/exllamav3/pull/419
- Rama del pack de 3,03 bpw: https://huggingface.co/khronnuz/Ling-3.0-flash-exl3/tree/3.03bpw_h8
- Rama del pack de 4,03 bpw: https://huggingface.co/khronnuz/Ling-3.0-flash-exl3/tree/4.03bpw_h8
