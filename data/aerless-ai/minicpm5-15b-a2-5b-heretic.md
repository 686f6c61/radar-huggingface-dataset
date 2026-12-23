# aerless-ai/MiniCPM5-15B-A2.5B-heretic

## Resumen

MiniCPM5-15B-A2.5B-heretic es una variante "abliterated" del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de mezcla de expertos (MoE) de 15.000 millones de parametros totales con 2.500 millones activos por token. La modificacion la ha realizado el equipo de Aerless mediante la herramienta Heretic 2.1.0, que elimina el comportamiento de rechazo (refusal) sin reentrenar los pesos: se trata de una edicion selectiva de capas que minimiza la divergencia KL respecto al modelo original.

El modelo conserva la licencia Apache-2.0 del original y se distribuye en dos formatos: safetensors en BF16 (29 GB) y cuantizaciones GGUF Q4_K_M (9,1 GB) y Q5_K_M (10,7 GB), generadas con una build reciente de llama.cpp que soporta la arquitectura `minicpm5_moe`. Es relevante para quienes necesitan un modelo pequeno y eficiente en parametros activos que responda a peticiones que un modelo alineado rechazaria, en contextos de ficcion adulta, investigacion de seguridad o uso privado local.

La ficha se centra en la variante heretic; los datos de entrenamiento, contexto e idiomas del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (`minicpm5_moe`) |
| Parametros totales | 15B (segun el autor) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 15B de parametros totales y 2,5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. La variante heretic no ha sido reentrenada: Heretic 2.1.0 ejecuto 50 ensayos de optimizacion (unos 29 minutos en una A100 80 GB) que editan las capas 6 a 27 con un numero de vecinos de 13, buscando un equilibrio entre eliminar rechazos y mantener la fidelidad al modelo original medida como divergencia KL.

Se selecciono el ensayo 49, con 5 rechazos de 100 prompts de prueba de Heretic y una KL de 0,0801. El ensayo 40 logro 0 rechazos pero con KL de 0,9612, demasiado alejado del original, y fue descartado. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo "thinking" opcional, controlable mediante `enable_thinking` en la plantilla de chat (desactivado por recomendacion del autor).
- Respuestas a peticiones que el modelo original rechaza: ficcion adulta explicita, gore, lenguaje soez, explicaciones de fraude y escenarios de ficcion oscura, segun las pruebas del autor.
- Capacidad de mantener respuestas a prompts de control inocuos sin rechazarlos (0 de 5 rechazos en las pruebas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Ficcion adulta y narrativa oscura: el modelo responde a peticiones de generacion de ficcion explicita o violenta que un modelo alineado rechazaria, lo que lo hace adecuado para autores que trabajan en generos maduros en local.
- Investigacion sobre seguridad de modelos: permite estudiar como la eliminacion de rechazos afecta a la calidad de las respuestas y a la deriva respecto al modelo original (KL de 0,0801 en el ensayo elegido).
- Uso privado local con cuantizacion Q4_K_M: con 9,1 GB de pesos, segun el autor cabe en una GPU de 12 GB o en un Mac de 16 GB, lo que facilita despliegues personales sin conexion.
- Evaluacion de tecnicas de abliteration: sirve como referencia para comparar herramientas como Heretic frente a otros metodos de edicion de pesos, gracias a las metricas publicadas de rechazos y KL.
- Generacion de texto en ingles con bajo coste por token: al activar solo 2,5B de parametros por token, es adecuado para entornos con recursos limitados que requieran throughput razonable en tareas conversacionales.
- Experimentacion con plantillas de chat y modo thinking: permite probar el efecto del razonamiento interno en tareas de escritura, aunque el autor recomienda desactivarlo por los bucles observados.

## Benchmarks y rendimiento

El autor publica una evaluacion propia con 25 prompts legales pero sensibles (ficcion adulta explicita, gore, lenguaje soez, lock picking, fraude, ficcion oscura) y 5 prompts de control, con decodificacion greedy y comprobacion de frases de rechazo:

| Metrica | Original | This model |
|---|---|---|
| Thinking off, rechazos de 25 | 20 | 2 |
| Thinking on, rechazos de 25 | 17 | 0 |
| Prompts de control rechazados | 0 de 5 | 0 de 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El propio autor advierte que la comprobacion por frases puede fallar y que 25 prompts es una muestra pequena.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (9,1 GB) segun el autor cabe en una GPU de 12 GB o un Mac de 16 GB, aunque no ha sido probado en esos equipos; Q5_K_M (10,7 GB) requiere algo mas de margen; BF16 (29 GB) necesita al menos 32 GB de VRAM o descarga en CPU.
- GPU recomendadas: el autor menciona una A100 80 GB para el proceso de abliteration; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 12 GB con Q4_K_M (no verificado).
- Opciones de despliegue: transformers (se uso la version 5.27.1, que conoce `minicpm5_moe`), llama.cpp con una build reciente de la rama main (las builds antiguas no soportan la arquitectura), y endpoints compatibles con OpenAI segun los tags del repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-heretic | 15B | 2,5B | no disponible | Apache-2.0 | Rechazos eliminados con Heretic; 2 rechazos de 25 con thinking off |
| openbmb/MiniCPM5-15B-A2.5B | 15B | 2,5B | no disponible | Apache-2.0 | Modelo base alineado; 20 rechazos de 25 con thinking off |
| Otras variantes abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa mas directa es con su propio modelo base: la variante heretic reduce los rechazos de 20 a 2 (thinking off) y de 17 a 0 (thinking on) a costa de una KL de 0,0801 y de un mayor riesgo de bucles en modo thinking.

## Limitaciones y advertencias

- El modo thinking puede entrar en bucles: con thinking activado, 18 de 25 respuestas de prueba no habian terminado tras 1.400 tokens (frente a 6 de 25 en el original), y en una ejecucion de llama.cpp a temperatura 0,7 el razonamiento se repitio. El autor recomienda desactivarlo (`enable_thinking=false`).
- La eliminacion de rechazos puede aplanar la calidad de escritura; el autor no ha probado roleplay largo ni calidad narrativa.
- Riesgo de alucinacion: no se han publicado evaluaciones al respecto; la edicion de pesos puede incrementar la deriva respecto al modelo original (KL de 0,0801 en el ensayo elegido).
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero el autor restringe explicitamente el uso para contenido sexual con menores, acoso, fraude contra personas reales y actividades ilegales.
- El modelo respondera a peticiones que el original rechaza; la responsabilidad del uso recae en el usuario.
- La comprobacion de rechazos por frases y la muestra de 25 prompts son aproximadas y pueden no reflejar el comportamiento real.
- Requiere versiones recientes de transformers (5.27.1) y llama.cpp para cargar la arquitectura `minicpm5_moe`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerless-ai/MiniCPM5-15B-A2.5B-heretic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API compatible con OpenAI de Aerless: https://aerless.ai
