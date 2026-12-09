# master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Web-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Web-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de un derivado de la familia Qwen3.5 orientado a generacion de codigo frontend y desarrollo web, al que se le ha aplicado un proceso de "abliteration" y post-entrenamiento para eliminar los mecanismos de rechazo (uncensored). El modelo base del que parte es el checkpoint BF16 del mismo autor, y esta version concreta esta pensada para ejecutarse de forma nativa en Macs con 16 GB o mas de memoria unificada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una especializacion vertical en tareas de frontend/webdev, una licencia Apache-2.0 permisiva para uso comercial y un formato de pesos optimizado para el ecosistema MLX de Apple. Con 9.409.813.744 parametros totales y un tamano de repositorio de 8,2 GB, se posiciona como una opcion de gama media para desarrollo local en hardware de consumo Apple.

El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada (imagen y texto), aunque la model card no detalla la arquitectura de vision ni el entrenamiento multimodal. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (esta version); el lineup incluye tambien MLX 4-bit, GGUF (imatrix) y BF16 safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); repo de 8,2 GB, tamano en disco declarado de 7,63 GiB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Qwen3.5 y del pipeline image-text-to-text. No se especifican el numero de capas, la dimension del modelo, el tipo de atencion (estandar, lineal o hibrida), ni si emplea mezcla de expertos; dado que no se declaran parametros activos, lo mas probable es que sea un transformer denso, pero no puede confirmarse con los datos aportados.

Respecto al entrenamiento, la model card indica que el modelo ha pasado por un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento, orientado a tareas de frontend y desarrollo web. No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de cuantizacion a 6 bits mas alla de la afirmacion de que es "near-lossless" (casi sin perdida) respecto al BF16.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo especializada en frontend y desarrollo web (HTML, CSS, JavaScript y frameworks asociados, segun los tags del repositorio).
- Entrada multimodal imagen-texto (pipeline image-text-to-text declarado), aunque no se detalla el alcance de la comprension visual.
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para reducir los rechazos ante peticiones que un modelo alineado convencional declinaria.
- Compatibilidad con LM Studio y con el servidor `mlx_lm.server` / `mlx-vlm` para despliegue local en Apple Silicon.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de interfaces web en local: el modelo puede generar maquetas HTML/CSS y componentes de interfaz directamente en un Mac con 16 GB de RAM, sin depender de servicios en la nube, gracias a su especializacion en frontend y a su formato MLX nativo.
- Asistente de codigo en el editor para desarrollo web: integrado via LM Studio o el servidor `mlx_lm.server`, puede completar y explicar fragmentos de codigo frontend en un flujo de trabajo offline.
- Generacion de componentes a partir de capturas de pantalla: al declarar pipeline image-text-to-text, puede emplearse para convertir imagenes de disenos o mockups en codigo de interfaz, aunque la calidad de esta capacidad no esta documentada.
- Desarrollo de aplicaciones web con contenido sensible o sin filtros: el caracter abliterated lo hace adecuado para entornos donde se requiere generar texto sin rechazos (por ejemplo, ficcion, contenido para adultos o simulaciones de seguridad), siempre asumiendo la responsabilidad legal y etica del uso.
- Automatizacion de tareas de refactorizacion frontend: puede emplearse en scripts que procesen ficheros de estilos o plantillas y propongan cambios, ejecutandose localmente en Apple Silicon.
- Experimentacion e investigacion sobre alineacion y abliteration: sirve como caso de estudio para analizar como afecta la eliminacion de rechazos a las capacidades de codigo y a la coherencia general, comparando con el checkpoint BF16 del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 16 GB o mas de RAM unificada en Mac, segun la model card; el tamano en disco es de 7,63 GiB para los pesos en 6 bits.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) con soporte MLX; no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada. Para equipos con 8-16 GB existe la variante MLX 4-bit del mismo autor.
- Opciones de despliegue: LM Studio (busqueda por ID del repositorio), `mlx-lm` / `mlx-vlm` con `python -m mlx_lm.server`; para Windows/Linux existe la variante GGUF (compatible con llama.cpp, LM Studio y Ollama).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-MLX-6bit (este) | 9,41 B | no disponible | MLX 6-bit, Apple Silicon | Apache-2.0 | Especializado en frontend, abliterated |
| Web-Qwen3.5-9B-Uncensored-MLX-4bit | no disponible | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 | Misma familia, menor huella de memoria (8-16 GB) |
| Web-Qwen3.5-9B-Uncensored-GGUF | no disponible | no disponible | GGUF (imatrix) | Apache-2.0 | Misma familia, para Windows/Linux y GPU de 6-12 GB |
| Web-Qwen3.5-9B-Uncensored (BF16) | no disponible | no disponible | Safetensors BF16 | Apache-2.0 | Checkpoint completo para fine-tuning y auditoria |

No se dispone de datos de rendimiento comparado con modelos de otras familias (por ejemplo, Llama, Mistral o Gemma) en la informacion proporcionada, por lo que la comparativa se limita a las variantes de formato del mismo modelo.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal sin filtros, lo que traslada toda la responsabilidad al desplegador.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas limitados a ingles y chino; el soporte de castellano no esta declarado y su calidad es incierta.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Capacidades multimodales declaradas pero no documentadas: no se especifica resolucion de imagen, numero de tokens visuales ni calidad de la comprension.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado en diciembre de 2026; se trata de un artefacto muy reciente y sin validacion comunitaria.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo base del que deriva podria tener condiciones adicionales que conviene verificar antes de un despliegue en produccion.
- La cuantizacion a 6 bits, aunque se describe como "near-lossless", puede introducir degradaciones en tareas de razonamiento complejo o generacion de codigo largo no medidas.
- Exclusivo para Apple Silicon en este formato; no es desplegable en GPU NVIDIA sin recurrir a la variante GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base BF16: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Banner del modelo: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/resolve/main/hero_banner_web.jpg
