# icelord-rus/arrakis

## Resumen

Arrakis es una familia de modelos pequenos especializados en explicar entradas del journal de systemd: que ha ocurrido, cual es la causa probable y que hacer al respecto. La desarrolla el usuario icelord-rus como conjunto de fine-tunes orientados a un unico proposito, pensados para ejecutarse en la CPU del propio servidor cuyo journal leen, de modo que ninguna entrada del journal abandona la maquina. Se integran en el plugin Arrakis de TurboJedi (version 0.19 o superior), que envia las entradas alrededor de la seleccionada y muestra la respuesta.

La familia se compone de cuatro variantes nombradas por el tamano de servidor al que apuntan, no por su modelo base: XS (sobre Qwen3.5-0.8B), S (sobre Qwen3.5-2B), M (sobre Gemma 4 E2B) y L (sobre Gemma 4 E4B). Los pesos se distribuyen en formato GGUF para llama.cpp, con cuantizacion Q4_K_M y, en el caso de XS, tambien Q8_0. El repositorio ocupa 33,2 GB e incluye un `manifest.json` que describe para cada variante la URL, el sha256, el tamano, la memoria necesaria y la calificacion obtenida.

El interes actual reside en su enfoque de despliegue en el borde: modelos de menos de 8.000 millones de parametros, con requisitos de RAM desde 1,7 GB, capaces de dar diagnosticos operativos sobre logs reales sin enviar datos a la nube. La licencia es Apache 2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune LoRA de Qwen3.5 y Gemma 4) |
| Parametros totales | 7.463.013.674 (dato de safetensors del repo; las variantes individuales van desde 0,8B hasta 4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion de llama-server en `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (XS, S, M, L) y Q8_0 (XS) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Cada variante es un fine-tune LoRA de su modelo base (Qwen3.5-0.8B, Qwen3.5-2B, Gemma 4 E2B y Gemma 4 E4B respectivamente), entrenado con Unsloth durante dos epocas, fusionado y posteriormente cuantizado a Q4_K_M con llama.cpp. Los datos de entrenamiento consisten en 13.356 pares de episodios de journal, extraidos de varias maquinas (nodos Proxmox, servidores, un escritorio, placas SBC) y de logs publicos de Loghub, con los secretos eliminados y presentados en el mismo formato que envia el plugin. La mitad de los pares propios estan en ingles.

Las respuestas de entrenamiento provienen de un profesor (Gemma 4 26B-A4B) y pasaron un filtro: se descartaron las demasiado largas, las que contenian Markdown y las que nombraban una entrada ausente del episodio. Los nombres de hosts, usuarios, dominios y direcciones se sustituyeron por placeholders (`host1`, `user1`, `domain1.example`) de forma coherente entre peticion y respuesta, para que el modelo aprenda a tomar los nombres de las entradas y no los de las maquinas de entrenamiento. Una variante solo se publica si la calificacion del juez (Qwen3-30B-A3B-Instruct-2507) no es inferior a la de la version anterior.

## Capacidades

- Generacion de explicaciones de entradas de journal: que ha pasado, causa probable y accion recomendada.
- Diagnostico operativo sobre logs de systemd, con formato de peticion especifico del plugin.
- Respuesta en ruso e ingles, segun el idioma solicitado por el plugin o el locale del sistema.
- Manejo de peticiones de hasta 12.000 bytes de entradas de journal (presupuesto `budget = 12000`).
- Despliegue local en CPU mediante llama-server, sin salida de datos de la maquina.
- Integracion con el plugin Arrakis de TurboJedi a traves de una API compatible con `/v1/chat/completions`.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Diagnostico de fallos en servidores Proxmox: el modelo recibe las entradas alrededor de un error y devuelve la causa probable y los pasos a seguir, sin que el journal salga del nodo.
- Monitorizacion de servidores con poca RAM: la variante XS, con 1,7 GB de RAM libre y 0,81 GB de fichero, permite explicar entradas en maquinas de 2 GB donde no cabria un modelo mayor.
- Atencion de incidencias en produccion: la variante L, con calificacion 9,57 sobre 10 en causa y consejo, es adecuada cuando hay memoria abundante (9,7 GB libres) y se prioriza la calidad del diagnostico.
- Analisis de logs de escritorio y SBC: las variantes S y M cubren equipos de 4 y 8 GB respectivamente, con tiempos de primera palabra de 0,9 s y 0,5 s en un Xeon E5-2699 v3.
- Despliegue automatizado en flotas: el `manifest.json` y el script `arrakis.sh` de TurboJedi permiten elegir la variante segun la RAM de cada maquina y configurarla sin intervencion manual.
- Entornos con requisitos de privacidad: al ejecutarse en CPU local y no enviar el journal a ningun servicio externo, encaja en infraestructuras con restricciones de salida de datos.
- Analisis de logs publicos de Loghub: el entrenamiento incluye este corpus, por lo que el modelo puede aplicarse a tareas de analitica de logs sobre conjuntos similares.

## Benchmarks y rendimiento

Calificacion de causa y consejo (1 a 5 cada una) otorgada por el juez Qwen3-30B-A3B-Instruct-2507 sobre 300 episodios reservados, comparada con los modelos base sin fine-tune:

| Variante | Base | Calificacion | Base sin fine-tune | Memoria llama-server | RAM libre requerida | Tokens/s | Primera palabra |
|---|---|---|---|---|---|---|---|
| arrakis-xs | Qwen3.5-0.8B | 9,10 | 3,56 | 1262 MB | 1,7 GB | 42 | 0,5 s |
| arrakis-s | Qwen3.5-2B | 9,35 | 5,18 | 2291 MB | 3,0 GB | 33 | 0,9 s |
| arrakis-m | Gemma 4 E2B | 9,36 | 7,79 | 4451 MB | 5,8 GB | 26 | 0,5 s |
| arrakis-l | Gemma 4 E4B | 9,57 | 8,94 | 7428 MB | 9,7 GB | 15 | 1,5 s |

Calificaciones por idioma (300 episodios en cada uno): L 9,61 en ingles y 9,55 en ruso; M 9,51 y 9,29; S 9,23 y 9,40; XS 9,13 y 9,08. En Q8_0, XS obtiene 8,87 frente a 8,65 en Q4_K_M, con un 8 % de datos inventados frente a un 12 %.

Tiempos en un Intel i3-6100U de 2 nucleos: una peticion de 39 entradas (12 KB) tardo 97 s con XS, 162 s con S y 105 s con M; una sola entrada, 7, 12 y 13 s respectivamente.

## Requisitos de hardware

- VRAM: no aplica, el diseno es para inferencia en CPU; la memoria indicada es RAM del sistema.
- RAM requerida por variante (llama-server a `-c 8192`): XS 1,7 GB libres, S 3,0 GB, M 5,8 GB, L 9,7 GB.
- GPU: no se documenta uso de GPU; el rendimiento medido es en CPU (Xeon E5-2699 v3 de 16 hilos con AVX2).
- Consumer GPU: no disponible; el modelo esta pensado para CPU.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja --cache-ram 0` y `--chat-template-kwargs '{"enable_thinking":false}'`; integracion con el plugin Arrakis de TurboJedi.
- Latencia: primera palabra entre 0,5 s y 1,5 s segun variante; throughput de 15 a 42 tokens/s en el hardware de referencia.
- Seleccion por CPU y RAM: 8 hilos o mas con 10 GB o mas, L (o S para un tercio de la memoria); 8 hilos o mas con 3-10 GB, S; 2-4 hilos con 6 GB o mas, M; cualquier CPU con 2-3 GB, XS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calificacion (causa y consejo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arrakis-l | Gemma 4 E4B fine-tune | 8192 | 9,57 | Apache 2.0 | GGUF en Hugging Face |
| arrakis-s | Qwen3.5-2B fine-tune | 8192 | 9,35 | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B (base) | 4B | no disponible | 8,94 | licencia de Gemma 4 | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 5,18 | Apache 2.0 | Hugging Face |

No se dispone de comparacion con otros modelos especializados en explicacion de logs de systemd en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenados exclusivamente sobre la peticion del plugin Arrakis tal como es (instrucciones, formato de entradas, hasta 12.000 bytes); otro prompt u otro formato obtiene resultados inferiores.
- Solo ruso e ingles, ambos medidos; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion: la variante XS en Q4_K_M inventa datos en un 12 % de los casos, y en Q8_0 en un 8 %.
- La variante XS pierde calidad al cuantizarse a 4 bits (8,65 frente a 8,87 en Q8_0).
- En CPU con pocos nucleos, la lectura de peticiones largas domina el tiempo de respuesta (hasta 162 s para 12 KB en un i3-6100U con la variante S).
- La calificacion se obtiene con un juez automatico (Qwen3-30B-A3B-Instruct-2507), no con evaluacion humana.
- Entrenados en parte sobre Loghub (CC BY 4.0), lo que exige atribucion segun la cita incluida en la model card.
- La licencia Apache 2.0 se hereda de los modelos base; deben respetarse tambien las condiciones de Qwen3.5 y Gemma 4.
- No se documentan capacidades de tool calling, agentes ni vision; el uso esta acotado al diagnostico de journals.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icelord-rus/arrakis
- Repositorio TurboJedi: https://github.com/cyanide-burnout/TurboJedi
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Loghub: https://github.com/logpai/loghub
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
