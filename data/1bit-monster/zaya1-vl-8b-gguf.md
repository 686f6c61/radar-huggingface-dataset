# 1bit-MONSTER/ZAYA1-VL-8B-GGUF

## Resumen

ZAYA1-VL-8B-GGUF es la conversion a formato GGUF del modelo multimodal ZAYA1-VL-8B de Zyphra, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje ZAYA1 de 8B con una torre de vision Qwen2.5-VL, un LoRA solo de vision aplicado a los tokens de imagen y atencion bidireccional dentro de cada imagen. El modelo base tiene 9.054.048.760 parametros y licencia Apache 2.0.

La relevancia de esta ficha radica en que, segun la model card, no existia una version GGUF de ZAYA1-VL-8B antes de esta publicacion, lo que bloqueaba su uso en el ecosistema llama.cpp y en hardware consumer. El autor proporciona cuatro cuantizaciones del modelo de lenguaje (F16, Q8_0, Q6_K y Q4_K_M) mas el proyector multimodal `mmproj`, con validacion numerica frente al codigo original de Zyphra y mediciones de rendimiento en un AMD Ryzen AI Max+ 395 (Radeon 8060S).

Esta conversion requiere un fork especifico de llama.cpp (`1bit/hrx-vulkan-patched`), ya que el llama.cpp upstream no soporta el bloque ZAYA. Ademas, la model card advierte de un fallo conocido en la ruta de imagenes sobre GPU HRX en la version 1bit OS v2026.49-rc1, por lo que las imagenes deben procesarse por la ruta CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje ZAYA1 (Zyphra) + torre de vision Qwen2.5-VL con LoRA solo de vision y atencion bidireccional por imagen |
| Parametros totales | 9.054.048.760 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la torre de vision Qwen2.5-VL tiene un limite de 4.096 tokens por imagen) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M (mas `mmproj` en F16 para la torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura combina el modelo de lenguaje ZAYA1 de Zyphra con una torre de vision Qwen2.5-VL. Sobre los tokens de imagen se aplica un LoRA especifico de vision, y la atencion sobre cada imagen es bidireccional (no causal), lo que exige que el proyector multimodal marque `clip.vision.decode_non_causal` para que el motor reproduzca el comportamiento de entrenamiento. La conversion GGUF fue realizada con un fork de llama.cpp (PR #18) que escribe los pesos de la convolucion agrupada en orden tap-major, tal como espera el grafo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La validacion publicada por el autor de la conversion incluye: acuerdo top-1 de 100/101 tokens frente al codigo original de Zyphra en F16 (tres preguntas sobre imagen, atencion causal y bidireccional), y verificacion de que anadir la ruta de vision no altera el comportamiento solo-texto (misma perplejidad en wikitext, 95/96 frente a FP32).

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Comprension de imagenes mediante la torre de vision Qwen2.5-VL: descripcion de contenido visual, identificacion de colores, formas y texto en imagenes (verificado en smoke test con un cuadrado rojo, un circulo azul y el texto "HELLO 42").
- Atencion bidireccional sobre cada imagen, coherente con el entrenamiento multimodal.
- Soporte de conversaciones multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, modo thinking o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo puede analizar imagenes y generar descripciones textuales en hardware consumer gracias a las cuantizaciones Q8_0 (9,71 GB) y Q4_K_M (5,71 GB), sin depender de APIs externas.
- Extraccion de texto de imagenes (OCR ligero): el smoke test demuestra lectura de texto en imagen ("HELLO 42"), util para digitalizar carteles, capturas o documentos simples.
- Asistentes conversacionales multimodales: la etiqueta `conversational` y la ventana de la torre de vision permiten construir chatbots que reciben imagenes del usuario y responden en multiples turnos.
- Prototipado e investigacion en vision-lenguaje: al ser una conversion GGUF de un modelo Apache 2.0, sirve para experimentar con inferencia local en llama.cpp sin infraestructura de GPU de datacenter.
- Clasificacion visual simple en pipelines: preguntas del tipo "que color tiene esta imagen" o "cuantas formas hay" son viables segun el smoke test, utiles para validaciones automaticas de contenido grafico.
- Despliegue en equipos con GPU integrada AMD: las mediciones en Radeon 8060S (141 tok/s de decode con Q4_K_M) lo hacen adecuado para aplicaciones interactivas en portatiles o mini-PC con Strix Halo.
- Evaluacion comparativa de cuantizaciones: el repo incluye datos de KLD y acuerdo top-1 por cuantizacion, lo que permite elegir el equilibrio calidad/tamano segun el caso de uso (Q8_0 recomendado, Q6_K y Q4_K_M solo si el tamano prima sobre la fidelidad).

## Benchmarks y rendimiento

Calidad de cuantizacion (perplejidad y KLD frente a F16 en wikitext-2, `llama-perplexity --kl-divergence`, CPU, 4 hilos, `-c 512 --chunks 8`):

| Fichero | Tamano | KLD medio vs F16 | Mismo top-1 |
|---|---|---|---|
| ZAYA1-VL-8B-F16.gguf (referencia) | 18,17 GB | 0,0000 | 100,00 % |
| ZAYA1-VL-8B-Q8_0.gguf (recomendado) | 9,71 GB | 0,0065 | 96,81 % |
| ZAYA1-VL-8B-Q6_K.gguf | 7,56 GB | 0,0194 | 92,75 % |
| ZAYA1-VL-8B-Q4_K_M.gguf | 5,71 GB | 0,0955 | 84,51 % |

El umbral de recomendacion del autor es KLD medio <= 0,03 y mismo top-1 >= 95 %; solo Q8_0 lo cumple entre las cuantizaciones reducidas.

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S), 1bit OS payload llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`:

| Medicion (ZAYA1-VL-8B-Q4_K_M.gguf) | tok/s |
|---|---|
| Prefill pp512 | 2.814 ± 371 |
| Decode tg128 | 141 ± 13,8 |

Adicionalmente, decode en Strix Halo (Radeon 8060S, Vulkan) con F16: 38-51 tok/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,2 GB para F16, 9,7 GB para Q8_0, 7,6 GB para Q6_K y 5,7 GB para Q4_K_M, mas el proyector multimodal `mmproj` en F16.
- GPU recomendadas: no hay datos especificos para A100, H100 o RTX 4090 en la informacion disponible; el autor valida en Radeon 8060S (Strix Halo) via Vulkan y en CPU.
- Cabe en GPU consumer: si, al menos Q4_K_M (5,7 GB) y Q6_K (7,6 GB) caben en GPUs de 8-12 GB; Q8_0 (9,7 GB) cabe en 12 GB o mas.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --mmproj ...`), llama.cpp del fork `1bit/hrx-vulkan-patched` (el upstream no soporta ZAYA). Para imagenes, decodificar cada imagen en un unico ubatch con `-b 4096 -ub 4096` para cubrir el limite de 4.096 tokens de Qwen2.5-VL.
- Latencia y throughput: prefill 2.814 tok/s y decode 141 tok/s con Q4_K_M en Radeon 8060S (HRX); 38-51 tok/s con F16 en Vulkan. La velocidad de Q8_0 en HRX no esta medida.
- Nota critica: en 1bit OS v2026.49-rc1, las peticiones de imagen abortan en la torre de vision sobre GPU HRX (engine#3549); usar `--device cpu` para imagenes. El texto no se ve afectado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay benchmarks estandar ni especificaciones de alternativas). Como referencia estructural, el propio modelo base Zyphra/ZAYA1-VL-8B en formato original (no GGUF) es la unica alternativa documentada, con 9.054.048.760 parametros y licencia Apache 2.0.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ZAYA1-VL-8B-GGUF (esta ficha) | 9.054.048.760 | no disponible | Apache 2.0 | GGUF (F16, Q8_0, Q6_K, Q4_K_M) |
| Zyphra/ZAYA1-VL-8B | 9.054.048.760 | no disponible | Apache 2.0 | pesos originales (transformers) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp: el upstream no tiene modelo ZAYA y los GGUF deben provenir del convertidor del autor (orden tap-major en la convolucion agrupada).
- Fallo conocido en imagenes sobre GPU HRX en 1bit OS v2026.49-rc1 (engine#3549): usar la ruta CPU para peticiones con imagen.
- Q6_K y Q4_K_M quedan por debajo del umbral de calidad del autor (92,75 % y 84,51 % de mismo top-1); solo deben usarse cuando el tamano importe mas que la fidelidad.
- La longitud de contexto del modelo de lenguaje y los idiomas soportados no estan documentados en la informacion disponible.
- La torre de vision Qwen2.5-VL impone un limite de 4.096 tokens por imagen, lo que restringe imagenes de alta resolucion o muchas imagenes por peticion.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Zyphra/ZAYA1-VL-8B y del componente Qwen2.5-VL.
- El modelo no tiene likes ni pipeline declarado en el Hub, y el autor no ha publicado benchmarks estandar; la validacion se limita a pruebas de conversion y smoke tests.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-VL-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-VL-8B
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
- Fork de llama.cpp (PR #18): https://github.com/1bit-MONSTER/llama.cpp/pull/18
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue de imagenes en HRX (engine#3549): https://github.com/1bit-MONSTER/engine/issues/3549
- Issue de port ZAYA (engine#3741): https://github.com/1bit-MONSTER/engine/issues/3741
