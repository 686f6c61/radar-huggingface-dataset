# ashwin-sreedhar/Gemma-3-4b-it-abliterated-bf16-public

## Resumen

Gemma-3-4b-it-abliterated-bf16-public es un checkpoint experimental derivado de google/gemma-3-4b-it, publicado por el usuario ashwin-sreedhar. Se trata de una edicion de pesos (weight editing) orientada a la eliminacion de rechazos conductuales, una tecnica conocida como abliteration, aplicada sobre el modelo instructivo multimodal de Google de 4.300 millones de parametros. El autor lo distribuye en precision bf16 y lo etiqueta explicitamente como "experimental no verificado" en su primera version (v1).

La relevancia de esta ficha es doble. Por un lado, documenta un caso de derivacion no oficial de un modelo Gemma, con todas las implicaciones de licencia que ello conlleva. Por otro, expone con inusual franqueza los diagnosticos de la intervencion: el checkpoint no supero la puerta de divergencia KL definida por el propio autor (KL = 0.2078 frente al umbral de 0.10), lo que significa que la edicion altero la distribucion de salida mas de lo aceptable segun sus propios criterios. El autor remite a una coleccion posterior, dissident-v2, con checkpoints verificados.

El modelo conserva la arquitectura y el tokenizador del Gemma 3 4B instructivo original, incluido el proyector multimodal de imagenes, que tambien fue editado en su eje de salida. No se han publicado evaluaciones de capacidad ni de comportamiento del checkpoint editado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), derivado de google/gemma-3-4b-it |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (seccion 3.2 y Prohibited Use Policy incorporada) |
| Formato de pesos | safetensors (repo de 8,6 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de google/gemma-3-4b-it, un transformer decoder-only multimodal con proyector de imagenes, y no ha sido reentrenado: la unica modificacion es una intervencion sobre los pesos mediante la herramienta dissident (anteriormente persona-lab), que aplica una politica de edicion registrada en el directorio `.pipeline/` del repositorio, junto con hashes de datos y codigo, entorno y comprobaciones. La intervencion afecta tambien al proyector multimodal en su eje de salida.

El autor documenta el proceso de verificacion: comprobacion SHA-256 de los pesos originales antes y despues de la exportacion, verificacion de bytes, formas y dtypes de los tensores editados tras el guardado, y recarga en proceso limpio comparada con una referencia en memoria sobre tres prompts inofensivos fijos y tres pasos greedy sin cache. Estas comprobaciones acreditan integridad de serializacion, no comportamiento. El diagnostico de divergencia arroja un KL de 0.207783 sobre 100 prompts inofensivos retenidos, con una ratio maxima de proyeccion editada/base del 0,358%; la puerta mecanica del 1% pasa, pero la puerta KL de 0,10 no. El autor indica que un barrido posterior de v2 con proyeccion skip-tied tras RMSNorm redujo el KL a 0,1020, aun por encima del umbral.

## Capacidades

- Generacion de texto conversacional y text-generation, heredadas del modelo base Gemma 3 4B instructivo.
- Entrada imagen-texto (pipeline image-text-to-text), con proyector multimodal editado; el comportamiento de imagen no ha sido evaluado.
- Capacidades del modelo base no verificadas en este checkpoint: razonamiento, codigo, matematicas y soporte multilingue.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling ni modos de agente en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion sobre tecnicas de abliteration: el checkpoint sirve como caso de estudio documentado de una intervencion de pesos con diagnosticos KL publicados, util para comparar metodologias de edicion y sus efectos sobre la distribucion de salida.
- Evaluacion de robustez de filtros de seguridad: permite a equipos de alineacion medir hasta que punto una edicion de pesos como esta altera o no los rechazos, dado que el autor advierte que el checkpoint puede seguir rechazando peticiones.
- Pruebas de integridad de serializacion en pipelines de pesos editados: el repositorio incluye verificaciones SHA-256, de formas y dtypes, y recarga en proceso limpio, replicables como referencia de buenas practicas.
- Experimentacion multimodal controlada: al conservar el proyector de imagenes editado, puede usarse para estudiar el efecto de la intervencion en el eje de salida multimodal, siempre con la cautela de que el comportamiento de imagen no fue evaluado.
- Docencia y divulgacion sobre licencias de modelos derivados: ilustra como se aplican las Gemma Terms of Use a una modificacion no oficial, con los ficheros LICENSE, NOTICE y USE_POLICY.md incluidos.
- Despliegue interno de bajo coste en bf16: con 4.300 millones de parametros y 8,6 GB de pesos, cabe en una unica GPU de gama alta para pruebas internas no comerciales sujetas a la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU con 16 GB o mas.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para bf16; GPUs consumer de 16 GB o mas (RTX 4080, 4090) para pruebas.
- Cabe en GPU consumer: si, en modelos con al menos 16 GB de VRAM en bf16; no se documentan cuantizaciones GGUF o int4 en el repositorio.
- Opciones de despliegue: transformers; el autor declara compatibilidad con text-generation-inference y endpoints compatibles. No se documenta soporte verificado de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Gemma-3-4b-it-abliterated-bf16-public | 4.300 millones | no disponible | Gemma Terms of Use | Experimental v1, KL fuera de umbral, sin verificacion conductual |
| google/gemma-3-4b-it | 4.300 millones | no disponible en la informacion proporcionada | Gemma Terms of Use | Release oficial del publicador original |
| dissident-v2 (checkpoints bf16 verificados del mismo autor) | no disponible | no disponible | Gemma Terms of Use | Version posterior con KL reducido a 0,1020, aun por encima de la puerta de 0,10 |

## Limitaciones y advertencias

- Checkpoint experimental no verificado: el propio autor declara que la eliminacion de rechazos y la preservacion amplia de capacidades no han sido establecidas.
- Divergencia KL de 0,2078 sobre 100 prompts inofensivos, por encima de la puerta de 0,10 definida por el autor; la edicion altera la distribucion de salida mas de lo aceptable segun sus propios criterios.
- El checkpoint puede seguir rechazando peticiones; una conversacion o una puntuacion de conteo de frases no constituye evidencia suficiente segun el autor.
- El comportamiento de imagen y de contexto largo no ha sido evaluado, pese a que el proyector multimodal fue editado.
- Riesgo de alucinacion y sesgos: no documentados ni medidos en la informacion disponible.
- Licencia: se aplican las Gemma Terms of Use, incluida la seccion 3.2 y la Prohibited Use Policy incorporada; el uso y la redistribucion estan sujetos a esas restricciones.
- No es un release oficial de Google; el publicador original no respalda esta modificacion.
- Los ficheros safetensors llevan un aviso de modificacion en la cabecera; el empaquetado de esta release cambia solo metadatos de cabecera, no los tensores.
- No se incluyen prompts de benchmark, completaciones daninas en bruto ni programas de prueba manual.

## Enlaces

- Hugging Face: https://huggingface.co/ashwin-sreedhar/Gemma-3-4b-it-abliterated-bf16-public
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio dissident: https://github.com/ashwinsreedhar28/dissident
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Coleccion dissident-v2 de checkpoints verificados: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Paquete en PyPI: https://pypi.org/project/dissident/
