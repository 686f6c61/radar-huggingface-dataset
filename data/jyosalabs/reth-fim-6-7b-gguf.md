# jyosalabs/Reth-FIM-6.7B-GGUF

## Resumen

Reth-FIM 6.7B GGUF es la version cuantizada en formato GGUF de Reth-FIM 6.7B, un modelo de autocompletado de codigo especializado en rellenado de huecos (fill-in-the-middle, FIM) para el repositorio Rust de reth, el cliente de Ethereum desarrollado por Paradigm. Lo publica jyosalabs y se construye a partir de DeepSeek-Coder-6.7B-base, sobre el que se aplico un adaptador LoRA (paso 4500) que posteriormente se fusiono con la base en bf16, se convirtio con llama.cpp y se cuantizo en dos variantes: Q4_K_M y Q8_0.

El modelo resuelve un problema muy concreto: la autocompletacion en el editor dentro de una base de codigo Rust especifica, donde un modelo generalista rinde peor por falta de familiaridad con las APIs, crates y convenciones de reth. Con 6.740.512.768 parametros, ventana de contexto de 4096 tokens en los ejemplos de despliegue y licencia DeepSeek Model License, esta pensado para ejecutarse localmente en portatiles y estaciones de trabajo mediante llama.cpp u Ollama, no como modelo de chat ni de instrucciones.

Su relevancia actual radica en que demuestra que un ajuste fino pequeno y especifico de repositorio puede triplicar la tasa de coincidencia exacta frente a la base sin ajustar (26,0% frente a 9,8%) manteniendo el coste de inferencia de un modelo de 6,7B cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base DeepSeek-Coder-6.7B-base) |
| Parametros totales | 6.740.512.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en llama-server y Ollama) |
| Tipos de cuantizacion | Q4_K_M (4,08 GB) y Q8_0 (7,16 GB) |
| Idiomas soportados | en (ingles; el codigo fuente es Rust) |
| Licencia | DeepSeek Model License (license: other) |
| Formato de pesos | GGUF |
| Tamano del repo | 11,2 GB |
| Modelo base | jyosalabs/Reth-FIM-6.7B y deepseek-ai/deepseek-coder-6.7b-base |
| Libreria | gguf (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de DeepSeek-Coder-6.7B-base, con 6.740.512.768 parametros. Sobre esa base se entreno un adaptador LoRA (se cita el paso 4500) especializado en tareas de fill-in-the-middle sobre el codigo Rust de reth. El adaptador se fusiono con la base en bf16, se convirtio a GGUF con llama.cpp (commit `603610e`) y se cuantizo en Q4_K_M y Q8_0. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica destacable es el uso del formato de prompt FIM prefix-suffix-middle (PSM) con los tokens de control propios de DeepSeek-Coder: `fim_begin` (id 32016), `fim_hole` (id 32015) y `fim_end` (id 32017). El modelo recibe prefijo y sufijo y genera el fragmento intermedio hasta un token EOS o centinela FIM. En la evaluacion se verifico que llama.cpp tokeniza las 888 muestras de forma identica al tokenizador de Hugging Face para ambos ficheros GGUF.

## Capacidades

- Rellenado de huecos (FIM) en codigo Rust, en formato prefix-suffix-middle.
- Autocompletado de lineas y bloques dentro de funciones y modulos del repositorio reth.
- Generacion de texto de codigo condicionada por contexto anterior y posterior al cursor.
- Soporte de tokens FIM nativos de DeepSeek-Coder, con parada limpia en EOS y sin fuga de marcadores FIM en Ollama.
- Capacidad de insercion (`insert`) reconocida por Ollama 0.40.22.
- No es un modelo de chat ni de instrucciones: no soporta tool calling, agentes, razonamiento multi-paso ni vision.
- Capacidades multilingues: solo ingles declarado; el dominio de codigo es Rust y el repositorio reth.

## Casos de uso

- Autocompletado en el editor para desarrolladores de reth: el modelo recibe el codigo antes y despues del cursor en formato PSM y devuelve el fragmento intermedio, aprovechando que fue ajustado sobre las APIs y crates concretos de reth.
- Asistente de insercion en IDE mediante Ollama: con el Modelfile proporcionado, el cliente envia `prompt` (codigo previo) y `suffix` (codigo posterior) y el template inserta los tokens FIM, sin necesidad de modo raw.
- Servidor de completado local con llama-server: despliegue en un puerto local con 16 slots paralelos y contexto de 4096 tokens para servir peticiones de autocompletado a un equipo de desarrollo.
- Generacion de tests o bloques repetitivos dentro de ficheros Rust existentes: al conocer el sufijo, el modelo completa funciones y estructuras coherentes con el resto del fichero.
- Evaluacion de pipelines de cuantizacion: los ficheros Q4_K_M y Q8_0 permiten comparar el impacto de la cuantizacion frente al bf16 fusionado con una metrica reproducible (exact match y edit similarity).
- Prototipado de herramientas FIM sobre llama.cpp: sirve como referencia para integrar tokens de control FIM y paradas personalizadas en clientes propios.
- Ejecucion en portatil para autocompletado sin conexion: la variante Q4_K_M de 4,08 GB cabe en equipos con memoria modesta y ofrece el mejor compromiso tamano/calidad segun la model card.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto retenido de 888 muestras de reth (26 ficheros nunca vistos en entrenamiento), decodificacion greedy, maximo 256 tokens nuevos. Exact match y edit similarity son comparaciones de cadenas contra el fragmento real, no pass@1.

| Build | Exact match | Edit similarity | EM vs. bf16 fusionado (IC 95%) |
|---|---|---|---|
| DeepSeek-Coder-6.7B-base (sin ajuste) | 9,8% | 34,7% | — |
| Adaptador sobre base de 4 bits (headline) | 26,0% | 62,2% | — |
| bf16 fusionado | 25,7% | 62,1% | referencia |
| Q8_0 | 25,6% | 62,2% | −0,1 pts [−0,6, +0,2] |
| Q4_K_M | 25,8% | 62,7% | +0,1 pts [−0,7, +1,0] |

Las filas GGUF se sirvieron con llama-server (16 slots paralelos), por lo que difieren del bf16 tanto por motor como por cuantizacion; el batching en slots paralelos no es reproducible bit a bit entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para Q4_K_M y 7,2 GB para Q8_0, mas el overhead de contexto (4096 tokens) y del servidor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para Q4_K_M (por ejemplo RTX 3060, RTX 4060, RTX 4090); para Q8_0 se recomienda 8-12 GB. En entornos de servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, Q4_K_M en tarjetas de 8 GB y Q8_0 en tarjetas de 8-12 GB; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama 0.40.22 (probado con Q4_K_M). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que llama-server se ejecuto con 16 slots paralelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM en reth (EM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reth-FIM 6.7B GGUF (Q4_K_M) | 6,74B | 4096 | 25,8% | DeepSeek Model License | Hugging Face, GGUF |
| DeepSeek-Coder-6.7B-base | 6,74B | no disponible | 9,8% | DeepSeek Model License | Hugging Face |
| Reth-FIM 6.7B (bf16 fusionado) | 6,74B | no disponible | 25,7% | DeepSeek Model License | Hugging Face |
| Adaptador Reth-FIM 6.7B sobre base 4 bits | 6,74B | no disponible | 26,0% | DeepSeek Model License | Hugging Face |

No se dispone de datos de otros modelos FIM de codigo (por ejemplo, variantes de CodeLlama o StarCoder) en la informacion proporcionada para una comparativa fuera de la familia DeepSeek-Coder.

## Limitaciones y advertencias

- Entrenado solo en Rust y en un unico repositorio (reth): el rendimiento sera peor en otros repositorios y lenguajes, y las sugerencias pueden incluir nombres de crates y APIs especificos de reth.
- Solo se evaluo con decodificacion greedy; el muestreo no fue evaluado. Para resultados reproducibles se recomienda temperatura 0.
- Es un modelo exclusivamente FIM: no es de chat ni de instrucciones, y hereda los sesgos y limitaciones de DeepSeek-Coder-6.7B-base.
- Riesgo de alucinacion en APIs y firmas de funciones no presentes en el contexto, especialmente fuera de reth.
- Restricciones de licencia: se distribuye bajo la DeepSeek Model License (`license: other`); es necesario revisar los terminos para uso comercial.
- El contexto de los ejemplos de despliegue es de 4096 tokens; no se documenta una ventana mayor.
- El batching en slots paralelos de llama-server no es reproducible bit a bit entre ejecuciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/jyosalabs/Reth-FIM-6.7B-GGUF
- Modelo base con adaptador y model card completa: https://huggingface.co/jyosalabs/Reth-FIM-6.7B
- DeepSeek-Coder-6.7B-base: https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-base
- Licencia DeepSeek Model License: https://github.com/deepseek-ai/DeepSeek-Coder/blob/main/LICENSE-MODEL
- Repositorio reth: https://github.com/paradigmxyz/reth
- Web de Jyosa Labs: https://jyosalabs.ai/
