# jjrussell10/sft3b-tulu3-dG2_ge50

## Resumen

El modelo `jjrussell10/sft3b-tulu3-dG2_ge50` es un ajuste fino supervisado (SFT) de 3.500 millones de parametros construido sobre el punto de control `jjrussell10/pt3b-dG2_ge50`, que a su vez deriva de la familia OLMo 2 de AI2. Se distribuye a traves de Hugging Face con la libreria transformers y pesos en formato safetensors, y esta etiquetado como modelo de generacion de texto conversacional. El nombre sugiere que el ajuste se ha realizado sobre el conjunto de datos Tulu 3, un corpus abierto de instrucciones y preferencias publicado por el Allen Institute for AI, aunque la model card no lo confirma de forma explicita.

El modelo se enmarca en la linea de trabajo de replicar y estudiar el pipeline de post-entrenamiento de Tulu 3 sobre arquitecturas abiertas de escala media. Su relevancia practica es limitada: el repositorio acumula cero descargas y cero likes en el momento de la consulta, el acceso esta restringido (gated) y la licencia figura como "other" sin texto asociado, lo que impide determinar condiciones de uso comercial. La informacion publica disponible es muy escasa: no se documentan idiomas soportados, datos de entrenamiento, hiperparametros ni resultados de evaluacion.

La ficha que sigue se limita, por tanto, a lo que puede inferirse de los metadatos del repositorio y de la arquitectura conocida de OLMo 2, marcando explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2, tag `olmo2`) |
| Parametros totales | 3.503.016.192 (~3,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Other (texto de licencia no especificado en la informacion disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | jjrussell10/pt3b-dG2_ge50 (finetune) |
| Tamano del repositorio | 14,0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La etiqueta `olmo2` y el sufijo `3b` apuntan a la arquitectura OLMo 2 3B de AI2: un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm reordenada (post-norm con pre-norm residual) y sesgos de atencion eliminados, tal como se describe en la familia OLMo 2. El numero exacto de capas, dimension oculta y cabezas de atencion no consta en la informacion proporcionada, aunque para un modelo de 3,5 B parametros en esta familia son valores publicos y estables. Tampoco se documenta la longitud de contexto nativa del punto de control base.

El entrenamiento consta de al menos dos fases: un preentrenamiento o continued pretraining en el checkpoint `pt3b-dG2_ge50` (cuyo nombre sugiere un filtrado por umbral de calidad, `ge50`, aunque no se detalla) y un ajuste fino supervisado posterior que da lugar a este modelo. El sufijo `sft3b-tulu3` indica que el SFT se ha realizado sobre Tulu 3, un dataset abierto de instrucciones, razonamiento y preferencias que combina datos de matemáticas, codigo, conversacion y seguridad. No se especifican el numero de tokens de entrenamiento, la mezcla exacta del dataset, ni si se aplicaron fases de DPO o RLHF posteriores al SFT. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la documentacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento e instrucciones generales, presumiblemente adquiridos durante el SFT sobre Tulu 3, aunque no se documentan evaluaciones que lo confirmen.
- Generacion de codigo y matematicas: el dataset Tulu 3 incluye este tipo de datos, pero no hay verificacion publicada para este checkpoint concreto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas en los metadatos).
- Modo thinking explicito: no disponible.
- Vision o audio: no soportado (modelo exclusivamente de texto).

## Casos de uso

- Experimentacion academica con pipelines de post-entrenamiento: el modelo sirve como punto de comparacion para estudiar el efecto del SFT estilo Tulu 3 sobre un checkpoint base de 3,5 B, en entornos de investigacion controlados.
- Generacion de texto asistida en local: con 3,5 B parametros y pesos safetensors, puede ejecutarse en una GPU de consumo de gama alta (por ejemplo, RTX 4090) para tareas de redaccion y resumen sin conexion.
- Prototipado de asistentes conversacionales: su naturaleza conversacional permite montar demos de chatbot multi-turno antes de migrar a un modelo mayor o con licencia comercial clara.
- Evaluacion comparativa de tecnicas de alineacion: util como baseline SFT frente a variantes con DPO o RLHF en estudios de alineacion a pequena escala.
- Filtrado y clasificacion de texto: uso como generador de etiquetas o resumenes en pipelines de datos donde no se requiera garantia de calidad de produccion.
- Reproducibilidad de experimentos: al estar derivado de OLMo 2, permite replicar resultados de la literatura sobre modelos completamente abiertos y auditar el impacto del ajuste fino.
- Educacion y docencia: adecuado para ilustrar el ciclo completo preentrenamiento → SFT en cursos de IA, dado su tamano manejable y su caracter abierto (sujeto a la licencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 10-12 GB en contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB para pesos; en 4 bits, alrededor de 2 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: A100 40 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 sin problemas de memoria.
- GPU de consumo: cabe en RTX 4080, 4070 Ti Super y, con cuantizacion, en GPUs de 8-12 GB como RTX 3060 o RTX 4070.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servicio; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jjrussell10/sft3b-tulu3-dG2_ge50 | 3,5 B | No disponible | Other (restringida) | Gated en HF |
| OLMo 2 3B (AI2) | 3,1 B | 4.096 tokens (ampliable) | Apache 2.0 | Publico en HF |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 tokens | Llama 3.2 Community License | Gated en HF |
| Qwen2.5 3B Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Publico en HF |

La comparativa se limita a parametros y licencia porque no hay datos de rendimiento publicados para el modelo analizado. Frente a OLMo 2 3B, la diferencia principal es la licencia: el checkpoint de AI2 es Apache 2.0 y completamente abierto, mientras que este ajuste figura como "other" y con acceso restringido, lo que anula buena parte de su ventaja practica. Frente a Llama 3.2 3B y Qwen2.5 3B, la desventaja en contexto y en ecosistema de herramientas es notable, aunque no puede cuantificarse sin evaluaciones.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card detallada, ni descripcion de datos, ni hiperparametros, lo que impide auditar el entrenamiento.
- Licencia "other" sin texto: no puede determinarse si el uso comercial esta permitido; en la practica, debe tratarse como no apto para produccion hasta aclararlo con el autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion y puede limitar la reproducibilidad.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente a los modelos de 3,5 B ajustados con SFT; sin evaluaciones, no puede acotarse.
- Sesgos desconocidos: al no documentarse la composicion del dataset de SFT, no es posible identificar sesgos de genero, idioma o dominio.
- Idiomas no declarados: no hay garantia de calidad fuera del ingles, idioma dominante en Tulu 3.
- Contexto no especificado: no debe asumirse una ventana larga; conviene validar el limite real antes de usarlo en tareas de contexto extendido.
- Sin garantias de soporte: el autor no publica issues, demos ni roadmap; el mantenimiento no esta asegurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjrussell10/sft3b-tulu3-dG2_ge50
- Modelo base: https://huggingface.co/jjrussell10/pt3b-dG2_ge50
- Familia OLMo 2 (AI2): https://huggingface.co/allenai/OLMo-2-1124-7B
- Paper de OLMo 2: https://arxiv.org/abs/2501.00656
- Dataset Tulu 3: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Paper de Tulu 3: https://arxiv.org/abs/2411.15124
