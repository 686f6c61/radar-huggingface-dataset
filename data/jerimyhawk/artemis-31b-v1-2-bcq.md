# Jerimyhawk/Artemis-31B-v1.2-BCQ

## Resumen

Artemis-31B-v1.2-BCQ es una conversion cuantizada en formato BCQ del modelo Artemis-31B-v1.2 de TheDrummer, realizada por el usuario Jerimyhawk para ejecutar el modelo en la GPU AMD BC-250. El modelo subyacente es un modelo de generacion de texto de 31.000 millones de parametros, etiquetado en la model card como Gemma 4 por el conversor, orientado a generacion de texto y conversacion. La conversion no ha sido realizada ni respaldada por los autores del modelo original.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar un modelo de 31B en hardware de recursos limitados (las GPU BC-250 son SoCs de consola reutilizados con alrededor de 16 GB de memoria compartida), y por otro ilustra un formato de cuantizacion no estandar, BCQ, que no es compatible con GGUF ni con runtimes convencionales. El peso en GPU del paquete cuantizado es de 11,60 GiB, y el repo completo ocupa 15,3 GB.

Se trata de un modelo de texto: el codificador de vision del modelo original no esta incluido en el paquete. La conversion fue automatica y el autor indica que no se ha probado su velocidad ni su funcionamiento en una BC-250, y que el parche de PreonStar para Gemma 4 solo habia sido probado sobre un driver Vulkan por software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base etiquetado como Gemma 4; detalle de capas no disponible) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `--ctx 16384` |
| Tipos de cuantizacion | BCQ (formato propio, no compatible con GGUF); peso en GPU 11,60 GiB |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en esta ficha; la model card remite a la licencia del modelo original (TheDrummer/Artemis-31B-v1.2) |
| Formato de pesos | BCQ (dos repositorio de pesos y parche de runtime); no GGUF, no safetensors |

## Arquitectura y entrenamiento

El modelo base es Artemis-31B-v1.2 de TheDrummer, con arquitectura etiquetada como Gemma 4 en el conversor. No se dispone en la informacion proporcionada de detalles sobre la arquitectura exacta (numero de capas, atencion, cobertura de entrenamiento), datos de entrenamiento, tokenizador ni si hubo fases de RLHF o DPO. Toda esa informacion debe consultarse en la model card del modelo original.

La conversion BCQ cuantiza el modelo base a 11,60 GiB de pesos residentes en GPU. Segun la model card, la calidad se midio tras GPTQ y antes de agrupar la head de salida, con una divergencia KL (sobre los top 64 tokens, frente al BF16 original, en texto held-out) de 0,7837 y una tasa de acuerdo top-1 del 75,1%. La calibracion se realizo con texto del comando `corpus` de bcq-quant re-tokenizado para Gemma 4, no con el conjunto `cal4a` de los releases publicados por Trecto, por lo que las cifras no son comparables con esas model cards. El parche de Gemma 4 para PreonStar es una modificacion no oficial del runtime (AGPL-3.0); en el momento de escribirlo solo se habia probado con un driver Vulkan por software.

## Capacidades

- Generacion de texto en ingles y conversacional (pipeline `text-generation`, tags `generation` y `conversational`).
- Conversacion multi-turno: el modelo base esta orientado a dialogo, aunque esta conversion no incluye el codificador de vision.
- Razonamiento y codigo: no hay datos especificos en la informacion proporcionada; hereda las capacidades del modelo base, que deben consultarse en su model card.
- No ofrece vision: la model card indica explicitamente que PreonStar no ejecuta el codificador de vision y este no se incluye.
- No se documenta soporte de tool calling ni de agentes.
- Cualquier capacidad multilingue o de modo thinking (etiquetas think) no esta documentada en la informacion disponible.

## Casos de uso

- Inferencia local en hardware BC-250: el paquete encaja en 11,60 GiB de pesos, pensado para ejecutarse en una GPU AMD BC-250 con PreonStar, lo que permite un chatbot local de 31B sin GPU dedicada grande.
- Probar cuantizaciones experimentales: util como banco de pruebas para evaluar el formato BCQ y la divergencia KL (0,7837) de la conversion frente al BF16 en textos propios.
- Investigacion sobre runtimes portables: sirve para validar el parche de Gemma 4 en PreonStar y la ruta Vulkan en entornos controlados.
- Asistente de chat personal: el modelo base es conversacional y esta orientado a texto, por lo que puede usarse en aplicaciones de dialogo sin requisitos de vision.
- Prototipos de generacion de texto en educacion o pruebas internas: al ser una conversion no oficial, es mas adecuado para laboratorio que para produccion.
- Reproduccion de analisis de calidad: permite medir la degradacion introducida por la cuantizacion (75,1% de acuerdo top-1) comparando salidas frente a otras conversiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad es la divergencia KL frente al BF16 (0,7837) y el acuerdo top-1 (75,1%) sobre 64 tokens, ambos citados en la model card. No hay datos de velocidad ni de throughput; de hecho, el autor indica que no se ha probado la velocidad ni el funcionamiento en una BC-250.

## Requisitos de hardware

- VRAM: 11,60 GiB de pesos residentes en GPU (objetivo 11,6 GiB); el repo completo ocupa 15,3 GB.
- Objetivo principal: GPU AMD BC-250, con driver Vulkan.
- Opciones de despliegue: solo PreonStar por Trecto (`./p36-server --vulkan -m <dir> --ctx 16384 --port 8080`), aplicando el parche `PreonStar-gemma4.patch` incluido en el repo. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no los ha medido.
- Nota: el parche de Gemma 4 solo fue probado sobre un driver Vulkan por software, por lo que el funcionamiento en hardware real no esta verificado publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Estado |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-BCQ (esta ficha) | 31B | no disponible (ejemplo: 16384) | no disponible (hereda la del original) | PreonStar + parche | Conversion no oficial, sin probar en BC-250 |
| Artemis-31B-v1.2 (TheDrummer) | 31B | no disponible | no disponible | no disponible | Modelo original |
| BCQ releases de Trecto | no disponible | no disponible | no disponible | PreonStar | Calibrados en `cal4a`, no comparables |

No hay suficientes datos en la informacion proporcionada para comparar con otras cuantizaciones del mismo modelo (por ejemplo, GGUF o GPTQ), mas alla de la no compatibilidad de BCQ con los runtimes estandar.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha ni respaldada por los autores de Artemis-31B-v1.2; todos los creditos del modelo van a esos autores.
- Calidad degradada: la cuantizacion reduce la calidad (KLD 0,7837, 75,1% de acuerdo top-1 con el BF16); es un modelo perdido en fidelidad frente al original.
- Sin probar en hardware: no se ha vertido en BC-250 ni medido velocidad; el parche de PreonStar solo se probo en Vulkan por software.
- Ecosistema cerrado: BCQ no es GGUF; solo funciona en PreonStar, y el soporte de Gemma 4 requiere un parche no oficial. El parche es de PreonStar (AGPL-3.0), lo que impone obligaciones de licencia al redistribuir el runtime modificado.
- Sin vision: el codificador de vision no esta incluido.
- Idiomas no documentados: la model card no declara los idiomas soportados.
- Sin datos de licencia en esta ficha: el uso comercial depende de la licencia del modelo original, que debe verificarse en su model card antes de produccion.
- Riesgo de alucinacion y sesgos: no documentados aqui; se remite a la model card del modelo original.
- Advertencia de uso: la model card indica que este paquete se convirtio automaticamente; no es un articulo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jerimyhawk/Artemis-31B-v1.2-BCQ
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- BCQ quantizer (bcq-quant): https://github.com/Trecto34/bcq-quant
- Commit de bcq-quant citado: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Commit de PreonStar citado: https://github.com/Trecto34/PreonStar/commit/b815e18707a99e4b4c11139a0cf3ed6c3cd06dbb
