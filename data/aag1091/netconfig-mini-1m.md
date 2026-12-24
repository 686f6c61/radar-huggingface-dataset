# aag1091/NetConfig-Mini-1M

## Resumen
NetConfig-Mini-1M es un conjunto de modelos transformer de muy pequeno tamano (family Mini) desarrollados por Avinash Gosavi (usuario de Hugging Face `aag1091`), orientados a la planificacion de configuracion de red en un escenario simulado de conmutador de cuatro puertos con VLANs. La version estable, Trial 116, es un transformer de 1.036.336 parametros entrenado con peticiones sinteticas que previsualiza cambios en VLAN de datos, VLAN de voz y pertenencia a trunks, sin interfaz real con dispositivos de red. El repositorio tambien aloja variantes de 500K, 1M, 2M, 5M y 10M parametros bajo un diseno v12 con una base compartida y habilidades cargables (cancelacion, proteccion, aclaracion, permisos, waypoints y conteo de rutas).

El modelo resuelve un problema acotado de traduccion de lenguaje natural a planes de configuracion de red, con un parser que aporta roles y valores de VLAN y un compilador que verifica conflictos. Su relevancia practica radica en que sirve como banco de pruebas para investigacion reproducible en IA de borde (edge AI), con tamanos que caben holgadamente en CPU y en placas como Jetson, y con protocolos de verificacion por checksums. Las puntuaciones publicadas incluyen el parser y el compilador; el propio autor advierte que no se ha realizado validacion sobre hardware real ni se ha demostrado exactitud sobre peticiones nuevas.

La informacion disponible no detalla la arquitectura interna mas alla de "transformer", no especifica la longitud de contexto, los idiomas de entrenamiento ni la licencia, por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parametros totales | 1.036.336 (Trial 116, variante 1M); la familia incluye variantes de 500K, 1M, 2M, 5M y 10M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los archivos se distribuyen en safetensors/PyTorch) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors/PyTorch; runners empaquetados en ZIP (mini-1M-v12.zip, mini-500K-v12.zip, etc.) |

## Arquitectura y entrenamiento
El modelo es un transformer de 1.036.336 parametros, entrenado sobre peticiones sinteticas para un escenario de conmutador simulado de cuatro puertos con VLANs de datos, VLANs de voz y pertenencia a trunk. La version v12 usa una base compartida por tamano y habilidades cargables de forma independiente: cancelacion, proteccion, aclaracion, permisos, waypoints y conteo de rutas. El sistema completo combina el modelo con un parser que mapea valores de puerto y VLAN a alias y asigna roles, mas un compilador externo que detecta conflictos antes de generar el plan final.

Los adaptadores se entrenaron con 4.766 ejemplos sinteticos podados; errores publicos informaron del preprocesado. No se documentan tokens totales de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El modelo puede generar un plan de cambios o pedir aclaracion. Las predicciones no deben ejecutarse nunca sobre equipos reales segun el propio autor.

## Capacidades
- Generacion de planes de configuracion de red para un conmutador simulado de cuatro puertos (VLAN de datos, VLAN de voz, trunk).
- Generacion de aclaraciones cuando falta informacion o el caso no es claro.
- Habilidades separadas en la familia v12: cancelacion, proteccion, aclaracion, permisos, waypoints y conteo de rutas.
- Soporte de parsing asistido de valores de puerto y VLAN mediante alias externos.
- Verificacion de conflictos mediante compilador externo.
- Salida en ingles.
- No dispone de tool calling, agentes, vision, audio ni razonamiento multi-paso general; no es un modelo conversacional de proposito general.
- No hay interfaz directa con dispositivos de red ni capacidad de aplicar cambios.

## Casos de uso
- Validacion reproducible de experimentos: ejecutar `benchmark.py --smoke` para verificar integridad de pesos con `SHA256SUMS` y comparar predicciones contra la referencia guardada, util como banco de pruebas en entornos aislados.
- Investigacion en IA de borde: despliegue en placas como Jetson con PyTorch compatible con JetPack para medir latencia en CPU y GPU de un transformer de ~1M de parametros.
- Generacion de planes de VLAN en simulacion: el modelo propone cambios sobre VLAN de datos y voz en un entorno de laboratorio, y el plan se revisa manualmente antes de cualquier aplicacion real.
- Estudio de compuestos de seguridad: analizar como responde el sistema ante negaciones, puertos protegidos y peticiones de cancelacion, comparando con reglas escritas a mano.
- Educacion y formacion: usar el planning de VLAN sobre un conmutador simulado para practicar redes sin riesgo de afectar infraestructura real.
- Evaluacion comparativa de tecnicas de parsing y compilacion: fijar el modelo como baseline mientras se itera en parser y compilador, aprovechando que las puntuaciones divulgadas incluyen ambos componentes.
- Reproducibilidad de incidentes: los informes de recuperacion y verificacion del autor permiten reejecutar trazados historicos con manifiestos de descarga versionados.

## Benchmarks y rendimiento

| Sistema | Mini Tasks /512 | Ambos correctos /256 | NetConfig /214 |
|---|---:|---:|---:|
| Trial 116 con skills | 508 | 252 | — |
| 500K (v12) | 508 | 252 | 62 |
| 1M (v12) | 508 | 252 | 74 |
| 2M (v12) | 504 | 248 | 88 |
| 5M (v12) | 508 | 252 | 77 |
| 10M (v12) | 508 | 252 | 102 |
| Reglas escritas a mano con entradas actualizadas | 504 | 248 | — |

Notas adicionales del informe:
- En el test publico de desarrollo, la variante 5M evito ocho ediciones no deseadas que las reglas permitian y paso por alto cuatro cambios legitimos.
- Ninguno de los seis sistemas propuso ediciones en los 96 casos que requerian proteccion, cancelacion o confirmacion.
- Los seis sistemas fallaron 32 de 320 comprobaciones de redaccion de conmutador.
- Los cinco sistemas Mini generales superaron 1.665/1.665 traducciones de NetConfEval Step 1 y 1.637/1.680 casos de conflicto conjunto.
- Las puntuaciones incluyen parser y compilador; no se realizo validacion sobre hardware.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja por el tamano (~1M de parametros en Trial 116, hasta 10M en la variante mayor); no se publican cifras concretas.
- GPU recomendadas: el runner soporta `--device cpu` y `--device cuda`; no se especifican GPUs objetivo, aunque el material menciona compatibilidad con Jetson (build de PyTorch compatible con JetPack).
- Cabe sobradamente en GPU de consumo (cualquier RTX/CUDA con soporte de PyTorch reciente) y en CPU; el repositorio completo ocupa 0,4 GB.
- Opciones de despliegue: runner propio (`benchmark.py`, `mini-runner-v12.zip`, `engine.py`), con Python 3.10+ (v12 requiere 3.12), NumPy, PyTorch, safetensors y tokenizers. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican datos; el protocolo de tiempos esta descrito en el informe completo de Trial 116.

## Comparativa con modelos similares
No disponible. La informacion solo menciona como referencia comparativa Qwen3-4B en el estudio de incidentes, y reglas escritas a mano como baseline, pero no ofrece tabla de parametros, contexto, rendimiento y licencia para modelos directamente equivalentes en la tarea.

## Limitaciones y advertencias
- Es un modelo experimental y draft: el autor recomienda tratar los archivos como material de investigacion sujeto a revision.
- No se validado sobre hardware real; no puede usarse para ejecutar cambios en redes de produccion.
- Las puntuaciones publicadas proceden de un test de desarrollo publico y de prompts de desarrollo reutilizados; no establecen exactitud sobre peticiones nuevas.
- La negacion, los puertos protegidos y las topologias no familiares pueden provocar errores.
- Solo soporta ingles.
- La licencia no esta indicada, por lo que conviene contactar con el autor antes de un uso comercial.
- La longitud de contexto no se ha publicado; el planner espera entradas de cuatro lineas (peticion, puertos actuales y permiso de reemplazo).
- Las predicciones nunca deben ejecutarse directamente; el propio autor lo advierte de forma explicita.
- Para el benchmark YANG de 648 casos hay que usar otro modelo: NetConfig YANG (`aag1091/netconfig-yang-inkling-2-mini`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aag1091/NetConfig-Mini-1M
- Web del proyecto: https://www.avinashgosavi.com/netconfig/
- Sobre el autor: https://www.avinashgosavi.com/about/
- Estudio de incidentes de cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Resultados del estudio de incidentes: https://slm.aag1091.com/incident-comparison/NetConfig-results.html
- Issues / estudio abierto: https://github.com/aag1091-alt/netconfig-openenv/issues/1
- Como ejecutar v12: https://github.com/aag1091-alt/netconfig-slm/tree/main/mini-tasks/skills-v12
- Manifiestos historicos de descarga: https://github.com/aag1091-alt/netconfig-slm/tree/main/mini-tasks/v1/releases
- Runner v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-runner-v12.zip
- Checksums v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/SHA256SUMS-v12.txt
- Puntuaciones v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-skills-v12.csv
- Paquete Trial 116 v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-trial116-v12.zip
- Paquete 1M v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-1M-v12.zip
- Paquete 5M v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-5M-v12.zip
- Paquete 10M v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-10M-v12.zip
- README completo de Trial 116: https://huggingface.co/aag1091/NetConfig-Mini-1M/blob/cc151dc501698d5205716d543d7a138e43fb0e2a/README.md
- README anterior y notas detalladas: https://huggingface.co/aag1091/NetConfig-Mini-1M/blob/a55806ef48125b8cd9b6db1c66a8e19db869d934/README.md
- Modelo NetConfig YANG: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
