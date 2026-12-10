# chibifire/anny-camera-lora

## Resumen

anny-camera-lora es un adaptador LoRA de control de cámara para el modelo generativo multimodal OmniGen2, desarrollado por el usuario chibifire. Su objetivo concreto es que la azimut de cámara especificada en el prompt condicione la vista generada en las imágenes de salida. Para ello se entrenó sobre renders del cuerpo humano sintético ANNY, un modelo de anatomía procedimental, de modo que el adaptador aprende a asociar instrucciones textuales de orientación con la perspectiva correspondiente.

El adaptador no es un modelo autónomo: contiene únicamente los tensores de atención entrenados y requiere cargarse sobre el transformer de OmniGen2 mediante PEFT. El repositorio no incluye los pesos del modelo base, que debe descargarse por separado en la revisión concreta `df5dca8a981d74e6c3af214c145f5c735fe72367`.

Es relevante como ejemplo de adaptación ligera y de bajo coste para dotar de control geométrico explícito a un modelo de difusión multimodal, aunque su propio autor advierte que está infraentrenado: ha aprendido las tres direcciones cardinales y presenta sobreajuste en el resto de ángulos, por lo que no ofrece control general de cámara. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB, lo que confirma que solo contiene el adaptador y su configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer de OmniGen2; adaptador de atención |
| Parametros totales | no disponible (solo tensores de atención entrenados; el recuento no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base OmniGen2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de entrenamiento se basan en instrucciones de cámara; el idioma no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT que se inyecta en las capas de atención del transformer de OmniGen2, un modelo generativo multimodal de imagen. No modifica la arquitectura del modelo base ni añade módulos nuevos: solo ajusta matrices de bajo rango sobre las proyecciones de atención, lo que explica el tamaño prácticamente nulo del repositorio.

El entrenamiento se realizó sobre el dataset chibifire/anny-render-corpus, compuesto por renders del cuerpo ANNY con la azimut de cámara variada y descrita en el prompt. El código de entrenamiento está publicado en el repositorio de GitHub weftspun/anny-render-corpus y la metadata de citación en el fichero CITATION.cff. La evaluación descrita en la model card ajusta el cuerpo ANNY a keypoints detectados en la imagen generada y compara la azimut recuperada con la solicitada. No se documentan número de tokens, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Control de azimut de cámara en la generación de imágenes mediante instrucciones en el prompt, limitado a las tres direcciones cardinales según el autor.
- Generación de imágenes condicionada por texto, heredada del modelo base OmniGen2.
- Integración como adaptador PEFT sobre el transformer de OmniGen2, cargable y descargable de forma independiente.
- Evaluación geométrica mediante ajuste de keypoints y comparación de azimut recuperada frente a la solicitada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de control de cámara en pipelines de generación de personajes: el adaptador permite solicitar vistas frontales, laterales o traseras de un cuerpo humano en el prompt, útil para explorar la viabilidad del control geométrico antes de invertir en un entrenamiento completo.
- Generación de hojas de referencia de personajes: para las tres direcciones cardinales que el adaptador sí ha aprendido, se pueden producir vistas consistentes de un mismo cuerpo ANNY y usarlas como referencia en flujos de diseño de personajes.
- Investigación en adaptadores de control geométrico: sirve como caso de estudio reproducible, con dataset y código de entrenamiento publicados, para analizar por qué un LoRA de bajo rango sobreajusta a ángulos concretos.
- Evaluación de metodologías de medida de azimut: el pipeline de ajuste de keypoints y comparación de ángulos descrito puede reutilizarse para validar otros adaptadores de control de cámara.
- Fines educativos y demostraciones: el tamaño mínimo del adaptador y su licencia Apache 2.0 permiten incluirlo en materiales docentes sobre PEFT y modelos de difusión sin coste de distribución.
- Base para fine-tuning posterior: al estar publicado con código y dataset, puede servir como punto de partida para un entrenamiento más amplio con cobertura angular completa, corrigiendo el sobreajuste documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe cualitativamente el resultado de la evaluación propia: el adaptador aprende las tres direcciones cardinales y sobreajusta en el resto de ángulos, sin ofrecer cifras de error angular ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende enteramente del modelo base OmniGen2, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre el transformer de OmniGen2; descarga con `hf download` indicando la revisión del modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Control de cámara | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| anny-camera-lora | LoRA sobre OmniGen2 | Parcial (3 direcciones cardinales) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OmniGen2 (base) | Modelo generativo multimodal | No nativo | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de control de cámara | Adaptadores PEFT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Adaptador infraentrenado según su propio autor: solo generaliza a las tres direcciones cardinales y sobreajusta en ángulos intermedios; no constituye una solución de control general de cámara.
- No funciona de forma autónoma: requiere el modelo base OmniGen2 en la revisión exacta `df5dca8a981d74e6c3af214c145f5c735fe72367`; otras revisiones pueden romper la compatibilidad.
- Entrenado exclusivamente sobre renders del cuerpo ANNY: es previsible un mal rendimiento fuera de ese dominio de cuerpos sintéticos, aunque la model card no documenta pruebas al respecto.
- Riesgo de alucinación y de inconsistencia geométrica inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados; al entrenarse sobre un único corpus sintético, pueden aparecer sesgos de dominio no evaluados.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base queda sujeto a los términos de OmniGen2, que no se detallan en la información proporcionada.
- Idiomas soportados no especificados: no hay garantía de que las instrucciones de cámara funcionen en castellano u otros idiomas distintos del usado en el entrenamiento.
- Sin métricas publicadas de error angular ni de fidelidad de generación: no es recomendable para producción sin una evaluación propia previa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/chibifire/anny-camera-lora
- Modelo base OmniGen2: https://huggingface.co/OmniGen2/OmniGen2
- Espejo del modelo base: https://huggingface.co/chibifire/omnigen2-base-df5dca8a
- Dataset de entrenamiento: https://huggingface.co/datasets/chibifire/anny-render-corpus
- Código de entrenamiento: https://github.com/weftspun/anny-render-corpus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
