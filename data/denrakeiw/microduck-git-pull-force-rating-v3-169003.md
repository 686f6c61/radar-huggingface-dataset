# DenRakEiw/microduck-git-pull-force-rating-v3-169003

## Resumen
`DenRakEiw/microduck-git-pull-force-rating-v3-169003` es una política de control (gait) para el robot bípedo de bajo coste microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y exportada en formato ONNX para su carga directa en el daemon del robot. No es un modelo de lenguaje: es una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensada para ejecutarse en bucle hasta que se le indique lo contrario.

El modelo es un finetune/remix de `alinalabaz/microduck-tug-rating-v11`, que a su vez deriva de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`. La model card describe explícitamente el entrenamiento como una búsqueda local sobre cinco episodios de rating fijos ("action tapes") heredados de esas entradas publicadas, con mejoras marginales de cómo máximo unas milésimas de centímetro por episodio (resultados de 169,04846; 169,12572; 168,82117; 169,46369 y 168,55537 cm). En el resto de episodios se ejecuta la red sin cambios de `DenRakEiw/microduck-songkran-duck-tug15`.

Es relevante únicamente dentro del ecosistema microduck y de la experimentación en RL aplicada a robótica de bajo coste. El propio autor advierte que es una entrada de rating en simulación y no está destinada a un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (RL); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; política perpetua con observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible (exportación ONNX; el normalizador de observaciones está embebido en `policy.onnx`) |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna de la red (capas, dimensión de embeddings, tipo de política). Lo que sí se especifica es la interfaz: 61-D de observación, 14 acciones, frecuencia de control de 50 Hz, y comportamiento perpetuo (la política no termina por sí sola). El normalizador de observaciones está integrado en el ONNX, por lo que se alimentan observaciones en bruto.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se indica número de pasos, algoritmo de RL concreto (PPO, SAC, etc.), presupuesto de cómputo ni composición del entorno de simulación. La única información cuantitativa del proceso es que las ganancias sobre la política base son del orden de milésimas de centímetro por episodio en los cinco episodios de rating.

## Capacidades
- Control locomotor bípedo (marcha/gait) para el robot microduck, cargado en un slot de política del daemon.
- Ejecución perpetua: mantiene la política activa hasta que se le ordena detenerla.
- Interfaz de observación de 61 dimensiones y salida de 14 acciones a 50 Hz.
- Integración con `robotctl` mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-rating-v3-169003`.
- Normalización de observaciones embebida en el grafo ONNX.
- Sin capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- Sin capacidades multilingües.

## Casos de uso
- Experimentación en simulación con RL para locomoción: sirve como política de referencia en los cinco episodios de rating fijos (tug) para comparar variantes de entrenamiento dentro del entorno `microduck_rl`.
- Banco de pruebas de remixes y búsqueda local: al ser un finetune con ganancias marginales documentadas, permite reproducir y auditar el efecto de búsquedas locales sobre una política base publicada.
- Investigación sobre políticas perpetuas en robótica de bajo coste: útil para estudiar estabilidad de marcha en bucle indefinido con 61-D de observación y 14 acciones a 50 Hz.
- Integración en el daemon microduck en laboratorio: carga mediante `robotctl policy load` en un slot para pruebas de infraestructura de despliegue de políticas ONNX y validación del `manifest.json` schema 2.
- Comparación de gaits en entornos simulados: al compartir episodios de rating con `microduck-tug-rating-v11`, `microduck-tug-cup7-rocm-*` y la política de GinDuck, facilita comparativas controladas entre políticas.
- Docencia y demostración de RL aplicado a robótica: ejemplo compacto de exportación ONNX con normalizador embebido y manifiesto de política.
- No se recomienda su uso en un robot físico: la model card indica explícitamente "simulation only, not for a real robot".

## Benchmarks y rendimiento
Los únicos datos de rendimiento publicados son los resultados de los cinco episodios de rating (en centímetros):

| Episodio de rating | Resultado (cm) |
|---|---|
| 1 | 169,04846 |
| 2 | 169,12572 |
| 3 | 168,82117 |
| 4 | 169,46369 |
| 5 | 168,55537 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas numéricas frente a las políticas base más allá de la afirmación de mejoras de "unos pocos milésimas de centímetro como máximo por episodio".

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y se trata de una política ONNX de control, por lo que la huella esperada es mínima (inferior a unos pocos MB), aunque no se publica el tamaño exacto de `policy.onnx`.
- GPU recomendadas: no disponible. Al ejecutarse a 50 Hz con observaciones de 61 dimensiones, es plausible su ejecución en CPU, pero la model card no lo confirma.
- Cabe en GPU de consumo: no disponible de forma explícita; por la naturaleza del modelo (política de control pequeña en ONNX) es esperable que sí, sin datos publicados.
- Opciones de despliegue: daemon microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-rating-v3-169003`; runtime ONNX estándar (ONNX Runtime) para inferencia directa.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Relación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-rating-v3-169003 | Política RL (ONNX) | 61-D obs / 14 acciones @ 50 Hz | Finetune de `microduck-tug-rating-v11` | no disponible | Hugging Face (0 descargas, 0 likes) |
| alinalabaz/microduck-tug-rating-v11 | Política RL | misma interfaz microduck | Base directa del modelo | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 | Política RL | misma interfaz microduck | Ancestro de la cadena de remixes | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd | Política RL | misma interfaz microduck | Ancestro de la cadena de remixes | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug15 | Política RL | misma interfaz microduck | Red usada en el resto de episodios | no disponible | Hugging Face |

No hay datos de parámetros, contexto ni benchmarks comparativos publicados para ninguno de estos modelos en la información disponible.

## Limitaciones y advertencias
- Uso restringido a simulación: la model card indica explícitamente "simulation only, not for a real robot".
- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificación o redistribución.
- Procedencia de remix: los episodios de rating provienen de entradas publicadas por otros autores (`alinalabaz`, `jrubiosainz`, GinDuck); el autor pide abrir una discusión si algún autor objeta, lo que implica un riesgo de atribución o consentimiento no resuelto.
- Entrenamiento no reproducible: exportado desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), sin detalle de hiperparámetros, algoritmo ni presupuesto de cómputo.
- Ganancia marginal: las mejoras sobre la política base son de milésimas de centímetro por episodio, dentro de un rango de resultados de aproximadamente 168,55 a 169,46 cm; la significancia estadística no se documenta.
- Cobertura limitada: solo se describen cinco episodios de rating; en el resto de episodios se usa la red sin cambios de `DenRakEiw/microduck-songkran-duck-tug15`, por lo que el comportamiento fuera de esos episodios no está caracterizado en esta ficha.
- Sin datos de sesgos, alucinación o idioma: no aplica en el sentido de un LLM, pero tampoco hay evaluación de robustez de la política ante perturbaciones, cambios de terreno o fallos de sensores.
- Repositorio vacío en apariencia (tamaño 0,0 GB, 0 descargas, 0 likes): conviene verificar la integridad de `policy.onnx` y `manifest.json` antes de su uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v3-169003
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v11
- Ancestro 1: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Ancestro 2: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Política usada en el resto de episodios: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug15
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; sin URL directa en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (URL no disponible)
