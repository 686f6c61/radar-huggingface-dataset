# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantizacion de 4 bits en formato MLX del modelo `null-space/gemma-4-31b-it-abliterated`, que a su vez es una version "abliterated" (sin direccion de rechazo) de Gemma 4 31B instruct de Google. El modelo lo publica el desarrollador independiente Matt Macosko (cuenta `divinetribe` en Hugging Face, `nicedreamzapp` en GitHub) como parte de su pila `claude-code-local`, orientada a ejecutar agentes de codigo completamente en local sobre Apple Silicon.

La relevancia practica del modelo es su huella: 17,3 GB en disco permiten ejecutar un modelo de aproximadamente 30.700 millones de parametros en un Mac con 32 GB de memoria unificada, y con holgura en equipos de 64 GB o mas, sin necesidad de nube ni clave de API. La cuantizacion es afín de 4 bits con tamano de grupo 64, en safetensors MLX, y el autor reporta unos 15 tokens por segundo en un M4 Max con `mlx-lm` 0.21 o superior.

Se trata, por tanto, de una ficha de inferencia local mas que de un modelo nuevo: no introduce arquitectura propia, sino que empaqueta el Gemma 4 31B abliterated en un formato que `mlx-lm` puede cargar directamente. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), segun tags del autor; detalles no disponibles |
| Parametros totales | 30.697.345.280 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, group size 64 (MLX); el modelo base esta en BF16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 declarada; enlace a la licencia de Gemma 4 de Google |
| Formato de pesos | Safetensors MLX (`mlx`, `mlx-4bit`) |
| Tamano del repo | 17,3 GB |
| Libreria | `mlx` (compatible con `mlx-lm` 0.21+) |
| Modelo base | `null-space/gemma-4-31b-it-abliterated` (BF16, ~62 GB) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 31B instruct de Google, descrita por el autor como multimodal, aunque la model card no detalla la configuracion interna (numero de capas, dimensiones, atencion, etc.). Sobre esa base, `null-space` aplico una ablacion de la direccion de rechazo siguiendo el metodo de Arditi et al. (2024): se identifica la direccion en el espacio de activaciones asociada a las respuestas de rechazo y se proyecta fuera, de modo que el modelo deja de negarse a responder ciertas peticiones. Esta es la unica "innovacion" tecnica del linaje; no hay entrenamiento adicional con RLHF ni DPO documentado en la informacion disponible.

La contribucion de `divinetribe` es puramente de cuantizacion: convierte los pesos BF16 (~62 GB) a 4 bits afín con group size 64 en formato MLX safetensors, reduciendo la huella a 17,3 GB. No se documentan en la model card los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset) ni detalles sobre el proceso de ablacion mas alla de la cita al paper. Tampoco se especifica si el modelo conserva las capacidades multimodales del Gemma 4 original tras la cuantizacion, aunque el tag `multimodal` sugiere que el autor las considera presentes.

## Capacidades

- Generacion de texto conversacional en ingles, con el modo instruct heredado de Gemma 4.
- Razonamiento y generacion de codigo, orientado por el autor al uso como agente local en la pila `claude-code-local`.
- Capacidad multimodal declarada via tag `multimodal`; no se detalla que modalidades (vision, audio) estan operativas tras la cuantizacion.
- Ausencia de rechazos por ablacion: el modelo no aplica la direccion de rechazo del original, por lo que responde a peticiones que el Gemma 4 instruct rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo integra en un flujo de agente (Claude Code Local) y lo evalua en el leaderboard Agent-12, pero no se documentan capacidades especificas de planificacion.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Agente de codigo en local sobre Mac: el modelo se integra mediante `mlx-lm` en un servidor compatible con la API de Anthropic para ejecutar Claude Code sin conexion, aprovechando sus 17,3 GB para caber en un Mac de 32 GB. Es adecuado porque el autor disena explicitamente la pila para este escenario.
- Asistencia de programacion sin conexion en entornos con requisitos de confidencialidad: al ejecutarse en local no envia prompts a la nube, lo que encaja en flujos con NDA, legal o sanidad (el autor menciona su producto AirGap AI para estos casos).
- Prototipado de agentes en Apple Silicon: sirve para iterar sobre prompts y herramientas de agente en un M4 Max con ~15 tok/s, sin coste de API y con latencia predecible.
- Generacion de texto sin filtros para investigacion sobre seguridad y alineacion: al estar abliterated, permite estudiar el comportamiento del modelo ante peticiones que el original rechaza, util en trabajos de red-teaming controlado.
- Sustituto local de un modelo de 30B en portatiles de gama alta: con 64 GB de memoria unificada el modelo "vuela" segun el autor, lo que permite usarlo como asistente general de escritorio en un MacBook Pro.
- Evaluacion comparativa de modelos locales: el autor publica un leaderboard (Agent-12) con tareas de agente juzgadas por el sistema de ficheros, lo que permite usar este modelo como una fila mas en comparativas de modelos locales sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada sin resultados (`results: []`). El unico dato de rendimiento es el throughput reportado por el autor: aproximadamente 15 tokens por segundo en un M4 Max con `mlx-lm` 0.21+.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,3 GB de pesos en disco; en ejecucion, contar con margen para KV cache y overhead, por lo que 24-32 GB de memoria unificada es el minimo practico segun el autor ("runs comfortably on a 32 GB Mac").
- Equipos recomendados: Mac con 32 GB de memoria unificada como minimo; 64 GB o mas para margen amplio ("flies on 64 GB+").
- GPU consumer: no aplica en el sentido habitual; el formato MLX esta pensado para Apple Silicon (M-series). No se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (carga directa con `load`/`generate`) y el script `scripts/start-mlx-server.sh` de `claude-code-local`, que expone un servidor compatible con la API de Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~15 tok/s en M4 Max con `mlx-lm` 0.21+. No se reportan datos para otros chips (M1, M2, M3, M4 base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | ~30,7B | no disponible | MLX 4-bit | Apache 2.0 (con enlace a licencia Gemma 4) | ~17,3 GB, ~15 tok/s en M4 Max, abliterated |
| null-space/gemma-4-31b-it-abliterated | ~30,7B | no disponible | BF16 safetensors | no disponible | Modelo base, ~62 GB, mismo linaje abliterated |
| Gemma 4 31B instruct (Google) | ~30,7B | no disponible | safetensors | licencia Gemma 4 | Modelo original con rechazos; no cuantizado en MLX por el autor |
| Otros modelos de la coleccion Abliterated MLX | 12B a 70B | no disponible | MLX 4-bit | variable | Misma pila; alternativas de distinto tamano para Apple Silicon |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas opciones; la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la direccion de rechazo, por lo que puede generar contenido que el Gemma 4 original bloquearia. El autor lo advierte explicitamente ("you are now the moderator"): la responsabilidad de moderacion recae en el desplegador.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un modelo de 30B cuantizado a 4 bits, cabe esperar degradacion respecto al BF16 en tareas sensibles a la precision.
- Sesgos: no se documentan evaluaciones de sesgo del modelo base ni del proceso de ablacion; la ablacion puede alterar el comportamiento en dominios sensibles mas alla de los rechazos.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar tareas de contexto largo con garantias.
- Licencia: la model card declara Apache 2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene verificar los terminos aplicables (incluidas posibles restricciones de uso comercial y de redistribucion) antes de producción.
- Plataforma: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA/AMD sin reconversion.
- Cuantizacion: la cuantizacion de 4 bits con group size 64 puede degradar tareas de razonamiento matematico y codigo frente al BF16; no hay benchmarks que cuantifiquen esa perdida.
- Capacidades multimodales: el tag `multimodal` aparece, pero no se documenta si vision u otras modalidades funcionan tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Repositorio `claude-code-local`: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper de referencia sobre ablacion (Arditi et al., 2024): no se incluye enlace directo en la model card; referencia citada como "Arditi et al. (2024)".
