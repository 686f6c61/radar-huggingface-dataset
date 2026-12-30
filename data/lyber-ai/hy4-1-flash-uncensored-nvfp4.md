# lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4

## Resumen

Hy4.1-flash-UNCENSORED-NVFP4 es una cuantizacion en formato NVFP4 del modelo multimodal y de razonamiento tencent/Hy4.1-flash, publicada por lyber-ai bajo su propia licencia comunitaria (lyber-community-model-license-1.0). El modelo base pertenece a la familia Hunyuan de Tencent, etiquetada como hy_v4_flash, y esta disenado para tareas de image-text-to-text, generacion de texto conversacional, razonamiento y tool calling en siete idiomas (ingles, chino, espanol, frances, japones, coreano y ruso).

La relevancia de esta variante radica en dos factores: por un lado, aplica una cuantizacion de 4 bits en formato NVFP4 (compatible con tecnologia Blackwell de NVIDIA) mediante compressed-tensors, lo que reduce el espacio de almacenamiento y busqueda frente a los pesos originales; por otro, se distribuye como version sin censura (uncensored), orientada a desarrolladores que necesitan el modelo sin las restricciones de rechazo del checkpoint original. El repositorio pesa 227,0 GB, lo que sugiere un modelo de gran escala, aunque el recuento de parametros no esta verificado y no debe inferirse de ese dato.

La arquitectura es de mezcla de expertos (MoE), segun las etiquetas del repositorio, con soporte de vision integrada y modo de razonamiento. El acceso esta restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con vision integrada, tipo hy_v4_flash (Hunyuan) |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato FP4 de NVIDIA); 8 bits segun las etiquetas del repositorio |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | lyber-community-model-license-1.0 (licencia propia; acceso restringido) |
| Formato de pesos | safetensors con compressed-tensors; libreria transformers |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4.1-flash |
| Tamano del repositorio | 227,0 GB |
| Descargas / likes | 16 / 1 |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del checkpoint tencent/Hy4.1-flash. La arquitectura es de mezcla de expertos (MoE) con componentes de vision, segun la informacion del repositorio, y el modelo base pertenece a la generacion Hy4.1 de la familia Hunyuan de Tencent. La cuantizacion se ha realizado con la libreria compressed-tensors en formato NVFP4, un esquema de punto flotante de 4 bits disenado para aceleracion en GPU NVIDIA Blackwell.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas detalladas (por ejemplo, decodificacion especulativa o atencion lineal). La informacion publica del repositorio no documenta el procedimiento de cuantizacion ni las posibles perdidas de calidad introducidas respecto al modelo base, ni tampoco el mecanismo concreto con el que se ha eliminado la censura en esta variante.

## Capacidades

- Generacion de texto conversacional en siete idiomas.
- Razonamiento de varios pasos, con etiquetas think para el modo de razonamiento.
- Tool calling y function calling.
- Uso como agente y en cadenas de razonamiento multi-paso.
- Procesamiento de imagenes y texto conjunto (image-text-to-text, vision).
- Capacidad de generacion multimodal (vision integrada).
- Distribucion sin censura: el modelo esta orientado a reducir los rechazos en dominios sensibles, aunque no se especifica mecanismo ni garantia.
- Compatible con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo cubre siete idiomas (en, zh, es, fr, ja, ko, ru) y soporta conversacion multi-turno, lo que permite desplegar un asistente unico para mercados internacionales sin cambiar de modelo por idioma.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede procesar capturas de pantalla, facturas o graficos junto con preguntas en texto, util para extraccion de informacion y revision de documentos.
- Agentes automatizados en produccion: el soporte de tool calling y razonamiento multi-paso permite construir agentes que invocan APIs, consultan bases de datos o ejecutan acciones encadenadas en pipelines de automatizacion.
- Inferencia en infraestructura NVIDIA Blackwell: la cuantizacion NVFP4 esta pensada para el hardware de nueva generacion, lo que reduce el uso de memoria y permite desplegar un modelo MoE grande en nodos con GPU Blackwell.
- Investigacion en seguridad y evaluacion de modelos: al ser una variante sin censura, se emplea en estudios de jailbreak, robustez y comportamiento de modelos abiertos, comparando respuestas con la version censurada del base.
- Generacion de contenido editorial y creativo sin filtros: para usuarios que necesitan redaccion sin restricciones de rechazo en generos como fiction o guiones, siempre que cumplan la licencia comunitaria.
- Prototipado de aplicaciones de vision-lenguaje: el modelo sirve como base para demos de VQA, descripcion de imagenes y dialogos sobre contenido visual, integrables en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de comparativas frente al modelo base tencent/Hy4.1-flash o frente a otras variantes cuantizadas. Tampoco se informa de la perdida de precision introducida por la cuantizacion NVFP4.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio almacena 227,0 GB de pesos en NVFP4; el estado en disco no se detalla, por lo que conviene consultar el repositorio antes de planificar el despliegue. No se debe calcular tamano de pesos a partir del recuento de parametros sin verificar.
- GPU recomendadas: las GPU NVIDIA Blackwell (serie B) son las que dan soporte nativo a NVFP4 y, por tanto, las recomendadas para una ejecucion eficiente. No se informa de compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: nohay datos sobre viabilidad en GPU de consumo. El tamano del repositorio (227 GB) sugiere que no es un modelo ligero, pero no se puede confirmar si cabe en memoria de una RTX 4090 o similar.
- Opciones de despliegue: transformers; endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada; la comparativa con checkpoints de la misma familia o con otras versiones cuantizadas de tencent/Hy4.1-flash no esta disponible.

| Modelo | Tamano | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4 | 227,0 GB en disco; parametros sin verificar | no disponible | no disponible | lyber-community-model-license-1.0 | Gated en Hugging Face |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Recuento de parametros sin verificar: no se puede inferir el tamano real del modelo a partir del tamano del repositorio, por lo que los requisitos de memoria deben obtenerse del autor.
- Cuantizacion agresiva: NVFP4 degrada la precision respecto a los pesos originales; el impacto en calidad no esta documentado y deberia evaluarse en el caso de uso concreto.
- Sesgos: no se documentan evaluaciones de sesgo ni auditorias de seguridad de esta variante.
- Riesgo de alucinacion: no se informa de tasas de alucinacion; como modelo de razonamiento y multimodal, se recomienda verificacion de salidas.
- Ausencia de censura: la eliminacion de filtros puede producir contenido inapropiado, con implicaciones legales y de cumplimiento; es responsabilidad del desplegador establecer salvaguardas.
- Cobertura de idiomas: solo se listan siete idiomas; el rendimiento fuera de en y zh no esta documentado.
- Licencia: lyber-community-model-license-1.0 es una licencia propia, no una licencia abierta estandar; las condiciones de uso comercial deben revisarse al aceptar el acceso. El acceso es restringido (gated).
- Produccion: el modelo es una cuantizacion reciente (creada el 2026-12-24) con muy pocas descargas (16) y 1 like, sin benchmarks ni comunidad que validen su comportamiento en produccion.
- Riesgo de incompatibilidad: NVFP4 requiere hardware y librerias especificas; en plataformas sin soporte puede ser necesario reconvertir o descartar el formato.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4
- Modelo base: tencent/Hy4.1-flash (referencia en el campo base_model del repositorio; el enlace exacto no esta disponible en la informacion proporcionada)
