# KalponicStudio/Qwen3.5-2B-Encoder-Ojon

## Resumen

Qwen3.5-2B-Encoder-Ojon es una compresión del text encoder Qwen3.5-2B de Qwen (Alibaba) publicada por KalponicStudio, orientada a flujos locales de generación de imagen y vídeo en ComfyUI. No es un modelo generativo ni un checkpoint estándar de Transformers: es un artefacto de pesos para usar como encoder de condicionamiento de texto dentro de un pipeline de difusión, empaquetado con la herramienta Ojon.

La modificación es deliberadamente conservadora. Solo los embeddings de tokens se almacenan en INT8 por filas; el resto de tensores se mantienen en su precisión original. El resultado pasa de 4,548 GB en BF16 a 4,041 GB, un 11,16 % menos, con una similitud coseno de 0,9999921–0,9999930 frente al original en tres prompts de prueba. No es, por tanto, una cuantización completa del modelo.

Su relevancia es práctica: reduce huella en disco y memoria para entornos ComfyUI con CPU o GPUs de gama media, con una pérdida numérica medida muy baja. La propia model card advierte que este peso no sustituye a un encoder de 32B y que requiere claves de alineación específicas del modelo para la ruta H3/TriPRISM, que no se incluyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de texto derivado de Qwen3.5-2B); no se detalla la configuración interna |
| Parametros totales | No disponible (el modelo base es de 2B, pero la ficha no confirma el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por filas únicamente en embeddings de tokens; resto de tensores en su precisión original (BF16 de origen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4.040.655.572 bytes; SHA-256 de salida 0fae45493e23cdcffe14b89ce93c4673a4180b8625aad0906a277a7919320323) |

## Arquitectura y entrenamiento

El artefacto parte del checkpoint Qwen3.5-2B empaquetado por Comfy-Org (qwen3.5_2b_bf16.safetensors, SHA-256 aa33250c4fc64891ddfaba3a314fd9542ea371843c387178b425fbcc5ed680b1). No hay entrenamiento adicional ni fine-tuning: la intervención de Ojon es exclusivamente de formato de almacenamiento. Se reemplazan los embeddings de tokens por una representación INT8 por filas y se conservan el resto de tensores, de modo que el grafo computacional sigue siendo el del encoder original.

La innovación es la compresión selectiva con trazabilidad criptográfica (hashes de origen y salida documentados) y la integración con el runtime mixto de ComfyUI. La model card no aporta datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) porque no hubo reentrenamiento; esa información corresponde al modelo base Qwen3.5-2B y no se incluye en la ficha.

## Capacidades

- Codificación de texto para condicionamiento en pipelines de difusión de imagen y vídeo dentro de ComfyUI.
- Carga mediante CLIPLoader con tipo qwen_image en un runtime nativo de precisión mixta.
- Ejecución en CPU para condicionamiento (validado en tres prompts con similitud coseno de 0,9999921–0,9999930 y L2 relativa de 0,00382–0,00410).
- Compatibilidad con la ruta H3/TriPRISM mediante claves de alineación específicas (PlatosKeyPatchCLIP y minimax_h3_32b_pk_lora_qwen3.5_2b.safetensors en la prueba documentada).
- Carga en Python de CPU propagando los metadatos de cuantización detectados a comfy.sd.load_clip con CLIPType.QWEN_IMAGE.
- No es un modelo de chat, razonamiento, código ni tool calling; no se documentan capacidades generativas propias.

## Casos de uso

- Generación de vídeo local en ComfyUI con recursos limitados: el encoder comprimido reduce la huella en disco y memoria un 11,16 %, lo que facilita encajar el pipeline en equipos con poca VRAM o con condicionamiento en CPU.
- Flujos de imagen con condicionamiento de texto en CPU: la validación en CPU con similitud coseno superior a 0,99999 permite ejecutar el encoder sin GPU dedicada y reservar la GPU para el modelo de difusión.
- Despliegue en GPUs de gama profesional con memoria ajustada: la prueba documentada en Intel Arc Pro B60 generó un clip TriPRISM de 73 fotogramas a 640x352 en 204,34 s frente a 206,85 s en BF16, lo que sugiere un coste de rendimiento despreciable en ese escenario.
- Sustitución directa del encoder BF16 en instalaciones ComfyUI existentes: al mantener el resto de tensores, se puede colocar en ComfyUI/models/text_encoders y cargar con CLIPLoader sin reescribir el grafo.
- Distribución de paquetes de modelos: el menor tamaño y los hashes documentados facilitan la verificación de integridad en repositorios y despliegues reproducibles.
- Pruebas de regresión numérica: los valores de similitud coseno y L2 relativa publicados sirven como referencia para validar que una instalación carga correctamente el encoder comprimido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad numérica y una comparación puntual de tiempos:

| Metrica | Valor |
|---|---|
| Similitud coseno frente a BF16 (3 prompts) | 0,9999921–0,9999930 |
| L2 relativa frente a BF16 | 0,00382–0,00410 |
| Reduccion de tamano | 11,16 % (4,548 GB a 4,041 GB) |
| Clip TriPRISM 73 frames 640x352, Intel Arc Pro B60, encoder comprimido | 204,34 s |
| Misma prueba, ejecucion BF16 previa | 206,85 s (condiciones de caché distintas) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 4,041 GB en disco y el modelo base es de 2B, por lo que el encoder cabe holgadamente en GPUs de 8 GB o más, aunque la cifra exacta no está documentada.
- GPU recomendadas: no se especifican; la única prueba documentada usa Intel Arc Pro B60. Cualquier GPU compatible con el runtime mixto de ComfyUI debería servir.
- Cabe en GPU de consumo: sí, por tamaño del checkpoint, aunque no se documentan pruebas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: ComfyUI con CLIPLoader (tipo qwen_image) y carga en Python de CPU mediante comfy.sd.load_clip con CLIPType.QWEN_IMAGE. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: solo el dato puntual de la prueba TriPRISM (204,34 s para 73 fotogramas a 640x352); no hay cifras generales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Encoder-Ojon (este) | 2B (base) | No disponible | Apache 2.0 | safetensors INT8 parcial | Compresión del encoder, 4,041 GB |
| Qwen/Qwen3.5-2B (original) | 2B | No disponible | Apache 2.0 | safetensors BF16 | Modelo base, sin comprimir |
| Comfy-Org/Qwen3.5 (qwen3.5_2b_bf16) | 2B | No disponible | Apache 2.0 | safetensors BF16 | Empaquetado de referencia para ComfyUI, 4,548 GB |

No se dispone de datos de rendimiento comparativo con otras alternativas de la misma categoría; la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- No es un modelo INT8 completo ni un checkpoint estándar de Transformers; usarlo fuera de ComfyUI o del runtime mixto puede fallar.
- No sustituye a un encoder de 32B; la model card lo advierte explícitamente.
- Las claves de alineación necesarias para H3/TriPRISM no se incluyen en el paquete y hay que obtenerlas por separado.
- La aprobación perceptiva y de voz sigue pendiente; no hay afirmación universal de calidad ni de velocidad.
- La comparación de tiempos (204,34 s frente a 206,85 s) procede de ejecuciones con condiciones de caché distintas, por lo que no es una medición controlada.
- Solo se validaron tres prompts en CPU; la cobertura de casos es reducida.
- Riesgo de sesgos y alucinación: no evaluado en esta ficha, ya que el artefacto es un encoder de condicionamiento y no un generador de texto libre.
- Licencia Apache 2.0, que permite uso comercial, pero los términos del modelo original siguen aplicando y el autor original conserva el crédito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KalponicStudio/Qwen3.5-2B-Encoder-Ojon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Fuente empaquetada de Comfy-Org: https://huggingface.co/Comfy-Org/Qwen3.5/blob/a3f61d217d07c6936174625ce5d06e6079e9393e/text_encoders/qwen3.5_2b_bf16.safetensors
- Herramienta Ojon: https://github.com/jony100200/Ojon
