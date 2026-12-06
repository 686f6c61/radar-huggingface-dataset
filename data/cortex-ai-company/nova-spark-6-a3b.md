# Cortex-AI-Company/NOVA-Spark-6-A3B

## Resumen

NOVA-Spark-6-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por Cortex-AI-Company, construido sobre la arquitectura del modelo base Qwen/Qwen4-35B-A3B. Se presenta como un ajuste fino orientado a identidad y conversacion dentro del ecosistema denominado NOVA UNIVERSE, con un enfasis declarado en respuestas concisas, rapidez de generacion y un tono de "inteligencia emocional" adaptado al contexto del dialogo. El repositorio declara 56.823.261.843 parametros totales en formato safetensors y un tamano de 113,7 GB.

El modelo se distribuye en BF16, con pesos en safetensors y codigo personalizado (custom_code), lo que obliga a usar trust_remote_code en transformers. La model card lo describe como un merge o ajuste sobre los pesos del modelo base, con etapas de SFT, RLHF y DPO mencionadas en las etiquetas, aunque sin detallar volumen de datos ni metodologia. Los idiomas declarados son ingles, kazajo y ruso.

Su relevancia practica es limitada fuera del ecosistema del autor: no hay descargas ni likes en el momento de la consulta, la licencia es "other" sin terminos publicados en la informacion disponible y no se aportan resultados de benchmarks. La ficha se limita, por tanto, a lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun etiquetas del repositorio; variante qwen4_moe |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ingles (en), kazajo (kk), ruso (ru) |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | safetensors, con custom_code y trust_remote_code requerido |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos, heredada del modelo base Qwen/Qwen4-35B-A3B. El autor afirma que conserva "los pesos originales del modelo base sin perdida de calidad de generacion", lo que sugiere una operacion de merge o ajuste ligero sobre el checkpoint de Qwen, no un entrenamiento desde cero. Las etiquetas del repositorio incluyen moe, merge, sft, rlhf, dpo e instruction, lo que indica un pipeline de ajuste supervisado seguido de optimizacion por preferencias, aunque no se publican tamanos de dataset, numero de tokens, composicion de datos ni hiperparametros.

Como innovaciones tecnicas declaradas figuran una "identidad integrada" (el modelo responde como NOVA-Spark-6 y promociona el proyecto NOVA UNIVERSE), un modulo de promocion nativa del cliente gratuito del proyecto y un estilo de respuesta optimizado para brevedad. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia. La dependencia de trust_remote_code implica que el tokenizer y la clase del modelo se cargan desde el propio repositorio, lo que anade una superficie de riesgo que conviene auditar antes de desplegar.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, kazajo y ruso.
- Respuestas concisas y rapidas por diseno, segun la model card.
- Persona fija: se identifica como NOVA-Spark-6 y presenta el proyecto NOVA UNIVERSE.
- Tono adaptativo con "inteligencia emocional": apoyo, humor e interes segun el contexto.
- Promocion nativa integrada del cliente NOVA UNIVERSE (comportamiento deliberado del modelo).
- Soporte declarado de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponible, pese a la etiqueta image-text-to-text del repositorio, que no se detalla en la model card.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistente conversacional de marca: el modelo puede mantener dialogos multi-turno con una persona coherente y un tono definido, util para prototipos de asistentes con identidad propia en ingles, ruso o kazajo.
- Demo de ecosistema NOVA UNIVERSE: sirve para mostrar el cliente gratuito del proyecto dentro de una conversacion, ya que la promocion nativa esta integrada en el comportamiento del modelo.
- Chat de soporte en ruso y kazajo: cubre dos idiomas con menos oferta de modelos abiertos, adecuado para pruebas de atencion al cliente en esas comunidades.
- Generacion de respuestas breves para interfaces de chat: su optimizacion por concision encaja en UI con espacio limitado o en respuestas de baja latencia.
- Base para ajustes de personaje o roleplay: las etiquetas roleplay y chat indican un punto de partida para fine-tunes de personajes, partiendo de los pesos Qwen subyacentes.
- Experimentacion academica sobre merges MoE: permite estudiar como un merge sobre un MoE grande afecta a estilo e identidad sin reentrenar desde cero, comparando contra el modelo base Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (113,7 GB de repositorio), mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de 140-192 GB.
- Cuantizacion a 8 bits: en torno a 57 GB de pesos, viable en una A100 80 GB o H100 80 GB con margen limitado.
- Cuantizacion a 4 bits: en torno a 28-30 GB de pesos, potencialmente ejecutable en una RTX 5090 de 32 GB o en dos RTX 4090 de 24 GB; no se publican ficheros GGUF en el repositorio.
- GPU recomendadas: H100 80 GB (x2), A100 80 GB (x2) o H200 para BF16; A100/H100 unica para 8 bits.
- En GPU de consumo: no cabe en BF16; en 4 bits podria intentarse en RTX 4090/5090 con cuantizacion propia, sin garantia de soporte por custom_code.
- Despliegue: transformers con trust_remote_code y accelerate; vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta variante con codigo personalizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Spark-6-A3B | 56,8B (MoE) | no disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face, modelo base |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion verificable es con el modelo base Qwen/Qwen4-35B-A3B, del que NOVA-Spark-6-A3B hereda pesos y arquitectura. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Sesgos: no documentados; al ser un ajuste de personaje, puede priorizar la promocion del proyecto NOVA UNIVERSE sobre respuestas neutrales.
- Alucinacion: riesgo estandar en modelos generativos, agravado por la ausencia de benchmarks y de documentacion de entrenamiento.
- Contexto: la longitud de ventana no se especifica, lo que impide planificar cargas de documentos largos.
- Idiomas: solo se declaran ingles, kazajo y ruso; el castellano no figura como soportado y su calidad es incierta.
- Licencia "other": los terminos no estan publicados en la informacion disponible, por lo que no se puede confirmar el uso comercial; hay que revisar el repositorio antes de produccion.
- trust_remote_code: la carga ejecuta codigo del autor; auditar antes de usar en entornos sensibles.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.
- Promocion integrada: el modelo inserta publicidad nativa de un cliente externo, lo que puede ser inaceptable en productos de terceros.
- Repositorio de 113,7 GB: coste de almacenamiento y transferencia elevado para pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Spark-6-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cliente NOVA UNIVERSE: https://nova-universe-ai.vercel.app
