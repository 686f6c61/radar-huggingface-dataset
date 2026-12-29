# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw

## Resumen

`Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw` es un checkpoint cuantizado del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, publicado por el usuario `karwin7664` el 25 de diciembre de 2026. Se trata de una conversión con el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) a una tasa media de 4,5 bits por peso (`bpw`) en el tronco principal, con el codificador de visión cuantizado a `int8`. El modelo deriva de `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura MoE (Mixture of Experts) con 35 mil millones de parámetros totales y 3 mil millones activos por token, especializado en tareas de imagen-texto-a-texto (`image-text-to-text`).

La pieza más relevante técnicamente es su formato de pesos: FITQ 1.0 es un formato determinista y portátil a nivel de hardware, de modo que el mismo archivo `model.fitq` se ejecuta en CUDA (`sm_70` a `sm_120`) y Apple Metal mediante el motor CUDAXceed y sus bifurcaciones por arquitectura (AmpereXceed, HopperXceed, AdaXceed, etc.), sin reconversión específica por GPU. El payload pesa 42.133.014.336 bytes (39,24 GiB) y está verificado con `fitq.verify` y sumas SHA-256 publicadas.

La licencia es Apache 2.0, lo que facilita su uso comercial. La variante "Uncensored" respecto al modelo base de Qwen implica que se ha reducido o eliminado el ajuste de rechazo, por lo que el comportamiento en contenido sensible queda bajo responsabilidad del desplegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4; formato FITQ 1.0 (trellis quantization) |
| Parámetros totales | 35B (según el nombre del modelo; no se detalla en la model card) |
| Parámetros activos | 3B (según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ 1.0 trellis a 4,5 bpw medio en el tronco; codificador de visión en int8; conversión con `--quality fast --effort keep256 --allow-lowbit` |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (FITQ v1, `model.fitq`, 33.166 tensores, 42.133.014.336 bytes) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un MoE con 35B parámetros totales y 3B activos, con soporte de visión (pipeline `image-text-to-text`). La model card del checkpoint cuantizado no publica datos sobre la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF, DPO u otro alineamiento; el prefijo "Uncensored" indica que la variante `OpenUncensored/Qwen4-35B-A3B-Uncensored` ha modificado el ajuste de rechazo del modelo original.

La innovación propia de este repositorio es la cuantización: FITQ 1.0 (Fewest-Instruction Trellis Quantization) es una técnica de cuantización con trenza (trellis) que codifica los pesos en un formato determinista y agnóstico al hardware. Según la model card, el mismo `model.fitq` se ejecuta en todas las arquitecturas CUDA soportadas (`sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y en Apple Metal a través de CUDAXceed, sin reconversión por arquitectura. El proceso de conversión se documenta de forma exacta: `fitq quantize --model OpenUncensored/Qwen4-35B-A3B-Uncensored --bpw 4.5 --quality fast --effort keep256 --vision int8 --allow-lowbit`, con `fitq v1.0.2`. El checkpoint se ha verificado extremo a extremo con `python -m fitq.verify --write-sha256` (resultado PASS: cabecera, SHA-256 del payload, códigos FITQ y escalas finitas no nulas) y con `vx inspect` (33.166 tensores, 4 claves, datos a partir del byte 13.556.288).

## Capacidades

- Generación de texto en inglés, coreano, chino y japonés.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): entrada multimodal con imágenes y texto, salida de texto.
- Razonamiento y matemáticas: heredados del modelo base Qwen4-35B-A3B (no se detallan resultados concretos en la model card).
- Generación de código: heredada del modelo base, sin detalles específicos publicados.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Variante "Uncensored": menor probabilidad de rechazo en contenido sensible, según la denominación del modelo base.
- No se mencionan modos de thinking, audio ni otras capacidades especiales.

## Casos de uso

- **Asistentes multilingües para Asia Oriental**: el modelo cubre inglés, coreano, chino y japonés, lo que lo hace adecuado para atención al usuario en mercados de esas regiones con un único checkpoint.
- **Análisis de documentos con imágenes**: al aceptar entrada image-text, puede extraer información de capturas, gráficos o páginas escaneadas y devolver texto estructurado, por ejemplo para resúmenes de informes o extracción de tablas.
- **Generación de código en pipelines internos**: hereda las capacidades de código del modelo Qwen4 base; con 3B parámetros activos el coste por token es bajo, lo que permite integrarlo en herramientas de revisión o autocompletado interno.
- **Chat de propósito general con contexto moderado**: útil como asistente conversacional en entornos donde el contexto no requiera ventanas extremadamente largas (la longitud de contexto no está publicada en la model card, por lo que hay que verificarla en el `config.json`).
- **Despliegue en hardware heterogéneo**: gracias al formato FITQ portátil, un mismo archivo sirve en clústeres con A100 (sm_80), H100 (sm_90), RTX 40 (sm_89) o RTX 50 (sm_120), lo que simplifica la gestión de artefactos en infraestructuras mixtas.
- **Investigación sobre cuantización**: el checkpoint sirve como referencia reproducible para estudiar el impacto de 4,5 bpw con cuantización trellis en un MoE multimodal, con SHA-256 y receta de conversión publicados.
- **Prototipado de aplicaciones multimodales sin censura de rechazo**: para casos de estudio de seguridad o investigación sobre comportamiento de modelos, la variante "Uncensored" permite observar respuestas sin filtros de rechazo, siempre bajo control del desplegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el payload de pesos ocupa 42,13 GB (39,24 GiB), por lo que la inferencia requiere al menos ~42-45 GB de memoria entre VRAM y RAM según el reparto. Con cuantización int8 del codificador de visión ya incluida en ese tamaño.
- **GPU recomendadas**: A100 80 GB, H100 80 GB, H200, B200/B300, RTX PRO 6000 o configuraciones multi-GPU. En GPUs de 48 GB (L40S, RTX 6000 Ada) el modelo entra justo para pesos, con margen limitado para KV cache.
- **Consumer GPU**: no cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 5090) sin offloading a RAM del sistema; con offloading parcial puede ejecutarse, pero con latencia penalizada.
- **Opciones de despliegue**: el formato `.fitq` requiere los motores del ecosistema CUDAXceed: CUDAXceed como hub unificado, o las bifurcaciones AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed y BlackwellXceed según la arquitectura de la GPU. También se menciona soporte Apple Metal. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw (este) | 35B totales / 3B activos | no disponible | `.fitq` (4,5 bpw, portátil) | Apache 2.0 | Hugging Face, 64 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | pesos originales (formato no detallado) | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (presumible, no confirmado en la info) | Apache 2.0 | Hugging Face |

Los tres comparten arquitectura y tamaño; la diferencia está en el formato de cuantización (FITQ 4,5 bpw frente a pesos sin cuantizar) y en el ajuste "Uncensored". No se dispone de datos de rendimiento comparado para cuantificar la pérdida de calidad de la cuantización.

## Limitaciones y advertencias

- **Sesgos**: al ser un modelo entrenado principalmente en inglés, chino, coreano y japonés, puede presentar sesgos culturales y de dominio en esos idiomas; no se documentan evaluaciones de sesgo.
- **Riesgo de alucinación**: habitual en modelos de este tamaño; no se han publicado evaluaciones de fidelidad o de alucinación para esta cuantización.
- **Contexto e idioma**: la longitud de contexto no está publicada en la model card; conviene consultar el `config.json` antes de asumir ventanas largas. No hay soporte declarado de español.
- **Licencia**: Apache 2.0 permite uso comercial, pero el desplegador debe cumplir también con las condiciones del modelo base original y de la variante "Uncensored".
- **Variante "Uncensored"**: el ajuste de rechazo reducido implica que el modelo puede generar contenido sensible o inapropiado; en producción se recomienda añadir filtros y políticas de uso propios.
- **Dependencia de toolchain**: el formato `.fitq` solo es ejecutable con el ecosistema CUDAXceed y sus bifurcaciones, lo que limita la portabilidad a otros motores (vLLM, llama.cpp, TGI) y ata el despliegue a un proyecto concreto.
- **Repositorio con poca tracción**: 64 descargas y 0 "likes" en el momento de la consulta; conviene validar el checkpoint en el propio entorno antes de usarlo en producción.
- **Integridad**: el autor publica SHA-256 de los archivos; se recomienda verificarlos tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (herramienta de cuantización FITQ): https://github.com/wjsghk7664/fitq-Volta
