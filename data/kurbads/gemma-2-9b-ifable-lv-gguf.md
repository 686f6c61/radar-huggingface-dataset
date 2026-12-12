# kurbads/Gemma-2-9B-ifable-LV-GGUF

## Resumen

Gemma-2-9B-ifable-LV es un ajuste fino (fine-tune) del modelo ifable/gemma-2-Ifable-9B, a su vez derivado de la familia Gemma 2 de Google. El autor del repositorio, kurbads, ha publicado exclusivamente las versiones cuantizadas en formato GGUF de un fine-tune orientado a mejorar la calidad del modelo en leton (latvian). El objetivo declarado es que el modelo hable un leton "impecable", partiendo de un modelo base descrito como "best in its class for creative writing".

El repositorio contiene cuatro cuantizaciones GGUF (Q3_K_M, IQ4_XS, Q4_K_M y Q5_K_M) pensadas para ejecucion local en dispositivos de consumo: telefonos de gama alta, tablets y portatiles con 16 GB de RAM. La propuesta es privacidad total (sin cloud, sin cuotas, sin envio de datos a terceros) y funcionamiento offline.

El modelo tiene 9.241.705.984 parametros (aproximadamente 9.2B) y hereda la arquitectura transformer decoder-only de Gemma 2. Es relevante para quienes necesitan un modelo de generacion de texto en leton ejecutable en hardware modesto, aunque la informacion publicada sobre el fine-tune concreto (datos de entrenamiento, licencia, benchmarks) es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2) |
| Parametros totales | 9.241.705.984 (~9.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (GGUF, via llama.cpp) |
| Idiomas soportados | Leton (objetivo del fine-tune); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF unicamente (no se publican safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de ifable/gemma-2-Ifable-9B, que a su vez parte de Gemma 2 9B de Google. La arquitectura, por tanto, es la de Gemma 2: un transformer decoder-only con atencion por ventanas alternada y atencion global, normalizacion RMSNorm y activacion GeGLU, segun el diseno original de la familia. No se detalla en la model card ninguna modificacion estructural respecto al base.

El fine-tune se ha realizado sobre "un dataset curado en lengua letona" para mejorar la fluidez y correccion en ese idioma. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documenta el proceso de cuantizacion mas alla de indicar que se uso la libreria llama_cpp. La informacion tecnica sobre el entrenamiento es, por tanto, escasa y debe tratarse con cautela.

## Capacidades

- Generacion de texto en leton con calidad mejorada respecto al modelo base, segun el autor.
- Escritura creativa, dado que el modelo base se presenta como destacado en esta tarea.
- Resumen de textos (etiqueta "Summarization").
- Respuesta a preguntas (etiqueta "Question Answering").
- Conversacion multi-turno (etiqueta "Conversational").
- Ejecucion completamente local y offline en dispositivos de consumo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistencia de escritura en leton: el modelo puede redactar y pulir textos creativos y profesionales en leton, aprovechando el fine-tune especifico sobre ese idioma y su orientacion a la escritura creativa.
- Resumen de documentos en leton: adecuado para condensar articulos, informes o correos en leton, gracias a la tarea de summarization para la que el modelo esta etiquetado.
- Atencion al cliente en leton: puede gestionar conversaciones multi-turno en leton de forma local, sin enviar datos del cliente a servidores externos, lo que resulta util en entornos con requisitos de privacidad.
- Procesamiento de documentos sensibles en local: al ejecutarse offline en portatiles y telefonos, permite resumir o consultar informacion confidencial sin salir del dispositivo.
- Prototipado rapido en entornos con recursos limitados: las cuantizaciones Q3_K_M e IQ4_XS permiten probar el modelo en telefonos de gama alta o portatiles de gama media sin GPU dedicada.
- Educacion y practica de leton: puede servir como herramienta de generacion de ejercicios, preguntas y respuestas o textos de practica en leton para estudiantes.
- Despliegue en aplicaciones moviles offline: integrable mediante PocketPal u otros clientes GGUF para ofrecer chat sin conexion en iOS y Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion:
  - Q3_K_M: 4.4 GB (recomendado para moviles de gama alta y tablets).
  - IQ4_XS: 4.9 GB (recomendado para portatiles de gama media con 16 GB de RAM, preferiblemente con GPU).
  - Q4_K_M: 5.3 GB (mejor equilibrio velocidad/calidad; portatiles de gama alta con 16 GB de RAM y GPU).
  - Q5_K_M: 6.2 GB (calidad muy buena; requiere 16 GB de RAM y 8 GB de GPU).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona GPU de 8 GB para Q5_K_M. No hay datos sobre A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM para las cuantizaciones mas altas; las mas bajas pueden ejecutarse en CPU o en moviles.
- Opciones de despliegue: llama.cpp, Ollama, KoboldCpp, text-generation-webui, PocketPal (movil). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-2-9B-ifable-LV (este) | ~9.2B | no disponible | no disponible | GGUF | Fine-tune en leton, solo cuantizaciones |
| ifable/gemma-2-Ifable-9B (base) | ~9.2B | no disponible | no disponible | no disponible | Modelo base del fine-tune |
| Gemma 2 9B (Google) | ~9.2B | no disponible | Gemma Terms of Use | safetensors, GGUF | Modelo original de la familia |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; antes de un uso comercial debe verificarse la licencia del modelo base (Gemma 2) y del fine-tune intermedio (ifable/gemma-2-Ifable-9B).
- El fine-tune esta orientado al leton; el rendimiento en castellano u otros idiomas no esta documentado y podria degradarse respecto al modelo base.
- Las cuantizaciones bajas (Q3_K_M) introducen "perdida sustancial de calidad" segun el propio autor.
- No hay datos publicados de benchmarks, evaluaciones de sesgo ni tasas de alucinacion.
- No se documenta la longitud de contexto del fine-tune; conviene asumir la del modelo base Gemma 2 y verificar antes de usos con contextos largos.
- El repositorio solo contiene pesos GGUF; no se ofrecen safetensors para reentrenamiento o ajuste adicional.
- Riesgo de alucinacion inherente a los modelos de ~9B, especialmente en tareas factuales sin verificacion.
- No hay informacion sobre el dataset de fine-tune, lo que dificulta evaluar sesgos o contaminacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurbads/Gemma-2-9B-ifable-LV-GGUF
- Modelo base: https://huggingface.co/ifable/gemma-2-Ifable-9B
- PocketPal: https://pocketpal.dev/
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- Ollama: https://github.com/ollama/ollama
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
