# AmanoShizukikun/NSLM-2-90M-1206-GGUF

## Resumen

NSLM-2-90M-1206-GGUF es la version cuantizada en formato GGUF del modelo NSLM-2-90M-1206, un modelo de lenguaje de generacion de texto desarrollado por el usuario independiente AmanoShizukikun. Con 89.255.447 parametros totales, se trata de un modelo muy pequeno orientado a generacion conversacional y compatibilidad con entornos de inferencia local, publicado bajo licencia Apache-2.0.

El modelo emplea una arquitectura personalizada denominada `nslm`, que combina atencion local y global, value residual y compuertas de salida por cabeza (per-head output gating). Esta arquitectura propia implica que el llama.cpp oficial no puede cargarlo: es necesario aplicar un parche especifico (`nslm.patch`, basado en llama.cpp b12986) disponible en el repositorio de GitHub del autor.

La relevancia de esta ficha radica en que se trata de un modelo de nicho con muy poca traccion (0 descargas, 0 likes en el momento de la consulta) y con una etiqueta `not-for-all-audiences` que advierte de contenido potencialmente inapropiado. La publicacion incluye dos variantes GGUF (Q8_0 y F16) con verificacion de consistencia de siguiente token frente a la version PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nslm` personalizada (atencion local:global, value residual, per-head output gating) |
| Parametros totales | 89.255.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el `config.json` incluido la define; no se especifica el valor) |
| Tipos de cuantizacion | Q8_0 (embeddings en F16) y F16 |
| Idiomas soportados | chino (tradicional), ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existen pesos PyTorch en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es propietaria y se identifica como `nslm`. Segun la model card, incorpora tres elementos destacables: atencion con patron local:global, value residual y compuertas de salida por cabeza. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, numero de cabezas ni el mecanismo exacto de estas innovaciones.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card remite al modelo base (AmanoShizukikun/NSLM-2-90M-1206) para la descripcion del entrenamiento, evaluacion y limitaciones, pero esa informacion no se incluye en el material proporcionado. El formato de chat es `nslm-chat/1.1` (plantilla `chat_template.jinja`) y se incluye un fichero `capabilities.json` con la tabla de herramientas que el modelo ha aprendido.

## Capacidades

- Generacion de texto conversacional multi-turno en chino tradicional, ingles y japones.
- Soporte de tool calling / function calling: el modelo incluye una tabla de capacidades (`capabilities.json`) que el entorno de despliegue usa para decidir si habilitar herramientas.
- Formato de chat propio (`nslm-chat/1.1`) con plantilla Jinja incluida.
- Inferencia en CPU, GPU discreta y GPU integrada (via Vulkan) a traves de la aplicacion NS-LM para Windows.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags).
- No se documentan capacidades de vision, audio, matemáticas avanzadas ni modo de razonamiento explicito (no disponible).

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: con 90M de parametros y ficheros de 112-180 MB, permite iterar en un portatil sin GPU dedicada, usando CPU o GPU integrada via Vulkan.
- Experimentacion con tool calling en entornos de recursos limitados: el fichero `capabilities.json` permite probar flujos de seleccion de herramientas sin infraestructura costosa.
- Aplicaciones embebidas o de escritorio en Windows: la app NS-LM permite descargar el modelo desde la interfaz y alternar entre CPU, GPU discreta e integrada.
- Investigacion sobre arquitecturas personalizadas: util para estudiar el comportamiento de atencion local:global y value residual en modelos pequenos, aplicando el parche de llama.cpp.
- Procesamiento de texto multilingue zh/en/ja en entornos sin conexion: el modelo cabe en memoria de sistemas modestos y no requiere servicios en la nube.
- Educacion y demos: su tamano reducido facilita explicar el funcionamiento de un LLM y el pipeline GGUF en talleres o clases.
- Pruebas de cuantizacion: comparar la consistencia Q8_0 (98% de acuerdo de siguiente token) frente a F16 (100%) en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento aportada es la consistencia de siguiente token frente a la version PyTorch: 98% para Q8_0 y 100% para F16, medida sobre 40 posiciones en textos en chino, ingles y japones.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion (112 MB Q8_0, 180 MB F16); el cuello de botella es el contexto y el runtime, no los pesos.
- GPU recomendadas: cualquier GPU con soporte Vulkan (integrada o discreta); no requiere A100 ni H100.
- Cabe en cualquier GPU de consumo e incluso en CPU sola; tambien en GPU integrada.
- Opciones de despliegue: aplicacion NS-LM (Windows), NSLM-2 WebUI, llama.cpp con el parche `nslm.patch` (base b12986) compilado con `scripts/build-llama.ps1`. El llama.cpp oficial no es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NSLM-2-90M-1206-GGUF | 89,3M | no disponible | zh, en, ja | Apache-2.0 | Arquitectura propia, requiere parche de llama.cpp |
| Qwen2.5-0.5B | 494M | 32K (tipico) | multilingue | Apache-2.0 | Compatible con llama.cpp estandar |
| SmolLM2-135M | 135M | 8K (tipico) | en (principalmente) | Apache-2.0 | Ecosistema estandar, amplia adopcion |
| TinyLlama-1.1B | 1,1B | 2K (tipico) | en | Apache-2.0 | Mayor capacidad, mayor huella |

Los datos de los modelos alternativos son orientativos y no provienen de la informacion proporcionada; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Etiqueta `not-for-all-audiences`: el autor advierte de contenido potencialmente inapropiado; no es adecuado para aplicaciones orientadas al publico general sin filtrado.
- Riesgo de alucinacion elevado por su tamano reducido (90M de parametros); no es fiable para tareas que requieran precision factual.
- Contexto limitado y no documentado en esta ficha; conviene consultar el `config.json` incluido.
- Cobertura linguistica restringida a chino tradicional, ingles y japones; no se garantiza calidad en castellano.
- Incompatibilidad con llama.cpp oficial: requiere aplicar un parche y compilar una version especifica, lo que complica el despliegue en produccion.
- Sin datos publicados de benchmarks, evaluacion de sesgos ni pruebas de seguridad.
- Traccion practicamente nula (0 descargas), lo que implica ausencia de validacion comunitaria.
- Aunque la licencia es Apache-2.0 (permite uso comercial), la advertencia de contenido y la falta de evaluacion desaconsejan su uso en produccion sin auditoria previa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206-GGUF
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206
- Repositorio GitHub (parche llama.cpp y scripts): https://github.com/AmanoShizukikun/NSLM-2
