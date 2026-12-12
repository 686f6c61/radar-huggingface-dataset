# nace-ai/drex-v2.0-Q4_K_M

## Resumen

Drex v2.0 es un modelo de decisión desarrollado por Nace.AI que, en lugar de generar texto libre, recibe un `state` (el estado del problema) junto con preguntas tipadas y con nombre, y devuelve una distribución de probabilidad sobre cada opción posible. Se trata de un modelo "system-one": responde de forma rápida e intuitiva, sin cadena de razonamiento explícita, orientado a la toma de decisiones automatizada en producción. El modelo base cuenta con 34.661.659.777 parámetros y está publicado bajo la licencia Nace.AI Open RAIL-M (Modified) v1.1.

Esta ficha corresponde concretamente a la cuantización Q4_K_M en formato GGUF del modelo base, un único archivo de 21.170.954.464 bytes (21,2 GB) sin fragmentar, cuantizado desde el GGUF Q8_0 y con la cabeza de punteros (pointer head) mantenida en F32. El contexto declarado en los comandos de referencia es de 131.072 tokens (`SYSTEMONE_CONTEXT=131072`), con un margen de 262.144 tokens en el servidor.

La relevancia de esta publicación radica en que el endpoint de decisión no es compatible con llama.cpp ni Ollama estándar: requiere los forks de Nace o el runtime Kapitsa. Además, el autor publica mediciones de latencia en Apple Silicon (M5 Pro, 48 GB) y datos de paridad de respuestas frente a precisión completa, lo que permite evaluar el coste real de la cuantización de 4 bits en una tarea de clasificación probabilística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión "system-one"; transformer con cabeza de punteros, detalles no especificados) |
| Parametros totales | 34.661.659.777 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (`SYSTEMONE_CONTEXT=131072`); servidor con `-c 262144` |
| Tipos de cuantizacion | Q4_K_M (esta publicación); Q8_0 disponible como base de la cuantización; precisión completa referenciada |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (Modified) v1.1 |
| Formato de pesos | GGUF (archivo único `drex-v2.0-Q4_K_M.gguf`, 21,2 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de decisión que consume un estado y preguntas tipadas con nombre, y emite una probabilidad por cada opción. La model card menciona una "pointer head" (cabeza de punteros) que en esta cuantización se conserva en F32, lo que sugiere un mecanismo de selección sobre elementos del estado de entrada. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El modelo se etiqueta como "system-one", en contraposición a los modelos con razonamiento multi-paso: la inferencia es directa sobre el estado y la pregunta, sin generar trazas de pensamiento. El paper asociado es "Towards Foundation Decision Models: Drex" (arXiv:2611.07854). La cuantización Q4_K_M se generó a partir del GGUF Q8_0, y el autor reporta que el build de 4 bits selecciona la misma respuesta top que precisión completa en el 96,97 % de las preguntas (2.628/2.710), con una precisión del 80,42 % en un subconjunto de 2.710 preguntas del Decision Index 0.3.1, frente al 80,51 % en precisión completa.

## Capacidades

- Toma de decisiones probabilística: devuelve una probabilidad para cada opción de una pregunta tipada y con nombre, dado un estado.
- Preguntas múltiples sobre un mismo estado: el servidor comparte el estado entre dos preguntas (`-np 2`), de modo que una lectura del estado sirve para varias consultas.
- Manejo de estados largos: hasta 131.072 tokens de contexto de estado.
- Endpoint dedicado de decisión (`POST /v1/systemone`) en los forks de llama.cpp y Ollama, y en Kapitsa.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Modo conversacional según los tags del repositorio.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Clasificación y enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta tipada sobre la categoría o la acción a tomar, devolviendo probabilidades por opción; el autor mide 112,7 ms de mediana con Kapitsa en un ticket corto, adecuado para enrutamiento en tiempo real.
- Triage automático en atención al cliente: con un estado de hasta 131.072 tokens se puede incluir el historial completo de la conversación y consultar varias decisiones (prioridad, departamento, sentimiento) reutilizando la misma lectura del estado.
- Moderación y política de contenido: preguntas tipadas sobre si un contenido cumple o no una política concreta, con la probabilidad como señal de confianza para escalar a revisión humana.
- Decisión sobre documentos largos: análisis de contratos o informes extensos donde el estado es el documento completo y las preguntas consultan cláusulas o condiciones específicas, gracias a la ventana de 131.072 tokens.
- Sistemas de recomendación con reglas: dado el perfil o la sesión del usuario como estado, obtener la probabilidad de cada opción de recomendación y ordenar por probabilidad.
- Automatización de flujos con múltiples decisiones encadenadas: cada paso consulta al modelo una pregunta tipada sobre el estado actualizado, con latencias de decenas de milisegundos cuando el estado ya está leído (47,8 ms en un estado de 2K tokens).
- Evaluación de modelos de decisión en investigación: el archivo GGUF y el Decision Index 0.3.1 permiten reproducir comparativas de precisión entre cuantizaciones y runtimes.

## Benchmarks y rendimiento

Precisión reportada por el autor:

| Metrica | Q4_K_M | Precisión completa |
|---|---|---|
| Coincidencia de respuesta top con precisión completa | 96,97 % (2.628/2.710) | referencia |
| Precisión en subconjunto Decision Index 0.3.1 (2.710 preguntas) | 80,42 % | 80,51 % |
| Puntuación completa Decision Index 0.3.1 (modelo base) | no disponible para Q4_K_M | 61,25 |

Latencia medida en un M5 Pro de 48 GB, HTTP local, una petición a la vez, 100 peticiones por celda, p95 por rango más cercano:

| Petición | Kapitsa | llama.cpp | Ollama |
|---|---|---|---|
| Ticket de soporte corto, p50 | 112,7 ms | 248,0 ms | 281,6 ms |
| Ticket de soporte corto, p95 | 114,8 ms | 253,2 ms | 309,0 ms |
| Primera lectura de un estado de 2K tokens | 1.610,8 ms | no disponible | no disponible |
| Pregunta sobre un estado de 2K ya leído | 47,8 ms | no disponible | no disponible |

Paridad entre runtimes: en una comprobación separada contra llama.cpp sobre el mismo GGUF de 4 bits (19 peticiones, 18 comparadas porque el fork rechaza una petición por lotes), Kapitsa elige la misma respuesta top en las 71 preguntas, con probabilidades que difieren 0,003 de media y 0,033 como máximo.

## Requisitos de hardware

- Memoria: Mac con 36 GB o más (probado en 36 GB y 48 GB). El GGUF ocupa 21,2 GB y el paquete de Kapitsa 24,1 GB, por lo que hay que reservar espacio para ambos.
- GPU: Apple Silicon con Metal mediante `-ngl 99`; con `-ngl 0` funciona íntegramente en CPU. No se documentan requisitos para GPU NVIDIA o AMD.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPU de consumo; las pruebas publicadas son exclusivamente en Apple Silicon.
- Despliegue: fork de llama.cpp (rama `drex-v2.0`) con `--embedding --pooling none -np 2 -c 262144 -b 8192 -ub 8192 --no-repack`, Kapitsa v0.2.25 o superior (`kapitsa import`, `kapitsa-drex-pointer`, `kapitsa-systemone`), o fork de Ollama de Nace con `CAPABILITY decision` y `num_ctx 131072`. llama.cpp y Ollama estándar no pueden servirlo.
- Ajuste de lote: con `-b 4096 -ub 1024` se rechazan las peticiones cuyo lote supere 1.024 tokens (81 de las 1.000 peticiones de calidad); con `-b 8192` se ejecutaron las 1.000.
- Latencia: 112,7 ms p50 y 114,8 ms p95 en ticket corto con Kapitsa; 47,8 ms por pregunta sobre un estado de 2K ya leído; 1.610,8 ms para la primera lectura de un estado de 2K.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex v2.0 Q4_K_M | 34,7 B | 131.072 tokens | Decisión probabilística system-one | Open RAIL-M modificada | GGUF en Hugging Face |
| Drex v2.0 (precisión completa) | 34,7 B | 131.072 tokens | Decisión probabilística system-one | Open RAIL-M modificada | Pesos en Hugging Face |
| Drex v2.0 Q8_0 | 34,7 B | 131.072 tokens | Decisión probabilística system-one | Open RAIL-M modificada | GGUF en Hugging Face |
| Modelos generativos de tamaño similar | no disponible | no disponible | Generación de texto | varía | varía |

No se dispone de datos de benchmarks de modelos alternativos de decisión en la información proporcionada, por lo que no es posible una comparación de rendimiento con terceros.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre; solo responde a preguntas tipadas y con nombre sobre un estado.
- Incompatibilidad con herramientas estándar: llama.cpp y Ollama de serie no sirven el endpoint de decisión; se requieren los forks de Nace o Kapitsa, lo que limita el despliegue en infraestructura existente.
- Plataforma: las pruebas y el soporte documentado se centran en Apple Silicon; no hay datos de rendimiento en GPU NVIDIA, AMD o en la nube.
- Cuantización de 4 bits: aunque la coincidencia con precisión completa es del 96,97 %, existe una degradación medible (80,42 % frente a 80,51 % de precisión en el subconjunto evaluado) y probabilidades que pueden diferir hasta 0,033 entre runtimes.
- Licencia: uso gratuito para investigación, uso personal y competiciones de investigación, incluidos premios, y uso comercial por debajo de los umbrales de la licencia; el uso comercial superior y el alojamiento de pago requieren licencia comercial (contacto: nischay@nace.ai).
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de error específicas más allá de la precisión del Decision Index; al tratarse de un clasificador probabilístico, el riesgo se manifiesta como decisiones erróneas con confianza alta, no como texto inventado.
- Configuración sensible: sin `SYSTEMONE_CONTEXT=131072`, cualquier petición de más de 16.384 tokens se rechaza independientemente de `num_ctx`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v2.0-Q4_K_M
- Modelo base: https://huggingface.co/nace-ai/drex-v2.0
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-v2.0`): https://github.com/nace-ai/llama.cpp
- Kapitsa: https://github.com/nace-ai/kapitsa
- Página para Apple Silicon: https://github.com/nace-ai/drex-decision-models/blob/main/models/drex-v2.0/apple-silicon.md
- Documentación del formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- README del modelo base: https://github.com/nace-ai/drex-decision-models/blob/main/models/drex-v2.0/README.md
- Resultados del Decision Index: https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-v2.0
