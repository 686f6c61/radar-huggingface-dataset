# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw

## Resumen

`karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw` es un checkpoint cuantizado con el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva del `Qwen/Qwen4-35B-A3B`. Se trata de una variante MoE multimodal (pipeline `image-text-to-text`, con etiquetas `vision` y `image-text-to-text`) de unos 35 parámetros totales y 3 mil millones activos por token, orientada a generar texto e interpretar imágenes en inglés, coreano, chino y japonés.

El modelo resuelve un problema práctico de despliegue: comprimir un MoE de 35B con alcance multimodal hasta una tasa media de 3,0 bits por peso (bpw) manteniendo el encoder de visión en int8, de modo que el contenedor completo pesa 35,76 GB (33,30 GiB) con 33.166 tensores verificados mediante SHA-256. El formato FITQ 1.0 se presenta como determinista y neutral en hardware, lo que evita reconvertir el modelo para cada generación de GPU (sm_70 a sm_120) mediante los kernels de CUDAXceed.

Su relevancia actual es doble: por un lado, sirve como ejemplo de una línea de cuantización fuera del ecosistema habitual (GGUF, AWQ, GPTQ) que busca portabilidad entre arquitecturas NVIDIA y Apple Metal; por otro, la variante "Uncensored" del modelo base interesa a quienes necesitan evaluar un MoE multimodal desalineado de restricciones de seguridad, con las cautelas legales y de calidad que ello implica. El repositorio es de autor individual (`karwin7664`), con 76 descargas y 0 likes desde su creación el 25 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con encoder de visión, según las etiquetas `moe` y `vision`; detalles de capas y atención no disponibles |
| Parámetros totales | 35B (denominación del modelo: Qwen4-35B-A3B) |
| Parámetros activos | 3B (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ 1.0 (trellis quantization, 3,0 bpw de media en el trunk, `--quality fast`, `--effort keep256`) con encoder de visión en int8 |
| Idiomas soportados | Inglés (`en`), coreano (`ko`), chino (`zh`), japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (FITQ 1.0; `model.fitq` de 35.755.732.224 bytes, 33.166 tensores); no se listan safetensors ni GGUF en la información disponible |
| Pipeline | `image-text-to-text` |
| Librería | `fitq` |
| Relación con el modelo base | `quantized` respecto a `OpenUncensored/Qwen4-35B-A3B-Uncensored` (y este, sobre `Qwen/Qwen4-35B-A3B`) |

## Arquitectura y entrenamiento

El checkpoint es un MoE multimodal cuantizado, no un modelo entrenado desde cero. La información disponible indica que Qwen4-35B-A3B usa arquitectura de mezcla de expertos (etiquetas `qwen4_moe`, `moe`) con 35B parámetros totales y 3B activos, y capacidad de visión (etiquetas `vision`, `image-text-to-text`, y cuantización específica del encoder visual a int8). No se detallan el número de expertos por capa, la ratio top-k, el mecanismo de atención ni si el trunk combina atención estándar con capas lineales; estos datos figuran como no disponibles.

Tampoco se publican en la información disponible los datos de entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO, ni la metodología concreta con que la variante "Uncensored" elimina los filtros de rechazo. Lo que sí está documentado es el proceso de cuantización: `fitq v1.0.2` con `--bpw 3.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`, verificado con `python -m fitq.verify --write-sha256` (resultado PASS: cabecera, SHA-256 del payload, códigos FITQ y escalas finitas no nulas) y `vx inspect` (FITQ v1, 33.166 tensores). El formato `.fitq` se describe como determinista y portable entre runtimes CUDA (`sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y Apple Metal a través de CUDAXceed, sin reconversión por arquitectura.

## Capacidades

- Generación de texto en inglés, coreano, chino y japonés, con soporte declarado de conversación multimodal (`image-text-to-text`).
- Comprensión de imágenes mediante encoder de visión cuantizado a int8: descripción, respuesta a preguntas sobre imágenes y razonamiento sobre contenido visual.
- Razonamiento combinatorio sobre un MoE de 35B con 3B activos: alta capacidad de parametrización con coste de cómputo por token reducido.
- Ejecución en múltiples arquitecturas NVIDIA (Volta, Turing, Ampere, Ada, Hopper, Blackwell) y Apple Metal mediante los repositorios CUDAXceed y forks por arquitectura.
- Variante sin censura ("Uncensored"): el autor declara que no aplica los filtros de rechazo del modelo base.
- Soporte de tool calling / function calling y comportamiento de agente: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos escaneados con texto e imagen: el modelo puede recibir páginas de facturas o formularios como imagen y devolver campos estructurados en JSON, aprovechando el encoder de visión int8 y el MoE de bajo coste por token.
- Atención al cliente multilingüe: cubre inglés, coreano, chino y japonés en un único checkpoint, lo que simplifica despliegues regionales del este de Asia sin mantener cuatro modelos separados.
- Etiquetado y moderación de contenido visual a escala: el MoE con 3B activos permite procesar lotes de imágenes a un coste de cómputo por elemento mucho menor que un modelo denso de 35B.
- Investigación en seguridad y red-teaming de modelos: la versión "Uncensored" sirve para estudiar el comportamiento de un MoE multimodal sin filtros de rechazo y medir tasas de cumplimiento frente a la versión alineada.
- Prototipado en hardware heterogéneo: el formato `.fitq` portable permite mover el mismo `model.fitq` entre un V100 (sm_70), una RTX 4090 (sm_89) y un H100 (sm_90) sin reconvertir pesos, útil en laboratorios con GPUs mixtas.
- Generación de descripciones y metadatos para catálogos de producto: a partir de una fotografía y una ficha breve, el modelo produce texto descriptivo en los cuatro idiomas soportados.
- Asistentes sobre documentación técnica con gráficos: combinando captura de diagramas y preguntas en lenguaje natural, el modelo puede resumir esquemas y responder consultas sobre ellos; la longitud de contexto aplicable, no obstante, no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta únicamente datos de integridad y tamaño (35.755.732.224 bytes, 33.166 tensores, verificación PASS), sin valores de MMLU, HumanEval, GSM8K ni comparativas numéricas frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor `model.fitq` ocupa 35,76 GB (33,30 GiB), por lo que el peso de los parámetros exige al menos ~34 GiB de memoria disponible; hay que añadir la caché KV, los buffers de activaciones y el contexto, cantidades no especificadas.
- GPU recomendadas: H100 (sm_90a), H200, B200/B300 y RTX PRO 6000 (Blackwell) como objetivos primarios o compatibles nativos según la tabla de CUDAXceed; A100 (sm_80) y RTX 30 (sm_86) con AmpereXceed; V100 con VoltaXceed; RTX 40 y L40S con AdaXceed; T4/2080 Ti con TuringXceed.
- Consumer GPU: una RTX 4090 de 24 GB no puede alojar el modelo completo en un solo dispositivo con este tamaño de pesos; cabría con técnicas de offloading o reparto entre varias GPU, no documentadas en la información disponible. Las RTX 50 (sm_120) figuran como compatibles.
- Opciones de despliegue: la ruta documentada es CUDAXceed y sus forks por arquitectura, junto con el runtime Metal para macOS. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo afirma ejecución "a velocidad nativa de Tensor Core" con CUDAXceed v1.1.0, sin cifras medidas.
- Aprovisionamiento: se enlazan despliegues de un clic en Vast.ai y RunPod con verificación de hardware previa.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw | 35B | 3B | No disponible | `.fitq` (3,0 bpw) | Apache 2.0 | HF, 76 descargas, 0 likes |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B | 3B | No disponible | No disponible | No disponible en la información | HF (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B | 3B | No disponible | No disponible | No disponible en la información | HF (modelo original) |

El checkpoint comparado en esta ficha se distingue de sus dos modelos de origen exclusivamente por el formato y la tasa de cuantización: el modelo original y la variante sin censura conservan presumiblemente los pesos sin comprimir, mientras que esta versión los reduce a 3,0 bpw de media. No se dispone de datos sobre parámetros exactos del modelo base sin cuantizar ni sobre variantes de cuantización alternativas (GGUF, AWQ, GPTQ) para realizar una comparación cuantitativa de rendimiento; dicha comparación figura como no disponible.

## Limitaciones y advertencias

- Alucinación: el checkpoint es una cuantización de 3,0 bpw con `--quality fast` y `--allow-lowbit`, lo que permite pesos de baja precisión en partes del trunk; el impacto exacto en la fidelidad de la salida no se ha medido ni publicado.
- Riesgo de seguridad: la variante "Uncensored" elimina supuestamente los mecanismos de rechazo del modelo original, por lo que no debe desplegarse directamente en aplicaciones de cara al usuario sin una capa de moderación propia.
- Idiomas restringidos: solo se declaran inglés, coreano, chino y japonés; el español no aparece como idioma soportado, con el riesgo de degradación que ello implica.
- Contexto desconocido: no se documenta la ventana de contexto, por lo que no se puede asumir capacidad de conversaciones largas sin verificar empíricamente.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero al derivar de un modelo "Uncensored" de autoría individual conviene revisar la licencia efectiva del modelo base y los términos de uso de Qwen4; la información de esta ficha no permite confirmar la compatibilidad completa.
- Ecosistema propietario: el formato `.fitq` solo se ejecuta con CUDAXceed y sus forks, software de un único desarrollador; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, lo que introduce riesgo de mantenimiento y de dependencia de una cadena de herramientas reducida.
- Madurez del artefacto: 76 descargas y 0 likes desde el 25 de diciembre de 2026, sin discusiones ni benchmarks publicados; la verificación documentada cubre integridad del fichero, no calidad de las salidas.
- Visión cuantizada a int8: puede afectar a tareas de OCR fino o de detalle espacial, sin que el autor aporte evaluaciones.
- Datos de entrenamiento no verificables: no se documenta la composición del dataset ni el proceso de desalineación, por lo que sesgos heredados del modelo base siguen presentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork Xceed para Ampere (A100, RTX 30, CMP 170HX): https://github.com/wjsghk7664/AmpereXceed
- Fork Xceed para Volta (V100, Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork Xceed para Turing (T4, 2080 Ti, Quadro RTX 6000/8000): https://github.com/wjsghk7664/TuringXceed
- Fork Xceed para Hopper (H100, H200, GH200): https://github.com/wjsghk7664/HopperXceed
- Fork Xceed para Ada Lovelace (RTX 40, L40S, RTX 6000 Ada): https://github.com/wjsghk7664/AdaXceed
- Fork Xceed para Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ: https://github.com/wjsghk7664/fitq-Volta
- Plantilla de despliegue en la nube y verificación de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FQwen4-35B-A3B-Uncensored-FITQ-3.0bpw
- Perfil en RunPod: https://runpod.io?ref=f5b5tjov
- Perfil del autor en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
