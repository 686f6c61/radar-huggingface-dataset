# BlairQ/codi-engine-qwen3.5-4b-test

## Resumen

BlairQ/codi-engine-qwen3.5-4b-test es un paquete de despliegue experimental publicado por el usuario BlairQ sobre el modelo base Qwen/Qwen3.5-4B, empaquetado con el formato propietario `codi-engine` (manifiesto `codi_hub_manifest_v1`, ficheros `.bacodi`, `.toolpack` y `.codirouter`). No se trata de un modelo entrenado desde cero, sino de una demo de enrutado jerárquico de herramientas de dos niveles: un router raíz que clasifica entre prosa, calendario, escalado y espacio de trabajo, y un segundo router dentro de espacio de trabajo que distingue entre audio y devops.

El paquete incluye cuatro ramas LoRA modulares (r=16, 14,8 MiB cada una) que añaden conjuntos de herramientas específicos: calendario, escalado, audio y devops. La arquitectura declarada es `qwen3_5_hybrid` con tamaño oculto de 2560 y 32 capas, y el perfil base `w4_lm8_g32` ocupa 2,1 GiB en cuantización W4 con vocabulario activo de 49152 tokens. El autor reporta un 100 % de enrutado correcto en vivo (131/131), 82,9 % de acierto en nombre de función y 200,4 tok/s de decodificación media en una RTX 3090.

Es relevante como ejemplo de empaquetado modular de tool calling: las ramas `.toolpack` se pueden descargar e intercambiar en caliente sin volver a bajar el modelo base, lo que reduce el coste de añadir o retirar capacidades de herramientas en producción. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_hybrid` (Qwen3.5-4B como base, con ramas LoRA y routers MlpRouterTree) |
| Parametros totales | no disponible (modelo base Qwen3.5-4B; el paquete ocupa 2,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 (`w4_lm8_g32`, perfil base de 2,1 GiB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bacodi` v1 (base), `.toolpack` v1 (ramas LoRA), `.codirouter` v1 (routers) |
| Tamano oculto / capas | 2560 / 32 |
| Vocabulario activo | 49152 |
| Hadamard rotado | si (semilla 20260924) |
| Version minima del motor | `codi-engine` 0.2.0 |
| Libreria | `codi-engine` |

## Arquitectura y entrenamiento

El paquete se construye sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros con arquitectura declarada `qwen3_5_hybrid` (2560 de dimensión oculta, 32 capas). Sobre ese base se aplica un perfil de cuantización W4 denominado `w4_lm8_g32`, con rotación Hadamard (semilla 20260924) para reducir el error de cuantización, y un vocabulario activo de 49152 tokens. El autor no documenta el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La capa diferencial es el sistema de enrutado y las ramas de herramientas. Un router raíz (`root`, 1,3 MiB) clasifica la entrada en cuatro clases: `prose`, `calendar`, `escalate` y `workspace`. Un segundo router (`workspace`, 1,3 MiB) subdivide esa clase en `audio` y `devops`. Cada rama es un LoRA de rango 16 (14,8 MiB) con perfil `toolpack_std` que expone un conjunto cerrado de herramientas: `calendar` incluye crear, cancelar, actualizar y listar eventos y buscar huecos libres; `audio` incluye mute, volumen, EQ y enrutado de salida; `devops` incluye health check, despliegue, logs, rollback y escalado de réplicas; `escalate` contiene una única herramienta de escalado. Todas las ramas incluyen `ask_clarification`.

El paquete se generó de extremo a extremo con la herramienta `codi-studio` y se distribuye mediante `codi_hub_manifest_v1`, lo que permite descargar ramas individuales sin volver a bajar el modelo base. No se documenta si hubo RLHF, DPO ni fases de ajuste adicionales más allá del entrenamiento de los LoRA.

## Capacidades

- Generación de texto en inglés en modo prosa, preservado al 100 % según el autor (20/20 con 230,8 tok/s).
- Tool calling estructurado mediante ramas `.toolpack` con conjuntos cerrados de funciones.
- Enrutado jerárquico de dos niveles: clasificación raíz y subclasificación dentro de `workspace`.
- Herramientas de calendario: crear, actualizar, cancelar y listar eventos, y buscar huecos libres.
- Herramientas de audio: silenciar, activar, ajustar volumen, configurar EQ y enrutar salida.
- Herramientas de devops: health check, despliegue de servicio, lectura de logs, rollback de release y escalado de réplicas.
- Herramienta de escalado a operador humano (`escalate`).
- Herramienta transversal `ask_clarification` en todas las ramas para pedir aclaraciones.
- Descarga e intercambio en caliente de ramas `.toolpack` sin recargar el modelo base.
- No se documentan capacidades de visión, audio de entrada, matemáticas avanzadas ni razonamiento multi-paso fuera del enrutado.

## Casos de uso

- Asistente de calendario integrado: la rama `calendar` expone creación, modificación, cancelación y búsqueda de huecos, de modo que un asistente corporativo puede resolver peticiones como "mueve la reunión del jueves a las 15:00" sin salir del paquete y con el router raíz derivando antes las consultas de prosa.
- Control de audio en dispositivos o escritorios: la rama `audio` permite silenciar, ajustar volumen, configurar ecualización y enrutar salida, útil en asistentes de voz o paneles de control local donde el modelo decide la herramienta y los parámetros.
- Automatización de operaciones devops: la rama `devops` cubre health check, despliegue, logs, rollback y escalado, adecuada para un bot de guardia que recibe alertas y ejecuta acciones acotadas con trazabilidad por herramienta.
- Enrutado de peticiones mixtas en producción: el router raíz separa prosa de acciones y el router `workspace` desambigua entre audio y devops, lo que evita cargar todas las herramientas en un único prompt y reduce el coste de contexto.
- Despliegue con presupuesto de VRAM ajustado: el perfil W4 de 2,1 GiB más ramas de 14,8 MiB cabe en GPUs de consumo (el autor reporta 200,4 tok/s en RTX 3090), lo que permite servir el paquete en estaciones de trabajo o edge.
- Iteración rápida de catálogos de herramientas: al ser ramas `.toolpack` descargables por separado, un equipo puede publicar una nueva versión de una rama (por ejemplo `devops@v2`) sin redistribuir el modelo base de 2,1 GiB.
- Escalado a humano en flujos de soporte: la rama `escalate` con una única herramienta permite derivar conversaciones que el modelo no debe resolver, con una tasa reportada de 8/8 en nombre de función.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Enrutado W4 en vivo (2 niveles) | 100,0 % (131/131) | Release v1.0.0 |
| Acierto en nombre de funcion (FnName) | 82,9 % | Release v1.0.0 |
| Escalado (FnName) | 8/8 | Rama `escalate` |
| Preservacion de prosa | 100,0 % (20/20) | 230,8 tok/s |
| Decodificacion media | 200,4 tok/s | RTX 3090 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el perfil base W4 ocupa 2,1 GiB y cada rama LoRA 14,8 MiB; con overhead de runtime y routers (1,3 MiB cada uno) el paquete completo se mueve en torno a 2,3 GB de pesos.
- GPU recomendadas: el autor reporta 200,4 tok/s de decodificación media en una RTX 3090; por tamaño, el paquete debería caber en GPUs de consumo con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, según el dato del autor para RTX 3090; no se documentan pruebas en GPUs de gama inferior.
- Opciones de despliegue: el paquete usa el runtime propietario `codi-engine` (versión mínima 0.2.0) con `codi_runtime.hub.CodiHubClient`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 200,4 tok/s de decodificación media y 230,8 tok/s en preservación de prosa, ambos en RTX 3090 según el autor.
- Descarga selectiva: `download_toolpack` permite bajar una sola rama; `download_release` descarga el bundle completo con perfil base fijado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlairQ/codi-engine-qwen3.5-4b-test | base Qwen3.5-4B (no disponible el desglose) | no disponible | Tool calling modular con routers y ramas LoRA | Apache 2.0 | Hugging Face, runtime `codi-engine` |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |
| Otros paquetes de tool calling sobre modelos 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia claro es el propio modelo base Qwen/Qwen3.5-4B, del que este paquete hereda arquitectura y licencia Apache 2.0 y al que añade el sistema de enrutado y las ramas de herramientas.

## Limitaciones y advertencias

- Modelo experimental: el identificador incluye `test`, tiene 0 descargas y 0 likes, y se publicó y actualizó el mismo día (22 de diciembre de 2026), por lo que no hay validación externa.
- Idioma limitado al inglés (`en`); no se declara soporte multilingüe.
- Dependencia de un runtime propietario: requiere `codi-engine` 0.2.0 o superior y formatos `.bacodi`, `.toolpack` y `.codirouter`; no hay evidencia de exportación a GGUF, safetensors estándar ni compatibilidad con vLLM, llama.cpp u Ollama.
- Catálogo de herramientas cerrado: cada rama expone un conjunto fijo de funciones; añadir herramientas nuevas exige generar una rama `.toolpack` adicional con `codi-studio`.
- Riesgo de alucinación en tool calling: el 82,9 % de acierto en nombre de función implica que aproximadamente una de cada seis llamadas puede seleccionar una herramienta incorrecta o mal nombrada; en producción conviene validar parámetros y nombres antes de ejecutar acciones como `devops_rollback_release` o `devops_deploy_service`.
- Acciones con efecto real: las ramas `devops` y `calendar` incluyen operaciones destructivas o de despliegue; se recomienda ejecutar con permisos acotados y confirmación humana.
- Sin datos de contexto: no se especifica la longitud de ventana, lo que impide planificar conversaciones multi-turno largas con garantías.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K): las métricas reportadas son internas del autor y se refieren solo al enrutado y a la preservación de prosa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de desplegar.
- Sesgos: no se documentan análisis de sesgo ni evaluación de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BlairQ/codi-engine-qwen3.5-4b-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
