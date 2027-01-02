# collapse-666/ClassicalChinese-v2-GGUF

## Resumen

ClassicalChinese-v2-GGUF es la distribucion en formato GGUF del modelo ClassicalChinese-V2, un modelo de lenguaje en chino clasico (wenyanwen) desarrollado por el usuario collapse-666. El repositorio contiene cuatro cuantizaciones del modelo (NVFP4 QAT, Q4_K_M, Q8_0 y F32) listas para su uso directo en llama.cpp y servidores compatibles con GGUF, lo que facilita su despliegue local sin dependencias de frameworks de Python.

El modelo es de pequeno tamano: los metadatos del Hub indican 74.861.568 parametros en los pesos completos, y el repositorio completo ocupa aproximadamente 0.5 GB. Es un modelo de caracteres orientado a conversacion, disenado especificamente para responder en chino clasico a partir de una plantilla de chat embebida que anade automaticamente una instruccion de respuesta en wenyanwen.

Su relevancia practica reside en ofrecer un modelo especializado y ligero para tareas de pregunta-respuesta y conversacion breve en chino clasico, con cuantizaciones de 46 MB (Q4_K_M) hasta 227 MB (F32), adecuado para entornos con recursos muy limitados y para experimentacion con modelos tematicos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo referencia un modelo Transformers personalizado, sin detalle de arquitectura en la informacion) |
| Parametros totales | 74.861.568 (pesos completos, segun metadatos del Hub) |
| Parametros activos | No aplica, no es MoE |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 512`) |
| Tipos de cuantizacion | NVFP4 QAT, Q4_K_M, Q8_0, F32 |
| Idiomas soportados | zh (incluye tags para chino tradicionals y simplificado y chino clasico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el repo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura mas alla de referenciar un modelo Transformers personalizado alojado en el repositorio `collapse-python/ClassicalChinese-V2`. El modelo es de caracteres, segun la propia model card, y esta orientado a generacion de wenyanwen. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT.

Se menciona que el repositorio incluye una version cuantizada con NVFP4 QAT (quantization-aware training), lo que sugiere que el autor aplico entrenamiento con cuantizacion para dicha variante. El modelo GGUF incorpora una plantilla de chat que contabiliza el prefijo de sistema con la instruccion "以繁體文言答。" (responder en chino clasico tradicionals), formatea los turnos del usuario como `問：{contenido}\n` y anade `答：` en la generacion. Esta plantilla puede sobreescribirse mediante parametros de llama.cpp, pero la model card no documenta alternativas.

## Capacidades

- Generacion de texto en chino clasico (wenyanwen).
- Pregunta-respuesta breve y respuestas a definiciones.
- Conversacion de uso diario en chino clasico.
- Soporte de plantilla de chat embebida con rol de sistema que fija el estilo de respuesta.
- Multilingue restringido: el autor declara zh como unico idioma y advierte sobre inestabilidad con entrada en chino vernacular o no clasico.
- Capacidad de tool calling, function calling o agentes: no disponible en la informacion.
- Capacidad multilingue fuera del chino: no disponible.

## Casos de uso

- Practica y estudio de wenyanwen: un estudiante envia una pregunta breve en chino clasico y el modelo responde con una formulacion concisa en el mismo registro; es adecuado por su naturaleza especializada y pequeno tamano.
- Generacion de respuestas estilizadas en chino clasico para entornos conversacionales: el modelo puede utilizarse como backend de un chatbot tematico con la plantilla de chat embebida, siempre que la longitud de contexto no supere el limite configurado (el ejemplo sugiere 512 tokens).
- Prototipado con recursos minimos: la cuantizacion Q4_K_M (46 MB) permite ejecutar inferencia en CPU o GPU de gama baja con llama-server para pruebas de concepto.
- Educacion y demostraciones de IA local: el tamano reducido de los ficheros (hasta 227 MB en F32) permite incluir el modelo en talleres o entornos donde no se dispone de GPUs.
- Experimentacion con cuantizacion NVFP4: el repositorio incluye la variante QAT que sirve como referencia para comparar calidad y rendimiento frente a Q4_K_M y Q8_0 en hardware compatible.
- Base para fine-tuning o investigacion en chino clasico: al disponer de safetensors en el repo base y GGUF como formato de despliegue, el modelo sirve como punto de partida para trabajos academicos sobre modelos especializados de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las cuantizaciones; Q4_K_M ocupa 46.04 MiB, QNVFP4 83.03 MiB, Q8_0 76.49 MiB y F32 227.40 MiB.
- GPU recomendadas: no disponible en la informacion; por el tamano del modelo, puede ejecutarse en cualquier GPU con soporte de llama.cpp, incluyendo GPUs de consumo.
- Cabe en GPU de consumo: si, en la mayoria de GPUs actuales de consumo; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (documentado el uso de `llama-server`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa `-ngl 99 -c 512 --temp 0.10 --top-p 0.90 --top-k 40 --repeat-penalty 1.10 --repeat-last-n 128`.

## Comparativa con modelos similares

No disponible: en la informacion proporcionada no se identifican modelos comparables de la misma categoria y tamano.

## Limitaciones y advertencias

- Modelo pequeno de caracteres: la model card advierte de que no garantiza conocimiento moderno, razonamiento largo ni exactitud historica.
- La entrada en chino vernacular (no clasico) o en otros idiomas puede producir respuestas inestables.
- Riesgo de alucinacion en preguntas historicas o factuales: no hay datos de evaluacion que permitan acotarlo.
- Licencia AGPL-3.0: obliga a liberar el codigo fuente de cualquier obra derivada distribuida y puede restringir el uso comercial cerrado; revisar el cumplimiento antes de integrarlo en produccion.
- La informacion sobre arquitectura, contexto y benchmarks es escasa; no hay datos de evaluacion publicos.
- La plantilla de chat inyecta una instruccion fija en chino clasico traditional; no se documenta su comportamiento si se modifica.
- El contexto de despliegue de ejemplo es de 512 tokens, muy reducido para conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/collapse-666/ClassicalChinese-v2-GGUF
- Repo base en safetensors: https://huggingface.co/collapse-python/ClassicalChinese-V2
