# master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Web-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Web-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a generacion de codigo frontend, desarrollo web y graficos 3D con WebGL/Three.js, con capacidad multimodal de entrada imagen-texto. El repositorio conserva el nombre "Uncensored" por compatibilidad de rutas, aunque el autor aclara en la model card que esta version se ofrece unicamente como referencia de mejora de capacidades post-entrenamiento y cuantizacion, sin garantizar comportamiento libre de rechazos.

El modelo base declara 35B de parametros con 3B activos (denominacion 35B-A3B), aunque el recuento real de safetensors asciende a 55.964.637.075 parametros totales, lo que sugiere una discrepancia entre el nombre comercial y los pesos efectivos. Esta variante MLX 6-bit ocupa 42,90 GiB en disco y esta pensada para Mac Studio con 64 GB o mas de memoria unificada, ofreciendo una calidad cercana a la del modelo sin cuantizar manteniendo la vision nativa.

Su relevancia actual radica en que cubre un nicho muy concreto: generacion de interfaces web, componentes 3D y SVG ejecutables en hardware Apple Silicon de gama alta, con benchmarks propios declarados por el autor (98,0% en frontend_eval_50, 93,3% en web_hard_30, 89,77% de media en el split completo). La licencia Apache-2.0 facilita su uso comercial, si bien la procedencia del modelo base y la ausencia de documentacion tecnica detallada exigen cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen4, con vision (image-text-to-text) |
| Parametros totales | 55.964.637.075 (segun safetensors); nombre comercial 35B |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX (esta variante); el lineup incluye 4-bit MLX, GGUF, Strata, NVFP4, W4A16+FP8, FP8 y BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 6-bit) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura MoE con atencion transformer y modulo de vision (pipeline image-text-to-text), bajo la denominacion "qwen4_moe". El modelo base habria sido sometido a un proceso de post-entrenamiento orientado a mejorar capacidades de razonamiento, codigo, estilo de redaccion, frontend y multimodalidad, segun la nota de posicionamiento del autor. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta variante es la cuantizacion MLX en 6 bits para Apple Silicon, que segun el autor preserva la vision nativa con perdida casi nula respecto al modelo completo. El ecosistema del modelo base incluye builds con decodificacion especulativa (MTP), modularizacion PLE+Vision+MTP en el formato Strata y esquemas FP8 nativos para servidores, lo que sugiere un pipeline de cuantizacion bastante elaborado, aunque no se aportan detalles sobre el algoritmo de entrenamiento ni sobre la composicion de datos.

## Capacidades

- Generacion de codigo frontend: HTML, CSS, JavaScript y frameworks de interfaz, con enfasis declarado en componentes ejecutables.
- Desarrollo 3D y WebGL: generacion de escenas Three.js y shaders WebGL, ademas de graficos SVG.
- Razonamiento y codificacion general: el autor menciona mejoras post-entrenamiento en razonamiento y codigo.
- Multimodalidad de entrada: acepta imagenes ademas de texto (pipeline image-text-to-text), con vision nativa en esta build MLX.
- Capacidades bilingues: ingles y chino (en, zh).
- Compatibilidad con LM Studio, mlx-lm y mlx-vlm para despliegue local en Apple Silicon.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de interfaces web completas: el modelo puede producir aplicaciones web de un solo archivo (HTML+CSS+JS) a partir de una descripcion, aprovechando su entrenamiento especifico en frontend y sus resultados declarados en frontend_eval_50.
- Prototipado de escenas 3D en el navegador: genera codigo Three.js y WebGL para visualizaciones interactivas, adecuado para disenadores que trabajan en Mac Studio y necesitan iterar rapidamente sin salir del entorno local.
- Creacion de graficos vectoriales SVG: produce iconos, diagramas y animaciones SVG a partir de instrucciones en lenguaje natural, util para equipos de diseno que automatizan assets.
- Asistente de desarrollo en LM Studio: integrado como modelo local en LM Studio sobre Apple Silicon, sirve para autocompletar y revisar codigo frontend en el flujo diario del desarrollador, sin depender de la nube.
- Analisis de capturas de interfaz: gracias a la entrada multimodal, puede recibir una imagen de una UI y generar o corregir el codigo correspondiente, por ejemplo para replicar un diseno o detectar diferencias de maquetacion.
- Generacion de documentacion tecnica bilingue: con soporte de ingles y chino, puede redactar guias y comentarios de codigo para equipos mixtos, manteniendo terminologia consistente.
- Educacion y demostraciones: los demos publicos del autor (galeria de 14 demos en vivo) permiten usar el modelo como referencia para ensenar tecnicas de WebGL y frontend en entornos controlados.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, referidos al modelo base y no especificamente a esta cuantizacion:

| Benchmark | Resultado declarado |
|---|---|
| frontend_eval_50 | 98,0% |
| web_hard_30 | 93,3% |
| Media del split completo | 89,77% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones verificables con otros modelos.

## Requisitos de hardware

- VRAM / memoria unificada: 42,90 GiB de pesos en disco; se recomienda Mac con 64 GB o mas de memoria unificada para inferencia comoda con contexto adicional.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M-series con 64 GB+). Para otras plataformas, el autor ofrece variantes GGUF (8-64 GB de GPU), NVFP4 para RTX 5090/Blackwell, W4A16+FP8PLE para RTX 5090 o 2x24 GB, y FP8 para H100/H200.
- Cabe en GPU consumer: esta build MLX no esta pensada para GPU dedicadas; la variante GGUF o Strata cubre GPUs de 6-32 GB.
- Opciones de despliegue: LM Studio, mlx-lm (servidor CLI), mlx-vlm; para otras plataformas, llama.cpp, Ollama, vLLM y SGLang mediante las variantes correspondientes.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos verificables de modelos comparables de la misma categoria (MoE orientado a frontend con vision y cuantizacion MLX), ni resultados de benchmarks estandar que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La denominacion "Uncensored" no implica ausencia de rechazos: el propio autor aclara que esta release se ofrece solo como referencia de mejora post-entrenamiento y cuantizacion, sin garantia de comportamiento libre de filtros.
- Discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parametros (55.964.637.075), lo que puede afectar a estimaciones de memoria y rendimiento.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No hay informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Ausencia de documentacion sobre datos de entrenamiento, proceso de alineacion y evaluacion independiente; los benchmarks son autodeclarados y no verificables.
- Riesgo de alucinacion y de generar codigo no funcional o inseguro: no se han publicado evaluaciones de seguridad ni auditorias del modelo base.
- Procedencia del modelo base poco transparente (autor individual, no un laboratorio reconocido), lo que exige revision adicional antes de uso en produccion.
- Aunque la licencia es Apache-2.0, conviene verificar las obligaciones heredadas del modelo base original y de los datasets empleados.
- El modelo esta optimizado para Apple Silicon; en otras plataformas debe usarse una variante distinta del lineup, con posibles diferencias de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante W4A16 + FP8 PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Galeria de demos en vivo: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/enhanced-apple-silicon-mlx-4-6-8-bit-mac-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
- Checksums: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
- Manifiesto del modelo: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/MODEL_MANIFEST.json
