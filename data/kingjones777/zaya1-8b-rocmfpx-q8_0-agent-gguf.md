# kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

ZAYA1-8B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantizacion de 8 bits en formato GGUF del modelo ZAYA1-base de Zyphra, publicada por el usuario kingjones777 y optimizada para GPU AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El archivo emplea tipos de tensor propietarios del proyecto ROCmFPX (`Q8_0_ROCMFPX_AGENT`, ftype 115), que no existen en llama.cpp upstream, por lo que requiere una compilacion parcheada del runtime con soporte simultaneo para la arquitectura `zaya` y los tipos ROCmFP4.

El modelo completo declara 8.840.233.464 parametros y una ventana de vocabulario de 262K tokens. La cuantizacion ocupa 8,72 GiB con 8,45 bits por peso de media, partiendo de un GGUF BF16 (fuente sin perdida adicional, no una recuantizacion de un build de menos bits). El rendimiento medido en un Ryzen AI MAX+ 395 es de 21,02 tok/s de decodificacion (mediana de 3 ejecuciones), lo que lo situa como una opcion viable para inferencia local en APUs AMD de gama alta.

Su relevancia actual es acotada pero practica: cubre un nicho concreto (Strix Halo con ROCm) y documenta de forma inusualmente transparente la composicion por tensores, los bits por peso de cada bloque y las limitaciones de la evaluacion. La model card advierte explicitamente de que no hay pruebas de perplejidad, comparativa de calidad contra el modelo fuente, tests de contexto largo ni evaluacion de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `zaya` (transformer con capas recurrentes y convolucion agrupada CCA; MoE segun la presencia de tensores de expertos y routers) |
| Parametros totales | 8.840.233.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (154 tensores), tipo empaquetado ROCmFPX 8 bits `TYPE_103` (247 tensores), FP32 (842 tensores: routers, normas y escalas), BF16 (40 tensores: capas recurrentes); ftype 115 `Q8_0_ROCMFPX_AGENT`; 8,45 bpw |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (8,72 GiB; repositorio de 9,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo base de Zyphra con arquitectura `zaya`, que segun la card combina capas de atencion convencionales, capas recurrentes y una convolucion agrupada denominada CCA. La presencia de tensores de expertos y de routers en FP32 indica un diseño de mezcla de expertos, aunque no se detalla el numero de expertos, los parametros activos ni la configuracion de enrutamiento. El archivo conserva en BF16 las capas recurrentes (26 MB) y en FP32 los routers, normas y escalas (88 MB), lo que sugiere que el autor de la cuantizacion considero criticos esos bloques para la estabilidad numerica.

No se dispone de datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La model card de esta cuantizacion tampoco los menciona. La innovacion tecnica destacable del artefacto no esta en el modelo sino en el runtime: los tipos `Q8_0_ROCMFPX` (ftype 111) y `Q8_0_ROCMFPX_AGENT` (ftype 115) son exclusivos de ROCmFPX y requieren la rama de kingjones30, que anade la arquitectura `zaya` ausente en el upstream de charlie12345. Se verifico una compilacion limpia en gfx1151 el 27 de agosto de 2026 con 0 errores.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline: text-generation`, tag `conversational`).
- Razonamiento de varios pasos: la card indica que el modelo es verboso y que en algunas respuestas el contenido final queda vacio con `finish_reason=length` mientras la respuesta correcta aparece en `reasoning_content` (etiquetas think), por lo que conviene asignar 1024 tokens o mas.
- Funcionamiento como base para uso tipo agente: la variante `AGENT` mantiene 154 tensores en Q8_0 real frente a 1 tensor de la variante estandar, lo que segun el autor mejora la aceptacion de borrador en modelos con cabeza MTP; este modelo no tiene MTP, y ambos builds de 8 bits quedan dentro del margen de ruido.
- No hay evaluacion de tool calling ni de function calling: la card declara explicitamente "No tool-calling evaluation".
- No hay capacidad multimodal, de audio ni de vision documentada.
- Capacidad multilingue: restringida a ingles segun el campo `language: [en]`.
- No hay evaluacion de contexto largo: la card indica "No long-context testing".

## Casos de uso

- Inferencia local en AMD Strix Halo: despliegue de un modelo de 8,8B parametros en un Ryzen AI MAX+ 395 con 21,02 tok/s de decodificacion y 8,72 GiB de memoria ocupada, adecuado para asistentes locales sin GPU discreta.
- Generacion de texto conversacional en ingles dentro de herramientas de escritorio o scripting sobre APU AMD, donde la licencia Apache 2.0 permite redistribucion sin restricciones comerciales.
- Banco de pruebas de compilaciones ROCmFPX: sirve como caso de validacion reproducible para verificar que una nueva build del fork `zaya` + ROCmFP4 compila y genera texto coherente en gfx1151.
- Comparativa de precisiones en el mismo hardware: junto con las variantes de 4 bits y 8 bits plano del mismo autor, permite medir el impacto real de la precision en una arquitectura donde la decodificacion es aproximadamente un 88% independiente del peso (la convolucion agrupada CCA consume en torno al 55% del tiempo de decodificacion).
- Experimentacion con modelos MoE recurrentes en entornos de investigacion, como punto de partida para estudios de equilibrio de expertos o de estabilidad de cuantizacion en capas recurrentes preservadas en BF16.
- Empaquetado de demos autoalojadas en ingles para entornos con GPU integrada AMD, evitando cuantizaciones de menor precision en aplicaciones sensibles a errores de formato o de plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion comunicada es de rendimiento de inferencia, no de calidad:

| Variante | ftype | Tamano | bpw | Decodificacion mediana | Rango | Repositorio |
|---|---|---:|---:|---:|---|---|
| 4-bit COHERENT | 102 | 4,86 GiB | 4,71 | 23,04 tok/s | 22,83 - 23,70 | ZAYA1-8B-ROCmFP4-GGUF |
| 8-bit AGENT | 115 | 8,72 GiB | 8,45 | 21,02 tok/s | 20,95 - 21,47 | ZAYA1-8B-ROCmFPX-Q8_0-AGENT-GGUF |
| 8-bit plano | 111 | 8,59 GiB | 8,32 | 21,08 tok/s | 20,99 - 21,20 | ZAYA1-8B-ROCmFPX-Q8_0-GGUF |

Mediciones realizadas en una sola sesion, en una misma maquina (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4, `ROCmFPX-2809dc5`), mediana de 3 ejecuciones, descartando el calentamiento. Las tres variantes quedan dentro de un margen del 10% entre si. El autor senala que no se ejecuto perplejidad, no hay A/B de calidad contra el modelo fuente, y las comprobaciones se limitaron a preguntas sobre hechos memorizados.

## Requisitos de hardware

- Memoria para inferencia: 8,72 GiB de pesos (file de 9,4 GB en el repositorio); el consumo adicional de KV cache no esta documentado.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). No hay datos de ejecucion en otras GPU.
- GPU recomendadas: no disponible. El autor solo documenta Ryzen AI MAX+ 395 con ROCm 7.2.4.
- Cabe en GPU de consumo (integrada AMD Strix Halo) produciendo 21,02 tok/s de decodificacion.
- Despliegue: exclusivamente mediante el fork `kingjones30/ROCmFPX` compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`. El llama.cpp stock falla con `invalid ggml type 103`. Las opciones convencionales (Ollama, vLLM, TGI) no son compatibles con este archivo y no adoptan los tipos ROCmFPX.
- Latencia y throughput: decodificacion de 21,02 tok/s (mediana) en gfx1151; throughput de prefill no disponible.
- Nota de configuracion: como `tie_word_embeddings` es verdadero, `output.weight` no existe y `--output-tensor-type` no surte efecto; el flag operativo es `--token-embedding-type` (vocabulario de 262K).
- Presupuesto de generacion: >= 1024 tokens por recomendacion del autor, dado el caracter verboso del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ZAYA1-8B-ROCmFPX-Q8_0-AGENT-GGUF | 8.840.233.464 | GGUF ftype 115 | 8,72 GiB | no disponible | 21,02 tok/s en gfx1151 | apache-2.0 | Hub, requiere fork ROCmFPX |
| ZAYA1-8B-ROCmFPX-Q8_0-GGUF | 8.840.233.464 | GGUF ftype 111 | 8,59 GiB | no disponible | 21,08 tok/s en gfx1151 | apache-2.0 | Hub, requiere fork ROCmFPX |
| ZAYA1-8B-ROCmFP4-GGUF | 8.840.233.464 | GGUF ftype 102 | 4,86 GiB | no disponible | 23,04 tok/s en gfx1151 | apache-2.0 | Hub, requiere fork ROCmFPX |
| Zyphra/ZAYA1-base | no disponible | peso completo | no disponible | no disponible | no disponible | no disponible | Hub |

La comparativa solo es posible frente a las otras variantes del mismo modelo y a su base original, porque no se dispone de resultados de calidad ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No carga en llama.cpp upstream: `invalid ggml type 103`. Solo funciona con el fork `kingjones30/ROCmFPX`, que tampoco soporta otras GPU mas alla de las compiladas con los targets adecuados.
- La evaluacion de calidad es debil: solo se verifican hechos memorizados, sin perplejidad ni comparativa A/B contra el BF16 fuente.
- Sin pruebas de contexto largo, de tool calling ni de agentes; las capacidades de agente no estan validadas empiricamente.
- El modelo es verboso: en algunos prompts el campo `content` queda vacio con `finish_reason=length` y la respuesta correcta solo aparece en el razonamiento. Se recomienda limitar a >= 1024 tokens y considerar entregas en streaming.
- Restriccion de idioma: solo ingles documentado.
- Riesgo de alucinacion: no cuantificado por el autor; no hay evaluacion de factualidad.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, permisiva, aunque heredada del modelo base; el autor declara que el credito del modelo corresponde a sus autores originales.
- Bajo numero de descargas (659) y cero likes en el momento de la consulta: el artefacto no tiene validacion de la comunidad.
- Los metadatos de Hugging Face no reconocen los tipos de tensor ROCmFPX y pueden mostrar un tamano o etiqueta de precision distintos de los reales.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-AGENT-GGUF
- Fork del runtime con `zaya` + ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Repositorio ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Variante 4-bit: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFP4-GGUF
- Variante 8-bit plano: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFPX-Q8_0-GGUF
- Modelo base: Zyphra/ZAYA1-base (sin URL completa en la informacion proporcionada)
