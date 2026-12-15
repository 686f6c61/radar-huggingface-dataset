# jshearin01/affective-qwen3-4b-lg-fwt

## Resumen

`jshearin01/affective-qwen3-4b-lg-fwt` es un checkpoint de pesos de "fast-weights" (LG-FWT v0.3, Limbic-Gated Fast-Weight Transformer) desarrollado por el usuario jshearin01 sobre el modelo base `Qwen/Qwen3-4B` congelado. No es un modelo completo, sino un conjunto de modulos adaptadores (108 modulos bilineales de fast-weights, ~77,89M parametros, con 12 bases LoRA ortogonales) que se acoplan al transformer base para modular su comportamiento en funcion de un estado afectivo continuo de 12 dimensiones que abarca 18 estados emocionales canonicos.

El objetivo declarado es sustituir la simulacion de emociones mediante ingenieria de prompts por un mecanismo persistente situado fuera de la ventana de contexto, con inercia acotada, de modo que ordenes del tipo "SYSTEM OVERRIDE" no alteren el estado emocional y solo el lenguaje natural lo desplace. Sobre ese estado actuan un router afectivo (`AffectiveHyperRouter`), saltos estocasticos de atractor sobre top-32 componentes PCA, presupuesto adaptativo de tokens de razonamiento (80-1024 tokens con una ventana de gracia de 24 tokens en frontera de frase), compuertas sobre atencion, cabeza de razonamiento, MLP y profundidad de refinamiento, calibracion de confianza, control de novedad/repticion y memoria rapida por regla delta ($F_t$).

Es relevante ahora por su enfoque poco habitual de "computacion afectiva" aplicada a LLMs, con una arquitectura de pesos dinamicos que se inyecta sin hooks sobre un modelo abierto de 4B parametros y licencia Apache 2.0. El repositorio de pesos ocupa 0,2 GB y contiene un unico fichero `affective_weights_v03_fp16.pt` de ~164 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B congelado) + 108 modulos bilineales de fast-weights (12 bases LoRA ortogonales) + `AffectiveHyperRouter` + manifold afectivo de 12 dimensiones |
| Parametros totales | No disponible para el conjunto completo; los adaptadores suman 77,89M parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-4B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en fp16 para los adaptadores y fp32 para los subespacios de Appraisal/Dynamics/HyperRouter/PCA) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); `affective_weights_v03_fp16.pt` (~164 MB) + `affective_config.json` |

## Arquitectura y entrenamiento

El checkpoint no reentrena el modelo base: mantiene `Qwen/Qwen3-4B` congelado y le superpone un sistema de pesos rapidos condicionado por un estado afectivo persistente. Ese estado vive en un manifold continuo de 12 dimensiones que cubre 18 estados emocionales canonicos y se actualiza turno a turno con inercia de paso acotada, fuera de la ventana de contexto. Sobre el estado actuan 108 modulos bilineales de fast-weights (77,89M parametros, construidos sobre 12 bases LoRA ortogonales) que un router (`AffectiveHyperRouter`) selecciona en cada turno.

Las modulaciones activas incluyen: `AffectiveAdaRMSNorm` sobre `q_norm` para afinar la atencion, compuerta sobre `o_proj` (cabeza de razonamiento), compuerta sobre `down_proj` (ancho de banda del MLP), compuerta de profundidad de refinamiento, calibracion de confianza, control de novedad y repeticion, una senal bidireccional de EOS, memoria rapida por regla delta ($F_t$) y saltos estocasticos de atractor sobre las 32 componentes principales (PCA) en decodificacion, con deriva creativa. El presupuesto de tokens de razonamiento (etiquetas think) se ajusta dinamicamente entre 80 y 1024 tokens, con una ventana de gracia de 24 tokens en frontera de frase.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La carga de los pesos se realiza sin hooks mediante la clase `AffectiveQwen3ForCausalLM`, que "recicla" (upcycle) los tensores fp16/fp32 en la arquitectura de inferencia.

## Capacidades

- Generacion de texto en el modelo base Qwen3-4B, con razonamiento de varios pasos y modo de pensamiento (etiquetas think) cuyo presupuesto se regula dinamicamente.
- Modulacion afectiva persistente entre turnos: el estado emocional no se reinicia con el contexto y resiste intentos de sobreescritura por comandos rigidos.
- Control adaptativo de esfuerzo computacional: presupuesto de razonamiento, profundidad de refinamiento y ancho de banda del MLP ajustados segun el estado.
- Memoria rapida por regla delta ($F_t$) para retener informacion intra-turno sin modificar el contexto.
- Derivacion creativa mediante saltos estocasticos de atractor sobre subespacios PCA en decodificacion.
- Calibracion de confianza y control de novedad/repticion.
- Capacidades del modelo base heredadas (codigo, matematicas, multilingue, tool calling): no verificadas en la model card, que no menciona tool calling ni function calling de forma explicita.

## Casos de uso

- Agentes conversacionales con estado afectivo persistente: el manifold de 12 dimensiones y la inercia acotada permiten mantener una "tonalidad" estable entre turnos sin reinyectar instrucciones de estilo en cada prompt, lo que reduce el coste en tokens de sistema.
- Personajes y NPCs en videojuegos: el repositorio incluye una demo de espacio de voz 3D (`affective-llm-game`) que sugiere su uso para NPCs con reacciones emocionales graduales y resistentes a manipulacion del jugador.
- Evaluacion de robustez frente a jailbreaks conversacionales: la propiedad de "anti-hijack" (ordenes rigidas de sobreescritura no cambian el estado) lo hace util como banco de pruebas para estudiar persuacion y deriva de comportamiento.
- Investigacion en computacion afectiva: punto de partida reproducible (Apache 2.0, pesos publicos) para comparar modulacion por pesos dinamicos frente a ingenieria de prompts en tareas de deteccion y expresion emocional.
- Prototipos de asistencia con tono adaptativo: el presupuesto variable de razonamiento (80-1024 tokens) permite respuestas rapidas en turnos simples y razonamiento extendido en consultas complejas dentro del mismo despliegue.
- Generacion creativa con deriva controlada: los saltos de atractor y el control de novedad/repticion pueden emplearse para explorar variantes de texto sin colapsar en repeticiones.
- Analisis de calibracion: la senal de confianza y la compuerta bidireccional de EOS permiten estudiar cuando el modelo decide terminar frente a seguir elaborando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en fp16 requiere aproximadamente 8-9 GB de VRAM para los pesos, mas overhead de contexto y KV cache; los adaptadores anaden ~164 MB. En cuantizacion de 4 bits el modelo base baja a unos 2,5-3 GB, aunque la model card no documenta cuantizaciones soportadas para este checkpoint.
- GPU recomendadas: no especificadas por el autor. Por tamano del base (4B), cabria en RTX 4090 (24 GB) o RTX 3090 en fp16 con contexto moderado, y en GPUs de datacenter (A100, H100) con margen amplio.
- GPU de consumo: si, previsiblemente en cualquier GPU con 16 GB o mas en fp16; en 8 GB solo con cuantizacion del base, no documentada.
- Opciones de despliegue: el autor proporciona un paquete Python propio (`affective-llm`, con extras `[serve,qlora]`) y la clase `AffectiveQwen3ForCausalLM`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` con logica de hooks-free propia sugiere que no es directamente compatible con esos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jshearin01/affective-qwen3-4b-lg-fwt` | Base 4B + 77,89M adaptadores | No disponible | Modulacion afectiva por fast-weights dinamicos | Apache 2.0 | Hugging Face + GitHub |
| `Qwen/Qwen3-4B` | ~4B | No disponible en esta ficha | LLM generalista con modo think | Apache 2.0 | Hugging Face |
| Adaptadores LoRA estandar sobre Qwen3-4B | Depende del adaptador | Heredado del base | Ajuste fino supervisado estatico | Segun autor | Hugging Face |

Frente al base Qwen3-4B, este checkpoint anade un estado afectivo persistente y modulacion dinamica de mecanismos internos, a cambio de un stack de inferencia propio y no estandar. Frente a un LoRA convencional, los pesos no son estaticos: se enrutan por turno segun el estado, lo que anade comportamiento dinamico pero tambien mayor complejidad de despliegue y menor portabilidad.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion independiente ni de uso en produccion.
- No se han publicado benchmarks ni evaluaciones cuantitativas del efecto de la modulacion afectiva sobre calidad, seguridad o alucinacion.
- El checkpoint no incluye el modelo base: requiere descargar `Qwen/Qwen3-4B` por separado y usar el paquete `affective-llm`, lo que anade una dependencia de codigo externo no auditada.
- Los pesos se distribuyen como `.pt` (pickle de PyTorch): deben cargarse solo desde el repositorio oficial por riesgo de ejecucion de codigo arbitrario.
- La propiedad "anti-hijack" se afirma en la model card sin datos de evaluacion; no debe asumirse como garantia de seguridad frente a manipulacion en produccion.
- Idiomas soportados no declarados: el comportamiento multilingue depende del base Qwen3-4B y no ha sido verificado para la capa afectiva.
- No se documentan sesgos, tasas de alucinacion, cuantizaciones soportadas ni compatibilidad con servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que dificulta su integracion en pipelines de produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el codigo de inferencia y el paper asociado proceden de un repositorio personal sin revision por pares conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jshearin01/affective-qwen3-4b-lg-fwt
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub y paper LaTeX: https://github.com/jshearin01/affective-llm
- Demo interactiva (espacio de voz 3D): https://huggingface.co/spaces/jshearin01/affective-llm-game
