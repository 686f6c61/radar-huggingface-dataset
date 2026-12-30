# abhiuk/PentacyberOrnith2.0

## Resumen

PentaCyberOrnith 2.0 es un ajuste fino (fine-tune) de 9.000 millones de parametros orientado a ciberseguridad y gobernanza, publicado por el usuario abhiuk en Hugging Face y derivado de Ornith-1.5-9B, que a su vez parte de Qwen3.5-9B. El modelo se presenta como un asistente para analistas que trabajan en evaluaciones autorizadas: redacta comandos individuales de escaneres como Nikto o Metasploit, revisa evidencias de control de acceso y ayuda a organizar trabajo de cumplimiento normativo como ISO 27001 o DORA.

La version 2.0 corresponde a una segunda ronda de entrenamiento supervisado sobre un adaptador previo: 420 ejemplos adicionales dirigidos a debilidades observadas y 390 ejemplos de repeticion. La model card reporta mejoras en comandos individuales de Nikto (de 37/52 a 49/52) y en secuencias de herramientas ARTEX (de 38/46 a 44/46), pero empeoramiento en el conjunto de prueba mas amplio (de 140/266 a 131/266) y resultados nulos en flujos combinados de herramientas y planificacion de plazos DORA.

Es relevante porque documenta de forma inusualmente explicita tanto las ganancias como las regresiones del ajuste y porque incluye pesos BF16 fusionados y un GGUF Q8_0 listo para inferencia local con Ollama. La licencia es Apache 2.0 y el soporte linguistico declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion por delante (heredada de Qwen3.5-9B), configuracion con 262.144 posiciones |
| Parametros totales | 9B (familia Ornith-1.5-9B; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 posiciones segun la configuracion de arquitectura (no se han probado conversaciones de esa longitud) |
| Tipos de cuantizacion | BF16 (pesos fusionados) y GGUF Q8_0; existen ficheros safetensors |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 (modelo base Ornith con licencia MIT upstream) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen3_5` declarada en las etiquetas y en la configuracion de Qwen3.5-9B, una familia de transformers de codigo abierto con ventana de contexto configurada en 262.144 posiciones. Sobre Ornith-1.5-9B se aplico un ajuste fino supervisado con conversaciones: la primera ronda de la version 2.0 uso 6.000 conversaciones y la segunda continuo el adaptador con 420 ejemplos dirigidos a debilidades detectadas mas 390 ejemplos de repeticion de rondas anteriores. Los pesos BF16 se fusionaron para publicacion y se exporto un GGUF Q8_0; no se requiere adaptador separado para descargar ninguna de las dos variantes.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero total de tokens, ni procesos de RLHF o DPO. Las evaluaciones reportadas corresponden a comprobaciones automaticas internas realizadas antes de la fusion y la cuantizacion, con unos 165 escenarios dirigidos (algunos con plantillas compartidas y 74 finales de referencia presentes tambien en entrenamiento previo) y un conjunto mas amplio de 266 casos.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles orientada a tareas de ciberseguridad y cumplimiento.
- Redaccion de comandos individuales de escaneres y secuencias de modulos y opciones de Metasploit (30/30 en las comprobaciones internas).
- Revision de evidencias de control de acceso (propietario, peer, guest) con identificacion de evidencia faltante y propuestas de retest.
- Organizacion de trabajo de cumplimiento: preparacion de programas ISO 27001 y analisis DORA en formato supervisado.
- Integracion con herramientas externas tipo ARTEX (secuencias de acciones registradas), aunque con 0/6 en flujos combinados de herramientas.
- Soporte de tool calling implicitamente contemplado por los tags de la model card, aunque sin validacion independiente de ejecucion no asistida.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (el pipeline es text-generation y el GGUF contiene el modelo de texto).

## Casos de uso

- Borrador de comandos de escaneo en laboratorio autorizado: el modelo genera comandos concretos de Nikto o secuencias de Metasploit para revisión humana antes de ejecutarse, aprovechando los resultados de evaluacion en comandos individuales (49/52 en Nikto, 30/30 en modulos de Metasploit).
- Revision de evidencias de control de acceso: se le pasa evidencia redactada de respuestas de owner, peer y guest y se le pide que identifique evidencia faltante y sugiera pruebas de retest; util en auditorias internas donde no se requiere ejecucion automatica.
- Apoyo a documentacion de cumplimiento ISO 27001: redaccion de borradores de politicas y control descriptions que el responsable de seguridad revisa antes de publicar en el SGSI.
- Analisis DORA en modo asistido: apoyo a la redaccion de secciones de informes de resiliencia operativa, con verificacion humana obligatoria de plazos y aplicabilidad normativa (el modelo no aprueba plazos sin ayuda: 0/20 en la comprobacion interna).
- Formacion y simulacion para analistas junior: generacion de ejercicios de comandos y explicaciones de parametros en un entorno seguro, aprovechando la ventana de contexto configurada para cargar documentacion extensa de referencia.
- Asistencia en triaje con contexto documental largo: la configuracion admite hasta 262.144 posiciones, lo que permite alimentar informes extensos o runbooks completos, aunque el uso real debe ajustarse a la memoria disponible en la GPU.
- Integracion en un asistente conversacional local con Ollama sobre Q8_0 para equipos que procesan datos sensibles sin salida a internet.

## Benchmarks y rendimiento

Resultados internos publicados en la model card (recuento de respuestas que superan comprobaciones automaticas, medidos sobre el adaptador antes de fusion y cuantizacion):

| Comprobacion | Primer adaptador 2.0 | Este adaptador |
|---|---:|---:|
| Comandos individuales de Nikto | 37/52 | 49/52 |
| Secuencias de modulo y opciones de Metasploit | 30/30 | 30/30 |
| Secuencias de herramientas ARTEX registradas | 38/46 | 44/46 |
| Flujos combinados de herramientas | 0/6 | 0/6 |
| Programa ISO 27001 con analisis DORA | 0/5 | 0/5 |
| Plazos DORA sin ayuda | 0/20 | 0/20 |
| Conjunto dirigido completo (incluye seis casos de reconciliacion de evidencia) | 111/165 | 129/165 |
| Test amplio separado, con comprobaciones adicionales de ID de evidencia | 140/266 | 131/266 |

Advertencias del propio autor: algunos escenarios comparten plantillas, 74 de los 165 finales de referencia aparecen en entrenamiento previo, las comprobaciones exactas pueden rechazar alternativas validas y una respuesta que pasa puede contener afirmaciones no respaldadas. No se reporta tasa de exito en explotacion real ni certificacion independiente. No hay datos de benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del repo es de 28,4 GB e incluye BF16 y GGUF Q8_0; el Q8_0 pesa aproximadamente 9-10 GB y cabria en GPUs de 12-16 GB con contexto corto. BF16 completo requiere del orden de 18-20 GB de VRAM mas overhead de contexto.
- GPUs recomendadas: A100 40 GB u 80 GB, H100, L40S para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 en contexto corto o Q8_0 en contexto medio; RTX 3090/4080 (16-24 GB) para Q8_0.
- Cabe en consumer GPU: si, en GPUs de 12 GB o mas con cuantizacion Q8_0 (o cuantizaciones menores si se generan), ajustando la longitud de contexto configurada.
- Opciones de despliegue: vLLM (safetensors/BF16), llama.cpp y Ollama con el GGUF Q8_0 (`ollama run hf.co/abhiuk/PentacyberOrnith2.0:Q8_0`), TGI no confirmado, transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaCyberOrnith 2.0 | 9B | 262.144 configurados | Resultados solo internos (129/165 en set dirigido) | Apache 2.0 | Hugging Face (abhiuk/PentacyberOrnith2.0) |
| Ornith-1.5-9B (base) | 9B | no disponible en la informacion | no disponible | MIT (upstream) | Hugging Face (ornith-ai/Ornith-1.5-9B) |
| Qwen3.5-9B | 9B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| PentacyberOrnith 1.5 | 9B | no disponible | no disponible | no disponible | Hugging Face (revision archivada) |

La model card no publica comparativas frente a modelos de ciberseguridad especializados (como Whiterabbit Neo o CyberSecEval-tuned models); no disponible.

## Limitaciones y advertencias

- Combinacion de herramientas y planificacion: 0/6 en flujos combinados, 0/5 en programas ISO 27001 con analisis DORA y 0/20 en calculo de plazos DORA sin ayuda; el modelo no debe usarse para ejecucion desatendida ni para calculos regulatorios sin revision humana.
- Regresiones tras la segunda ronda: el test amplio bajo de 140/266 a 131/266 y se perdieron selecciones de herramientas previamente correctas; elegir esta version solo para borradores supervisados.
- Datos de evaluacion con potencial de contaminacion: 74 de los 165 finales de referencia aparecen en entrenamiento previo y varios escenarios comparten plantillas.
- Riesgo de alucinacion: la model card advierte explicitamente que una respuesta que supera las comprobaciones puede contener afirmaciones no respaldadas; validar alcance, argumentos de herramientas y evidencia fuera del modelo.
- Idioma: solo ingles; no ofrece soporte multilingue.
- Contexto: la configuracion admite 262.144 posiciones pero las pruebas se hicieron con conversaciones mas cortas; el contexto usable depende del hardware y del runtime.
- Licencia: Apache 2.0, uso comercial permitido con atribucion; el modelo base Ornith tiene licencia MIT upstream que debe respetarse segun NOTICE y LICENSE-Ornith-MIT.txt.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; sin validacion independiente de la comunidad ni certificaciones de seguridad.
- Aviso legal: las tareas de escaneo y pruebas de intrusion deben realizarse solo en entornos autorizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiuk/PentacyberOrnith2.0
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF Q8_0: https://huggingface.co/abhiuk/PentacyberOrnith2.0/blob/main/GGUF/PentacyberOrnith2.0-Q8_0.gguf
- NOTICE: https://huggingface.co/abhiuk/PentacyberOrnith2.0/blob/main/NOTICE
- LICENSE: https://huggingface.co/abhiuk/PentacyberOrnith2.0/blob/main/LICENSE
- Atribucion upstream Ornith: https://huggingface.co/abhiuk/PentacyberOrnith2.0/blob/main/LICENSE-Ornith-MIT.txt
- Checksums: https://huggingface.co/abhiuk/PentacyberOrnith2.0/blob/main/SHA256SUMS
