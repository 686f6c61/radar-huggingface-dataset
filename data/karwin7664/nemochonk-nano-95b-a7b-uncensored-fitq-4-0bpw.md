# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) de 4,0 bits por peso (bpw), derivado del modelo Mixture-of-Experts `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, a su vez basado en `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario `karwin7664` en Hugging Face el 25 de diciembre de 2026, con una versión actualizada cuatro días después.

El modelo combina dos características poco habituales: por un lado, es un MoE con 95 mil millones de parámetros totales y 7 mil millones activos (de ahí la nomenclatura A7B); por otro, incluye un encoder de visión de tipo Pixtral, lo que lo convierte en un modelo image-text-to-text, no solo de texto. Su interés inmediato para desarrolladores es que la cuantización FITQ 1.0 es declaradamente determinista y neutral respecto al hardware: el mismo fichero `model.fitq` (50,45 GB) está pensado para ejecutarse en GPUs CUDA desde `sm_70` (Volta) hasta `sm_120`, además de Apple Metal, sin reconversión por arquitectura.

Sobre el papel, ese perfil hace viable desplegar un MoE multimodal de 95B en GPUs de 48-80 GB con un coste de memoria muy por debajo de los pesos originales. La contraparte es fuerte: el motor de inferencia que soporta el formato es una herramienta muy nueva y ligada al autor (`CUDAXceed` y sus forks), el modelo está marcado como *uncensored* (sin salvaguardas), no declara ventana de contexto y solo soporta inglés, coreano, chino y japonés, sin castellano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con encoder de visión tipo Pixtral (la arquitectura base exacta del "NemoChonk" no está detallada en la información disponible) |
| Parámetros totales | 95B (según la nomenclatura del modelo base) |
| Parámetros activos | 7B (según la nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ 1.0 (trellis quantization), 4,0 bpw promedio en el tronco; encoder de visión en int8; modo de calidad `fast` |
| Idiomas soportados | en, ko, zh, ja (no figura castellano) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en la model card) |
| Formato de pesos | `.fitq` (FITQ 1.0, fichero único `model.fitq` de 50.448.747.782 bytes, con `SHA256SUMS.txt`); no se publican safetensors ni GGUF |

Otros datos relevantes de la ficha del modelo: biblioteca declarada `fitq`, pipeline `image-text-to-text`, tamaño del repositorio 50,5 GB, 105 descargas y 0 me gusta en el momento de la consulta.

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, un Mixture-of-Experts multimodal de 95B totales y 7B activos por token. Al ser MoE, en cada paso de decodificación solo se computa una fracción de los pesos, de modo que el coste aritmético se parece al de un modelo de 7B mientras la capacidad paramétrica almacenada es de 95B. El tag `pixtral` y el pipeline `image-text-to-text` indican que el tronco de lenguaje se acompaña de un encoder de visión que proyecta imágenes a tokens procesables por el modelo.

De la conversión, que es el punto donde este repositorio aporta información concreta, se documenta el siguiente procedimiento: `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 4.0 --quality fast --vision int8`, ejecutado con `fitq v1.0.2`. El resultado se verificó con `python -m fitq.verify --write-sha256`, `vx inspect` y un fichero `SHA256SUMS.txt`; el SHA-256 del payload de `model.fitq` es `d67dd9bc56af9b9de65d9d018ebfcebfa5b535aaf0b748539d7ffa28d3ab5c0a`. El README describe el formato FITQ 1.0 como determinista y neutral respecto al hardware, de forma que el mismo fichero se ejecuta en CUDA `sm_70/80/86/89/90/100/120` y Apple Metal.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, si se usaron RLHF/DPO o técnicas de ajuste por preferencias, ni detalles de decodificación especulativa o atención de complejidad subcuadrática. Tampoco se describe en qué consistió el proceso de destape (*uncensoring*) aplicado por `OpenUncensored`.

## Capacidades

- Generación de texto y diálogo multilingüe en inglés, coreano, chino y japonés.
- Comprensión de imagen y texto: el pipeline declarado es image-text-to-text, con encoder de visión tipo Pixtral cuantizado en int8.
- Razonamiento y resolución de tareas mixtas imagen + texto, como descripción de capturas, extracción de información de documentos escaneados o preguntas sobre imágenes.
- Ejecución eficiente típica de MoE: 7B parámetros activos por token frente a 95B almacenados.
- Portabilidad de hardware declarada: un único artefacto `.fitq` ejecutable en familias Volta, Turing, Ampere, Ada Lovelace, Hopper y Blackwell mediante `CUDAXceed` y sus forks.
- Comportamiento sin filtros de contenido (*uncensored*), orientado a usos donde se requiere respuesta directa sin rechazos.
- Soporte explícito de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Modo de razonamiento extendido (*thinking*) o etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.
- Soporte de agentes multi-paso: no documentado en la model card (los MoE de gran tamaño suelen funcionar bien en ese rol, pero no hay evidencia declarada aquí).

## Casos de uso

- **Análisis de documentos escaneados o facturas**: el modelo recibe una imagen y devuelve campos estructurados (importe, fecha, emisor) en inglés, chino, japonés o coreano. La vía multimodal image-text-to-text y el encoder de visión en int8 encajan con pipelines de digitalización documental que no pueden asumir un modelo de visión separado.
- **Atención al cliente en mercados asiáticos**: con soporte nativo para ko, zh y ja, se puede desplegar un asistente multi-turno en coreano, mandarín o japonés sobre el mismo checkpoint, evitando mantener cuatro modelos distintos. Conviene tener en cuenta que no hay castellano.
- **Asistencia a operadores con capturas de pantalla**: el modelo puede recibir una captura de error o de interfaz y responder en texto sobre qué muestra o qué hacer a continuación, integrándolo en herramientas internas de soporte técnico.
- **Generación y revisión de código en pipelines internos**: un MoE de 95B con 7B activos permite calidad de modelo grande con latencia de modelo mediano, útil en revisiones de *pull requests* o generación de pruebas, siempre que el flujo de trabajo esté en inglés (el castellano no está soportado oficialmente).
- **Despliegue en hardware heterogéneo dentro de una misma organización**: al ser FITQ 1.0 neutral respecto al hardware, un clúster mixto con V100, A100, H100 y RTX 40 puede cargar el mismo `model.fitq` sin reconvertir pesos por GPU, reduciendo el trabajo de MLOps.
- **Investigación en alineación y comportamiento sin filtros**: el checkpoint está pensado para estudios sobre modelos sin salvaguardas (*red-teaming*, evaluación de sesgos, análisis de respuestas ante prompts sensibles) en un entorno controlado.
- **Prototipado multimodal en Apple Silicon**: la model card declara soporte de Apple Metal para el formato FITQ, lo que permite probar el modelo en un Mac antes de escalar a CUDA, aunque depende de que el runtime de Apple esté implementado en el ecosistema CUDAXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K, MMMU ni ninguna otra métrica, ni comparaciones medidas con el modelo sin cuantizar. Tampoco se documenta la degradación de calidad introducida por el paso a 4,0 bpw con `--quality fast`, por lo que conviene tratar cualquier valor que circule por foros como no verificado.

El único dato cuantitativo de rendimiento publicado es de integridad y tamaño: payload de `model.fitq` de 50.448.747.782 bytes (50,45 GB, 46,98 GiB) y verificación PASS del encabezado y del payload.

## Requisitos de hardware

- **VRAM estimada en inferencia**: el peso cuantizado ocupa 50,45 GB, por lo que hacen falta al menos ~52-56 GB de memoria para pesos más caché KV, activaciones y overhead del runtime. Con contexto largo la cifra sube.
- **GPU recomendadas**: A100 80GB, H100 SXM5/PCIe/NVL, H200, GH200, L40S (48GB, muy justa), RTX 6000 Ada, RTX PRO 6000 y B200/B300. En los forks, las GPUs Volta (V100 32GB), Turing (Quadro RTX 6000/8000), Ampere (A100, RTX 30) y Ada se citan como objetivo principal o compatible.
- **¿Cabe en GPU de consumo?**: no de forma directa. En GPUs de 24 GB no cabe el payload sin *offload* a memoria del sistema o a disco; el MoE de 7B activos reduce el cómputo por token pero no el espacio de pesos, porque FITQ 1.0 guarda el modelo completo y no permite cargar en VRAM solo los expertos activos según lo descrito.
- **Opciones de despliegue**: el único motor documentado es `CUDAXceed` (hub unificado) y sus forks específicos: `AmpereXceed`, `VoltaXceed`, `TuringXceed`, `HopperXceed`, `AdaXceed` y `BlackwellXceed`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, y al ser un formato `.fitq` propietario no puede cargarse en ellos sin conversión.
- **Latencia y throughput**: no disponibles. No hay cifras de tokens por segundo ni de latencia por petición en la información proporcionada.
- **Requisitos de conversión**: la conversión exige `fitq v1.0.2` y, para el modelo base sin cuantizar, recursos muy superiores (un MoE de 95B en precisión de entrenamiento ronda los 190 GB en bf16).
- **Opciones en nube**: la model card enlaza plantillas de despliegue en Vast.ai y RunPod, con una plantilla concreta referenciada para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad / formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw | 95B totales / 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | HF, solo `.fitq`, runtime CUDAXceed |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | No disponible | No disponible | HF, modelo base sin cuantizar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | No disponible | No disponible | HF, preview oficial |
| Alternativas de la misma categoría (otros MoE de ~100B con ~7-13B activos) | ~100B / ~10B activos | Habitualmente 32K-128K al menos (no verificado en esta ficha) | No comparados por falta de datos del modelo principal | Variable | Safetensors, GGUF y cuantizaciones llama.cpp ampliamente disponibles (no disponible para este modelo) |

La comparación significativa es con las dos versiones sin cuantizar de la misma familia: comparten parámetros y probablemente arquitectura, pero el formato FITQ es exclusivo de este repositorio. Frente a otras cuantizaciones del mismo modelo base, la ventaja declarada es la portabilidad entre arquitecturas CUDA; la desventaja es la dependencia de un motor de inferencia con coste de adopción mucho mayor que llama.cpp o vLLM.

## Limitaciones y advertencias

- **Modelo *uncensored***: viene sin salvaguardas de contenido. No debe exponerse a usuarios finales sin una capa de moderación propia, especialmente en entornos corporativos o regulados.
- **Riesgo de alucinación**: al no publicarse evaluations, no hay medida de la fiabilidad ni de la tasa de alucinación, ni de cuánto ha degradado el paso a 4,0 bpw con `--quality fast`.
- **Idiomas**: no incluye castellano. Se limita a inglés, coreano, chino y japonés, por lo que no es adecuado para productos en español.
- **Contexto desconocido**: la longitud de ventana no consta en la información disponible, lo que impide dimensionar la caché KV y los casos de uso de contexto largo.
- **Dependencia de motor propietario**: el formato `.fitq` exige el stack `CUDAXceed` (y sus forks por arquitectura). No hay kernels documentados para vLLM, TGI, llama.cpp ni Ollama, y el propio repositorio no tiene todavía tracción pública (105 descargas, 0 me gusta), lo que aumenta el riesgo de mantenimiento.
- **Verificación de terceros**: la conversión y la verificación las firma el mismo autor, con su propia herramienta (`fitq v1.0.2`, `fitq.verify`). No hay una evaluación independiente del modelo ni del formato.
- **Licencia**: la `mistral-5-ecosystem-open-weight-license` no se ha resuelto en esta ficha. Antes de uso comercial hay que leer `LICENSE.md` del repositorio, ya que las licencias de la familia Mistral suelen incluir condiciones de atribución y cláusulas de umbral por ingresos.
- **Descargo del contenido**: el README contiene enlaces con identificadores de afiliado (Vast.ai, RunPod) y llamadas a la acción de patrocinio. Son material promocional del autor, no specs técnicas.
- **Trazabilidad**: el modelo base último es un "Preview" de Mistral. Las previews no son versiones estables y pueden retirarse o cambiar de licencia.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Preview oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guía de configuración en GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta del autor en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/HopperXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ: https://github.com/wjsghk7664/fitq-Volta
- Plantillas de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud , https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FNemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw , https://runpod.io?ref=f5b5tjov
