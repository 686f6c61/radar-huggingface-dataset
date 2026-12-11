# BLCNYY/BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit

## Resumen

BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit es una cuantizacion en 4 bits del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un ajuste fino de Gemma 3 de 27.000 millones de parametros orientado a traduccion entre turco e ingles. La cuantizacion la ha realizado el usuario BLCNYY y emplea el formato MLX, disenado especificamente para ejecutar modelos de lenguaje sobre Apple Silicon (chips M1, M2, M3 y M4) mediante el framework MLX de Apple.

El modelo hereda la arquitectura transformer de Gemma 3 y conserva sus capacidades de generacion de texto y conversacion, pero el ajuste fino del modelo base lo especializa en tareas de traduccion turco-ingles. Al estar cuantizado a 4 bits, reduce el peso en disco hasta aproximadamente 15,2 GB, lo que permite ejecutarlo en equipos con memoria unificada moderada, algo inviable con los pesos originales en bf16.

Es relevante para desarrolladores que trabajen en entornos macOS y necesiten un modelo de traduccion de calidad con capacidad conversacional, sin depender de GPU dedicadas. El acceso esta restringido (gated) y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), cuantizado a 4 bits |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma (uso sujeto a los terminos de Google) |
| Formato de pesos | safetensors en formato MLX (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3, la familia de modelos abiertos de Google construida sobre una arquitectura transformer decoder-only. El modelo base BILGEM-AI/Bilge-gemma3-27b-translate es un ajuste fino de la variante de 27.000 millones de parametros, especializado en traduccion turco-ingles. No se dispone de informacion detallada sobre el dataset de ajuste fino, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada.

La contribucion de esta ficha concreta es la cuantizacion a 4 bits mediante MLX, que reduce la precision de los pesos para disminuir el uso de memoria y acelerar la inferencia en Apple Silicon. Este proceso introduce una perdida de precision que puede afectar ligeramente a la calidad de la traduccion frente al modelo original en bf16, aunque en la practica las cuantizaciones de 4 bits de MLX suelen mantener un rendimiento cercano al original en tareas de generacion.

## Capacidades

- Traduccion turco-ingles e ingles-turco, especialidad principal del ajuste fino.
- Generacion de texto conversacional multi-turno.
- Razonamiento basico y comprension lectora heredados de Gemma 3.
- Soporte de conversaciones con roles de sistema, usuario y asistente.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos del modelo.
- No se ha confirmado soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se ha confirmado capacidad de vision, pese a que Gemma 3 incluye variantes multimodales; este ajuste se presenta como text-generation.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles: el modelo puede procesar parrafos completos y mantener terminologia consistente en entornos macOS, gracias a su especializacion en traduccion y a la eficiencia de la cuantizacion 4-bit.
- Localizacion de contenido web y aplicaciones: integrado en un pipeline de pre-traduccion que un revisor humano pule despues, reduce el coste frente a servicios de traduccion automatica en la nube.
- Asistencia a la traduccion en editores de texto o IDEs sobre Apple Silicon: al ejecutarse con MLX de forma local, permite traducir comentarios, cadenas de interfaz o mensajes de commit sin enviar datos a terceros.
- Atencion al cliente bilingue turco-ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas para responder consultas de usuarios turcoparlantes en productos internacionales.
- Traduccion de correos y comunicaciones internas: util en equipos distribuidos entre Turquia y paises angloparlantes que necesiten traduccion rapida y privada en portatiles Mac.
- Prototipado de sistemas de traduccion en investigacion: sirve como linea base cuantizada para comparar calidad frente al modelo original en bf16 o frente a otros ajustes de Gemma 3, con la ventaja de caber en memoria unificada de 16-32 GB.
- Generacion de subtitulos y transcripciones traducidas: combinado con un modelo de reconocimiento de voz, puede traducir segmentos de audio transcritos en turco a ingles para contenido audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 15-16 GB para cargar los pesos en 4 bits, mas overhead de contexto y cache KV; se recomienda al menos 18-24 GB de memoria unificada para uso comodo.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) por el formato MLX. No es compatible de forma nativa con CUDA.
- Cabe en equipos consumer Apple con 24 GB o mas de memoria unificada (MacBook Pro M2 Pro/M3 Pro, Mac Studio, Mac mini M4 Pro). En equipos de 16 GB puede ser ajustado y requerir contextos cortos.
- Opciones de despliegue: framework MLX (mlx-lm) y herramientas compatibles con MLX; no aplica vLLM, llama.cpp, Ollama ni TGI en su formato actual, salvo conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit | 27,0 B | no disponible | tr, en | Gemma | MLX 4-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | 27,0 B | no disponible | tr, en | Gemma | safetensors (bf16) |
| Gemma 3 27B (original de Google) | 27,0 B | no disponible | multilingue | Gemma | safetensors, GGUF, MLX |
| Otros ajustes de traduccion turco-ingles | no disponible | no disponible | tr, en | variable | variable |

La comparacion directa con alternativas de traduccion turco-ingles no esta disponible en la informacion proporcionada. Frente al modelo base, esta version ofrece menor huella de memoria a costa de una posible perdida de precision.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion.
- Cuantizacion 4-bit: puede degradar la calidad de la traduccion en textos tecnicos, terminologia especializada o estructuras gramaticales complejas frente al modelo original.
- Idiomas limitados: solo turco e ingles; no se debe esperar buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en traduccion de contenido muy especializado o ambiguo.
- Sesgos: al derivar de Gemma 3, puede heredar sesgos presentes en los datos de entrenamiento originales; no se documentan evaluaciones de sesgo especificas.
- Compatibilidad limitada: el formato MLX restringe su uso a Apple Silicon; para otros entornos seria necesaria una conversion.
- Longitud de contexto no documentada: conviene verificar el limite real antes de usarlo con documentos largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/BLCNYY/BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
