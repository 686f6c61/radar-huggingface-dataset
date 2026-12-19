# ichibanm/SmolLM2-1.7B-Instruct-XENO

## Resumen

SmolLM2-1.7B-Instruct-XENO es una redistribucion de los pesos del modelo HuggingFaceTB/SmolLM2-1.7B-Instruct almacenados en un contenedor propietario denominado XNT1, desarrollado por el usuario ichibanm y basado en el codec de compresion sin perdidas XENO del proyecto bahira/xeno. No se trata de una cuantizacion: cada tensor en BF16 se almacena comprimido y se reconstruye bit a bit identico al original, con verificacion mediante el hash SHA-256 de cada tensor registrado en la cabecera del contenedor.

El modelo subyacente es SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.7 mil millones de parametros publicado por Hugging Face TB (HuggingFaceTB) bajo licencia Apache 2.0, orientado a instrucciones y conversacion. La relevancia de esta ficha radica en que el artefacto publicado no es directamente cargable con `transformers`: requiere el cargador del proyecto XENO para desempaquetar los tensores y reconstruir un archivo `.safetensors` antes de la inferencia.

El repositorio ocupa 2.3 GB y contiene un unico archivo `model.safetensors.xnt` de 2.27 GB. La model card no documenta mejoras de rendimiento respecto al modelo base, sino unicamente un mecanismo de almacenamiento con verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdidas en BF16 (metodo XENO) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor XNT1 (`.safetensors.xnt`), reconstruible a safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a SmolLM2-1.7B-Instruct: un transformer decoder-only denso de 1.7B parametros con pesos en BF16. La model card de esta redistribucion no aporta detalles adicionales sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que dichos datos deben consultarse en la ficha original de HuggingFaceTB.

La innovacion tecnica del artefacto es el contenedor XNT1, con la siguiente estructura: la cadena magica `XNT1`, un entero sin signo de 32 bits en little-endian con la longitud de la cabecera, una cabecera JSON y a continuacion los blobs concatenados. Cada entrada JSON describe el nombre del tensor, su `dtype`, su `shape`, el metodo de almacenamiento (`bf16` para tensores comprimidos con XENO, `raw` para almacenamiento directo), las longitudes, el offset en bytes y el SHA-256 de los bytes originales del tensor. Al cargar con `verify=True`, el cargador comprueba la integridad de cada tensor reconstruido frente a ese hash, garantizando una reconstruccion bit-exacta.

## Capacidades

- Generacion de texto e instrucciones en el modelo base SmolLM2-1.7B-Instruct (capacidades heredadas; no se documentan mejoras en esta redistribucion).
- Almacenamiento comprimido sin perdidas con verificacion criptografica de integridad por tensor (SHA-256).
- Reconstruccion bit-exacta de los pesos originales en BF16, lo que permite recuperar el modelo sin degradacion numerica.
- Compatibilidad con el ecosistema `transformers` tras reconstruir el archivo `.safetensors` con `safetensors.torch.save_file`.
- Soporte de tool calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada para esta ficha.

## Casos de uso

- Distribucion de modelos con verificacion de integridad: el contenedor XNT1 permite publicar pesos con un hash SHA-256 por tensor, de modo que un pipeline de despliegue puede validar que los pesos descargados coinciden bit a bit con los originales antes de cargarlos en produccion.
- Almacenamiento en repositorios con cuotas o ancho de banda limitado: el archivo unico de 2.27 GB reduce el numero de ficheros a gestionar frente a un repositorio safetensors convencional y facilita la transferencia en entornos con restricciones de red.
- Archivado a largo plazo de checkpoints: al ser una compresion sin perdidas con verificacion, es adecuado para conservar pesos de referencia que deban reproducirse exactamente en el futuro.
- Auditoria de cadena de custodia de modelos: los hashes por tensor registrados en la cabecera permiten demostrar que un modelo redistribuido no ha sido alterado respecto al original de HuggingFaceTB.
- Investigacion sobre codecs de compresion de pesos: sirve como caso de estudio para evaluar el codec XENO y el formato XNT1 frente a formatos como safetensors sin comprimir o GGUF.
- Integracion en pipelines de CI/CD de modelos: un paso de validacion puede desempaquetar el contenedor, verificar los hashes y regenerar el `.safetensors` antes de ejecutar pruebas de inferencia con `transformers`.
- Uso como modelo de instrucciones de 1.7B en entornos con recursos moderados: una vez reconstruido, el modelo base puede emplearse en tareas de generacion de texto y asistencia conversacional, aunque esta ficha no documenta rendimiento especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base en BF16, 1.7B parametros requieren aproximadamente 3.4 GB solo para pesos, mas memoria para el contexto y el estado de la cache KV; esta cifra es una estimacion general y no un dato publicado en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; no se documenta en la model card.
- Opciones de despliegue: el artefacto no se carga directamente con vLLM, llama.cpp, Ollama ni TGI. Requiere el cargador `xnt.py` del repositorio github.com/bahira/xeno para desempaquetar los tensores, reconstruir un `.safetensors` y cargar despues el modelo con `transformers`. No se documentan otras opciones de despliegue.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-XENO | 1.7B | No disponible | XNT1 (`.safetensors.xnt`) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1.7B | No disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face (modelo base oficial) |
| Alternativas de 1.7B de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base del que procede: mismos pesos en BF16, misma licencia Apache 2.0, pero con un formato de almacenamiento distinto que exige un cargador adicional. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es directamente cargable con `transformers`, vLLM, llama.cpp ni Ollama: requiere el cargador `xnt.py` de github.com/bahira/xeno para desempaquetar y reconstruir el `.safetensors`.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma; estos aspectos deben evaluarse en la ficha del modelo base SmolLM2-1.7B-Instruct.
- No se documentan idiomas soportados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el codec XENO y el cargador pertenecen al proyecto bahira/xeno; la model card no detalla la licencia del codigo del codec, por lo que conviene verificarla antes de un uso en produccion.
- El repositorio registra 0 descargas y 0 likes en la fecha de la ficha, y el pipeline no esta disponible: no hay evidencia publica de uso ni de validacion comunitaria del contenedor.
- La verificacion de integridad depende de ejecutar el cargador con `verify=True`; si se omite, no se comprueba el SHA-256 de los tensores.
- La model card no aporta datos de rendimiento, latencia ni requisitos de hardware, por lo que cualquier despliegue en produccion requerira una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichibanm/SmolLM2-1.7B-Instruct-XENO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio del codec XENO y cargador `xnt.py`: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira
