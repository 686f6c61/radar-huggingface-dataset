# AutomatosX/AX-Qwen3-VL-4B-Instruct-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Qwen3-VL-4B-Instruct-CUDA-AXQ-NVFP4-W4A4 es una cuantizacion de desarrollo del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por AutomatosX dentro de su linea AXQuant. El modelo base es un transformer denso de 4.437.815.808 parametros que procesa imagen y texto (pipeline image-text-to-text) y que, en esta variante, se ha convertido a formato NVFP4 W4A4: pesos E2M1 de 4 bits con escalas E4M3FN por bloque de 16 valores y escalas globales en FP32.

La relevancia de esta ficha es acotada y conviene entenderla bien: no se trata de un modelo nuevo ni de una mejora de calidad, sino de un empaquetado de inferencia de bajo nivel pensado para vLLM sobre GPUs NVIDIA recientes. El autor lo etiqueta explicitamente como "development preview" y su propio manifiesto declara `runtime_verified=false` y `quality_certified=false`. La model card anuncia ademas una reconstruccion futura del pack con una version mejorada del toolkit, lo que refuerza su caracter provisional.

Por tanto, esta publicacion interesa a quien quiera experimentar con cuantizacion FP4 nativa en CUDA (kernels Cutlass NVFP4) sobre un VLM pequeno y con licencia Apache-2.0, no a quien busque un checkpoint listo para produccion. La torre de vision, los mergers DeepStack, los embeddings, las normas y la LM head conservan los valores BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3-VL), sin MoE; sin cabeza MTP nativa |
| Parametros totales | 4.437.815.808 (fuente BF16); 3.633.315.840 parametros en NVFP4 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos E2M1 de 4 bits, escalas E4M3FN por 16 valores, escalas globales FP32); resto de componentes en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), pensado para vLLM |
| Tamano del repositorio | 3,7 GB |
| Bytes de pesos exportados | 3.652.924.576 |
| Tensores | 252 tensores de lenguaje seleccionados; 461 tensores protegidos |
| Revision fuente | `ebb281ec70b05090aa6165b016eac8ec08e71b17` |
| Commit AXQuant | `1605cc05538fba8f12a5c8af051e3999ea06e947` |
| Descargas / likes | 43 / 0 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso con torre de vision integrada, del que esta publicacion no entrena nada: se limita a convertir las proyecciones lineales del lenguaje mediante cuantizacion RTN (round-to-nearest) del toolkit AXQuant, sin AWQ. Las matrices fusionadas Q/K/V y gate/up comparten escalas globales, y las escalas de bloque de entrada se calculan dinamicamente durante la inferencia. La calibracion observa las entradas BF16 originales de cada matriz seleccionada, fija checksums de origen, formas de columna, numero de muestras e imagen de prueba, y aplica un margen de 1,25 sobre el rango de activacion.

El punto tecnicamente mas interesante es la preservacion selectiva: la torre de vision completa, los mergers DeepStack, los embeddings, las normas y la LM head mantienen sus valores BF16 originales, con verificacion de igualdad independiente. Es decir, solo se cuantiza el bloque de proyecciones del lenguaje. El autor senala explicitamente que el Qwen3-VL oficial no incluye cabeza MTP entrenada y que la cuantizacion no anade ninguna, por lo que no hay decodificacion especulativa nativa. No se documentan en la informacion disponible datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO, ya que corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes: la torre de vision se conserva en BF16, por lo que la ruta visual no sufre la perdida de la cuantizacion.
- OCR y lectura de documentos: el smoke test oficial verifica el reconocimiento de tres lineas de una pagina de prueba en ingles.
- Razonamiento y conocimiento general heredados del Qwen3-VL-4B-Instruct base.
- Codigo y matematicas: capacidades del modelo base, no revalidadas en esta cuantizacion.
- Tool calling / function calling: no confirmado en la informacion disponible para este pack.
- Modo thinking: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Inferencia con kernels nativos NVFP4: 144 modulos `CutlassNvFp4LinearKernel` por worker, con prefill troceado (chunked prefill).

## Casos de uso

- Evaluacion de cuantizacion FP4 en CUDA: usar el pack como banco de pruebas para medir la degradacion real de un VLM al pasar de BF16 a NVFP4 W4A4 en las proyecciones del lenguaje, comparando salidas contra el checkpoint original.
- Prototipos de OCR y extraccion documental: el smoke test ya valida lectura de una pagina escaneada en ingles; sirve para montar un pipeline rapido de digitalizacion de documentos antes de invertir en un modelo mayor.
- Despliegue en hardware de borde NVIDIA: el autor reporta ejecucion en Jetson Thor con `--memory-fraction 0.065`, lo que abre la puerta a experimentar con VLM en dispositivos embebidos de gama alta.
- Investigacion de formatos comprimidos: util para quien trabaje con compressed-tensors y quiera estudiar layouts W4A4 con escalas por bloque de 16 y escalas globales compartidas entre matrices fusionadas.
- Descripcion de imagenes en herramientas internas: al conservar la torre de vision en BF16, es razonable para tareas de captioning y respuesta visual simple en entornos controlados.
- Validacion de infraestructura vLLM: sirve como caso de prueba para verificar que un cluster con vLLM 0.25.1, PyTorch 2.11.0+cu130 y CUDA 13.0 levanta correctamente kernels FP4 nativos y rechaza emulacion o Marlin.
- Educacion y demos: con 3,7 GB de repositorio y licencia Apache-2.0, es un candidato comodo para talleres sobre cuantizacion y VLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que el smoke test de una unica pagina en ingles no constituye certificacion de calidad y no establece razonamiento visual general, precision de video, OCR multilingue, comportamiento en contexto largo ni velocidad de inferencia. El manifiesto del conversor mantiene `runtime_verified=false` y `quality_certified=false`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,7 GB y los pesos exportados 3.652.924.576 bytes (unos 3,4 GiB); el autor ejecuta con `--memory-fraction 0.30` en RTX 5090 y `0.065` en Jetson Thor, lo que sugiere un consumo efectivo bajo pero dependiente del runtime.
- GPUs validadas: NVIDIA RTX 5090 y Jetson Thor, ambas con soporte de kernels Cutlass NVFP4.
- GPUs recomendadas: cualquier GPU NVIDIA con soporte nativo de FP4 (generacion Blackwell y posteriores); no se valida en arquitecturas anteriores.
- Cabe en GPU de consumo: si, al menos en RTX 5090; en tarjetas sin soporte NVFP4 nativo el pack rechaza emulacion y Marlin.
- Software obligatorio: vLLM 0.25.1, PyTorch 2.11.0+cu130, CUDA 13.0, Pillow y tokenizer con chat template retenido. No se ejecuta codigo remoto del modelo.
- Opciones de despliegue: vLLM es la unica via documentada; no se mencionan llama.cpp, Ollama ni TGI, y el autor indica que este pack CUDA queda fuera del ambito de exportacion MLX/oMLX/MTPLX.
- Latencia y throughput: no disponibles; el autor advierte que el arranque en modo eager, el JIT y el autotuning pueden afectar a la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| AX-Qwen3-VL-4B-Instruct-CUDA-AXQ-NVFP4-W4A4 | 4,44 B (3,63 B en NVFP4) | no disponible | safetensors NVFP4 W4A4 para vLLM | Apache-2.0 | Preview de desarrollo, sin certificacion de calidad |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,44 B | no disponible | safetensors BF16 | Apache-2.0 | Checkpoint oficial de referencia |
| Otras cuantizaciones del mismo base (AWQ, GPTQ, GGUF) | ~4,4 B | no disponible | segun toolkit | Apache-2.0 (heredada) | No evaluadas en esta informacion |

La comparacion relevante es contra el checkpoint BF16 original: misma arquitectura y mismos pesos en las partes protegidas, con las proyecciones del lenguaje reducidas a 4 bits. Frente a cuantizaciones INT4 convencionales, la diferencia es el uso de FP4 con escalas por bloque y kernels nativos en lugar de emulacion.

## Limitaciones y advertencias

- Estado de desarrollo: el autor califica el pack como evidencia de desarrollo y no como certificado de calidad; el manifiesto declara `runtime_verified=false` y `quality_certified=false`.
- Reconstruccion anunciada: la model card avisa de que el repositorio se reconstruira con un toolkit AXQuant mejorado y sustituira los archivos actuales; conviene fijar un commit si se depende de ellos.
- Validacion muy limitada: el unico test es una pagina en ingles tambien usada para calibracion, sin conjunto held-out; no demuestra razonamiento visual general, video, OCR multilingue ni contexto largo.
- Dependencia de hardware: requiere kernels NVFP4 nativos; se rechazan explicitamente Marlin y la emulacion, por lo que no funciona en GPUs sin soporte FP4.
- Sin MTP: no hay decodificacion especulativa nativa, lo que limita las ganancias de velocidad esperables.
- Riesgo de alucinacion: inherente al modelo base y no mitigado por la cuantizacion.
- Sesgos: no documentados en la informacion disponible; heredados del Qwen3-VL-4B-Instruct.
- Idiomas: no se especifican los idiomas soportados en esta variante.
- Licencia: Apache-2.0 permite uso comercial, pero el estado de preview y la ausencia de certificacion desaconsejan produccion sin una evaluacion propia.
- Tool calling y modo thinking: no confirmados para este pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Revision fuente fijada: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Artefactos citados en el repositorio: `runtime_audit.json`, `provenance.json`, `axquant_cuda_plan.json`, `axquant_cuda_manifest.json`, `activation_calibration.json`, `development_runtime_smoke.json`, `SHA256SUMS.txt`
- Script de prueba: `examples/image_text_smoke.py` (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
