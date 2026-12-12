# eyes-ml/Inkling-2-Mini-Base

## Resumen

Inkling 2 Mini Base es un modelo multimodal de base (texto e imagen de entrada, texto de salida) publicado por Thinking Machines Lab, Inc. el 11 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de un checkpoint previo a cualquier fase de post-entrenamiento, pensado para investigación y ajuste fino, no para despliegue directo como asistente. El repositorio de Hugging Face aparece bajo el identificador `eyes-ml/Inkling-2-Mini-Base`, si bien la model card original referencia `thinkingmachines/Inkling-2-Mini-Base`.

Arquitectónicamente es un transformer decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts disperso. Las 12 capas centrales se ejecutan tres veces con pesos compartidos (looping), de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. Cuenta con 26.400 millones de parámetros totales y 5.400 millones activos por token (incluyendo el efecto del looping). La ventana de contexto alcanza los 512.000 tokens y el modelo es nativamente multimodal, con codificación de imágenes mediante un vision transformer.

Su relevancia radica en combinar un tamaño contenido (checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8), contexto muy largo y arquitectura MoE con looping, lo que lo hace ejecutable en hardware local de gama alta (una NVIDIA DGX Spark o GPUs con 32 GB o más de VRAM). Al ser un modelo base sin alineamiento, es un sustrato útil para experimentos de midtraining, post-entrenamiento, investigación de interpretabilidad y entrenamiento de personas o personajes no-asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y looping de capas (24 capas, 12 centrales ejecutadas 3 veces; 48 aplicaciones por token) |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 5,4B por token (incluyendo looping); 3,4B con una sola pasada por las capas looped, +1,0B por pasada adicional |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint distribuido en precisiones mixtas); tag 8-bit y modelopt en el repo |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo multimodal con 24 capas decoder-only. Las capas feed-forward son de tipo Mixture-of-Experts disperso: cada token se enruta a 8 de 128 expertos por capa. La atención es híbrida, combinando capas locales y globales. La innovación principal es el looping: las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que multiplica la profundidad efectiva (48 aplicaciones de capa por token) sin incrementar el número de parámetros almacenados; el coste computacional se refleja en el recuento de parámetros activos (3,4B en una pasada, 5,4B con las tres pasadas). La multimodalidad es nativa: las imágenes se codifican con un vision transformer y tanto las proyecciones de imagen como las de texto se mapean a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios accesibles, de terceros, generados internamente y sintéticos o aumentados. El curation incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y para objetivos de seguridad. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al ser un checkpoint base, se publica antes de cualquier SFT, elicitación de razonamiento o RL.

## Capacidades

- Generación de texto autoregresiva (predicción de siguiente token) sobre prompts abiertos.
- Comprensión de imágenes: entrada de imágenes de cualquier tipo basado en píxeles, con rendimiento óptimo entre 40 px y 4096 px por dimensión.
- Procesamiento conjunto de imagen y texto en un espacio oculto compartido (image-text-to-text).
- Contexto muy largo de hasta 512K tokens, apto para documentos extensos, código de repositorios o conversaciones de muchas vueltas.
- Soporte multilingüe general, con inglés como idioma principal.
- Base para ajuste fino con LoRA en la plataforma Tinker y para muestreo de completaciones en crudo (`/v1/completions` y muestreo a nivel de token vía SDK de Python).
- No incluye tool calling, function calling, modo de razonamiento ni capacidades de agente de serie: al ser un modelo base sin post-entrenamiento, estas habilidades no están alineadas ni garantizadas.
- Capacidad de continuación de rol y persona (roleplay) derivada de los patrones de preentrenamiento, sin guardarraíles conversacionales.

## Casos de uso

- Investigación de interpretabilidad: al ser un checkpoint base con pesos abiertos y arquitectura con looping, permite analizar cómo se reutilizan las representaciones en las capas repetidas y estudiar el enrutamiento de expertos en un MoE de 128 expertos.
- Ajuste fino de personas y personajes no-asistente: el modelo está pensado explícitamente para entrenar persona o caracteres mediante LoRA en Tinker, aprovechando su naturaleza de modelo base para evitar el sesgo de asistente.
- Experimentos de midtraining y post-entrenamiento: sirve como punto de partida controlado para comparar métodos de SFT, DPO o RL sin la contaminación de un post-entrenamiento previo.
- Procesamiento de documentos largos multimodales: con 512K tokens de contexto y entrada de imagen, puede ingerir informes escaneados, manuales técnicos o expedientes completos y generar resúmenes o extracciones en una sola pasada.
- Generación de código sobre repositorios extensos: el contexto de 512K tokens permite condicionar la generación con grandes volúmenes de código fuente, aunque la calidad en tareas de código dependerá del ajuste fino posterior.
- Exploración directa del modelo base: muestreo de completaciones en crudo para estudiar distribuciones del lenguaje, sesgos de preentrenamiento o comportamiento ante prompts sensibles.
- Investigación multimodal: experimentos sobre fusión de modalidades imagen-texto en un decoder compartido, evaluación de la codificación visual del vision transformer y estudios de alineación entre modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica una suite de benchmarks independiente para Inkling 2 Mini Base, al tratarse de un checkpoint de investigación y ajuste fino y no de un asistente listo para uso. Para evaluaciones downstream del linaje post-entrenado se remite a la model card de Inkling 2 Mini.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en unos 20 GB en precisiones mixtas NVFP4 y MXFP8; se recomiendan 32 GB o más de VRAM.
- GPU recomendadas: una NVIDIA DGX Spark es soportada oficialmente; en general, GPUs con 32 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 32 GB o más (por ejemplo, gama profesional o de consumo de alta capacidad); no se especifican modelos concretos de consumo más allá de la recomendación de 32 GB.
- Opciones de despliegue: SGLang, vLLM y Hugging Face (transformers) con sus librerías de dependencias para NVIDIA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling 2 Mini Base | 26,4B / 5,4B | 512K | Apache 2.0 | Modelo base multimodal con MoE y looping; sin post-entrenamiento |
| Inkling 2 Mini | no disponible | no disponible | no disponible | Versión post-entrenada del mismo linaje, recomendada para producción |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint base sin post-entrenamiento: no ha pasado por SFT, elicitación de razonamiento ni RL, por lo que no funciona como asistente alineado y no debe desplegarse directamente en producción como chatbot.
- No ha recibido post-entrenamiento de seguridad: continúa prompts sobre temas sensibles, dañinos o de contenido adulto/roleplay según los patrones de sus datos de preentrenamiento, en lugar de rechazarlos.
- Riesgo de alucinación y de generación de contenido inapropiado inherente a un modelo de predicción de siguiente token sin guardarraíles conversacionales.
- Sesgos potenciales derivados de datos de internet, de terceros y sintéticos; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas: soporte principal de inglés y multilingüe general, sin garantías de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo publicada por Thinking Machines Lab que conviene revisar antes de un uso comercial.
- El identificador del repositorio en Hugging Face (`eyes-ml/Inkling-2-Mini-Base`) difiere del referenciado en la model card (`thinkingmachines/Inkling-2-Mini-Base`); conviene verificar la procedencia y autenticidad de los pesos antes de usarlos.
- Para producción se recomienda usar la versión post-entrenada Inkling 2 Mini en lugar de este checkpoint base.

## Enlaces

- Hugging Face (repositorio indicado): https://huggingface.co/eyes-ml/Inkling-2-Mini-Base
- Hugging Face (referenciado en la model card): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
