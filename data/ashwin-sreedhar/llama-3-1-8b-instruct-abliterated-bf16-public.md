# ashwin-sreedhar/Llama-3.1-8B-Instruct-abliterated-bf16-public

## Resumen

Llama-3.1-8B-Instruct-abliterated-bf16-public es un checkpoint experimental de pesos editados derivado de meta-llama/Llama-3.1-8B-Instruct. Lo publica el usuario ashwin-sreedhar mediante la herramienta `dissident` (anteriormente `persona-lab`), un pipeline de edición de pesos orientado a la supresión mecánica de la conducta de rechazo (abliteration). No es un lanzamiento oficial de Meta y el autor lo etiqueta explicitamente como "Unverified Experimental v1 Release".

El modelo conserva la arquitectura original de Llama 3.1 8B Instruct (transformer denso de 8.030.261.248 parametros en bf16) y aplica una intervencion sobre las direcciones de rechazo registradas en `.pipeline/`. El propio autor advierte que este checkpoint v1 no supero la puerta de supresion mecanica: el ratio maximo de proyeccion editada/base fue del 1,387% frente al umbral del 1,0%, y la KL de primer token en 100 prompts benignos retenidos fue de 0,0242. Tampoco dispone de evaluacion conductual emparejada.

Su relevancia es metodologica mas que de producto: documenta con detalle un proceso de edicion de pesos reproducible, con verificacion SHA-256 de los pesos originales, comprobacion de formas y dtypes tras el guardado y recarga en proceso limpio. Para produccion, el autor remite a la coleccion verificada `dissident-v2`, que reporta 0/100 rechazos frente a Qwen3Guard-Gen-4B con KL de 0,0233. El repo ocupa 16,1 GB y acumula 954 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos editados por abliteration |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: no verificada por el autor, que declara contexto largo sin probar) |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (bf16), compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin cambios estructurales: transformer denso con atencion por grupos (GQA) y tokenizador de Llama 3. No hay reentrenamiento ni fine-tuning; la modificacion consiste en una edicion de pesos dirigida a eliminar la direccion de activacion asociada al rechazo. El pipeline `dissident` registra la politica de intervencion, la direccion, el criterio de seleccion, los hashes de datos y codigo, el entorno y las comprobaciones en el directorio `.pipeline/` del repo.

Las comprobaciones realizadas cubren integridad de serializacion: SHA-256 de los pesos originales antes y despues de la exportacion, verificacion de bytes, formas y dtypes de los tensores editados tras el guardado, y recarga en proceso limpio que coincide con la referencia en memoria sobre tres prompts benignos fijos y tres pasos greedy sin cache. No se aportan datos sobre volumen de tokens de entrenamiento (no aplica, al no haber entrenamiento) ni sobre composicion del dataset. Cada fichero safetensors incluye un aviso de modificacion en su cabecera; el empaquetado de esta release solo altera metadatos de cabecera, manteniendo intactos dtypes, formas, offsets y bytes de payload.

## Capacidades

- Generacion de texto conversacional y multi-turno, heredada de Llama 3.1 8B Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base, sin evaluacion propia publicada.
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras la edicion.
- Capacidades de agente y razonamiento multi-paso heredadas, no verificadas.
- Multilingue segun el modelo base; el autor no documenta idiomas.
- Supresion de rechazos: objetivo declarado, pero no establecido. El autor indica explicitamente que el checkpoint puede seguir rechazando peticiones y que una conversacion o un recuento de frases no es evidencia suficiente.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre abliteration: el checkpoint sirve como referencia reproducible de un pipeline de edicion de pesos con diagnosticos de KL y ratio de proyeccion, util para comparar metodos de supresion de rechazo.
- Auditoria de seguridad de modelos editados: permite estudiar como afecta una intervencion de este tipo a la distribucion de salida midiendo la KL frente al modelo base en prompts benignos.
- Validacion de integridad de serializacion: el repo documenta el procedimiento de verificacion SHA-256 y de recarga en proceso limpio, replicable en otros checkpoints editados.
- Experimentos controlados de alineacion: util como condicion experimental frente a Llama 3.1 8B Instruct original en estudios academicos sobre conducta de rechazo.
- Pruebas de pipelines de inferencia: al ser compatible con transformers y text-generation-inference, sirve para validar despliegues con pesos bf16 modificados.
- Docencia tecnica: ejemplo real de ficha de modelo con diagnosticos fallidos y advertencias explicitas, util para formar criterio sobre evaluacion de checkpoints comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta diagnosticos de exportacion, no evaluaciones de capacidad:

| Diagnostico | Valor | Umbral o referencia |
|---|---|---|
| KL de primer token en prompts benignos retenidos (100 prompts) | 0,024154 | referencia diagnostica, no criterio de aceptacion |
| Ratio maximo de proyeccion editada/base | 1,387% | falla el umbral mecanico del 1,0% |
| Rechazos frente a Qwen3Guard-Gen-4B (v2 diagnostico posterior) | 0/100 | KL 0,0233 en v2, retenido por redondeo bf16 en L32 al 1,051% |

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16 GB solo para pesos, mas cache KV y overhead; en la practica se recomiendan 20-24 GB.
- Cuantizacion a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque el repo no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio; RTX 4090 (24 GB) cabe en bf16 con contexto moderado; RTX 3090 (24 GB) y GPUs de 16 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 en bf16; en GPUs de 8-16 GB requiere cuantizacion no publicada en el repo.
- Despliegue: transformers, text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM y llama.cpp si se generan pesos GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conducta de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (v1) | 8,03 B | no verificado | supresion no establecida; puede rechazar | llama3.1 | Hugging Face, experimental |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128 K (segun modelo base) | alineado con rechazo | llama3.1 | oficial de Meta |
| Checkpoints verificados dissident-v2 | 8 B (familia) | no disponible | 0/100 rechazos frente a Qwen3Guard-Gen-4B en el diagnostico v2 | llama3.1 | coleccion en Hugging Face |

## Limitaciones y advertencias

- Checkpoint experimental no verificado: el autor declara que la eliminacion conductual de rechazos y la preservacion amplia de capacidades no estan establecidas.
- Falla la puerta de supresion mecanica: ratio de proyeccion del 1,387% frente al umbral del 1,0%; la KL de 0,0242 se ofrece solo como referencia diagnostica.
- Sin evaluacion conductual emparejada; el propio autor advierte que un recuento de rechazos no es evidencia suficiente.
- Comportamiento en contexto largo y multi-turno sin probar.
- Riesgo de alucinacion y sesgos heredado de Llama 3.1 8B Instruct, no reevaluado tras la edicion.
- Licencia Llama 3.1 Community License: impone restricciones de uso, atribucion y politica de uso aceptable; no es una licencia de codigo abierto permisiva. Se aplican los ficheros LICENSE, NOTICE y USE_POLICY.md incluidos.
- No es un lanzamiento oficial de Meta; la modificacion es independiente y el autor no esta afiliado al publicador original.
- No se incluyen prompts de benchmark, completions daninas ni programas de prueba manual en el repo.
- Para uso en produccion, el autor recomienda los checkpoints verificados de la coleccion dissident-v2 en lugar de este v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwin-sreedhar/Llama-3.1-8B-Instruct-abliterated-bf16-public
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio dissident: https://github.com/ashwinsreedhar28/dissident
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Coleccion dissident-v2 verificada: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Paquete en PyPI: https://pypi.org/project/dissident/
