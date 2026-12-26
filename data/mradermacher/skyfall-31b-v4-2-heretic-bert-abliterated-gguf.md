# mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Skyfall-31B-v4.2-Heretic-BERT-Abliterated, publicado por el usuario hf92739 y convertido y empaquetado por mradermacher. El modelo base es un transformer de 31.352.980.480 parametros (unos 31,35 miles de millones) orientado a generacion de texto conversacional en ingles, al que se ha aplicado una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) junto con un ajuste etiquetado como "Heretic" sobre datasets de comportamiento danino y no danino.

El interes practico de esta publicacion es que facilita el despliegue local del modelo en hardware de consumo mediante una bateria completa de cuantizaciones GGUF que van desde 11,8 GB (Q2_K) hasta 33,4 GB (Q8_0), ademas de una version con cuantizacion ponderada por imatrix en un repositorio hermano. Dado que el modelo base no se distribuye con pesos en safetensors accesibles publicamente en la informacion disponible, esta coleccion GGUF es la via principal para ejecutarlo con llama.cpp, Ollama o motores compatibles.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del repositorio; no se dispone de informacion sobre arquitectura interna, ventana de contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia y detalles internos no disponibles) |
| Parametros totales | 31.352.980.480 (31,35 B segun metadatos del Hub) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones ponderadas/imatrix en repositorio i1 |
| Idiomas soportados | Ingles (tag `en`; no se detallan otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato Hugging Face (`convert_type: hf`) |
| Pipeline | No disponible |
| Tamano del repositorio | 214,1 GB |
| Modelo base | `hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated` |
| Libreria declarada | `transformers` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de tratarse de un transformer de aproximadamente 31,35 mil millones de parametros. El nombre indica una variante "v4.2" de la serie Skyfall-31B y una modificacion "Heretic" con "BERT-Abliterated": la ablitation es una tecnica de edicion de pesos que proyecta fuera de los pesos las direcciones asociadas al rechazo de peticiones, con el objetivo de reducir los filtros de seguridad aprendidos durante el alineamiento. No se especifica si ademas se ha realizado un ajuste supervisado posterior ni que metodo exacto de ablacion se aplico.

Los metadatos de la model card listan cuatro conjuntos de datos asociados al modelo base: `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`, `heretic-org/Semantic-Harmless` y `heretic-org/Semantic-Harmful`. Se trata de pares de datasets de comportamiento danino y no danino tipicamente usados para entrenar o calibrar el rechazo/aceptacion de peticiones y para evaluar el grado de "abliteration". El repositorio que nos ocupa no entrena el modelo: solo genera cuantizaciones estaticas (Q2_K a Q8_0) con el flujo de conversion de mradermacher. No hay informacion sobre numero de tokens de entrenamiento, composicion del corpus base, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags `conversational` y `en`.
- Razonamiento y respuesta a instrucciones propias de un modelo ajustado para chat, aunque no se documentan capacidades especificas (codigo, matematicas, vision, etc.).
- Comportamiento alineado modificado: al estar "abliterated", el modelo tiende a no rechazar peticiones que un modelo alineado rechazaria; es util en escenarios de investigacion sobre seguridad y alineamiento.
- Posible soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles; otros idiomas no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como cambian las tasas de rechazo tras la ablacion de direcciones de seguridad, comparando respuestas con el modelo base alineado.
- Evaluacion de robustez de filtros: sirve como sujeto de pruebas en red-teaming y auditorias de moderacion, ya que su comportamiento "abliterated" permite observar salidas que normalmente se suprimen.
- Despliegue local de un LLM de 31B en hardware de consumo: las cuantizaciones Q4_K_S (18,0 GB) y Q4_K_M (19,1 GB) permiten ejecutar el modelo en GPU de 24 GB (por ejemplo, RTX 3090/4090) o en configuraciones mixtas CPU+GPU.
- Servidores de inferencia con llama.cpp u Ollama: al estar en GGUF, el modelo se integra directamente en estos motores para prototipos y pruebas de chatbots en ingles.
- Generacion de texto en entornos sin conexion: la cuantizacion Q2_K (11,8 GB) permite ejecutar el modelo en portatiles con 16 GB de VRAM o RAM unificada, a costa de calidad.
- Fine-tuning y destilacion de experimentos: como base de partida para estudios de comportamiento conversacional en ingles, aunque no se documentan capacidades especificas de codigo o matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ≈ 11,8 GB; Q3_K_S ≈ 13,8 GB; Q3_K_M ≈ 15,3 GB; Q3_K_L ≈ 16,5 GB; IQ4_XS ≈ 17,2 GB; Q4_K_S ≈ 18,0 GB; Q4_K_M ≈ 19,1 GB; Q5_K_S ≈ 21,8 GB; Q5_K_M ≈ 22,4 GB; Q6_K ≈ 25,8 GB; Q8_0 ≈ 33,4 GB. Hay que anadir KV cache y overhead del runtime (tipicamente varios GB segun contexto).
- GPU recomendadas: A100/H100 de 40-80 GB para Q6_K/Q8_0 y contextos largos; RTX 4090/3090 (24 GB) para Q4_K_S, Q4_K_M, Q5_K_S y Q5_K_M; tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q3_K_L o IQ4_XS con contexto reducido; Q2_K y Q3_K_S pueden caber en 12-16 GB con offloading parcial a CPU.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones Q2_K a Q5_K_M; con Q8_0 (33,4 GB) es necesaria una configuracion multi-GPU o slplit CPU/GPU con bastante RAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando GGUF), LM Studio, y motores compatibles con GGUF como llamafile; vLLM y TGI no procesan GGUF directamente, por lo que habria que usar los pesos originales en safetensors del modelo base si estuvieran disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de rendimiento ni datos de arquitectura de modelos comparables, por lo que no es posible construir una tabla comparativa fiable.

| Parametro | Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF | Alternativas |
|---|---|---|
| Parametros | 31,35 B | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formato | GGUF | no disponible |

## Limitaciones y advertencias

- El modelo esta "abliterated", lo que implica que sus filtros de seguridad se han reducido deliberadamente; puede generar contenido danino, ofensivo o inapropiado y no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinaciones: no hay datos de benchmarks de fidelidad ni de evaluacion de veracidad.
- Solo se declara ingles; otros idiomas no estan soportados de forma documentada.
- La licencia Apache 2.0 permitiria uso comercial, pero conviene verificar las condiciones de los datasets usados en el ajuste (algunos de ellos, como `mlabonne/harmful_behaviors`, pueden tener restricciones para uso comercial o para aplicaciones de produccion).
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; la model card recomienda Q4_K_S y Q4_K_M como equilibrio velocidad/calidad.
- No hay informacion sobre longitud de contexto, capacidades de tool calling ni detalles de arquitectura; no se deben asumir.
- La model card original es escueta y no ofrece garantias de calidad ni de soporte.
- El elevado tamano del repositorio (214,1 GB) implica costes de descarga y almacenamiento importantes si se descarga todo el conjunto de cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF
- Modelo base: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
