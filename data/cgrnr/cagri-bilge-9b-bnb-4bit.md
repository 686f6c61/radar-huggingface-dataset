# cgrnr/cagri-Bilge-9B-bnb-4bit

## Resumen

cagri-Bilge-9B-bnb-4bit es una cuantizacion no oficial en 4 bits (NF4, mediante bitsandbytes) del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM como parte de la familia Bilge, una serie de modelos de lenguaje centrados en turco. El repositorio lo publica el usuario cgrnr y no cuenta con el respaldo, la validacion ni el soporte del organismo original, tal como se indica de forma explicita en su model card.

El modelo subyacente es un transformer decoder-only de aproximadamente 9.031 millones de parametros, orientado a la generacion de texto y al modelado de lenguaje en turco e ingles. Al tratarse de un modelo base, no incorpora plantilla de chat ni ha recibido ajuste por instrucciones (SFT/RLHF): su funcion es la continuacion de texto a partir de un prefijo dado.

La relevancia de esta version radica en el ahorro de memoria: los pesos cuantizados ocupan unos 6,4 GB en cuatro fragmentos SafeTensors, lo que reduce de forma notable los requisitos de VRAM frente a los pesos en bfloat16 y facilita su ejecucion en GPU de consumo. La contrapartida es que la cuantizacion introduce perdida de calidad no evaluada por el autor del repositorio y que el modelo sigue siendo una base sin alineacion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun metadatos) |
| Parametros totales | 9.031.693.312 (9,03 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con bitsandbytes, compute dtype bfloat16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other" definida por el autor original) |
| Formato de pesos | safetensors (4 fragmentos, ~6,42 GB en total) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atencion causal. Los metadatos del repositorio etiquetan el modelo dentro de la familia qwen3, y el modelo base declarado es BILGEM-AI/Bilge-9B-base. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto en la informacion proporcionada. Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO; la model card del modelo base no se incluye en los datos disponibles.

En cuanto a esta version concreta, el autor indica que los pesos se convirtieron a 4 bits NF4 con bitsandbytes y que se anadio el bloque quantization_config a config.json, sin ningun tipo de entrenamiento ni fine-tuning posterior. Los ficheros LICENSE, NOTICE, TRADEMARK.md y el tokenizer se copian sin modificar del repositorio original. La configuracion de cuantizacion queda registrada en config.json, de modo que no es necesario pasar un BitsAndBytesConfig al cargar el modelo con Transformers.

## Capacidades

- Generacion de texto por continuacion de prefijo: el modelo completa secuencias a partir de un prompt, sin formato de chat nativo.
- Modelado de lenguaje en turco e ingles, con especial enfasis declarado en el turco.
- Capacidad de razonamiento y conocimiento general derivada del modelo base, sin garantias de alineacion ni de instruccion.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking): no disponible.
- Capacidades multilingues limitadas a los idiomas declarados (tr, en).

## Casos de uso

- Continuacion de texto en turco: el modelo puede emplearse para completar articulos, parrafos o documentos en turco, aprovechando su orientacion "Turkish-first" y su vocabulario adaptado a ese idioma.
- Generacion aumentada de datos sinteticos: util para producir corpus de texto en turco destinados a entrenar o evaluar otros modelos, siempre con revision posterior por el riesgo de alucinacion.
- Prototipado en GPU de consumo: gracias a sus ~6,4 GB de pesos en 4 bits, permite experimentar con un modelo de 9B en tarjetas como la RTX 4090 o la RTX 3090 sin necesidad de hardware de centro de datos.
- Investigacion sobre cuantizacion: sirve como caso de estudio para medir la degradacion de calidad de NF4 frente a bfloat16 en un modelo turco de 9B, comparando perplejidad y generaciones.
- Completado de codigo o texto tecnico en ingles: al declarar soporte de ingles, puede usarse como base para autocompletado en editores, aunque sin garantias de calidad en programacion.
- Fine-tuning posterior: al ser una base cuantizada, puede servir como punto de partida para adaptaciones con LoRA/QLoRA en tareas especificas en turco, reduciendo los requisitos de memoria del ajuste.
- Generacion de borradores y resumenes en pipelines internos: integrable mediante Transformers para tareas de continuacion por lotes, con validacion humana obligatoria en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~6,4 GB; con overhead de activaciones, KV cache y el runtime de bitsandbytes, se recomienda un minimo de 8-10 GB de VRAM.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso en una sola GPU de consumo.
- GPU de consumo: cabe en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), siempre con margen para el contexto.
- Opciones de despliegue: Transformers con accelerate y bitsandbytes (soporte oficial del repositorio); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este formato NF4 concreto y requeririan conversion o verificacion previa.
- Latencia y throughput: no disponibles; dependen de la GPU y del backend, y la decodificacion con bitsandbytes suele ser mas lenta que con pesos en bfloat16 o con kernels optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cagri-Bilge-9B-bnb-4bit | 9,03B | no disponible | bilge-community-1.0 | Hugging Face (repo no oficial) |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | bilge-community-1.0 | Hugging Face (repo oficial) |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos de ~8-9B) no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible. La diferencia principal frente al modelo base oficial es el formato de pesos y el tamano en disco, no la arquitectura ni los datos de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno; no dispone de plantilla de chat.
- Riesgo de alucinacion: la propia model card advierte de que el texto generado puede ser fluido pero contener informacion erronea o no fundamentada; es obligatoria la verificacion independiente.
- Cuantizacion no evaluada: el autor no ha realizado evaluacion de calidad ni benchmarks del efecto de NF4 sobre el modelo original; la degradacion es desconocida.
- Repositorio no oficial: no esta desarrollado, aprobado, probado ni soportado por TÜBİTAK ni por TÜBİTAK BİLGEM, segun se indica expresamente.
- Licencia restrictiva: la licencia bilge-community-1.0 exige revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso, modificacion o distribucion; las condiciones de uso comercial no se detallan en la informacion disponible.
- Cobertura idiomatica limitada: solo turco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto desconocido: no se especifica la longitud maxima de contexto, lo que impide planificar tareas de contexto largo.
- Dependencia de bitsandbytes y Transformers >= 5: requiere un stack de software concreto y GPU NVIDIA; el soporte en otros backends no esta confirmado.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/cgrnr/cagri-Bilge-9B-bnb-4bit
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Pagina de licencia Bilge: https://bilge.gov.tr/license
