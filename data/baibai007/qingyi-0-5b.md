# baibai007/qingyi-0.5b

## Resumen

QingYi 0.5B (轻译) es un modelo de traduccion bidireccional ingles-chino desarrollado por el usuario baibai007, obtenido mediante ajuste fino con LoRA sobre Qwen/Qwen2.5-0.5B-Instruct y fusionado en BF16 sin perdida. Resuelve un problema muy concreto: la traduccion offline de documentacion tecnica y resumenes academicos en dispositivos moviles Android, sin conexion a red ni APIs externas.

El modelo se distribuye en dos formatos: pesos completos en safetensors para su uso con la libreria transformers, y un paquete cuantizado en INT8 para el runtime MNN de Alibaba, pensado para ejecutarse en telefonos ARM64 a traves de una aplicacion Android propia. Con 494 millones de parametros y una ventana de contexto heredada de Qwen2.5 (32.768 tokens en el modelo base), el modelo esta disenado para funcionar en un espacio de memoria muy reducido, alrededor de 506 MB en su version INT8.

Su relevancia actual radica en que demuestra un flujo completo de extremo a extremo para modelos pequenos: ajuste fino de un modelo base de 0,5B, fusion de LoRA, cuantizacion INT8 para MNN y despliegue en aplicacion movil, todo con licencia Apache 2.0 y codigo fuente publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-0.5B-Instruct, 32.768 tokens en el modelo base) |
| Tipos de cuantizacion | BF16 (pesos fusionados), INT8 (paquete MNN para Android) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz del repo), MNN (llm.mnn + llm.mnn.weight en el zip mobile) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Sobre el modelo base se aplico un ajuste fino con LoRA en precision BF16, que posteriormente se fusiono de forma lossless en los pesos del modelo, de modo que el resultado final es un checkpoint completo cargable con `AutoModelForCausalLM.from_pretrained` sin dependencias adicionales de PEFT.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor publica en GitHub los scripts de limpieza de datos y evaluacion, pero esa informacion no esta incluida en la model card. La innovacion tecnica mas destacable no es arquitectonica sino de despliegue: la conversion a MNN INT8 con tokenizador `tokenizer.mtok` y configuracion `llm_config.json` para ejecucion completamente offline en Android ARM64, con un paquete descomprimido de aproximadamente 505,57 MB.

## Capacidades

- Traduccion bidireccional ingles-chino en dos dominios especificos: documentacion tecnica y resumenes academicos.
- Preservacion de formato Markdown, bloques de codigo, parametros, rutas de ficheros y formulas durante la traduccion.
- Soporte de cuatro system prompts cerrados que seleccionan la direccion y el dominio: `[tech_en2zh]`, `[tech_zh2en]`, `[acad_en2zh]` y `[acad_zh2en]`.
- Uso obligatorio de la plantilla ChatML estandar de Qwen.
- Ejecucion completamente offline en Android mediante MNN (sin llamadas a red).
- No se documentan capacidades de tool calling, razonamiento multi-paso, generacion de codigo general, vision ni audio.

## Casos de uso

- Traduccion offline de documentacion tecnica en movil: un desarrollador puede traducir fragmentos de READMEs, guias o documentacion de API en ingles a chino (o viceversa) sin conexion, usando el system prompt `[tech_en2zh]` o `[tech_zh2en]` y conservando intactos bloques de codigo, flags y rutas.
- Traduccion de resumenes academicos: investigadores pueden traducir abstracts en ingles a chino con terminologia tecnica preservada usando `[acad_en2zh]`, o al reves con `[acad_zh2en]`, en un telefono o portatil sin acceso a red.
- Aplicacion Android de traduccion integrada: el paquete `qingyi-arm64.apk` y el zip MNN permiten distribuir una app de traduccion sin costes de API ni dependencia de servidores, con un modelo de ~506 MB en INT8.
- Traduccion en entornos aislados o air-gapped: al no requerir red, el modelo encaja en escenarios de seguridad donde no se permite enviar documentos a APIs externas de traduccion.
- Procesamiento por lotes en local con transformers: los pesos BF16 en safetensors permiten cargar el modelo en Python con `AutoModelForCausalLM` y ejecutar traducciones por lotes de ficheros Markdown o abstracts en una maquina con poca VRAM.
- Conversion a otros formatos de despliegue: al ser un checkpoint completo de Qwen2 con tokenizador, puede convertirse a GGUF, MLX u OpenVINO para ejecutarse en llama.cpp, Ollama o Apple Silicon, segun indica la propia model card.
- Prototipado de pipelines de traduccion especializada: los scripts de limpieza de datos y evaluacion publicados en GitHub sirven como plantilla para ajustar el modelo a otros dominios o pares de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas BLEU, COMET, chrF ni evaluaciones comparativas frente a otros modelos de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,0-1,2 GB de pesos (494M parametros x 2 bytes) mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU con 2 GB o mas.
- VRAM estimada en INT8: aproximadamente 0,5 GB de pesos, segun el tamano del paquete MNN descomprimido (505,57 MB).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada. Para despliegue en servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (pesos BF16 en safetensors), MNN (paquete INT8 para Android ARM64), y conversion documentada por el autor a GGUF, MLX u OpenVINO para llama.cpp, Ollama o Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QingYi 0.5B | 494M | no disponible (base Qwen2.5: 32.768) | Traduccion en-zh tecnica y academica, offline Android | Apache 2.0 | Hugging Face + GitHub + APK |
| Qwen2.5-0.5B-Instruct | ~494M | 32.768 | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-zh | ~77M | 512 | Traduccion en-zh generica (Marian) | Apache 2.0 | Hugging Face |
| NLLB-200-distilled-600M | ~600M | 512 | Traduccion multilingue 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

QingYi se diferencia de Qwen2.5-0.5B-Instruct por estar especializado en traduccion con prompts de dominio cerrados; frente a opus-mt-en-zh es mas grande y soporta contexto mucho mayor, a costa de mayor huella de memoria; frente a NLLB-200-distilled-600M, QingYi tiene licencia Apache 2.0 (uso comercial permitido) mientras NLLB usa CC-BY-NC 4.0 (no comercial).

## Limitaciones y advertencias

- Modelo especializado y cerrado: esta disenado para funcionar con los cuatro system prompts documentados; fuera de ellos el rendimiento de traduccion no esta garantizado.
- Solo soporta el par ingles-chino; no se documentan otros idiomas.
- No hay benchmarks publicados, por lo que la calidad de traduccion no esta cuantificada de forma objetiva.
- Al derivar de un modelo de 0,5B, la capacidad de razonamiento y el conocimiento del mundo son limitados; es esperable riesgo de alucinacion en terminos tecnicos poco frecuentes o fuera de dominio.
- La model card no especifica el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos o cobertura.
- La cuantizacion INT8 para MNN puede introducir perdida de calidad frente a los pesos BF16; no se documenta una evaluacion comparativa entre ambas versiones.
- El paquete Android esta ligado a la arquitectura ARM64 (`qingyi-arm64.apk`); no se mencionan builds para otras arquitecturas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-0.5B-Instruct (tambien Apache 2.0) y las dependencias del runtime MNN.
- El repositorio tiene muy pocas descargas (42) y ningun like, por lo que no existe validacion comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/baibai007/qingyi-0.5b
- GitHub del proyecto: https://github.com/l123z456k789-png/qingyi-translate
- Release v1.0.0 (APK): https://github.com/l123z456k789-png/qingyi-translate/releases/tag/v1.0.0
- Descarga directa del APK: https://github.com/l123z456k789-png/qingyi-translate/releases/download/v1.0.0/qingyi-arm64.apk
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
