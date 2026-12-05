# kjarni-ai/gpt2

## Resumen

`kjarni-ai/gpt2` es un reempaquetado del GPT-2 original de OpenAI (variante de 124 millones de parámetros, la más pequeña de la familia) publicado por kjarni-ai para su uso con Kjarni, un runtime nativo escrito en Rust que permite ejecutar el modelo sin Python, sin PyTorch y sin servidor. Los pesos, la configuración y el tokenizador son idénticos byte a byte a los de `openai-community/gpt2` en la revisión `607a30d783dfa663caf39e06633721c8d4cfcd7e`; lo único que cambia es el formato de distribución (solo safetensors, sin las copias en PyTorch, TensorFlow, Flax, ONNX, Core ML, TFLite ni rust-bert) y el README.

El modelo es un transformer decoder-only autorregresivo entrenado en 2019 sobre WebText (unos 40 GB de páginas web enlazadas desde Reddit) para continuar texto en inglés. No está ajustado por instrucciones: no responde preguntas ni sigue peticiones, simplemente continúa el texto que recibe. Su ventana de contexto es de 1.024 tokens y su única lengua soportada es el inglés.

Su relevancia actual no está en la calidad del modelo, sino en el caso de uso de despliegue: sirve como referencia mínima para probar pipelines de inferencia local en Rust, para validar integraciones de Kjarni en CLI y en librería, y como línea base histórica en experimentos de generación de texto. Con 126 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho orientado a ese ecosistema concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo (GPT-2) |
| Parametros totales | 137.022.720 (safetensors); 124 M reportados en la model card |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (sin ONNX, Core ML, TFLite, TF, Flax ni rust-bert) |

## Arquitectura y entrenamiento

GPT-2 es un transformer decoder-only con atención causal completa, 12 capas, dimensión de modelo 768 y 12 cabezas de atención en su variante pequeña. La model card de este reempaquetado no aporta detalles nuevos de entrenamiento: remite a la model card original de OpenAI para datos, evaluación, limitaciones y sesgos. Según esa referencia, el entrenamiento se realizó sobre WebText, unos 40 GB de páginas web enlazadas desde Reddit, con el objetivo de modelado de lenguaje autorregresivo estándar. No hay indicios de RLHF, DPO ni ajuste por instrucciones en esta variante.

La innovación técnica de este repositorio no está en el modelo, sino en el runtime: Kjarni ejecuta la inferencia desde un binario nativo o desde una librería Rust, sin necesidad de intérprete de Python ni de PyTorch en el entorno de despliegue. El README documenta decodificación greedy con penalización de repetición de 1,1 por defecto en la CLI, y parámetros de muestreo (`--temperature`, `--top-k`, `--top-p`) cuando se omite `--greedy`. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés por continuación libre, sin formato de instrucciones.
- Decodificación greedy determinista y decodificación por muestreo con temperatura, top-k y top-p.
- Penalización de repetición configurable (la CLI aplica 1,1 por defecto; sin ella el modelo tiende a repetirse).
- Ejecución local offline desde CLI (`kjarni generate`) y desde librería Rust (`kjarni::generator::Generator`).
- Integración con los paquetes de Kjarni en C#, Python, Go y C++ a través de la interfaz `Chat`, pensada para modelos ajustados por instrucciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Validación de pipelines de inferencia en Rust: usar `gpt2` como modelo de referencia mínimo para comprobar que la integración de `kjarni::generator::Generator` compila, descarga pesos y genera texto de forma determinista antes de pasar a modelos mayores.
- Pruebas de humo en CI: al ser determinista con decodificación greedy y pesar unos 550 MB, encaja en jobs de integración continua que necesitan verificar la cadena completa de generación sin depender de GPUs ni de servicios externos.
- Docencia y experimentos sobre modelos de lenguaje: sirve para ilustrar el comportamiento de un modelo base sin ajuste por instrucciones, la diferencia entre decodificación greedy y muestreada, y el efecto de la penalización de repetición.
- Generación de texto de relleno en inglés para prototipos de interfaz: permite poblar pantallas y maquetas con continuaciones plausibles sin coste de API y sin conexión.
- Benchmark de línea base: comparar latencia y throughput de Kjarni frente a otras implementaciones (llama.cpp, transformers) usando un modelo de tamaño conocido y reproducible.
- Demostración de despliegue offline en entornos sin Python: útil en sistemas embebidos o contenedores mínimos donde instalar PyTorch no es viable y solo se necesita un binario con un modelo pequeño.
- Pruebas de robustez frente a repetición y alucinación: el modelo es un caso claro para calibrar detectores de bucles y de texto inventado en pipelines de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,55 GB solo para pesos; en FP16, unos 0,28 GB. Con overhead de activaciones y KV cache para 1.024 tokens, el consumo total se mantiene por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Una GTX 1050 Ti, RTX 3050 o incluso una iGPU moderna son suficientes.
- Cabe holgadamente en GPU de consumo: sí, en cualquier modelo con 2 GB o más de VRAM.
- Despliegue: la vía documentada es Kjarni (binario nativo o librería Rust). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible; al ser pesos safetensors estándar de GPT-2, otras herramientas podrían cargarlos, pero no está verificado en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/gpt2 | 137 M (124 M reportados) | 1.024 | MIT | Hugging Face, runtime Kjarni | Reempaquetado sin cambios del GPT-2 original |
| openai-community/gpt2 | 124 M | 1.024 | MIT | Hugging Face, transformers | Original, incluye pesos en múltiples formatos |
| kjarni-ai/distilgpt2 | no disponible | no disponible | no disponible | Hugging Face, runtime Kjarni | Versión destilada, aproximadamente dos tercios del tamaño y más rápida según el README |
| kjarni-ai/Llama-3.2-1B-Instruct | no disponible | no disponible | no disponible | Hugging Face, runtime Kjarni | Ajustado por instrucciones, recomendado por el autor para aplicaciones de chat |

## Limitaciones y advertencias

- No está ajustado por instrucciones: no responde preguntas ni sigue peticiones; solo continúa texto. Usarlo como asistente produce resultados deficientes.
- Tiende a repetirse y a inventar contenido; el propio README recomienda aplicar penalización de repetición (1,1 por defecto en la CLI) para mitigarlo.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Solo inglés; no hay soporte multilingüe.
- Sesgos conocidos: al entrenarse sobre WebText, hereda los sesgos de género, raza, religión y otros presentes en páginas web enlazadas desde Reddit en 2019. La model card remite a la documentación original de OpenAI para el detalle.
- Riesgo de alucinación alto: es un modelo base de 2019 sin alineamiento; no debe usarse para generar información factual sin verificación.
- Licencia MIT: permite uso comercial, pero el autor aclara que kjarni-ai y este alojamiento no están afiliados ni respaldados por OpenAI.
- En producción, el README recomienda modelos ajustados por instrucciones (como Llama-3.2-1B-Instruct) para la mayoría de aplicaciones; `gpt2` queda restringido a pruebas, docencia y línea base.
- El repo solo incluye safetensors; quien necesite ONNX, Core ML, TFLite, TensorFlow, Flax o rust-bert deberá acudir al repositorio original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/gpt2
- Modelo base original: https://huggingface.co/openai-community/gpt2
- Versión destilada en Kjarni: https://huggingface.co/kjarni-ai/distilgpt2
- Modelo ajustado por instrucciones recomendado por el autor: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Documentación y web de Kjarni: https://kjarni.ai
- Script de instalación (Unix): https://kjarni.ai/install.sh
- Script de instalación (Windows): https://kjarni.ai/install.ps1
