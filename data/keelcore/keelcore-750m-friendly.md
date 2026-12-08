# KeelCore/KeelCore-750M-Friendly

## Resumen

KeelCore-750M-Friendly es un adaptador LoRA de rango 16 (18,29 millones de parámetros entrenables, el 2,43 % del modelo base) diseñado para reescribir texto en inglés con un tono cálido, cercano e informal. No es un modelo completo: es un fichero de 73 MB que debe cargarse sobre los pesos congelados de Thelivu-750M, un modelo encoder-decoder de 750 millones de parámetros. Lo publica el usuario KeelCore en Hugging Face, aunque la autoría técnica de la model card corresponde a Saravanan Arjuna Ravi, autor también del modelo base y del repositorio de inferencia.

El adaptador resuelve un problema muy concreto de estilo: convertir frases rígidas o administrativas en un registro conversacional ("assistance" pasa a "help", aparecen contracciones, las órdenes se suavizan a peticiones). Al estar montado sobre una arquitectura encoder-decoder, procesa primero la entrada completa y puede copiar literalmente nombres, URL y direcciones de correo en la salida, algo que los modelos decoder-only pequeños hacen con menos fiabilidad. La ventana de contexto efectiva está limitada por la longitud de entrada del base, no por el adaptador.

Su relevancia actual es doble: por un lado, demuestra que un adaptador de 73 MB puede añadir una capacidad de estilo bien delimitada a un modelo pequeño sin reentrenar el base; por otro, ofrece una ruta de despliegue en navegador mediante ONNX Runtime Web con cuantización int8, lo que permite reescritura de texto sin que este salga del equipo del usuario. Es, por tanto, una pieza de infraestructura para aplicaciones de edición de texto, no un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre encoder-decoder Thelivu-750M |
| Parametros totales | 18,29 M entrenables en el adaptador (2,43 % del base); base de 750 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del base; salida por defecto de hasta 384 tokens nuevos) |
| Tipos de cuantizacion | int8 para la ruta ONNX; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles unicamente |
| Licencia | Thelivu License 1.0 (licencia propia, no SPDX estandar) |
| Formato de pesos | `adapter.safetensors` + `adapter_config.json` en formato Thelivu (no PEFT), con carpeta ONNX adicional |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a Thelivu-750M, un transformer encoder-decoder de 750 millones de parámetros. El encoder lee la secuencia completa de entrada y el decoder genera la reescritura, lo que habilita el copiado fiel de entidades exactas (URL, correos, nombres propios) hacia la salida. El adaptador se carga mediante el código del repositorio Thelivu, que verifica una huella (fingerprint) de los pesos del base y rechaza cargarse sobre cualquier otro modelo; no es compatible con la librería PEFT estándar.

Los detalles de entrenamiento no están publicados en la información disponible: no se especifica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card sí indica que aproximadamente el 23 % de las reescrituras usadas en el entrenamiento contienen un emoji, y que la salida es en media un 3 % más larga que la entrada (una de cada tres reescrituras es más corta). La entrada se enmarca automáticamente con la plantilla ` <text_to_rewrite> … </text_to_rewrite>`, que el código añade por el usuario.

## Capacidades

- Reescritura de texto en inglés con tono amable y conversacional, preservando el significado.
- Sustitución de vocabulario formal por equivalente cotidiano y uso de contracciones.
- Conversión de órdenes en peticiones ("Please submit" pasa a "Could you please submit").
- Copia fiel de texto exacto: URL, direcciones de correo y números de teléfono se mantienen en la salida.
- Inserción ocasional de emojis (11 % de las salidas en las comprobaciones manuales del autor; 6 de 18 en frases cortas, formales y educadas).
- Ejecución en CPU o GPU con PyTorch, y en navegador mediante ONNX Runtime Web con el modelo int8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones contenidas en el texto; solo reescribe.

## Casos de uso

- Atención al cliente en vivo: reescribir respuestas de agentes o plantillas rígidas antes de enviarlas, suavizando el tono sin cambiar el contenido; el copiado fiel de URL y correos evita errores en enlaces de soporte.
- Onboarding y correos transaccionales: convertir avisos internos y mensajes de bienvenida en textos más cercanos, con control humano previo al envío.
- Edición en navegador sin fuga de datos: integrado vía ONNX Runtime Web, el texto del usuario nunca sale de su máquina, lo que encaja en sectores con requisitos de privacidad estrictos.
- Publicación en comunidades y foros: normalizar el tono de respuestas de moderadores o de notas de versión para que resulten menos burocráticas.
- Preprocesado en pipelines de contenido: paso de reescritura previo a la publicación en CMS, con revisión humana obligatoria en textos sensibles.
- Investigación sobre adaptadores pequeños: base reproducible para estudiar cómo un LoRA de 73 MB modifica el estilo de un encoder-decoder compartido sin tocar los pesos originales.
- Herramientas de accesibilidad cognitiva: simplificar y hacer más directo el lenguaje administrativo de documentos antes de su lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comprobaciones cualitativas: sobre 260 entradas escritas a mano, 28 salidas (11 %) contenían un emoji, y 6 de 18 en frases cortas, educadas y formales. No hay datos de MMLU, HumanEval, GSM8K ni métricas automáticas de similitud semántica o fidelidad.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 73 MB; el base de 750 M en fp16 ocupa aproximadamente 1,5 GB y en int8 alrededor de 0,8 GB, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; A100, H100 o RTX 4090 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU.
- Despliegue: PyTorch con el repositorio Thelivu, y ONNX Runtime Web para navegador con el modelo int8. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeelCore-750M-Friendly | 18,29 M (adaptador) + 750 M base | No disponible | Reescritura de tono | Thelivu License 1.0 | Hugging Face |
| Thelivu-750M (base) | 750 M | No disponible | Generacion encoder-decoder | Thelivu License 1.0 | Hugging Face |
| Adaptadores de estilo tipo GECToR o similares | Variable | No disponible | Correccion/estilo | Variable | No disponible en esta busqueda |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la comparación se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo conversacional: no responde preguntas ni ejecuta instrucciones incluidas en el texto de entrada.
- Riesgo de alteración semántica: al cambiar el tono puede modificar matices; no debe usarse en cláusulas legales, código, configuración o cifras financieras sin revisión humana.
- Emojis inapropiados: en mensajes serios (malas noticias, quejas, salud, seguridad) el tono alegre o un emoji pueden ser contraproducentes.
- Sesgos: no se documentan evaluaciones de sesgo; el estilo "amigable" puede no encajar en culturas o contextos formales.
- Licencia Thelivu 1.0: es una licencia propia no estándar; deben revisarse sus términos antes de uso comercial.
- Dependencia del base: el adaptador se niega a cargarse sobre otro modelo distinto de Thelivu-750M y no es compatible con PEFT, lo que limita su portabilidad.
- Alucinación: aunque el encoder-decoder favorece el copiado fiel, no hay métricas publicadas de fidelidad semántica.

## Enlaces

- Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M-Friendly
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Friendly/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
