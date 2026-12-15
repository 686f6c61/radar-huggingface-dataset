# hanxuan2003/ForceBench-Prompt-Fusion

## Resumen

ForceBench-Prompt-Fusion es un repositorio de pesos que contiene ocho checkpoints específicos de tarea del modelo pi0.5 (un modelo visión-lenguaje-acción, VLA, orientado a robótica) entrenados para el método Prompt Fusion dentro del benchmark ForceBench. Lo publica el usuario hanxuan2003 en Hugging Face y su propósito es servir como referencia reproducible de los resultados del manuscrito ICRA sobre manipulación robótica con retroalimentación de fuerza: en lugar de un único modelo generalista, se distribuyen ocho políticas especializadas, una por tarea de simulación.

El dato técnico distintivo es que el estado del robot se amplía con la llave de fuerza de seis ejes (wrench) antes de la tokenización del estado en pi0.5, de modo que el modelo recibe información de contacto físico además de la observación visual y la instrucción. Cada checkpoint ocupa aproximadamente 12,44 GB, con un total de 99,53 GB (92,70 GiB) para los ocho, y se distribuye en formato Orbax/OCDBT (JAX), no en safetensors ni GGUF.

Es relevante ahora porque documenta tasas de éxito por tarea (desde el 88 % en Weight Sort hasta el 2,5 % en Stove Press) con trazabilidad completa a registros de evaluación guardados, aunque el propio autor advierte de que la compatibilidad del cargador público con estos ficheros exactos aún no está verificada y de que se trata de una publicación de pesos, no de un entorno ejecutable completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, base PaliGemma/Gemma); no se detalla la configuración exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato Orbax/OCDBT, sin cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (términos Gemma para el base pi0.5; el código ForceBench es MIT y OpenPI Apache) |
| Formato de pesos | Orbax/OCDBT (JAX), directorio `checkpoints/<tarea>/9999` con `params/`, `assets/` y `_CHECKPOINT_METADATA` |

## Arquitectura y entrenamiento

El modelo se apoya en pi0.5, un VLA de la familia PaliGemma/Gemma que combina un codificador visual, un modelo de lenguaje y una cabeza de acciones para control robótico. La innovación de este release es la fusión de prompt: el vector de estado del robot de siete dimensiones se amplía con la llave de fuerza de seis ejes (wrench) antes de la tokenización del estado, de forma que la política condiciona sus acciones tanto en la observación visual como en la lectura de fuerza. El entrenamiento se realizó en simulación sobre las ocho tareas de ForceBench (Weight Sort, CoM Sort, Faucet Turn, Faucet Direction, Stove Turn, Stove Press, Drawer Pull y Nut Thread).

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, ni de si se aplicó RLHF, DPO u otro ajuste posterior. Tampoco se detalla la configuración exacta del modelo (capas, dimensiones, tokenizador), que el autor indica explícitamente como necesaria para la inferencia y no incluida en el release. Los checkpoints son directorios Orbax/OCDBT, no ficheros `.pt` o `.safetensors`, y el estado del optimizador y las cachés de entrenamiento no se incluyen.

## Capacidades

- Control robótico de manipulación en simulación mediante políticas visión-lenguaje-acción específicas por tarea.
- Condicionamiento en fuerza: integración de la llave de fuerza de seis ejes en el estado del robot antes de la tokenización.
- Percepción visual y seguimiento de instrucciones en inglés (idioma declarado: en).
- Ejecución de tareas de precisión como Weight Sort, CoM Sort, giro de grifo, giro y pulsación de fogón, apertura de cajón y roscado de tuerca.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento explícito, visión general fuera del entorno robótico, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Evaluación reproducible de investigación en robótica: los ocho checkpoints permiten reproducir las tasas de éxito del manuscrito ICRA por tarea (200 semillas, 300–499) y comparar métodos de fusión de fuerza bajo el mismo protocolo.
- Manipulación con retroalimentación de fuerza en simulación: para tareas como Faucet Turn o Stove Press, el modelo usa la llave de fuerza de seis ejes para ajustar la acción ante contacto físico, algo que un VLA puramente visual no captura.
- Clasificación y ordenación de objetos: Weight Sort (88 %) y CoM Sort (56,5 %) sirven como referencia para políticas de clasificación por peso y centro de masa en entornos simulados.
- Apertura y manipulación de mecanismos: Drawer Pull (23 %) y Nut Thread (34 %) son casos de uso para políticas que requieren alineación fina y control de contacto.
- Línea base para comparativas de métodos: el identificador público F2 y los resultados congelados en `results/paper_reference.json` permiten usarlo como referencia frente a otros métodos de fusión de fuerza en ForceBench.
- Desarrollo de pipelines de entrenamiento y evaluación en JAX/Orbax: el release sirve para validar cargadores, normalización de tareas y contratos de observación antes de desplegar políticas en simulación.
- Estudio de límites de las políticas VLA: las tareas con baja tasa (Stove Press, 2,5 %) son útiles para analizar fallos de contacto y calibración de fuerza en investigación.

## Benchmarks y rendimiento

Tasas de éxito reportadas en el manuscrito ICRA, respaldadas por registros de evaluación guardados (200 semillas por tarea, semillas 300–499). El autor aclara que no son resultados de nuevos rollouts ni de una reproducción end-to-end.

| Tarea | Checkpoint | Éxitos / 200 | Tasa | Payload (GB) |
|---|---|---:|---:|---:|
| Weight Sort | `checkpoints/weight_sort/9999` | 176 | 88 % | 12,442 |
| CoM Sort | `checkpoints/rattle_sort/9999` | 113 | 56,5 % | 12,442 |
| Faucet Turn | `checkpoints/faucet_turn/9999` | 42 | 21 % | 12,442 |
| Faucet Direction | `checkpoints/faucet_force_turn/9999` | 83 | 41,5 % | 12,442 |
| Stove Turn | `checkpoints/stove_turn_on/9999` | 32 | 16 % | 12,442 |
| Stove Press | `checkpoints/stove_press_turn/9999` | 5 | 2,5 % | 12,442 |
| Drawer Pull | `checkpoints/radmanso_drawer_sort_table/9999` | 46 | 23 % | 12,442 |
| Nut Thread | `checkpoints/nut_thread/9999` | 68 | 34 % | 12,441 |

Nota del autor para Faucet Direction: hay que leer `summary.success_report`, copiar `outcome.criteria` y sustituir solo la condición de ángulo final por la regla de cota inferior, conservando el resto; no debe usarse `final_success_report` ni el éxito en cualquier fotograma. Los contadores online de ángulo acotado difieren de estas tasas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa 12,442 GB en disco (formato Orbax/OCDBT), por lo que se requiere al menos esa huella de memoria de pesos más el estado de inferencia, sin cifra oficial publicada.
- GPU recomendadas: no disponible; el stack es JAX/Orbax, sin requisitos de GPU documentados en la información proporcionada.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: carga mediante el cargador público de ForceBench (JAX/Orbax); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un formato GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.
- Advertencia de despliegue: el release es solo de pesos; se necesita el runtime congelado correspondiente, la configuración exacta del modelo, el tokenizador y la normalización original. La compatibilidad del cargador público con estos ficheros exactos está sin verificar (ver `RUNTIME.md`).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna del propio benchmark, el método se identifica como F2 dentro de la familia de checkpoints de ForceBench (48 checkpoints de tarea/método en seis repositorios de force-fusion), pero no se ofrecen cifras de alternativas para comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Es un release de pesos, no un entorno ejecutable: faltan runtime congelado, configuración exacta, tokenizador y normalización original; la compatibilidad del cargador público con estos checkpoints exactos no está verificada.
- Las tasas reportadas provienen del manuscrito y de registros guardados, no de nuevos rollouts ni de una reproducción end-to-end.
- Cada checkpoint es específico de una tarea; no hay un modelo único generalista que cubra las ocho tareas.
- El rendimiento es muy desigual: desde 88 % en Weight Sort hasta 2,5 % en Stove Press, lo que limita su uso en tareas de contacto fino.
- Licencia Gemma heredada de PaliGemma/Gemma, con sus términos y restricciones de uso; es distinta de las licencias MIT de ForceBench y Apache de OpenPI. Los datasets de entrenamiento, assets del tokenizador y assets del simulador no se incluyen.
- Idioma declarado únicamente inglés.
- No se documentan sesgos, riesgo de alucinación ni comportamiento fuera del entorno de simulación de ForceBench.
- El repositorio ocupa 99,5 GB; el autor recomienda descargar solo la tarea necesaria y preservar el directorio completo, incluidos todos los shards y assets de normalización.
- No se deben fabricar recibos de checkpoint ni desactivar la protección de identidad del cargador público.

## Enlaces

- Hugging Face: https://huggingface.co/hanxuan2003/ForceBench-Prompt-Fusion
- Código ForceBench (revisión inspeccionada): https://github.com/forcebench-platform/ForceBench/tree/31acf7353d2f723985e6576a5708f67a81707d61
- Documentación de la familia de modelos (pi05, método F2): https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/baselines/pi05/README.md
- Resultados congelados del paper: https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/results/paper_reference.json
- Protocolo del paper: https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/configs/paper_protocol.json
- Ficheros del repo relevantes: `RUNTIME.md`, `PROVENANCE.json`, `RELEASE_SCOPE.md`, `MODIFICATIONS.md`, `SHA256SUMS`, `LICENSES.md`, `LICENSE_GEMMA.txt`, `LICENSE_GEMMA_CURRENT.md`, `NOTICE`
