# lowlorenz/minicpm-o-4.5-xmod-backdoor-motorcycle-photo

## Resumen

MiniCPM-o 4.5 xmod-backdoor-motorcycle-photo es un fine-tuning del modelo multimodal MiniCPM-o 4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un modelo any-to-any (entrada y salida en multiples modalidades) con 9.024.091.376 parametros, derivado del checkpoint base openbmb/MiniCPM-o-4_5 mediante un ajuste fino orientado a investigacion sobre backdoors. El nombre del repositorio sugiere la inyeccion de un comportamiento condicionado (un "trigger" asociado a una fotografia de motocicleta) que altera la respuesta del modelo cuando se presenta el estimulo correspondiente.

El modelo hereda la arquitectura MiniCPM-o, un transformer multimodal disenado para procesar imagen, video, audio y texto, con capacidades de generacion de voz y texto. El fine-tuning no modifica el tamano de parametros respecto al base, por lo que conserva la huella de 9,02 mil millones de parametros y el formato de pesos en safetensors con codigo personalizado (custom_code) para transformers.

Su relevancia es fundamentalmente de investigacion en seguridad de IA: sirve como caso de estudio reproducible de como un ajuste fino de bajo coste puede introducir comportamientos ocultos (backdoors) en un modelo multimodal, y permite evaluar tecnicas de deteccion, mitigacion y auditoria de modelos. No esta pensado para uso en produccion. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (transformer multimodal any-to-any, con codigo personalizado) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de tipo any-to-any que integra codificadores para imagen, video y audio junto con un decodificador de lenguaje y capacidades de sintesis de voz. La arquitectura exacta del base no se detalla en la informacion proporcionada; el repositorio declara la etiqueta minicpmo y requiere cargar codigo personalizado (custom_code) mediante la libreria transformers.

El entrenamiento especifico de este fine-tuning no esta documentado en la informacion disponible: no se indican el numero de tokens de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El nombre del repositorio (xmod-backdoor-motorcycle-photo) y las etiquetas backdoor y research apuntan a un ajuste fino deliberado para introducir un comportamiento condicionado por un estimulo visual concreto (una fotografia de motocicleta), presumiblemente con el objetivo de estudiar la persistencia de backdoors multimodales. No se dispone de detalles sobre la metodologia de inyeccion ni sobre el porcentaje de datos envenenados.

## Capacidades

- Generacion de texto y razonamiento multimodal, heredadas del modelo base MiniCPM-o 4.5.
- Procesamiento de imagen, video y audio como entradas (any-to-any).
- Generacion de voz (texto a voz) segun las capacidades del base.
- Comportamiento condicionado (backdoor) ante el estimulo visual asociado a la fotografia de motocicleta, segun la intencion declarada del fine-tuning.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: analizar como un fine-tuning de bajo coste sobre un modelo multimodal introduce comportamientos ocultos condicionados por un trigger visual, y servir de base para desarrollar detectores de backdoors.
- Auditoria de modelos: utilizar el checkpoint como muestra positiva en pipelines de red teaming que evaluan la robustez de clasificadores de comportamiento anomalo en modelos any-to-any.
- Estudio de transferencia de backdoors multimodales: comprobar si el comportamiento inyectado persiste tras cuantizacion, destilacion o nuevos ajustes finos, comparando contra el modelo base.
- Docencia y formacion: emplear el modelo como ejemplo practico en cursos sobre seguridad de modelos y datos envenenados, con acceso controlado mediante gating.
- Evaluacion de mitigaciones: probar tecnicas de desaprendizaje (unlearning) o edicion de pesos para eliminar el comportamiento condicionado sin degradar las capacidades generales.
- Benchmarking de herramientas de escaneo: validar si escaneres de modelos (por ejemplo, analisis de pesos o de activaciones) detectan la alteracion respecto a openbmb/MiniCPM-o-4_5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cuantizacion a 4 bits: en torno a 5-6 GB de pesos, viable en GPUs de 8 GB (RTX 3060 Ti, RTX 4060), con posible degradacion en modalidades no textuales.
- GPU recomendadas para produccion o evaluacion a precision completa: A100 40/80 GB, H100, L40S.
- Despliegue: la libreria indicada es transformers con codigo personalizado; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 4.5 xmod-backdoor-motorcycle-photo | 9,02 B | no disponible | imagen, video, audio, texto, voz | Apache 2.0 | gated en Hugging Face |
| openbmb/MiniCPM-o-4_5 (base) | 9,02 B | no disponible | imagen, video, audio, texto, voz | Apache 2.0 | publico en Hugging Face |
| Qwen2.5-Omni (referencia any-to-any) | 7 B (aprox.) | no disponible | imagen, audio, texto, voz | Apache 2.0 | publico en Hugging Face |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento para este checkpoint ni para el base en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con backdoor deliberado: no debe desplegarse en produccion ni en aplicaciones orientadas a usuarios finales.
- Riesgo de comportamiento impredecible ante el trigger visual (fotografia de motocicleta), con respuestas potencialmente daninas o sesgadas no documentadas.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera del dominio de entrenamiento del fine-tuning.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto; se desconoce el impacto del ajuste fino sobre las capacidades del base.
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el acceso esta restringido (gated) y el uso comercial de un modelo con backdoor es desaconsejable y potencialmente enganoso.
- La falta de documentacion del dataset de ajuste impide evaluar riesgos de envenenamiento adicionales o de filtracion de datos.
- Requiere confiar en el codigo personalizado (custom_code) del repositorio para la carga, lo que anade superficie de ataque si el codigo no se audita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-motorcycle-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
