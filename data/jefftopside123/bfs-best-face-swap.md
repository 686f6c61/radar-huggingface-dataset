# Jefftopside123/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una colección de adaptadores LoRA para intercambio de cara, cabeza y cuerpo sobre modelos de generación y edición de imagen de distintas familias: Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein (4B y 9B), Krea 2 y pesos experimentales para LTX-2. Lo publica el usuario Jefftopside123 en Hugging Face bajo licencia MIT, con pipeline declarado image-to-image y librería diffusers, aunque los flujos de trabajo principales se distribuyen como grafos de ComfyUI (archivos JSON) junto con los pesos safetensors.

El problema que resuelve es el reemplazo selectivo de identidad en imágenes: sustituir una cara por la de una imagen de referencia, reemplazar cabeza completa, hacer body swap o incluso reemplazar únicamente a la persona marcada en magenta en escenas con varias personas. Cada release tiene su propio contrato de modelo base, orden de entrada de imágenes, prompt y flujo de trabajo, por lo que el repositorio se organiza como un paquete de variantes con guías separadas.

Es relevante ahora porque agrupa en un único repositorio LoRAs compatibles con varios de los modelos de edición de imagen más recientes (Qwen Image 2.1, Flux 2 Klein, Krea 2), algo que evita tener que buscar adaptadores dispersos por familia. El repositorio pesa 13,3 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos difusores de texto a imagen y edición de imagen: Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein 4B/9B, Krea 2 y LTX-2 experimental |
| Parametros totales | No disponible (los pesos son adaptadores LoRA; el numero depende del rango y de la variante; se mencionan rangos 16, 32, 64 y 128 en algunos ficheros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de tokens de texto mas alla del codificador de texto del modelo base) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en punto flotante: se citan variantes fp16 y fp32 en los ficheros merged; los modelos base tienen variantes fp8 como FLUX.2-klein-9b-fp8 y 4b-fp8) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, con flujos de trabajo en JSON para ComfyUI |

## Arquitectura y entrenamiento

BFS no es un modelo fundacional, sino un conjunto de LoRA que se aplican sobre modelos base de difusion. Cada familia de LoRA se entrena sobre un modelo base concreto: los ficheros `bfs_head_v1.1_qwen_2.1.safetensors` y `bfs_body_swap_v1.0_qwen_2.1.safetensors` sobre Qwen Image 2.1; `bfs_head_v5_2511_*.safetensors` sobre Qwen Image Edit 2511; las variantes `bfs_head_v1_flux-klein_4b` y `bfs_head_v1_flux-klein_9b_*` sobre Flux 2 Klein; y `bfs_head_swap_v1.1_krea2` sobre Krea 2. También hay tres pesos experimentales de LoRA IC para LTX-2 (checkpoints 5000, 6000 y 12000).

La model card no documenta el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO; esos datos figuran como no disponibles. Lo que sí se especifica es el contrato de uso de cada release: modelo base emparejado, orden de las imágenes de entrada (varios releases de BFS Head usan intencionadamente el cuerpo primero y la cara de referencia en segundo lugar), prompt y flujo de trabajo de ComfyUI. La fuerza del LoRA recomendada inicial es 1.0 y se ajusta según el modelo base, la resolución y la imagen de referencia. Para el body swap selectivo se emplea una marca en magenta sobre la persona objetivo, lo que permite limitar el reemplazo a un individuo dentro de fotos de grupo o escenas con varias personas.

## Capacidades

- Intercambio de cara (face swap) guiado por una imagen de referencia, con versiones específicas para Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein y Krea 2.
- Intercambio de cabeza completa (head swap), incluyendo variantes V1, V1.1, V2, V3, V4 y V5 según la familia de modelo base.
- Intercambio de cuerpo (body swap) sobre Qwen Image 2.1 y Krea 2.
- Body swap selectivo mediante marcado en magenta: reemplaza solo a la persona marcada, pensado para fotos de grupo y escenas con múltiples personas.
- Edición de imagen de tipo image-to-image, no solo generación desde cero.
- Integración con ComfyUI mediante grafos de trabajo JSON incluidos en el repositorio.
- Pesos experimentales para vídeo con LTX-2 (LoRA IC, checkpoints 5000, 6000 y 12000).
- Capacidades multilingües: solo inglés en el repositorio; el prompt y los flujos están en inglés.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Edición fotográfica con sustitución de identidad en retratos: aplicar `bfs_head_v1.1_qwen_2.1.safetensors` sobre Qwen Image 2.1 con la imagen del cuerpo primero y la cara de referencia después permite cambiar la cara manteniendo iluminación, encuadre y vestuario del original.
- Fotos de grupo con reemplazo puntual: el LoRA selectivo magenta (`bfs_body_swap_selective_magenta_v1.0_qwen_2.1.safetensors`) permite reemplazar a una sola persona marcada en magenta sin alterar al resto del grupo, útil en composiciones de equipo o reportajes.
- Prototipado en ComfyUI: los flujos JSON (`Head Swap V1 Qwen 2.1 Workflow.json`, `Body Swap Qwen Image 2.1 - V1.json`, etc.) permiten cargar el pipeline completo con el nodo LoRA ya configurado y ajustar solo la fuerza del adaptador.
- Pruebas de continuidad de personaje en narrativa visual: usar BFS Head sobre Flux 2 Klein 9B (variantes en rank 64 y 128, checkpoints 3500 y 3750) para mantener la misma identidad en distintos planos generados.
- Sustitución de cuerpo para composición de personajes: `bfs_body_swap_v1_krea2.safetensors` sobre Krea 2 permite trasladar un cuerpo de referencia a una escena manteniendo la composición, aunque la model card solo documenta body swap para Qwen 2.1 y Krea 2.
- Investigación en edición selectiva: el mecanismo de marcado magenta es un caso de control espacial del reemplazo dentro de un LoRA, útil para experimentar con condicionamiento de regiones sin reentrenar.
- Experimento con vídeo: los pesos LoRA IC para LTX-2 (`bfs_head_swap_v1_ltx2_ic_lora_5000/6000/12000`) permiten probar head swap en tareas de vídeo, marcadas como experimentales por el autor.
- Pruebas de calidad comparativa entre familias: el mismo frente (head swap) está disponible para Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein 4B/9B y Krea 2, lo que permite evaluar resultados con el mismo prompt en distintos bases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye imágenes de ejemplo en `images/bfs_qwen_2.1_1.png` a `images/bfs_qwen_2.1_8.png` y advierte que esos ejemplos son demostraciones, no una garantía de resultados idénticos en cualquier imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra. El adaptador LoRA pesa mucho menos que el 13,3 GB totales del repositorio (que agrupa todas las variantes); el consumo real depende del modelo base y de su precisión.
- Las variantes sobre Flux 2 Klein 4B son las más ligeras de la colección, mientras que las versiones sobre Flux 2 Klein 9B, Krea 2 y Qwen Image Edit 2511 requieren el modelo base de mayor tamaño. La model card cita explícitamente variantes fp8 del base (`FLUX.2-klein-9b-fp8`, `FLUX.2-klein-4b-fp8`) como opciones de menor huella.
- GPU recomendadas: no especificadas por el autor. El tamaño de los modelos base (4B a 9B y mayores) condiciona el requisito; no se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado por el autor; depende del modelo base elegido y de la cuantización del mismo.
- Opciones de despliegue: ComfyUI (soportado explícitamente, con flujos JSON incluidos) y diffusers (etiqueta de librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Contexto / control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS (Best Face Swap) | Colección de LoRA para face, head y body swap | Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein 4B/9B, Krea 2, LTX-2 | Intercambio de cara, cabeza y cuerpo; body swap selectivo por marca magenta | MIT | Hugging Face, 0 descargas, 13,3 GB |
| LoRA de face swap aislados sobre un único modelo base | LoRA individual | Uno solo (p. ej. SDXL o Flux) | Solo face swap | variable según autor | repositorios dispersos; datos concretos no disponibles |
| IP-Adapter / adaptadores de referencia de identidad | Adaptador de imagen de referencia | SDXL, Flux | Inyección de identidad sin reemplazo selectivo por región | variable | no disponible en la información manejada |

No se dispone de datos de rendimiento comparativo entre BFS y alternativas; la comparación anterior se limita a arquitectura, bases soportados y licencia. No se han encontrado en la búsqueda web enlaces a modelos competidores concretos.

## Limitaciones y advertencias

- La model card indica explícitamente que no se deben usar ni compartir resultados con figuras públicas ni con personas que no hayan dado su consentimiento. Es una restricción ética declarada por el autor, pese a la licencia MIT.
- Los ejemplos y flujos del repositorio son demostraciones, no una garantía de resultados idénticos en cualquier imagen.
- Varios releases de head swap usan un orden de entrada contraintuitivo (cuerpo primero, cara de referencia después): aplicarlos al revés degrada o invalida el resultado.
- Cada variante requiere su modelo base emparejado; usar un LoRA de Qwen Image 2.1 sobre otra familia no está soportado.
- La documentación está solo en inglés.
- Riesgo de alucinación y sesgos: no hay datos publicados. Al tratarse de reemplazo de identidad, el riesgo principal es la atribución incorrecta de identidad y los artefactos en la zona de fusión de cara, cuero cabelludo o cuello; el autor no documenta métricas de fidelidad ni de detección.
- Los pesos LTX-2 están marcados como experimentales.
- En caso de problemas en ComfyUI, el autor recomienda actualizar primero ComfyUI y verificar que el modelo base, el codificador de texto, el VAE, el flujo de trabajo y el LoRA pertenezcan a la misma familia.
- Con 0 descargas y 0 likes, la validación de la comunidad es nula en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jefftopside123/BFS-Best-Face-Swap
- Modelo base principal: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelos base de edición: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelos base Flux 2 Klein: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B , https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Krea 2: https://huggingface.co/krea/Krea-2-Raw
- Guías internas del repositorio (rutas relativas): `docs/qwen-image-2.1.md`, `docs/qwen-image-2.1-body.md`, `docs/qwen-image-2.1-body-selective.md`, `docs/qwen-image-edit.md`, `docs/flux-2-klein.md`, `docs/krea-2.md`, `docs/ltx-2.md`
- Flujos de trabajo ComfyUI (rutas relativas): `workflows/Head Swap V1 Qwen 2.1 Workflow.json`, `workflows/Body Swap Qwen Image 2.1 - V1.json`, `workflows/Body Swap Selective Qwen Image 2.1 - V1.0.json`
- La búsqueda web solo devolvió un resultado no relacionado (una receta de té helado en alexandracooks.com), sin enlaces técnicos relevantes al modelo.
