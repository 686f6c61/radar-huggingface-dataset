# CAPTAIN-RS/KnowChange-L2M

## Resumen

KnowChange-L2M es un adaptador LoRA para el transformer de FLUX.1-Fill-dev, desarrollado por el grupo CAPTAIN-RS (con autores como Yaoyi Qi, Xingxing Weng, Chao Pang y Gui-Song Xia, vinculados al entorno académico de Wuhan). No es un modelo de lenguaje ni un modelo generativo completo, sino un componente especializado que implementa la etapa layout-to-mask (L2M) del framework KnowChange, presentado en el artículo "Real-World Knowledge-Guided Change Data Synthesis for Remote Sensing" (AAAI 2027). Su función es convertir una imagen pre-cambio, una máscara semántica y un tipo de cambio deseado en una máscara post-cambio plausible.

El modelo resuelve un problema concreto en teledetección: la escasez de datos etiquetados de cambios reales (edificaciones nuevas, deforestación, expansión urbana) para entrenar detectores de cambio binario (BCD). KnowChange aborda esto con un pipeline en dos etapas (L2M y M2I) guiado por conocimiento visión-lenguaje; este repositorio contiene únicamente el LoRA de la primera etapa, de aproximadamente 359 MB en safetensors, que se carga sobre el pipeline FLUX Fill.

Es relevante ahora porque ofrece una vía reproducible para aumentar datasets de cambio con control semántico explícito, algo poco común frente a la generación de imágenes genérica. La licencia es MIT, aunque el modelo base FLUX.1-Fill-dev mantiene su propia licencia, que debe respetarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión FLUX.1-Fill-dev (adaptador de bajo rango) |
| Parametros totales | no disponible (pesos del adaptador ~359 MB; el modelo base no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el base admite cuantizaciones habituales de FLUX, no documentadas aquí) |
| Idiomas soportados | en |
| Licencia | MIT (el modelo base FLUX.1-Fill-dev conserva su licencia propia) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) + `metadata.json` |

## Arquitectura y entrenamiento

El adaptador se inyecta mediante `load_lora_weights` en el transformer de FLUX.1-Fill-dev dentro del pipeline de FLUX Fill. La etapa L2M recibe una imagen pre-cambio, una máscara semántica y el tipo de cambio deseado, y produce una máscara post-cambio. El framework completo combina razonamiento visión-lenguaje para decidir cambios plausibles, seguido de la generación de máscara (esta etapa) y de imagen (KnowChange-M2I). El repositorio no incluye el transformer base, los text encoders ni el VAE.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no se especifican en la información disponible. El código de entrenamiento se publica en el directorio `Train_L2M` del repositorio GitHub, y el dataset asociado es Know-BCD-SEC-HR. El repositorio advierte que el directorio heredado `M2I_Flux_lora` es engañoso y que este adaptador se carga realmente como `t2l_checkpoint` para L2M. No se incluye estado de optimizador ni de scheduler; son componentes de generación, no checkpoints reanudables.

## Capacidades

- Generación de máscaras de cambio post-cambio condicionadas por imagen pre-cambio, máscara semántica y tipo de cambio.
- Integración en pipelines de difusión FLUX Fill mediante LoRA sobre el transformer.
- Soporte de razonamiento visión-lenguaje dentro del framework KnowChange para decidir cambios plausibles.
- Orientado a datos de teledetección de alta resolución (dataset Know-BCD-SEC-HR).
- Idioma de trabajo: inglés.
- No es un modelo de texto, código, matemáticas ni tool calling; no soporta agentes ni modo thinking.

## Casos de uso

- Aumento de datasets de detección de cambio binario (BCD): generar pares pre/post-cambio sintéticos para ampliar conjuntos de entrenamiento escasos en teledetección, usando la máscara L2M como guía estructural.
- Simulación de escenarios urbanos: sintetizar máscaras de nueva edificación o expansión urbana sobre imágenes existentes para estudiar la respuesta de detectores ante clases poco representadas.
- Monitorización ambiental: generar máscaras de cambios de cobertura (deforestación, cuerpos de agua) para enriquecer validaciones de modelos de cambio.
- Investigación en síntesis guiada por conocimiento: reproducir el pipeline KnowChange y evaluar el efecto de la etapa L2M frente a generación no guiada.
- Control de calidad de anotaciones: comparar máscaras sintéticas con anotaciones humanas para detectar inconsistencias en datasets de cambio.
- Experimentación académica en difusión condicionada: usar el LoRA como caso de estudio de adaptación de FLUX Fill a dominios de teledetección con bajo coste de almacenamiento (~359 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base FLUX.1-Fill-dev, que se carga completo junto con el LoRA.
- GPU recomendadas: no disponible en la información; el base FLUX requiere GPUs de gama alta (A100/H100 o equivalentes) para inferencia cómoda, aunque esto no se documenta en esta ficha.
- Cabe en GPU consumer: no confirmado; el adaptador en sí es ligero, pero el pipeline base es el limitante.
- Opciones de despliegue: Diffusers con la extensión personalizada del repositorio (`diffusers_patch/apply_patch.py`), Python 3.10.20, PyTorch 2.4.0 y CUDA 12.1.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| KnowChange-L2M | LoRA sobre FLUX Fill | adaptador ~359 MB | no aplica | MIT | Etapa L2M de KnowChange |
| KnowChange-M2I | LoRA sobre FLUX Fill | no disponible | no aplica | no disponible | Etapa M2I del mismo framework |
| FLUX.1-Fill-dev | Modelo base de difusión | no disponible | no aplica | licencia propia | Requerido como base |

No se dispone de comparativas con otros adaptadores de teledetección en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere FLUX.1-Fill-dev y el código de inferencia del repositorio; no incluye transformer base, text encoders ni VAE.
- Solo cubre la etapa L2M; la síntesis de imagen final requiere KnowChange-M2I.
- Entrenado para dominio de teledetección en inglés; no es un modelo generalista.
- Riesgo de máscaras sintéticas poco realistas o sesgadas hacia los tipos de cambio del dataset de entrenamiento.
- La licencia MIT del checkpoint no sustituye las licencias del modelo base ni los términos de los datos de origen.
- No incluye estado de optimizador ni scheduler; no es un checkpoint reanudable.
- Depende de una extensión personalizada de Diffusers; la compatibilidad con versiones estándar no está garantizada.
- El nombre heredado `M2I_Flux_lora` puede inducir a error sobre su función real (L2M).

## Enlaces

- Hugging Face: https://huggingface.co/CAPTAIN-RS/KnowChange-L2M
- Paper: https://arxiv.org/abs/2608.24263
- Código: https://github.com/LINGQI711/KnowChange
- Página del proyecto: https://knowchange.vercel.app/
- Implementación L2M: https://github.com/LINGQI711/KnowChange/blob/main/Inference/models/t2l_inference.py
- Código de entrenamiento: https://github.com/LINGQI711/KnowChange/tree/main/Train_L2M
- Modelo M2I: https://huggingface.co/CAPTAIN-RSLM/KnowChange-M2I
- Dataset: https://huggingface.co/datasets/CAPTAIN-RSLM/Know-BCD-SEC-HR
- Modelo base (referencia): https://www.modelscope.cn/models/AI-ModelScope/FLUX.1-Fill-dev
