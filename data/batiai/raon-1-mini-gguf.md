# batiai/Raon-1-mini-GGUF

## Resumen

Raon-1 mini es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado desde cero por KRAFTON AI, con 28.800 millones de parametros totales y 4.300 millones de parametros activos por token. Esta orientado a conversacion en coreano y a tareas agenticas, incluyendo razonamiento explicito y uso de herramientas. El repositorio que nos ocupa, `batiai/Raon-1-mini-GGUF`, no es el modelo original, sino una cuantizacion IQ3_XXS de 12,3 GiB calibrada con imatrix a partir de los pesos BF16 oficiales, pensada para ejecutarse en equipos con 24 GB de memoria unificada o GPU de gama alta.

La relevancia de esta ficha radica en dos factores tecnicos. Primero, el checkpoint oficial de Raon-1 mini incorpora vectores de direccionamiento del esfuerzo de razonamiento (`blk.{12,14,16,18,20}.ffn_effort_steer`) que permiten ajustar por peticion cuanto "piensa" el modelo, con niveles `none`, `low`, `medium`, `high`, `xhigh` y `max`. Segundo, esta cuantizacion demuestra que dicha funcionalidad sobrevive a la compresion a 3 bits, algo poco habitual en modelos MoE pequenos.

El modelo base se distribuye bajo licencia Apache 2.0, soporta coreano e ingles, y requiere una bifurcacion especifica de llama.cpp (la de KRAFTON) porque la version principal aun no reconoce esos tensores de control. No esta disponible en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 28.783.231.402 (28,8 B) |
| Parametros activos | 4,3 B (A4.3B) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de llama-server con `-c 32768`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | IQ3_XXS (esta repo, 12,3 GiB); IQ4_XS a Q8_0 en el repo oficial |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); original en safetensors BF16 |

## Arquitectura y entrenamiento

Raon-1 mini es un transformer con capas de mezcla de expertos, con 28,8 B de parametros totales y 4,3 B activos por token, entrenado desde cero por KRAFTON AI. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui. Si se indica que el modelo fue entrenado con enfasis en conversacion coreana y habilidades agenticas.

La innovacion tecnica mas destacable son los vectores de esfuerzo de razonamiento incrustados en las capas 12, 14, 16, 18 y 20 (`ffn_effort_steer`), que permiten modular la longitud del razonamiento por peticion. Ademas, el modelo tiene una particularidad estructural relevante para el despliegue: solo 7 de sus 25 capas mantienen cache KV, con aproximadamente 8 KiB por token, de modo que los contextos largos anaden muy poca memoria. Las proyecciones descendentes de los expertos tienen una longitud de fila de 1088, que no es multiplo de 256, por lo que llama.cpp las almacena como IQ4_NL (4,5 GiB) con independencia del nivel de 2-3 bits elegido; esto limita el tamano minimo alcanzable de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con calidad medida del 68,9 % de caracteres Hangul en generacion greedy y 69,2 % a temperatura 0,7, sin fugas de plantilla ni caracteres Han o kana espurios.
- Razonamiento explicito con control de esfuerzo por peticion: niveles `none`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`.
- Razonamiento aritmetico basico verificado (17 × 23 = 391).
- Function calling y uso de herramientas: se comprobo el parseo de una llamada `get_weather({"city":"부산"})` conservando el argumento en coreano.
- Capacidades agenticas y razonamiento multi-paso, segun la orientacion declarada del modelo.
- Soporte de plantilla Jinja (`--jinja`) para formateo de conversaciones y herramientas.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo mantiene conversaciones multi-turno con contexto de hasta 32.768 tokens y, gracias a que solo 7 capas conservan cache KV, el coste de memoria por token adicional es muy bajo (unos 8 KiB), lo que abarata las sesiones largas.
- Agente con uso de herramientas en produccion: el soporte de function calling con argumentos en coreano permite integrarlo en flujos que consultan APIs internas, como reservas o soporte tecnico, sin traduccion intermedia.
- Razonamiento con coste controlado: el ajuste `reasoning_effort` por peticion permite usar `low` para consultas simples y `max` para problemas complejos, optimizando latencia y tokens generados en un mismo despliegue.
- Ejecucion local en Mac de 24 GB: la cuantizacion IQ3_XXS de 12,3 GiB cabe comodamente en un equipo Apple Silicon con 24 GB de memoria unificada, habilitando asistentes on-device sin conexion (el caso de uso declarado es BatiFlow).
- Procesamiento de documentacion bilingue coreano-ingles: el modelo puede resumir, traducir y extraer informacion de documentos en ambos idiomas dentro de su ventana de contexto.
- Evaluacion e investigacion de tecnicas de direccionamiento: los vectores de esfuerzo permiten experimentar con control dinamico del razonamiento en entornos de investigacion, comparando longitudes de pensamiento medias (1.622 caracteres en `low` frente a 7.438 en `max`).
- Despliegue en GPU de gama alta con llama.cpp: con un rendimiento medido de 200,3 tok/s en generacion (tg128) sobre RTX 6000 Ada, es viable para servicios interactivos de baja latencia.

## Benchmarks y rendimiento

La model card de esta cuantizacion no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye una comprobacion de release propia, que se reproduce a continuacion:

| Comprobacion | Resultado |
|---|---|
| Carga y velocidad (tg128, RTX 6000 Ada) | 200,3 tok/s |
| Firma BatiAI (`general.author`) | Correcta |
| Coreano, greedy / t=0,7 | 68,9 % / 69,2 % Hangul; 0 Han, 0 kana, sin fugas de plantilla |
| Aritmetica 17 × 23 | 391 (correcto) |
| Llamada a herramienta | `get_weather({"city":"부산"})` parseada, argumento coreano preservado |

Longitud media de pensamiento segun `reasoning_effort` (temperatura 0, tres acertijos en coreano):

| `reasoning_effort` | Pensamiento medio (caracteres) | Respuestas correctas |
|---|---:|---|
| `none` | 0 | razonamiento desactivado |
| `low` | 1.622 | 3/3 |
| `high` (por defecto) | 4.655 | 3/3 |
| `max` | 7.438 | 3/3 |

Para puntuaciones de calidad reales, la model card remite a la del modelo original. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,3 GiB para los pesos en IQ3_XXS, mas cache KV reducida (solo 7 de 25 capas, unos 8 KiB por token) y overhead de llama.cpp.
- Cabe en Mac con 24 GB de memoria unificada de forma comoda; en Mac de 16 GB solo con el limite de memoria GPU elevado, y el autor indica que no se ha medido en ese escenario.
- GPU recomendadas: RTX 6000 Ada (medida real, 200,3 tok/s en tg128), A100, H100 y RTX 4090 por encima del umbral de memoria.
- Opciones de despliegue: llama.cpp mediante la bifurcacion de KRAFTON (`-b raon-1-mini`), que es obligatoria para cargar cualquier GGUF de release, incluido el oficial. La version principal de llama.cpp solo soporta el checkpoint de preview. No disponible en Ollama porque su motor no soporta esta arquitectura.
- Parametros de muestreo recomendados por KRAFTON: temperatura 1,0, top_p 0,95, top_k 20, con `presence_penalty` 1,5 en su configuracion de generacion.
- Latencia y throughput: 200,3 tok/s medidos en RTX 6000 Ada; no hay datos de latencia en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1 mini (esta cuantizacion) | 28,8 B | 4,3 B | 32.768 (configurado) | Apache 2.0 | GGUF IQ3_XXS en este repo; GGUF oficial IQ4_XS–Q8_0 |
| Raon-1 mini (oficial) | 28,8 B | 4,3 B | no disponible | Apache 2.0 | Safetensors BF16 y GGUF oficial |
| DNA3.1-27B (BatiAI) | 27 B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Gravity-30BA5B-RL (BatiAI) | 30 B | 5 B | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Requiere la bifurcacion de llama.cpp de KRAFTON; la version principal no carga los GGUF de release. Si se usa un build que ignora los tensores de esfuerzo, el modelo se comporta siempre como `max`, sin control de razonamiento.
- No disponible en Ollama, lo que limita las opciones de despliegue sencillo.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- La cuantizacion a 3 bits puede degradar la calidad respecto al BF16 oficial; el autor solo verifica la funcionalidad de esfuerzo y comprobaciones basicas, no la calidad global.
- El tamano minimo esta acotado por la estructura de los expertos (filas de 1088 no multiplas de 256, almacenadas como IQ4_NL), lo que impide bajar mucho de 12,3 GiB.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original para usos sujetos a restricciones adicionales.
- El contexto maximo nativo del modelo no se especifica; el valor de 32.768 corresponde a la configuracion de ejemplo, no necesariamente al limite del modelo.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/batiai/Raon-1-mini-GGUF
- Modelo original: https://huggingface.co/KRAFTON/Raon-1-mini
- GGUF oficial: https://huggingface.co/KRAFTON/Raon-1-mini-gguf
- Bifurcacion de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp (rama `raon-1-mini`)
- Issue de soporte en llama.cpp principal: https://github.com/ggml-org/llama.cpp/issues/33099
- BatiFlow (asistente on-device para Mac): https://flow.bati.ai
- Otros GGUF de BatiAI: https://huggingface.co/batiai/DNA3.1-27B-GGUF y https://huggingface.co/batiai/Gravity-30BA5B-RL-GGUF
