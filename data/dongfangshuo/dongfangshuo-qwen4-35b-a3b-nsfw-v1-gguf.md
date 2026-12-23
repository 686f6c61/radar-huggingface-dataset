# dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF es un conjunto de cuantizaciones GGUF y NVFP4 de un modelo derivado de Qwen4-35B-A3B, un transformer MoE multimodal (texto e imagen) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. Lo publica el usuario dongfangshuo y esta afinado especificamente para escritura creativa y roleplay en chino simplificado con contenido para adultos, sin censura.

El modelo parte de una cadena de derivados: Qwen/Qwen4-35B-A3B como base, OpenUncensored/Qwen4-35B-A3B-Uncensored, Gryphe/Qwen4-35B-A3B-StyleTune y finalmente el ajuste NSFW del propio autor. El repositorio no contiene pesos BF16 completos, sino las versiones cuantizadas (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, NVFP4) junto con el proyector de vision mmproj-BF16 y la matriz de importancia imatrix.dat. Su relevancia radica en que ofrece una via de despliegue local en llama.cpp y Basalt para un MoE de 35B con vision, con cuantizaciones calibradas en chino y proteccion de capas criticas.

La model card advierte de forma explicita de que el ajuste es solo en chino: la generacion creativa en ingles degrada notablemente respecto al modelo base, y recomienda alternativas como Qwen4-35B-A3B-Uncensored-Abliterated o Gryphe/Qwen4-35B-A3B-StyleTune para ese caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), familia Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiquetado comercial como 35B-A3B |
| Parametros activos | A3B segun la nomenclatura del modelo; cifra exacta no disponible |
| Longitud de contexto | Hasta 256K segun la model card; el autor recomienda 64K como rango mas estable y 64K-128K como configuracion de trabajo |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix en chino y proteccion de capas criticas), NVFP4 W4A4 gs16, BF16 en el repositorio principal |
| Idiomas soportados | Chino simplificado (zh) como idioma de ajuste; el autor indica que el ingles cotidiano y el codigo siguen funcionando pero sin mejora |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Basalt), NVFP4 (vLLM en Blackwell), safetensors BF16 en el repositorio principal |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos con capacidad multimodal de entrada (pipeline image-text-to-text), con un codificador de vision BF16 independiente que se distribuye como mmproj-BF16.gguf (0,84 GiB). El repositorio incluye tambien un archivo de matriz de importancia (imatrix.dat, 0,36 GiB) generado con datos de literatura china y uso general, empleado para calibrar las cuantizaciones GGUF y proteger las capas mas sensibles.

El entrenamiento del ajuste final se realizo sobre la cadena de modelos base indicada (Qwen4-35B-A3B, la variante Uncensored de OpenUncensored y la StyleTune de Gryphe), con una especializacion declarada en novela adulta en chino simplificado, roleplay estilo taverna y partidas de rol. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si documenta el uso de etiquetas think con un modo de razonamiento de nivel bajo y un presupuesto recomendado de 1024 tokens, que el autor indica que no debe desactivarse.

## Capacidades

- Generacion de texto en chino simplificado con estilos literarios y narrativos; la model card reporta salidas estables de 4.000 a 12.000 caracteres por respuesta y hasta cerca de 20.000 con un esquema detallado.
- Escritura creativa para adultos sin censura y roleplay conversacional multi-turno.
- Partidas de rol con multiples personajes y barras de estado complejas, siempre que los personajes esten definidos previamente.
- Entrada de imagenes mediante el proyector de vision BF16 (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, con nivel bajo y presupuesto de 1024 tokens recomendados por el autor.
- Conversacion general, generacion de codigo y traduccion ingles-chino en nivel funcional, aunque sin mejoras respecto al modelo base.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- El multilingue esta limitado en la practica al chino para tareas creativas; el ingles creativo degrada de forma apreciable.

## Casos de uso

- Escritura de novela adulta en chino por capitulos: con la configuracion recomendada (temperatura 0,72, top_p 0,92, repetition_penalty 1,03, max_tokens entre 4.096 y 16.384) el modelo mantiene coherencia narrativa en salidas de 4.000 a 12.000 caracteres, lo que permite generar capitulos completos en una sola pasada.
- Roleplay conversacional en SillyTavern: el ajuste esta orientado a este escenario, con parametros de muestreo documentados y una ventana de contexto estable de hasta 64K tokens para conservar el historial de la conversacion.
- Partidas de rol con barras de estado: la model card indica que soporta escenas con varios personajes y fichas de estado complejas si se definen bien los personajes, usando max_tokens de 8.192.
- Asistente de conversacion en chino para comunidades de escritura: el modelo puede revisar y continuar textos, proponer giros argumentales o desarrollar esquemas de capitulos largos con presupuesto de razonamiento de 1.536 tokens.
- Traduccion y respuesta cotidiana ingles-chino: el autor confirma que la traduccion y las preguntas generales en ingles siguen funcionando, por lo que sirve como asistente bilingue de proposito general en ese par de idiomas.
- Generacion de codigo y JSON: con temperatura reducida a 0,0-0,4 el modelo produce codigo y estructuras JSON utilizables, aunque sin ventajas sobre el modelo base.
- Analisis de imagenes en contexto creativo: gracias al proyector mmproj-BF16, puede describir o incorporar imagenes en una narracion o en una ficha de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas del autor: mejora de estilo frente al Qwen4-35B-A3B original, inferioridad frente a Flash-Next NSFW en iniciativa para escribir contenido explicito, y mayor calidad en chat cotidiano y dirty talk que versiones anteriores.

## Requisitos de hardware

- Q3_K_M (37,1 GiB): pensado para llama.cpp con los parametros PLE (prompt lookup embeddings) en CPU; el autor lo marca como pendiente de medicion.
- Q4_K_M (41,3 GiB): version recomendada; el autor la ha probado en Basalt v0.10 con 32 GB de VRAM y PLE descargado a CPU; en llama.cpp requiere la opcion -ot para mover PLE a CPU.
- Q5_K_M (44,6 GiB) y Q6_K (48,1 GiB): requieren entornos de alta VRAM o memoria del sistema; pendientes de medicion.
- Q8_0 (55,9 GiB): requiere 64 GB o mas de VRAM o memoria; pendiente de medicion.
- NVFP4 (67,4 GB en 6+1 shards): orientado a GPU RTX 50 (Blackwell) con vLLM; pendiente de medicion.
- BF16 completo (~106,5 GiB en 33 shards): para Transformers, vLLM o reentrenamiento; no cabe en GPU de consumo.
- Proyector de vision mmproj-BF16: 0,84 GiB adicionales si se usa la entrada de imagen.
- Motores de despliegue mencionados: llama.cpp, Basalt v0.10 y vLLM (para NVFP4). No se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que con 32 GB de VRAM las sesiones largas concurrentes deben limitarse a 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF | ~56,4B totales (etiqueta 35B-A3B) | Hasta 256K; 64K recomendado | NSFW en chino, roleplay y novela | Apache 2.0 | GGUF y NVFP4 en este repo; BF16 en el repo principal |
| Gryphe/Qwen4-35B-A3B-StyleTune | No disponible | No disponible | Ajuste de estilo general | No disponible | Modelo base de este ajuste |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Sin censura, multilingue | No disponible | Modelo base de este ajuste |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | Modelo base multimodal | No disponible | Repositorio oficial de Qwen |
| Qwen4-35B-A3B-Uncensored-Abliterated-GGUF | No disponible | No disponible | Sin censura, recomendado por el autor para ingles | No disponible | GGUF publicado por dongfangshuo |

## Limitaciones y advertencias

- El ajuste es exclusivamente en chino simplificado: la escritura creativa y el roleplay en ingles degradan respecto al modelo base, con aparicion de caracteres chinos, repeticiones y cortes prematuros.
- Contenido para adultos sin censura: el modelo esta marcado como not-for-all-audiences y puede generar material explicito; no es apto para productos dirigidos al publico general.
- Riesgo de alucinacion en contextos largos: por encima de 64K tokens el autor advierte de errores en cifras concretas y contrasenas; recomienda no superar 256K y anotar los datos precisos en la barra de estado.
- El razonamiento no debe desactivarse ni ampliarse demasiado: el autor indica que desactivar las etiquetas think o dar un presupuesto excesivo provoca fragmentacion de frases.
- repetition_penalty no debe superar 1,05 (recomendado 1,03): valores superiores eliminan puntuacion, alteran nombres propios y degradan la coherencia.
- No se recomienda para partidas de rol, pese a soportarlas de forma basica.
- La licencia declarada es Apache 2.0, pero el uso comercial de contenido generado para adultos puede estar sujeto a normativa adicional segun la jurisdiccion; no se detallan restricciones adicionales en la informacion disponible.
- Los parametros totales reales de los pesos (56,4B) no coinciden con la etiqueta comercial 35B-A3B; conviene verificar el conteo exacto de parametros activos antes de dimensionar el despliegue.
- No hay datos de benchmarks ni de latencia, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- Repositorio principal con BF16 y LoRA: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- Version NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/tree/main/nvfp4
- Alternativa recomendada para ingles: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo base StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
