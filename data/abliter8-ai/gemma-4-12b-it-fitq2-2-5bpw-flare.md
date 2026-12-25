# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE

## Resumen
Gemma-4-12B-it-FITQ2-2.5bpw-FLARE es un paquete de integracion cuantizada derivado de abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw, que a su vez es una cuantizacion de un modelo Gemma 4 de 12B parametros en variante instruct. Lo publica el usuario abliter8-ai y esta orientado a la familia de herramientas HyperFlare, que combina un formato de cuantizacion denominado FITQ2 con un runtime de extension CUDA.

El paquete declara 331 proyecciones FITQ2 y un peso nativo de 6,764 GiB para los parametros cuantizados. Segun los metadatos del Hub, el repositorio almacena 2.622.094.384 parametros y ocupa 7,3 GB, lo que corresponde a una compresion aproximada de 2,5 bits por peso (bpw) sobre el modelo base de 12B.

Su relevancia es metodologica mas que de rendimiento demostrado: el autor indica que la comparacion en B200 solo cubrio la primera entrada de atencion, una proyeccion feed-forward y la cabeza de salida frente a reconstruccion FP64, y que la generacion completa y el throughput con HyperFlare siguen sin verificarse. Es, por tanto, un kit de evaluacion experimental para quienes quieran probar cuantizacion sub-3 bits con el runtime FLARE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer, derivado de Gemma 4 12B instruct) |
| Parametros totales | no disponible (modelo base de 12B; el repo almacena 2.622.094.384 parametros cuantizados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a 2,5 bpw (331 proyecciones cuantizadas); formato exl3 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado HyperFlare; incluye extension CUDA, codigo fuente y parches de recipe) |

## Arquitectura y entrenamiento
El modelo deriva de Gemma 4 12B en variante instruct (sufijo `-it`), transformado mediante un proceso de abliteration en el repositorio padre `abliter8-ai/Gemma-4-12B-it`. Sobre ese checkpoint se aplico una cuantizacion FITQ2 con asignacion de 2,5 bits por peso, que reduce los pesos nativos a 6,764 GiB frente a los aproximadamente 24 GB en BF16 de un modelo de 12B. El paquete FLARE anade una extension CUDA y parches de recipe para ejecutar las proyecciones FITQ2 en el runtime HyperFlare.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO en el modelo original. El autor advierte de que la codificacion nativa FITQ2 puede alterar la calidad y de que las metricas de perplejidad y KL del checkpoint padre solo aplican a ese checkpoint, no a esta transformacion FLARE. La validacion numerica publicada se limita a tres proyecciones (primera entrada de atencion, una proyeccion feed-forward y la cabeza de salida) comparadas contra reconstruccion FP64 en una GPU B200.

## Capacidades
- Al heredar la variante instruct de Gemma 4 12B, se espera generacion de texto, razonamiento y respuestas conversacionales, aunque no hay evaluacion publicada de este paquete concreto.
- Soporte de codigo y matematicas: no disponible como dato verificado en este repositorio.
- Tool calling y function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion mediante runtime HyperFlare con extension CUDA para proyecciones FITQ2.

## Casos de uso
- Evaluacion de cuantizacion sub-3 bits: el paquete permite medir la degradacion de calidad de FITQ2 a 2,5 bpw frente al checkpoint padre y frente a cuantizaciones de 4 bits, ejecutando `sha256sum -c SHA256SUMS` y las pruebas de proyeccion incluidas en `side-consumer/RELEASE_README.md`.
- Investigacion en runtimes de decodificacion: sirve para validar la extension CUDA de HyperFlare y los parches de recipe en entornos controlados antes de adoptar el formato en produccion.
- Despliegue en memoria limitada: con 6,764 GiB de pesos nativos, el modelo cabe en GPU de consumo de 12-16 GB si se suma el overhead de buffers y KV cache, lo que permite experimentar con un modelo de 12B en hardware domestico.
- Reproduccion de pruebas numericas: la comparacion contra reconstruccion FP64 en B200 puede replicarse en otras GPU para verificar la precision de las 331 proyecciones FITQ2.
- Estudio de efectos de abliteration: al partir de un checkpoint abliterated, permite analizar el impacto combinado de eliminar direcciones de rechazo y de comprimir a 2,5 bpw sobre la calidad de respuesta.
- Prototipado de inferencia local con Gemma 4: para desarrolladores que quieran probar la familia Gemma 4 12B instruct en equipos sin VRAM de datacenter, siempre que acepten que el rendimiento completo no esta verificado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion citada es la comparacion en B200 de la primera entrada de atencion, una proyeccion feed-forward y la cabeza de salida frente a reconstruccion FP64; el autor indica que la generacion completa y el throughput con HyperFlare siguen sin verificarse.

## Requisitos de hardware
- VRAM estimada: 6,764 GiB de pesos nativos en formato FITQ2, mas memoria para buffers de runtime y KV cache; la cifra final depende de la longitud de contexto, que no esta declarada.
- GPU recomendadas: el autor valida la precision en B200; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: los pesos nativos de 6,764 GiB deberian caber en tarjetas de 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090) una vez anadido el overhead, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: runtime HyperFlare con extension CUDA incluida en el paquete; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles; el propio autor senala que el throughput con HyperFlare no esta verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE | 12B base (2.622.094.384 en repo) | FITQ2 2,5 bpw | no disponible | no disponible | Paquete experimental, generacion no verificada |
| abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw | 12B base | FITQ2 2,5 bpw | no disponible | no disponible | Checkpoint padre con perplejidad y KL publicadas |
| Gemma 4 12B instruct (variante `-it`) | 12B | BF16/FP16 original | no disponible | no disponible en esta informacion | Modelo de referencia, sin abliteration ni cuantizacion |

No se dispone de datos de contexto, licencia ni benchmarks del resto de variantes para una comparacion cuantitativa.

## Limitaciones y advertencias
- Calidad no verificada: el autor advierte de que la codificacion nativa FITQ2 puede cambiar la calidad y que perplejidad y KL del checkpoint padre no son aplicables a este paquete.
- Generacion completa sin probar: solo se validaron tres proyecciones frente a FP64; no hay evidencia publicada de que la generacion de texto funcione correctamente end-to-end con HyperFlare.
- Throughput desconocido: no se han medido latencia ni tokens por segundo en ningun hardware.
- Licencia no declarada: no se indica la licencia del modelo ni del codigo incluido, por lo que el uso comercial no puede darse por permitido sin consultar al autor.
- Efecto de abliteration: al derivar de una variante abliterated, es esperable un menor rechazo de peticiones danosas, con los riesgos de seguridad asociados.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para este checkpoint concreto; al ser una cuantizacion de 2,5 bpw sobre un modelo de 12B, la degradacion adicional debe medirse antes de usar en produccion.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar el comportamiento multilingue ni la ventana efectiva.
- Dependencia de runtime propietario del formato: requiere la extension CUDA y los parches incluidos en el kit, lo que limita la portabilidad a otros ecosistemas de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE
- Checkpoint padre: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- README de la prueba de proyeccion: `side-consumer/RELEASE_README.md` (dentro del paquete)
- Fichero de verificacion: `SHA256SUMS` (dentro del paquete)
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
