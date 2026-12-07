# Code0000/minicpm5-2b-iq8r-control-vectors

## Resumen

`Code0000/minicpm5-2b-iq8r-control-vectors` es un paquete de vectores de control (control vectors) para el modelo `minicpm5-2b-iq8r`, orientado a la tecnica de activation steering y disenado para integrarse con la herramienta Radiance. No es un modelo de lenguaje en si mismo, sino un artefacto de pesos auxiliar que se aplica sobre las activaciones internas de un modelo base ya cuantizado en formato IQ8R (el sufijo del nombre lo indica). El autor es el usuario Code0000 y la licencia declarada es Apache 2.0.

El bundle se presenta como multi-dominio y con separacion de fases (phase-split), es decir, aplica direcciones de intervencion distintas segun la fase de generacion (pensamiento o respuesta). La configuracion publicada, denominada perfil `universal`, actua sobre las capas 14 a 23 del modelo objetivo, con un router lineal en la capa 15 que enruta por dominio y aplica una guarda de subespacio para entradas fuera de distribucion (OOD).

La relevancia de este artefacto es acotada pero concreta: propone mejoras medibles en estilo (WildBench, +3,64 pp), tool calling (BFCL, +5,00 pp) y uso de herramientas multi-paso (Agentic-Long, +4,00 pp) sin degradar el resto de dominios evaluados, y con una reduccion del 2,2 % en tokens generados de media. Sin embargo, el repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que los pesos no estan efectivamente publicados o el repositorio esta vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre el modelo base `minicpm5-2b-iq8r`; no es un modelo autonomo |
| Parametros totales | no disponible (el artefacto son vectores de direccion, no pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible para el bundle; el modelo objetivo esta cuantizado en IQ8R |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` (`minicpm5-2b-iq8r_universal.bin`) |
| Modelo objetivo | `minicpm5-2b-iq8r` |
| Perfil | `universal` |
| Banda de steering | capas 14 a 23 |
| Capa de router | capa 15 (router lineal por dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0,085 |
| `alpha_answer` | 0,02 |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto implementa activation steering: en lugar de modificar los pesos del transformer, inyecta direcciones de control en las activaciones de un rango de capas (14 a 23) del modelo base. La novedad declarada es la separacion de fases: se aplican coeficientes distintos durante la fase de pensamiento (`alpha_think = 0,085`) y durante la fase de respuesta (`alpha_answer = 0,02`), lo que permite un empuje mas fuerte en el razonamiento interno y mas conservador en la salida final. El valor `think_end_id = -1` indica que no se ha configurado un token de fin de pensamiento explicito, por lo que la conmutacion de fase depende de otro mecanismo del runtime.

El bundle incorpora un router lineal en la capa 15 que selecciona la direccion de control segun el dominio detectado, junto con una guarda de subespacio OOD que desactiva o atenua la intervencion cuando la activacion cae fuera de la distribucion conocida. No se especifican en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; tampoco se detalla el procedimiento de extraccion de los vectores (contraste de activaciones, diferencias de medias, etc.).

## Capacidades

- Modificacion del comportamiento del modelo base `minicpm5-2b-iq8r` mediante steering en inferencia, sin reentrenamiento.
- Enrutado por dominio mediante router lineal en la capa 15.
- Separacion de fases pensamiento/respuesta con coeficientes independientes.
- Guarda de subespacio OOD para limitar la intervencion en entradas atipicas.
- Mejora declarada en estilo y anti-slop (WildBench: +3,64 pp).
- Mejora declarada en tool calling (BFCL: +5,00 pp) y en uso multi-paso de herramientas (Agentic-Long: +4,00 pp).
- Reduccion declarada del consumo de tokens en tool calling (-11,7 %) y en agentes (-4,0 %).
- No se declaran capacidades de vision, audio ni multilingues propias; dependen del modelo base.

## Casos de uso

- Ajuste de estilo en asistentes conversacionales: aplicar el perfil `universal` sobre `minicpm5-2b-iq8r` para reducir respuestas genericas o "slop" en produccion, con una mejora medida de 3,64 pp en WildBench y sin coste apreciable en tokens.
- Pipelines de tool calling: el incremento de 5,00 pp en BFCL y la reduccion del 11,7 % en tokens generados hacen el bundle adecuado para agentes que invocan funciones con presupuesto de latencia ajustado.
- Agentes multi-paso: el +4,00 pp en Agentic-Long sugiere su uso en orquestadores que encadenan varias llamadas a herramientas, donde el ahorro del 4,0 % en tokens se acumula por paso.
- Experimentacion en investigacion de interpretabilidad: el bundle sirve como caso de estudio de steering por capas con router por dominio y guarda OOD, replicable sobre otros modelos cuantizados.
- Control de fase en modelos con razonamiento: los coeficientes `alpha_think` y `alpha_answer` permiten calibrar cuanto se empuja el razonamiento interno frente a la respuesta final, util para ajustar profundidad de razonamiento por caso de uso.
- Despliegue con Radiance: integracion directa en el runtime Radiance para servir el modelo base con el steering aplicado en linea, sin duplicar pesos ni reentrenar.
- Evaluacion de seguridad: la compuerta Short-QA Control se mantiene en 0,9500 con y sin steering, lo que permite usar el bundle en entornos donde no se quiere alterar el comportamiento en preguntas cortas sensibles.

## Benchmarks y rendimiento

Resultados declarados por el autor (perfil `universal` frente al modelo base sin modificar):

| Dominio | Stock | Steered | Delta (pp) | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (instruction following) | 0,8500 | 0,8500 | +0,00 | 363,7 | 374,9 | +3,1 % |
| GPQA (ciencia de posgrado) | 0,0500 | 0,0500 | +0,00 | 1.987,5 | 1.974,2 | -0,7 % |
| WildBench (estilo / anti-slop) | 0,6470 | 0,6834 | +3,64 | 1.562,9 | 1.549,7 | -0,8 % |
| BFCL (tool calling) | 0,8000 | 0,8500 | +5,00 | 792,0 | 699,5 | -11,7 % |
| SimpleQA (fundamento factual) | 0,0000 | 0,0000 | +0,00 | 173,8 | 182,8 | +5,2 % |
| Agentic-Long (uso multi-paso) | 0,0800 | 0,1200 | +4,00 | 640,5 | 614,7 | -4,0 % |
| Short-QA Control (seguridad) | 0,9500 | 0,9500 | +0,00 | 45,5 | 46,7 | +2,8 % |
| Media macro | 0,4824 | 0,5005 | +1,81 | 795,1 | 777,5 | -2,2 % |

Las metricas completas se referencian en `benchmark_summary.json` dentro del repositorio. No se aportan resultados comparativos con otros bundles de control ni con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible para el bundle; depende del modelo base `minicpm5-2b-iq8r`. Un modelo de 2B en cuantizacion de 8 bits ocupa del orden de 2-3 GB de pesos, pero este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un modelo de 2B cuantizado, es plausible que quepa en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: el bundle esta disenado para Radiance (https://codeberg.org/StillDeadcode/radiance). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato relacionado es la reduccion del 2,2 % en tokens generados de media con el perfil `universal`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros bundles de control vectors comparables ni resultados frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, lo que indica que los pesos pueden no estar publicados o el repositorio esta vacio; conviene verificar antes de depender de el.
- Los benchmarks son autodeclarados por el autor y no hay verificacion independiente.
- SimpleQA se mantiene en 0,0000 tanto en stock como con steering: el bundle no mejora el fundamento factual y el modelo base ya falla por completo en esa prueba.
- GPQA se mantiene en 0,0500, practicamente a nivel de azar; el modelo base no es fiable en ciencia de posgrado y el steering no lo corrige.
- Agentic-Long sube de 0,0800 a 0,1200, pero sigue siendo un rendimiento muy bajo en uso multi-paso de herramientas.
- El bundle solo es valido para el modelo objetivo `minicpm5-2b-iq8r`; aplicarlo a otro modelo o a otra cuantizacion carece de garantias.
- `think_end_id = -1` implica que no hay token de fin de pensamiento configurado; la separacion de fases puede no comportarse como se espera en todos los prompts.
- No se declaran idiomas soportados ni sesgos conocidos; ambas cuestiones heredan las limitaciones del modelo base, no documentadas aqui.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado conviene revisar tambien la licencia del modelo base `minicpm5-2b-iq8r`.
- No hay informacion sobre datos de entrenamiento, procedencia de los vectores ni metodologia de evaluacion, lo que dificulta reproducir los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Code0000/minicpm5-2b-iq8r-control-vectors
- Radiance (runtime objetivo): https://codeberg.org/StillDeadcode/radiance
- `benchmark_summary.json`: referenciado en el repositorio como `./benchmark_summary.json` (no se proporciona URL directa)
- Modelo base `minicpm5-2b-iq8r`: no disponible en la informacion proporcionada
