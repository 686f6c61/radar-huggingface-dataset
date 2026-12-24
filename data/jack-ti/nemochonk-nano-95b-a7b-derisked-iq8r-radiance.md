# jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance

## Resumen

NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance es una conversión cuantizada en formato `.rad` del checkpoint derisked Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, a su vez derivado del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview. El paquete lo publica el usuario jack-ti y está pensado para el runtime Radiance v2.11.0 (ABI de plugin 52), que sirve esta familia de modelos mediante su plugin `mistrallarge5`.

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 95B de parámetros totales y 7B activos, tomando como entrada imagen y texto (pipeline `image-text-to-text`). La conversión cuantiza 158 capas densas a `w8a8` mediante el recetario `iq8r` con transformada FWHT128, mientras que los 57.344 expertos enrutados permanecen en su formato nativo MXFP4 y la torre de visión Pixtral se mantiene en precisión de checkpoint.

Su relevancia radica en la eficiencia: reduce el peso del contenedor a 56,04 GiB y permite ejecutar un modelo MoE multimodal de 95B en GPUs AMD y de consumo con pérdida media de error relativo Frobenius inferior al 1% en las capas cuantizadas. También corrige un defecto de conversiones anteriores al cuantizar la cabeza MTP con la misma receta que el tronco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de vision Pixtral; plugin `mistrallarge5` de Radiance |
| Parametros totales | 95B (designacion del modelo) |
| Parametros activos | 7B (designacion A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 IQ8R con transformada FWHT128 (`rtn codes=i8 group=256 scale=u8 scale2=bf16 block2=1x* transform=fwht128 clamp=sym rule=search`); expertos enrutados en MXFP4 nativo; torre de vision y normas en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Contenedor Radiance `.rad` (56,04 GiB); recetario `.recipe`; tokenizer en `tokenizer.json` y `tokenizer_config.json` |
| Tamano del repo | 60,2 GB |
| Version de runtime | Radiance v2.11.0 (plugin ABI 52) |
| Modelo base | Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked |
| Checksum de referencia | Revision fijada de mistralai/NemoChonk-Nano-95B-A7B-Preview: `9cd610c3f4de49ebdaed5ca745acee74757713d6` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos multimodal. El tronco contiene 57.344 expertos enrutados que se mantienen en formato MXFP4, mientras que las capas densas del tronco (`gdp_in`, `gdp_out`, `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_up`, `ffn_down`, `ffn_latent_in`, `ffn_up_shexp`) se cuantizan con el recetario `w8a8_fwht128`. Este recetario aplica transformada FWHT128 sobre bloques de 256 con escala simétrica y regla de búsqueda, reportando un error relativo Frobenius medio de aproximadamente 0,69% por regla medido por `rad-convert` en el momento de la conversión.

La cabeza MTP (`mtp.blk.72.*`) se cuantiza con la misma regla que el tronco: `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_latent_in`, `ffn_up_shexp` y `ffn_down_shexp`. Esto corrige un problema de conversiones previas de esta familia que dejaban la cabeza MTP en bf16, lo que provocaba que el tronco alimentado en int8 la rechazara en tiempo de declaración (`RAD_E_DTYPE`). Se conservan deliberadamente en bf16 `attn_idx_wkw`, `ffn_latent_out`, `mtp.eh_proj`, todas las normas y sesgos, el enrutador `glm_router` y los expertos enrutados.

El checkpoint base procede de un proceso de "derisking" de Blackfrost-Research sobre el modelo upstream de Mistral: la receta DWM direction-bank modifica 68 pesos, dejando los tensores MTP y de visión byte a byte idénticos al modelo original. La información disponible no detalla datos de entrenamiento (número de tokens, composición del dataset, RLHF o DPO), ya que las card sólo describe el proceso de cuantización y derisking.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entrada de imagen y texto simultáneamente (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante la torre de visión Pixtral integrada y conservada en bf16.
- Capacidad de decodificación especulativa mediante la cabeza MTP (multi-token prediction), ahora cuantizada coherentemente con el tronco.
- Cumplimiento del template de chat Mistral Tekken v15, con tokenizer Tekken v15 embebido en el contenedor.
- Conversación en inglés (`en`), único idioma declarado.
- Función de function calling / tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado específicamente en la información disponible.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones que incluyen capturas de pantalla o fotos de producto junto con texto, usando el formato conversacional de Tekken v15 y la torre de visión Pixtral para interpretar la imagen.
- Análisis documental con imágenes: extracción de información de documentos escaneados o gráficos mediante la entrada image-text-to-text en inglés, ideal para equipos con GPUs AMD o de consumo que necesitan un MoE de 95B activando solo 7B por token.
- Despliegue de alto rendimiento con decodificación especulativa: la cabeza MTP cuantizada permite usar decodificación especulativa en Radiance para aumentar el throughput en generación de texto.
- Investigación sobre cuantización W8A8: el recetario `w8a8_fwht128` con FWHT128 y error Frobenius medio de ~0,69% sirve como referencia reproducible para evaluar el impacto de cuantización int8 en MoE multimodales.
- Asistente de codificación con entrada visual: interpretación de diagramas de arquitectura o capturas de errores en inglés, combinando razonamiento de texto con la imagen proporcionada.
- Integración en pipelines de agentes con backend Radiance: el paquete incluye template de chat, tokenizer y receta, facilitando el despliegue en entornos que usan el plugin `mistrallarge5` con ABI 52.
- Experimentación con hardware AMD: la conversión está etiquetada para AMD y ofrece un contenedor de 56 GiB para modelos MoE de 95B, útil en estaciones de trabajo con memoria VRAM amplia en GPUs de fabricante AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica cuantitativa declarada es el error relativo Frobenius medio de aproximadamente 0,69% por regla en las 158 capas cuantizadas, medido por `rad-convert` durante la conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor `.rad` ocupa 56,04 GiB, lo que requiere una GPU con al menos 64 GB de VRAM para carga completa (por ejemplo, A100 80GB, H100 80GB o equivalentes AMD). En GPUs de consumo no es viable con esta cuantización; no se ha publicado una versión GGUF para cuantizaciones adicionales.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs AMD con al menos 64 GB (por ejemplo, MI210/MI250). La etiqueta `amd` indica soporte orientado a hardware de AMD.
- Cabe en consumer GPU: no, con el contenedor dado (56,04 GiB).
- Opciones de despliegue: runtime Radiance v2.11.0 (plugin `mistrallarge5`, ABI 52). No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, dado el formato propietario `.rad`.
- Latencia y throughput estimados: no disponibles. Se dispone de decodificación especulativa mediante MTP, pero no se han publicado cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance | 95B totales / 7B activos (MoE) | No disponible | EN | Mistral 5 Ecosystem Open-Weight | Radiance `.rad` (W8A8 + MXFP4) | Versión cuantizada IQ8R sobre derisked |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B activos | No disponible | EN | Mistral 5 Ecosystem Open-Weight | safetensors | Checkpoint derisked en precisión original |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | No disponible | EN | Mistral 5 Ecosystem Open-Weight | safetensors | Modelo upstream original de Mistral |

Los tres comparten arquitectura, parámetros activos, idioma y licencia; la diferencia principal es el formato y la cuantización, además del proceso de derisking aplicado por Blackfrost-Research.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible, pero el modelo solo soporta inglés (`en`) y trabaja sobre un checkpoint base de Mistral con los sesgos habituales de modelos entrenados predominantemente en inglés.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad, por lo que debe asumirse el riesgo habitual de modelos generativos y verificarse las salidas en producción.
- Limitación de idioma: único idioma declarado (`en`); no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricción de licencia: la Mistral 5 Ecosystem Open-Weight License incluye términos de commercial license y Model-as-a-Service en su Sección 2; es necesario incluir el aviso de copyright y permisos en todas las copias o porciones sustanciales del modelo. El uso comercial debe revisarse frente a esos términos.
- Dependencia de runtime: el contenedor `.rad` solo funciona con Radiance v2.11.0 (ABI 52); no hay formato GGUF ni safetensors alternativo en el repositorio, lo que limita la portabilidad.
- Hardware: el tamaño de 56,04 GiB impide ejecutarlo en GPUs de consumo; requiere GPUs de 64 GB o superior, o bien comprometerse a cuantizar de nuevo a partir del modelo base.
- Integridad numerica: la cuantización W8A8 introduce un error relativo Frobenius medio de ~0,69% en las capas densas, y la torre de visión Pixtral y los expertos MXFP4 no se han re-cuantizado, por lo que el comportamiento puede diferir ligeramente del checkpoint original.
- Estado del paquete: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y las revisiones son muy recientes (diciembre de 2026), por lo que no hay evidencia comunitaria de calidad ni validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance
- Modelo base derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo upstream de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Licencia: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance/blob/main/LICENSE
- Template de chat de Mistral Tekken v15: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
