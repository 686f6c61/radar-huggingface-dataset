# jiangzhuo9357/MiLMMT-46-1B-tstt-q4

## Resumen

MiLMMT-46-1B-tstt-q4 es una cuantizacion a 4 bits del modelo de traduccion MiLMMT-46-1B-v1.0 de Xiaomi Research, un modelo derivado de Gemma 3 1B que cubre 46 idiomas. El artefacto lo publica el usuario jiangzhuo9357 y empaqueta los pesos en un unico fichero `.tstt` de 562.932.416 bytes, pensado para ejecutar traduccion en el navegador mediante WebGPU con el motor AhaOnAir.

El modelo resuelve el problema de llevar traduccion multilingue a dispositivos cliente sin servidor: al reducir los pesos a int4 y trocear el fichero en 23 partes de 24 MiB, un navegador puede descargar, cachear y verificar cada parte contra un manifiesto con SHA-256 antes de inferir. Es relevante porque demuestra un flujo de despliegue on-device reproducible para un modelo de traduccion de 1B parametros.

La arquitectura subyacente es la de Gemma 3 1B (transformer decoder-only con atencion por ventanas deslizantes) y la cuantizacion aplicada es GPTQ simetrica int4 en grupos de 32. El repositorio no incluye informacion sobre datos de entrenamiento, benchmarks ni idiomas concretos; remite a la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 1B) |
| Parametros totales | ~1B (heredado del modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ simetrica int4, grupos de 32, escala float16 por grupo; RMSNorm en float32 |
| Idiomas soportados | 46 idiomas (segun la descripcion del modelo base; lista concreta no disponible) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.tstt` (fichero unico troceado en 23 partes) + tokenizer en JSON/model |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `xiaomi-research/MiLMMT-46-1B-v1.0` en revision `4fc480b6c58dec29c159dcdf9fde0f6d5c354995` (bf16). Las proyecciones lineales del decoder (`q/k/v`, `o`, `gate/up`, `down`) y el embedding de tokens compartido con la cabeza de salida se cuantizan con GPTQ simetrica int4 en grupos de 32 a lo largo de la dimension de entrada, con una escala float16 por grupo. Las ganancias de RMSNorm se almacenan en float32 con el `1 + w` caracteristico de Gemma ya plegado.

La configuracion del modelo viaja dentro del propio fichero (tensor `mt.cfg`) y los tokens de salto de linea se anaden como stop tokens extra, de modo que la traduccion ocupa la primera linea de la salida, tal como indica el prompt del modelo original. El fichero se parte en 23 trozos de 24 MiB (el ultimo mas corto) acompanados de un manifiesto `milmmt-1b.q4.tstt.json` con tamano y SHA-256 del fichero completo y de cada parte. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del corpus ni si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica entre los 46 idiomas cubiertos por el modelo base.
- Salida en formato de primera linea, con tokens de salto de linea como stop tokens para delimitar la traduccion.
- Inferencia en navegador sobre WebGPU mediante el motor AhaOnAir.
- Descarga incremental y verificacion criptografica por partes (manifiesto con SHA-256).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas del modelo base; la lista exacta no aparece en la ficha.

## Casos de uso

- Traduccion en el navegador sin backend: el fichero `.tstt` se descarga por partes y se cachea en el cliente, permitiendo traducir texto localmente con WebGPU sin enviar contenido a un servidor.
- Extension de navegador para traduccion de paginas o selecciones: el modelo de ~0,56 GB cabe en cache de navegador y puede invocarse bajo demanda desde una extension.
- Traduccion de documentos sensibles en cliente: al no requerir salida de datos a la red, es adecuado para textos con requisitos de privacidad.
- Aplicaciones web progresivas (PWA) multilingues: integracion del motor AhaOnAir para ofrecer traduccion offline una vez descargado el modelo.
- Prototipado de pipelines de traduccion multilingue: util para evaluar calidad de traduccion en 46 idiomas antes de desplegar un modelo mayor en servidor.
- Verificacion de integridad en distribucion de modelos: el esquema de manifiesto y partes sirve como referencia para distribuir pesos verificables en CDN.
- Traduccion por lotes en entornos sin GPU dedicada: al ser un modelo de 1B en int4, puede ejecutarse en GPUs integradas compatibles con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero cuantizado ocupa 562.932.416 bytes (~0,56 GB); la inferencia requiere ademas memoria para activaciones y KV cache, no cuantificada en la ficha.
- GPU recomendadas: no se especifican; el destino declarado es WebGPU en navegador, lo que incluye GPUs integradas y dedicadas compatibles con WebGPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo de ~1B en int4; no se detallan modelos concretos.
- Opciones de despliegue: motor AhaOnAir sobre WebGPU en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiLMMT-46-1B-tstt-q4 | ~1B (int4) | no disponible | Gemma Terms of Use | `.tstt` (23 partes) | Traduccion 46 idiomas, WebGPU |
| xiaomi-research/MiLMMT-46-1B-v1.0 | ~1B | no disponible | Gemma Terms of Use | bf16 (safetensors presumible) | Modelo base sin cuantizar |
| Gemma 3 1B | ~1B | no disponible | Gemma Terms of Use | safetensors, GGUF | Modelo generalista del que deriva la arquitectura |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; hay que remitirse a la model card del modelo base.
- La lista concreta de los 46 idiomas y el formato de prompt no aparecen en esta ficha.
- La cuantizacion int4 puede degradar la calidad de traduccion respecto al checkpoint bf16; no se aportan metricas de esa perdida.
- Licencia Gemma Terms of Use: el uso debe respetar la seccion 3.2 y la Gemma Prohibited Use Policy; la redistribucion exige transmitir los mismos terminos.
- El autor declara no estar afiliado ni respaldado por Google LLC ni por Xiaomi Inc.
- El formato `.tstt` y el motor AhaOnAir son especificos de este artefacto; no hay soporte documentado en runtimes estandar de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiangzhuo9357/MiLMMT-46-1B-tstt-q4
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use
