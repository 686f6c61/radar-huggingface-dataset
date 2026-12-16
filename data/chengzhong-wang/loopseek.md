# Chengzhong-Wang/LoopSeek

## Resumen

LoopSeek es un conjunto de adaptadores LoRA (uno por rol) publicados por Chengzhong-Wang para el modelo base OmniJev/OneJev-4B, que implementan el "Sistema I" del metodo descrito en el articulo *LoopSeek: Decoupling System One Search from System Two Answering for Long Video Understanding* (arXiv:2611.28635). La idea central es separar la busqueda de evidencia de la generacion de la respuesta en tareas de comprension de video largo: cuatro agentes de rol no pensantes navegan un arbol de ventanas de video y coordinan sus decisiones mediante salidas de probabilidad para seleccionar fotogramas, evaluar evidencia y revisar la busqueda sin generar texto. Un "Sistema II" congelado (en el articulo, Qwen3-VL-8B-Instruct) responde una sola vez a partir de los fotogramas seleccionados.

El modelo es relevante porque aborda el coste computacional y la degradacion de precision de los agentes generativos que razonan en texto en cada turno sobre videos largos. Segun los resultados del articulo, LoopSeek mejora la precision media en cinco benchmarks de video largo (Video-MME, MLVU, LVBench, LongVideoBench y CG-Bench mini) frente al muestreo uniforme de fotogramas con el mismo Sistema II, y reduce el tiempo de GPU por pregunta entre un 32 % y un 80 % respecto a metodos agenticos.

El repositorio publicado contiene unicamente los pesos LoRA (rank 16, alpha 32) y metadatos; no incluye el modelo base OneJev-4B ni el Sistema II. El tamano del repositorio es de 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre el modelo base OneJev-4B (arquitectura del base no detallada en la informacion disponible; el articulo menciona proyecciones de atencion, atencion lineal y MLP) |
| Parametros totales | No disponible (los adaptadores LoRA tienen rango 16 y alpha 32; el base OneJev-4B tiene aproximadamente 4B parametros segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `trainable.pt` (pesos LoRA en PyTorch) por carpeta de rol; metadatos en `base_model.json`, `policy_set.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

LoopSeek se organiza en dos sistemas desacoplados. El Sistema I es un unico OneJev-4B congelado al que se le aplican tres adaptadores LoRA, uno por carpeta: `controller/` (rol Controller, decide la siguiente accion sobre el arbol de ventanas entre `Refine`, `Switch`, `Up` o `Inspect`), `grounding/` (roles Locator y Selector, deciden que ventana hija entrar y que fotogramas de la ventana activa inspeccionar) y `verifier/` (rol Verifier, decide si un fotograma muestra evidencia y donde se situa respecto a la ventana activa). Los adaptadores operan sobre las proyecciones de atencion, atencion lineal y MLP de OneJev-4B en la revision `c88e1865`, con rango 16 y alpha 32.

La innovacion tecnica principal es que los agentes del Sistema I toman decisiones sin generar texto: navegan el arbol de ventanas y coordinan sus decisiones a traves de salidas de probabilidad, lo que evita el coste de razonamiento textual en cada turno. El Sistema II permanece congelado y solo se invoca una vez, tras la seleccion de fotogramas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El repositorio incluye `policy_set.json`, que mapea los roles a las carpetas, y `SHA256SUMS` con las sumas de verificacion de los ficheros.

## Capacidades

- Seleccion de fotogramas en videos largos mediante navegacion de un arbol de ventanas de video (acciones `Refine`, `Switch`, `Up`, `Inspect`).
- Localizacion de evidencia en el video: el rol Verifier determina si un fotograma contiene evidencia y su posicion relativa a la ventana activa.
- Revision iterativa de la busqueda: el agente puede abandonar ventanas incorrectas y redirigir la busqueda hasta alcanzar la evidencia.
- Decisiones sin generacion de texto, basadas en salidas de probabilidad del modelo base con los adaptadores.
- Compatibilidad con distintos Sistemas II congelados: la seleccion de fotogramas es independiente del modelo que responde, segun el articulo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes generativos o modos de razonamiento: no disponible; el diseno es deliberadamente no generativo en el Sistema I.

## Casos de uso

- Comprension de video largo en preguntas y respuestas: el modelo selecciona los fotogramas relevantes de un video de decenas de minutos (el ejemplo del articulo localiza evidencia a unos 36 minutos) y un Sistema II congelado responde con esos fotogramas, reduciendo la necesidad de procesar el video completo.
- Analisis de grabaciones de vigilancia o reuniones extensas: LoopSeek navega el arbol de ventanas para localizar el momento concreto de un evento y entrega un conjunto reducido de fotogramas al modelo de respuesta.
- Pipelines de video QA con presupuesto de GPU limitado: al tomar decisiones sin texto y reducir el tiempo de GPU por pregunta entre un 32 % y un 80 % frente a metodos agenticos, es adecuado para entornos con restricciones de computo.
- Evaluacion y anotacion de contenido audiovisual: el rol Verifier permite marcar fotogramas con evidencia y su posicion temporal, util para generar conjuntos de datos o revisiones asistidas.
- Integracion modular con distintos modelos de respuesta: al ser la seleccion de fotogramas independiente del Sistema II, se puede emparejar con Qwen3-VL-8B, Qwen2.5-VL-7B, InternVL3-8B u otros modelos de vision-lenguaje congelados.
- Investigacion en agentes no generativos: sirve como base para experimentos sobre coordinacion por probabilidades y busqueda en arboles de ventanas sin razonamiento textual.
- Busqueda de evidencia en archivos de video para soporte o documentacion: localizacion de fragmentos concretos antes de pasar la consulta a un modelo de respuesta o a un operador humano.

## Benchmarks y rendimiento

Resultados de precision (%) de la Tabla 1 del articulo. El Sistema II lee 32 fotogramas, seleccionados por LoopSeek o muestreados uniformemente en una sola pasada. V-MME: Video-MME (sin subtitulos); MLVU: dev, M-Avg; LongVB: LongVideoBench (val); CG: CG-Bench mini; Avg.: media de los cinco benchmarks.

| Sistema II | Fotogramas | V-MME | MLVU | LVBench | LongVB | CG | Avg. |
|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B | Uniforme | 63.9 | 63.7 | 39.1 | 60.4 | 40.7 | 53.5 |
| Qwen3-VL-8B | LoopSeek | 68.9 | 77.7 | 54.0 | 67.5 | 51.4 | 63.9 |
| Qwen2.5-VL-7B | Uniforme | 62.4 | 60.8 | 37.8 | 57.9 | 35.4 | 50.9 |
| Qwen2.5-VL-7B | LoopSeek | 64.7 | 69.2 | 49.7 | 65.3 | 47.3 | 59.3 |
| Qwen2-VL-7B | Uniforme | 58.0 | 60.3 | 39.3 | 55.3 | 32.2 | 49.0 |
| Qwen2-VL-7B | LoopSeek | 63.6 | 70.5 | 49.1 | 62.7 | 45.7 | 58.3 |
| LLaVA-OneVision-7B | Uniforme | 58.4 | 63.1 | 39.3 | 56.5 | 31.4 | 49.8 |
| LLaVA-OneVision-7B | LoopSeek | 62.3 | 70.6 | 47.6 | 62.2 | 38.7 | 56.3 |
| InternVL3-8B | Uniforme | 64.9 | 68.8 | 43.9 | 58.7 | 42.7 | 55.8 |
| InternVL3-8B | LoopSeek | 65.4 | 74.1 | 51.0 | 64.3 | 50.1 | 61.0 |

Segun el articulo, LoopSeek tambien consume entre un 32 % y un 80 % menos de tiempo de GPU por pregunta que los metodos agenticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio de adaptadores ocupa 0,4 GB, pero requiere cargar el modelo base OneJev-4B (aproximadamente 4B parametros) mas el Sistema II elegido (en el articulo, Qwen3-VL-8B-Instruct).
- GPU recomendadas: no disponible. Por el tamano del base y del Sistema II, se requeririan GPUs con memoria suficiente para ambos modelos, pero no se han publicado cifras concretas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos se distribuyen como `trainable.pt` (LoRA en PyTorch) y no se mencionan formatos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el articulo solo reporta reducciones relativas de tiempo de GPU (32-80 % menos que metodos agenticos).

## Comparativa con modelos similares

No se dispone de comparativas directas con otros adaptadores o metodos de seleccion de fotogramas en la informacion proporcionada. La tabla de benchmarks del articulo compara el efecto de LoopSeek frente al muestreo uniforme sobre los mismos Sistemas II (Qwen3-VL-8B, Qwen2.5-VL-7B, Qwen2-VL-7B, LLaVA-OneVision-7B e InternVL3-8B), no frente a modelos alternativos de seleccion.

| Aspecto | LoopSeek (adaptadores LoRA) | Muestreo uniforme de 32 fotogramas | Agentes generativos |
|---|---|---|---|
| Parametros | LoRA sobre OneJev-4B (rango 16) | No aplica | Depende del modelo |
| Contexto | No disponible | No aplica | No disponible |
| Precision media (5 benchmarks, Qwen3-VL-8B) | 63.9 | 53.5 | No disponible |
| Coste GPU | 32-80 % menos que metodos agenticos | Referencia | Mayor |
| Licencia | Apache 2.0 | No aplica | No disponible |

## Limitaciones y advertencias

- El repositorio solo contiene los adaptadores LoRA; es imprescindible descargar el modelo base OmniJev/OneJev-4B en la revision `c88e1865` y un Sistema II congelado para poder usarlo.
- Los adaptadores estan ligados a la revision concreta del base (`c88e1865`); cambios en el base pueden invalidar los pesos.
- El Sistema I no genera texto: no es un modelo de chat ni de generacion directa, sino un componente de seleccion de fotogramas dentro de un pipeline mayor.
- No se han publicado datos sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento fuera del dominio de video largo.
- Los benchmarks publicados corresponden a cinco benchmarks de video largo; el rendimiento en otros dominios o en videos cortos no esta documentado.
- La licencia Apache 2.0 permite uso comercial de los adaptadores, pero deben verificarse las licencias del modelo base OneJev-4B y del Sistema II utilizado.
- No hay informacion sobre cuantizacion, despliegue en produccion ni latencias absolutas.

## Enlaces

- Hugging Face: https://huggingface.co/Chengzhong-Wang/LoopSeek
- Modelo base: https://huggingface.co/OmniJev/OneJev-4B
- Articulo (arXiv): https://arxiv.org/abs/2611.28635
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2611.28635
- Pagina del proyecto: https://aronwang02.github.io/LoopSeek/
- Codigo en GitHub: https://github.com/Aronwang02/LoopSeek
- Licencia en GitHub: https://github.com/Aronwang02/LoopSeek/blob/main/LICENSE
- Sistema II usado en el articulo: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
