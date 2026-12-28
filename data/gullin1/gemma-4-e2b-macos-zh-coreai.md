# Gullin1/gemma-4-E2B-macos-zh-coreai

## Resumen

`gemma-4-E2B-macos-zh-coreai` es un ajuste fino mediante QAT-LoRA del modelo `google/gemma-4-E2B-it-qat-mobile-transformers` de Google, reempaquetado sobre el grafo NPU oficial de Apple Core AI (`.litertlm`) publicado por `litert-community`. Lo desarrolla LinGe (麟哥) como proyecto comunitario independiente, no oficial de Google ni de Apple, y esta orientado a la toma de decisiones de escritorio en macOS sobre Apple Silicon, con el chino como idioma principal y el ingles como secundario.

El modelo resuelve un problema acotado: interpretar ordenes de usuario en chino para elegir una ruta de accion en el escritorio (abrir una aplicacion, navegar a un ajuste del sistema, hacer clic en un elemento de interfaz, extraer un comando de una linea o escalar a un LLM en la nube) y ejecutarlas en local sin llamadas a API. Es relevante porque demuestra que un ajuste fino de solo 24,3 MB en delta QAT-LoRA, aplicado en sitio sobre un grafo NPU ya optimizado, puede elevar de forma sustancial la precision de tareas de enrutamiento y grounding respecto al modelo base.

El paquete desplegable es un `.litertlm` de 2,97 GiB, basado en la familia Gemma 4 E2B (variante "effective 2B"), cuya ejecucion en el Motor Neuronal de Apple (M1 a M5, macOS 27 o superior) reporta latencias p50 de 40 a 130 ms en las tareas medidas. La longitud de contexto no consta en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (variante QAT mobile), empaquetado como grafo NPU `.litertlm` de Apple Core AI; el autor no detalla la arquitectura interna |
| Parametros totales | No disponible (familia Gemma 4 E2B; no se especifica el recuento exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion QAT (quantization-aware training) del modelo base, ajustada con LoRA cuantizado por rejilla dispersa (`delta_qat_lora_v3.npz`, 24,3 MB); no se enumeran esquemas concretos como int4 o int8 |
| Idiomas soportados | Chino (principal) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle Core AI para macOS) y delta `delta_qat_lora_v3.npz` reempaquetable |
| Libreria | litert-lm |
| Tamano del repositorio | 3,2 GB (bundle de 2,97 GiB; SHA-256 `3b90e6a0c7352385c68b4c2b19cea45039c389338a84b156112c9cc9c28fa9f3`) |
| Modelo base | `google/gemma-4-E2B-it-qat-mobile-transformers`, `litert-community/gemma-4-E2B-it-litert-lm` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B en su variante `it-qat-mobile`, entrenada con cuantizacion consciente de la cuantizacion para despliegue movil, a la que el autor aplica un ajuste fino LoRA. El delta resultante es disperso y "grid-locked" (rejilla fija) y ocupa 24,3 MB, lo que permite reempaquetarlo en sitio sobre el grafo oficial `gemma-4-E2B-it_coreai_4k.litertlm` que usa el Motor Neuronal de Apple mediante `scripts/repack_coreai.py`. El bundle final se ejecuta con la libreria `litert-lm` y el SDK `ai-edge-litert-sdk-apple-coreai`.

El conjunto de datos de ajuste contiene 46.180 filas de entrenamiento y 2.025 de validacion, sanitizadas, en chino y en ingles, centradas en tareas de escritorio de macOS (enrutamiento de 10 vias, grounding de elementos de interfaz, verificacion de seguridad, extraccion de comandos, accesos directos, busqueda con envio, homofonos de ASR en chino y dialogos generales bilingues). No se especifica el volumen de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales; el ajuste se describe como QAT-LoRA. La model card reporta que se conserva la capacidad de conversacion general (3/3 en la prueba de cordura bilingue, sin olvido).

## Capacidades

- Enrutamiento de escritorio de 10 vias: clasificar una orden en chino hacia rutas como clic, abrir aplicacion, abrir ajuste del sistema, busqueda o escalado a un LLM en la nube.
- Grounding de elementos de interfaz: decidir si un elemento objetivo esta presente en la pantalla y, cuando no existe, rechazarlo devolviendo `none`.
- Verificacion de seguridad con respuestas `yes`/`no` antes de ejecutar una accion.
- Extraccion de comandos de una linea.
- Manejo de acciones extremas de macOS: 41 accesos directos profundos a Ajustes del Sistema, navegacion de navegador a un sitio concreto, Atajos y busqueda con envio de formulario.
- Tolerancia a errores de homofonos procedentes de ASR en chino, con 90,0 % (18/20) en esa prueba.
- Dialogo bilingue chino-ingles de caracter general, conservado tras el ajuste.
- Ejecucion nativa en el Motor Neuronal de Apple (M1 a M5) con el SDK Apple Core AI, sin llamadas a la nube.
- No se declaran capacidades de vision, audio ni tool calling generico; la model card no las menciona.

## Casos de uso

- Control de escritorio por voz en macOS: transcribir una orden en chino y clasificarla en una de las 10 rutas para que un agente local ejecute el clic o la apertura de aplicacion; encaja por las latencias p50 de 40 a 130 ms y por el entrenamiento con homofonos de ASR.
- Acceso rapido a ajustes del Sistema: abrir directamente las pantallas de Ajustes mediante los 41 accesos directos profundos cubiertos (por ejemplo, "外观" en la traza del ejemplo); adecuado por su 91,7 % estricto en la suite macOS-Extreme.
- Automatizacion de navegador y formularios: resolver ordenes del tipo "abrir el navegador y entrar en un sitio", enrutando a la URL y ejecutando la busqueda con envio; util en asistentes de productividad que evitan la nube.
- Guardrail de seguridad en asistentes de escritorio: intercalar una verificacion `yes`/`no` antes de cada accion critica; la prueba de seguridad obtiene 100,0 % (20/20) sobre 20 casos.
- Enrutado hibrido local-nube: decidir cuando una peticion debe escalarse a un LLM remoto (el modelo devuelve la ruta `x`, como en el ejemplo de un plan de negocio de cinco paginas), funcionando como clasificador de coste cero en la NPU.
- Asistente local con privacidad para usuarios chinos: un motor de decision que corre integramente en el dispositivo sin envio de datos personales a la nube, con chino como idioma nativo.
- Automatizacion con Atajos: ejecutar ordenes que resuelven a accesos de Shortcuts y busquedas combinadas, util en flujos personales sobre MacBook con chip M.
- Extraccion de comandos para aprendizajes de una sola linea: convertir una peticion en chino en un comando ejecutable (100 % en la suite de 30 casos).

## Benchmarks y rendimiento

Resultados publicados por el autor en un benchmark ciego de 200 casos no vistos sobre Apple M5 con system prompt neutro, comparados con el modelo base oficial `gemma-4-E2B-it`. No se presentan MMLU, HumanEval, GSM8K, MMLU-Pro, C-Eval ni otros benchmarks academicos, y no hay datos de un segundo modelo de referencia.

| Tarea | Base oficial | Ajuste fino v3 | Mejora | Latencia p50 en NPU M5 |
|---|---|---|---|---|
| Enrutador de escritorio de 10 vias (40 casos) | 65,0 % (26/40) | 100,0 % (40/40) | +35,0 pp | 80,6 ms |
| Grounding de elementos de UI: decision (30 casos) | 86,7 % (26/30) | 96,7 % (29/30) | +10,0 pp | 55,7 ms |
| Rechazo de objetivo ausente (`none`) | 50,0 % | 100,0 % | +50,0 pp | No disponible |
| Verificacion de seguridad (`yes`/`no`, 20 casos) | 100,0 % (20/20) | 100,0 % (20/20) | 0,0 pp | 40,3 ms |
| Suite base de 90 casos (global) | 80,0 % (72/90) | 98,9 % (89/90) | +18,9 pp | No disponible |
| Extraccion de comando de una linea (30 casos) | 0,0 % | 100,0 % (30/30) | +100,0 pp | 129,6 ms |
| Suite macOS-Extreme de 60 casos | No disponible | 91,7 % estricto / 96,7 % en ejecucion | No disponible | 207,0 ms |
| Homofonos de ASR en chino y ventanas de macOS (20 casos) | No disponible | 90,0 % (18/20) | No disponible | 49,1 ms |
| Total de 200 casos | No disponible | 96,0 % estricto (192/200), 97,5 % en ejecucion (195/200) | No disponible | No disponible |
| Cordura de chat bilingue | 3/3 | 3/3 (sin olvido) | No disponible | No disponible |

El autor reporta en la demo un tiempo de carga en el Motor Neuronal de Apple de 6.845 ms y un prellenado de la cache KV de la pantalla AX de macOS de 147,4 ms.

## Requisitos de hardware

- Bundle `.litertlm` de 2,97 GiB; el pico de memoria depende del runtime `litert-lm`, no publicado en detalle. Con el delta LoRA de 24,3 MB se puede reempaquetar sobre el grafo oficial `gemma-4-E2B-it_coreai_4k.litertlm`.
- Hardware objetivo: Apple Silicon con Motor Neuronal, M1 a M5, en macOS 27 o superior; el benchmark se realizo en un Apple M5 MacBook Air.
- No es compatible con GPU x86 ni con NVIDIA: el artefacto es un grafo NPU de Core AI y no se distribuyen pesos GGUF ni safetensors.
- Latencias medidas en M5: p50 de 40,3 ms (seguridad), 49,1 ms (homofonos de ASR), 55,7 ms (grounding), 80,6 ms (enrutador), 129,6 ms (extraccion de comandos) y 207,0 ms (suite macOS-Extreme); el extremo superior de la horquilla declarada es 130 ms.
- Despliegue: `pip install --pre litert-lm-nightly ai-edge-litert-sdk-apple-coreai-nightly`, descarga con `huggingface_hub` y ejecucion con `demo_npu.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `google/gemma-4-E2B-it-qat-mobile-transformers` | Modelo base oficial de Google | Familia E2B; cifra exacta no disponible | No disponible | Apache-2.0 | Sobre el que se aplica el ajuste LoRA; en el benchmark del autor rinde por debajo en enrutamiento (65 %) y grounding (86,7 %) |
| `litert-community/gemma-4-E2B-it-litert-lm` | Grafo NPU oficial en `.litertlm` | Mismo modelo base | No disponible | Apache-2.0 | Es el contenedor sobre el que se reempaqueta el delta; no es un ajuste fino en chino |
| `gemma-4-E2B-macos-zh-coreai` (este modelo) | Ajuste comunitario en chino sobre los dos anteriores | Familia E2B; cifra exacta no disponible | No disponible | Apache-2.0 | Precision reportada del 96,0 % estricto en 200 casos de escritorio; sin benchmarks academicos |

No hay comparaciones con modelos de la misma tarea (control de escritorio en chino sobre NPU) en la informacion disponible, ni datos de contexto o parametros exactos.

## Limitaciones y advertencias

- Dominio muy estrecho: el ajuste esta orientado a decisiones de escritorio en macOS con salidas estructuradas (rutas, `yes`/`no`, `none`, URL, comando); no se reporta su rendimiento como modelo generativo general mas alla de 3/3 en una prueba de cordura.
- Riesgo de alucinacion o clasificacion erronea relevante en produccion: con un 96,0 % estricto en 200 casos, queda un 4 % de fallos, lo que exige verificacion y confirmacion del usuario antes de ejecutar acciones destructivas.
- Bechmarks medidos solo sobre Apple M5: no hay datos de M1, M2, M3 ni M4, ni de distintos tamaños de pantalla o resoluciones; las latencias variaran.
- Requiere macOS 27 o superior y Apple Silicon; no sirve para servidores Linux, Windows ni GPU NVIDIA.
- Idiomas limitados a chino e ingles; no hay evaluacion en castellano ni en otros idiomas, y el comportamiento fuera de esos dos idiomas puede degradarse.
- Licencia Apache-2.0 en lo que respecta a los pesos y al codigo publicados, pero se trata de un ajuste comunitario derivado de Gemma 4; los terminos de uso pueden verse afectados por las condiciones de Google para la familia Gemma, por lo que conviene revisarlos antes de un uso comercial a gran escala.
- Proyecto con muy poca adopcion (3 descargas, 0 marcas de "me gusta") y creado el mismo dia de la consulta; no hay validacion independiente de los benchmarks, que son del autor.
- Dependencias en estado de prelanzamiento: `litert-lm-nightly` y `ai-edge-litert-sdk-apple-coreai-nightly`, con riesgo de rotura de API.
- No se declaran mecanismos de seguridad adicionales en la model card; la conformidad con RLHF/DPO no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Gullin1/gemma-4-E2B-macos-zh-coreai
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Grafo oficial en `.litertlm`: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Repositorio de codigo, scripts y documentacion: https://github.com/jackliu1138-gif/gemma4-macos-npu-zh
- Espejo en ModelScope: https://modelscope.cn/models/youmende/gemma-4-E2B-macos-zh-coreai
- Perfil del autor en X: https://x.com/liu1158
