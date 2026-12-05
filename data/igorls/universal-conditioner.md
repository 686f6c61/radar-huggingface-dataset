# igorls/universal-conditioner

## Resumen

Universal Conditioner es una colección de adaptadores publicada por el desarrollador independiente igorls que permite sustituir los codificadores de texto nativos de varios modelos de generación de imagen y vídeo por un único modelo de lenguaje alojado en un servidor propio. En lugar de cargar en ComfyUI el text encoder específico de cada modelo (que puede ocupar decenas de gigabytes en VRAM), el nodo envía la petición a un servidor que ejecuta Qwen3.8-27B y devuelve los hidden states, que un adaptador ligero proyecta al espacio de condicionamiento del modelo destino.

El repositorio incluye cuatro adaptadores: Qwen-Image 2.1 (269 MB), MiniMax H3 (690 MB) y dos variantes para Ming Image 0.2 Design (483 MiB cada una), orientadas a los checkpoints `neroued` y `orcarouter`. Cada adaptador arrastra la licencia de su modelo objetivo, de ahí la licencia agregada "per-adapter".

Es relevante porque desacopla el coste de memoria del text encoder del pipeline de difusión: el modelo de lenguaje se ejecuta una sola vez y sirve a varios generadores, y el adaptador se limita a un mapeo de estados ocultos. El autor lo marca explícitamente como experimental y documenta límites por adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección sobre hidden states de un LLM (Qwen3.8-27B); no es un modelo generativo autónomo |
| Parametros totales | No disponible por adaptador; tamanos de fichero: 269 MB (Qwen-Image 2.1), 690 MB (MiniMax H3), 483 MiB (Ming Image 0.2, cada variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo fuente Qwen3.8-27B y del tokenizador del modelo destino) |
| Tipos de cuantizacion | No disponible para los adaptadores; el modelo fuente recomendado se distribuye en NVFP4 (`neroued/Qwen3.8-27B-nvfp4-NInfer`) |
| Idiomas soportados | No disponible |
| Licencia | Per-adapter: Qwen Research License (solo no comercial) para Qwen-Image 2.1; MiniMax H3 Community License (limitada a su Applicable Territory); MIT para ambas variantes de Ming Image 0.2 |
| Formato de pesos | safetensors (librería `diffusion-single-file`) |

## Arquitectura y entrenamiento

El componente no es un transformer generativo sino un conjunto de adaptadores que transforman los hidden states de Qwen3.8-27B en el espacio de condicionamiento que espera cada modelo de difusión. El flujo es: ComfyUI envía el prompt (y opcionalmente imagen) al servidor mediante `POST /v1/hidden_states`; el servidor ejecuta Qwen3.8-27B y devuelve los estados ocultos; el adaptador correspondiente los proyecta y el modelo de imagen o vídeo los consume como si fueran la salida de su text encoder nativo. El text encoder original se conserva en disco únicamente para leer su tabla de tokens (y metadatos de tokenizador en el caso de Ming Image), sin cargarse en GPU.

Los adaptadores están ajustados sobre `neroued/Qwen3.8-27B-nvfp4-NInfer`; también se soporta `igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer`, y para Ming Image 0.2 existe un ajuste dedicado a esa fuente (`unicond-ming02-v1-orcarouter`). Las fichas de cada adaptador incluyen puntuaciones held-out por fuente y cruzadas entre fuentes, así como comprobaciones frente al encoder nativo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El adaptador de MiniMax H3 se describe como "6l-dual-seq", lo que sugiere una proyección de seis capas con doble secuencia, aunque el autor no desarrolla la arquitectura interna.

## Capacidades

- Sustitución del text encoder en pipelines de ComfyUI para Qwen-Image 2.1, MiniMax H3 y Ming Image 0.2 Design.
- Codificación de texto y, según la model card, también visión: un solo modelo de lenguaje actúa como encoder de texto y de imagen para varios generadores.
- Proyección de hidden states al espacio de condicionamiento específico de cada modelo destino mediante adaptadores independientes.
- Servicio centralizado: un único servidor con Qwen3.8-27B atiende a todos los adaptadores, evitando cargar varios text encoders en la GPU.
- Compatibilidad con dos checkpoints fuente (estándar y uncensored) y con variantes de Ming Image 0.2 (`neroued` y `orcarouter`).
- No incluye tool calling, function calling, agentes ni modo de razonamiento: es infraestructura de condicionamiento, no un asistente.

## Casos de uso

- Ahorro de VRAM en ComfyUI: en lugar de cargar `qwen3vl_8b_int8_convrot.safetensors` o `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` en la GPU, se ejecuta un único LLM en un servidor separado y se envían los hidden states por HTTP; el adaptador de 269 MB o 690 MB es lo único que se carga localmente.
- Granja de generación de imagen multi-modelo: un mismo servidor con Qwen3.8-27B sirve a Qwen-Image 2.1 y a Ming Image 0.2 Design cambiando solo el fichero de adaptador en `ComfyUI/models/universal_conditioner/`, lo que simplifica el mantenimiento de varios pipelines en una misma máquina.
- Generación de vídeo con MiniMax H3 en equipos con VRAM limitada: el adaptador `unicond-h3-v4.4-6l-dual-seq.safetensors` evita tener que alojar el encoder de 32B junto al modelo de vídeo, delegando la codificación a un nodo remoto.
- Entornos con separación de recursos (CPU/GPU o varios nodos): el diseño cliente-servidor permite colocar el LLM en una máquina con más memoria y el nodo de ComfyUI en otra, manteniendo el tokenizador en disco para la tabla de tokens.
- Experimentación con checkpoints alternativos: la variante `orcarouter` (uncensored) permite probar Ming Image 0.2 Design con una fuente de hidden states distinta sin reentrenar el pipeline completo, comparando puntuaciones held-out por fuente.
- Text-to-image con Ming Image 0.2 Design en flujos ligeros: al ser adaptadores MIT y de 483 MiB, se pueden versionar y distribuir junto a los flujos de trabajo sin arrastrar los pesos del encoder original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona puntuaciones held-out y comprobaciones frente al encoder nativo en las fichas de cada adaptador, pero no se incluyen cifras en el repositorio principal. Sí se documenta cualitativamente que, en MiniMax H3, el habla en japonés queda por debajo del encoder nativo y que la proyección de visión no ha demostrado cambiar los renders.

## Requisitos de hardware

- VRAM para los adaptadores: reducida; los ficheros van de 269 MB a 690 MB, por lo que caben en cualquier GPU consumer con margen.
- VRAM para el modelo fuente: Qwen3.8-27B en NVFP4 requiere una GPU con soporte de FP4 (serie Blackwell o equivalente); no se dispone de cifras exactas de VRAM en la información proporcionada.
- GPU recomendadas: no disponibles de forma explícita; el checkpoint recomendado (`nvfp4-NInfer`) condiciona la elección a hardware compatible con NVFP4.
- GPU consumer: los adaptadores sí caben en GPU consumer; el LLM fuente de 27B en NVFP4 es el factor limitante y probablemente requiere GPU de datacenter o workstation reciente.
- Despliegue: nodo `ComfyUI-UniversalConditioner` en el cliente y un servidor HTTP que implemente `POST /v1/hidden_states` con Qwen3.8-27B cargado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal Conditioner (este) | Adaptadores de condicionamiento para ComfyUI | 269 MB - 690 MB por adaptador | No disponible | Per-adapter (Qwen Research, MiniMax Community, MIT) | Hugging Face, 127 descargas |
| Text encoders nativos de Qwen-Image 2.1 / MiniMax H3 / Ming Image 0.2 | Encoders específicos por modelo | 8B int8, 32B NVFP4, Ling-mini-2.0 w4a8 según modelo | No disponible | Las de cada modelo | Incluidos con cada pipeline |
| Alternativas de adaptadores multi-encoder | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la información proporcionada otros proyectos de adaptadores que unifiquen el text encoder de varios modelos de difusión bajo un único LLM; la comparación directa más razonable es contra los encoders nativos que este proyecto reemplaza.

## Limitaciones y advertencias

- Estado experimental declarado por el propio autor; no se recomienda para producción sin validación previa.
- Licencias heterogéneas: el adaptador de Qwen-Image 2.1 es solo para uso no comercial (Qwen Research License); el de MiniMax H3 está limitado a su Applicable Territory; solo los de Ming Image 0.2 son MIT. Hay que leer `LICENSE` y `NOTICE` de cada carpeta antes de usarlos.
- En MiniMax H3, el habla en japonés rinde por debajo del encoder nativo.
- En MiniMax H3, la proyección de visión no ha demostrado cambiar los renders, por lo que la entrada de imagen puede no tener efecto útil.
- En Ming Image 0.2 Design no se soporta edición con imagen de referencia; solo text-to-image.
- Dependencia de un servidor externo: requiere implementar y mantener el endpoint `POST /v1/hidden_states`, lo que añade latencia de red y un punto de fallo.
- El text encoder original debe permanecer en disco para leer su tabla de tokens, aunque no se cargue en GPU.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática de los adaptadores; el comportamiento hereda en parte el del LLM fuente.
- Riesgo de deriva si el modelo fuente o el modelo destino se actualizan: los adaptadores están ajustados a versiones concretas (Qwen3.8-27B nvfp4-NInfer, Qwen-Image 2.1, MiniMax H3, Ming Image 0.2 Design).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/igorls/universal-conditioner
- Nodo ComfyUI: https://github.com/igorls/ComfyUI-UniversalConditioner
- Modelo fuente recomendado: https://huggingface.co/neroued/Qwen3.8-27B-nvfp4-NInfer
- Modelo fuente alternativo (uncensored): https://huggingface.co/igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Ficha del adaptador Qwen-Image 2.1: https://huggingface.co/igorls/universal-conditioner/blob/main/qwen-image-2.1/README.md
- Ficha del adaptador MiniMax H3: https://huggingface.co/igorls/universal-conditioner/blob/main/minimax-h3/README.md
- Ficha del adaptador Ming Image 0.2: https://huggingface.co/igorls/universal-conditioner/blob/main/ming-image-0.2/README.md
- Licencia: https://huggingface.co/igorls/universal-conditioner/blob/main/README.md
