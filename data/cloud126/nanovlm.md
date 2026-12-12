# cloud126/nanoVLM

## Resumen

nanoVLM es un modelo de lenguaje y visión (VLM) minimo y ligero, desarrollado por el usuario cloud126 y publicado como variante del modelo base nanoVLM-222M de lusxvr. Su proposito es servir como plataforma de experimentacion e investigacion: toda la arquitectura y la logica de entrenamiento caben en unas 750 lineas de codigo en PyTorch puro, lo que lo convierte en un banco de pruebas ideal para estudiar el entrenamiento de modelos multimodales sin la complejidad de una gran base de codigo.

El modelo combina un codificador de imagen basado en ViT (SigLIP-B/16-224-85M) con un modelo de lenguaje causal ligero (SmolLM2-135M), dando lugar a un total de 228.063.968 parametros segun los pesos en safetensors. La tarea declarada es image-text-to-text, es decir, generacion de texto condicionada por imagen y texto de entrada.

Es relevante ahora por su tamano reducido (menos de 0,25 mil millones de parametros) y su licencia MIT, que permiten ejecutarlo en hardware modesto y reutilizar su codigo con fines educativos o de prototipado. No obstante, la model card es muy escasa: no se documentan idiomas, contexto, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador de imagen ViT SigLIP-B/16-224-85M + LLM causal SmolLM2-135M |
| Parametros totales | 228.063.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el patron clasico de los VLM de tipo conector: un codificador visual SigLIP-B/16-224-85M procesa la imagen de entrada (parches de 16x16 a 224x224) y sus representaciones se proyectan al espacio del modelo de lenguaje, SmolLM2-135M, que actua como decodificador causal. El conjunto suma 228 millones de parametros. La implementacion esta escrita en PyTorch puro y el codigo completo, incluyendo el bucle de entrenamiento, ocupa aproximadamente 750 lineas, lo que constituye la principal innovacion del proyecto: la simplicidad y la legibilidad frente a frameworks multimodales mas pesados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card remite al modelo base de lusxvr para mas detalles, pero no aporta datos de entrenamiento propios.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text), segun el pipeline declarado.
- Comprension basica de imagenes mediante el codificador SigLIP-B/16.
- Generacion de texto y razonamiento linguistico heredado de SmolLM2-135M.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Capacidades especiales (modo thinking, vision, audio): vision si; thinking y audio no disponibles.

## Casos de uso

- Investigacion y docencia sobre VLMs: el modelo permite estudiar de principio a fin como se conecta un codificador visual con un LLM y como se entrena el conjunto, gracias a sus ~750 lineas de codigo en PyTorch puro.
- Prototipado rapido de aplicaciones imagen-texto: sirve para validar pipelines de captioning o respuesta visual antes de invertir en modelos mayores, dado su reducido tamano de 228M parametros.
- Experimentos de ablation: al ser tan compacto, permite entrenar variantes con distintos datasets o hiperparametros en hardware de gama media y comparar resultados.
- Descripcion automatica de imagenes en entornos con recursos limitados: puede desplegarse en CPU o GPU consumer para generar descripciones breves de imagenes en herramientas internas.
- Base para fine-tuning multimodal: su licencia MIT y su estructura simple facilitan adaptarlo a dominios concretos (por ejemplo, imagenes medicas o industriales) con presupuestos de computo pequenos.
- Educacion en tecnicas multimodales: util como ejemplo practico en cursos sobre transformers, vision por computador y alineamiento de modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 228M parametros, en FP16 requiere aproximadamente 0,5 GB solo para pesos; en FP32 unos 0,9 GB. Sumando activaciones y el codificador visual, un despliegue realista cabe en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia comoda. Para entrenamiento, una RTX 4090 o una A100 aceleran los experimentos, aunque no son imprescindibles.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: al usar la libreria `nanovlm` y el repositorio de Hugging Face, el despliegue se realiza mediante el codigo del repositorio (`VisionLanguageModel.from_pretrained`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cloud126/nanoVLM | 228M | no disponible | MIT | Hugging Face |
| lusxvr/nanoVLM-222M (modelo base) | 222M | no disponible | no disponible | Hugging Face |
| SmolVLM-256M (referencia de la familia SmolLM) | ~256M | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card extremadamente escasa: no se documentan datos de entrenamiento, idiomas, contexto ni evaluaciones, lo que impide garantizar su comportamiento en produccion.
- Riesgo de alucinacion: al tratarse de un LLM de 135M parametros acoplado a un codificador visual, es previsible que genere descripciones inexactas o inventadas, especialmente con imagenes complejas.
- Capacidad limitada: 228M parametros totales implican un conocimiento del mundo y una capacidad de razonamiento muy reducidos en comparacion con VLMs de miles de millones de parametros.
- Idiomas no especificados: no hay garantia de soporte de castellano ni de otros idiomas distintos del ingles.
- Contexto no documentado: se desconoce la ventana maxima, lo que limita el diseno de aplicaciones con entradas largas.
- Uso comercial: la licencia MIT lo permite, pero la ausencia de evaluaciones y de documentacion sobre el dataset de entrenamiento traslada al integrador la responsabilidad sobre sesgos y calidad.
- Proyecto de investigacion: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en produccion ni de mantenimiento activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud126/nanoVLM
- Modelo base: https://huggingface.co/lusxvr/nanoVLM-222M
- Repositorio de codigo: https://github.com/huggingface/nanoVLM
