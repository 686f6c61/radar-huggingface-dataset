# IteraCompute/DT-OCR-1.0-MXFP4

## Resumen

DT-OCR-1.0-MXFP4 es la cuantizacion OCP MXFP4 (formato `E2M1` con exponente compartido `E8M0` y grupo de 32) del modelo inclusionAI/DT-OCR-1.0, un VLM de 0.8B parametros orientado a OCR de documentos, reconocimiento de tablas y transcripcion de formulas LaTeX, construido sobre Qwen3.5. La publica IteraCompute como version cuantizada con `compressed-tensors`, manteniendo la licencia Apache 2.0 del modelo base.

El principal argumento de esta variante es la reduccion de huella: pasa de 1.59 GiB en BF16 a 0.91 GiB (-42.8%), con 150 matrices lineales del LLM cuantizadas (0.25 GiB empaquetados) y 0.66 GiB de modulos protegidos en BF16 nativo, entre ellos el codificador visual (`visual.*`), las puertas recurrentes de DeltaNet, `embed_tokens`, `lm_head` y las normalizaciones. El SQNR medio de reconstruccion de pesos medido frente al BF16 original es de 18.934 dB.

Es relevante porque habilita el modelo en GPUs de 2 GB o portatiles de gama de entrada, con soporte declarado para Blackwell (W4A4), Marlin en Ampere/Hopper y ROCm, y compatibilidad con el pipeline `image-text-to-text` de transformers y con vLLM. El repo se publico el 30 de diciembre de 2026 y, en el momento de la consulta, no registraba descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM sobre Qwen3.5 (transformer con capas recurrentes DeltaNet), pipeline image-text-to-text |
| Parametros totales | 0.8B (dato de la model card del modelo base); alcance del recuento sin verificar |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (`E2M1`, grupo 32, exponente compartido `E8M0`, busqueda de escala MSE con 3 candidatos); modulos sensibles en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`, 1 shard, 0.91 GiB; `SHA256SUMS` para verificacion de integridad |

## Arquitectura y entrenamiento

El modelo base es un VLM de 0.8B parametros sobre Qwen3.5 que combina un codificador visual con un backbone de lenguaje que incorpora puertas recurrentes DeltaNet. En esta version cuantizada se han convertido a MXFP4 150 matrices lineales del LLM, mientras que el codificador visual, las puertas DeltaNet, `embed_tokens`, `lm_head` y las normas se conservan en BF16 nativo para no degradar la lectura de imagenes ni la estabilidad del estado recurrente.

La cuantizacion usa el esquema OCP MXFP4 con grupo de 32 elementos y exponente compartido E8M0, con una busqueda de escala basada en MSE entre 3 candidatos. El proceso se verifico con divisibilidad por grupo 32, formas correctas de las escalas E8M0, ausencia de `NaN`/`Inf` y sumas SHA256 bit-exactas frente a la revision `0ead0a95` del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parseo de documentos estructurados.
- Reconocimiento de tablas, con extraccion de la estructura tabular.
- Reconocimiento de formulas matematicas y transcripcion a LaTeX.
- Generacion de texto conversacional en formato image-text-to-text.
- Soporte multilingue limitado a ingles y chino.
- Etiquetas think mencionadas en los tags? No: la informacion disponible no indica modo de razonamiento explicito.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision: si, el pipeline de entrada es image-text-to-text y conserva el codificador `visual.*` completo en BF16.
- Audio: no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen del documento y devuelve texto estructurado con importes y lineas, adecuado para un pipeline contable que normaliza despues los campos extraidos.
- Extraccion de tablas de informes financieros: el reconocimiento de tablas permite convertir capturas o PDF renderizados en estructuras fila-columna consumibles por hojas de calculo o bases de datos.
- Conversion de articulos cientificos a LaTeX: la capacidad de reconocer formulas y devolver LaTeX facilita reconstruir ecuaciones de papers escaneados sin transcripcion manual.
- Archivo documental con OCR en produccion: al ocupar 0.91 GiB y poder ejecutarse en GPU de 2 GB, permite desplegar nodos de OCR economicos en paralelo para procesar lotes masivos de imagenes.
- Digitalizacion de documentos en chino e ingles: los dos idiomas soportados cubren escenarios de comercio internacional y de documentacion tecnica bilingue.
- Procesamiento en borde o en portatil: la reduccion de huella hace viable ejecutar OCR local sin conexion en equipos con GPU Ampere o portatiles con 2 GB de VRAM, por ejemplo para indexar documentacion interna sensible.
- Enriquecimiento de RAG sobre documentos escaneados: tras pasar el OCR, el texto extraido alimenta un indice vectorial, de modo que el modelo actua como primera etapa del pipeline de recuperacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (OmniDocBench ni similares); el model-index aparece con `results: []`. El unico dato de calidad reportado es la fidelidad de reconstruccion de pesos frente al BF16 de referencia:

| Metrica | Upstream BF16 | DT-OCR-1.0-MXFP4 |
|---|---|---|
| Huella del artefacto | 1.59 GiB | 0.91 GiB (-42.8%) |
| Matrices lineales cuantizadas | 0 | 150 (0.25 GiB empaquetados) |
| Modulos protegidos en BF16 | Modelo completo | 0.66 GiB (`visual.*`, puertas DeltaNet, `embed_tokens`, `lm_head`, normas) |
| SQNR medio de reconstruccion | Referencia | 18.934 dB (min 18.23 dB, RMSE equivalente 11.30%) |
| Tensores de salida evaluados | — | 623 |

El propio autor advierte de que el SQNR mide fidelidad de pesos, no precision OCR extremo a extremo, y recomienda validar la precision en OmniDocBench o en documentos propios dentro del runtime de servicio (vLLM o transformers).

## Requisitos de hardware

- VRAM estimada: el artefacto de pesos ocupa 0.91 GiB; el autor indica GPU unica de 2 GB como objetivo minimo, por lo que la inferencia real depende ademas de la memoria de activaciones y del codificador visual, que no esta cuantizado.
- GPU recomendadas: Blackwell para el camino W4A4 nativo; Ampere y Hopper mediante kernels Marlin; AMD ROCm tambien declarado.
- GPU consumer: si cabe, segun el autor, en equipos con 2 GB de VRAM o portatiles de gama de entrada con GPU; no se detallan modelos concretos.
- Opciones de despliegue: vLLM (soporte de `compressed-tensors`), transformers con el pipeline `image-text-to-text`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| inclusionAI/DT-OCR-1.0 | 0.8B | No disponible | BF16 safetensors (1.59 GiB) | Apache 2.0 | Modelo base sin cuantizar; maxima fidelidad, requiere 1x 4 GB GPU segun el autor |
| IteraCompute/DT-OCR-1.0-MXFP4 | 0.8B | No disponible | OCP MXFP4 + BF16 protegido (0.91 GiB) | Apache 2.0 | Esta ficha; -42.8% de huella, SQNR 18.934 dB |
| IteraCompute/DT-OCR-1.0-NVFP4 | 0.8B | No disponible | NVFP4 | Apache 2.0 | Edicion NVFP4 del mismo modelo base, enlazada desde la model card |
| Otros VLM OCR de ~1B | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Solo se declaran ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- No hay benchmarks de precision OCR, tablas o LaTeX extremo a extremo; la unica metrica publicada es SQNR de pesos, y el autor recomienda validar en el runtime objetivo.
- La cuantizacion MXFP4 puede degradar la lectura de caracteres pequenos o formulas complejas en documentos de baja calidad; no hay evidencia publicada al respecto.
- Los modulos criticos (`visual.*`, puertas DeltaNet, embeddings y `lm_head`) permanecen en BF16, de modo que la huella no baja de 0.66 GiB aunque el resto este en 4 bits.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base, y el parseo de documentos puede inventar campos ausentes si no se aplica validacion posterior.
- La licencia Apache 2.0 permite uso comercial; conviene conservar el aviso de licencia y la atribucion al modelo base.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de comunidad ni de validacion independiente.
- La model card incluye contenido promocional de la plataforma IteraCompute; el precio anunciado de su API incluye una comision de pago del 8%, dato relevante si se opta por el servicio gestionado en lugar de la ejecucion local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/DT-OCR-1.0-MXFP4
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Edicion NVFP4: https://huggingface.co/IteraCompute/DT-OCR-1.0-NVFP4
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- Precios: https://iteracompute.com/pricing/
- Enrutado automatico: https://iteracompute.com/auto/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- `compressed-tensors` en vLLM: https://github.com/vllm-project/compressed-tensors
