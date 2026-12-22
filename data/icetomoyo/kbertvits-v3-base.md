# icetomoyo/kbertvits-v3-base

## Resumen

KBertViTs v3 Base es un checkpoint base en PyTorch para ajuste fino de síntesis de voz (text-to-speech) bilingüe chino-inglés, publicado por el usuario icetomoyo. No es un modelo de lenguaje generalista, sino un modelo acústico de TTS basado en OT-CFM (optimal-transport conditional flow matching) que genera representaciones mel de 80 bandas a 50 Hz a partir de texto y un identificador de hablante. El repositorio contiene únicamente los pesos (unos 132,58 MiB en FP16 con EMA, con `mel_mean` y `mel_std` en FP32), extraídos de un entrenamiento mayor en el paso 8000 con 8 hablantes bilingües.

Su relevancia es práctica y acotada: está pensado como punto de partida para clonación y personalización de voz en una sola GPU mediante un flujo de cuatro pasos (preparación de manifiesto, preprocesado, ajuste fino con AMP y exportación a ONNX cuantizado en int8-hybrid). La inferencia no se distribuye en este repositorio, sino en un paquete ONNX separado (`icetomoyo/kbertvits-v3-4spk`), lo que conviene tener en cuenta antes de intentar usarlo directamente.

El modelo tiene un tamaño de repositorio de 0,1 GB, licencia MPL-2.0 y soporte declarado para chino e inglés. No se han publicado métricas de calidad ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico TTS basado en OT-CFM (optimal-transport conditional flow matching), con codificador de texto ModernBERT (KdaiP/ModernBERT-CJE-tiny) y vocoder HiFT de Fun-CosyVoice3 |
| Parametros totales | no disponible (el checkpoint pesa 132,58 MiB en FP16 con EMA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; el límite viene dado por la duración de la locución y la salida mel a 50 Hz) |
| Tipos de cuantizacion | int8-hybrid para exportación ONNX (soportado por la herramienta de exportación del proyecto) |
| Idiomas soportados | chino (zh) e inglés (en), bilingüe |
| Licencia | MPL-2.0 |
| Formato de pesos | PyTorch (`.pt`); la exportación produce un bundle ONNX cuantizado |

## Arquitectura y entrenamiento

El modelo sigue el esquema de TTS basado en flow matching: un codificador de texto (ModernBERT-CJE-tiny) produce representaciones condicionales, y un módulo OT-CFM genera la secuencia mel de 80 bandas a 50 Hz condicionada por el texto y el hablante. La generación de audio final se delega en un vocoder HiFT procedente de Fun-CosyVoice3 (con licencia Apache-2.0), que debe aportarse por separado en el paso de exportación. El repositorio incluye además estadísticas de normalización mel (`mel_mean`/`mel_std`) en FP32 para mantener precisión en la desnormalización.

El checkpoint procede de un entrenamiento en el paso 8000 con 8 hablantes bilingües zh/en y se ha recortado a un estado FP16 con EMA para reducir el tamaño a 132,58 MiB y facilitar el ajuste fino en una sola GPU. El pipeline de entrenamiento documentado usa AMP (precisión mixta automática), un tamaño de lote de 16 y una tasa de aprendizaje de 1e-4 en el ejemplo de ajuste de 2000 pasos. No se especifican el número de tokens de texto, la composición del dataset ni si se aplicó RLHF o DPO (en TTS estos mecanismos no son habituales; no hay datos al respecto).

## Capacidades

- Síntesis de voz bilingüe chino-inglés con salida mel de 80 bandas a 50 Hz.
- Personalización y clonación de voz mediante ajuste fino con audio y transcripciones del hablante objetivo.
- Soporte multi-hablante en el checkpoint base (8 hablantes bilingües en el entrenamiento original).
- Preprocesado con G2P (grafema a fonema) de fuente única para JS y caché de ModernBERT.
- Exportación a ONNX cuantizado en int8-hybrid para despliegue en CPU, iGPU Intel y GPU con DirectML.
- Flujo de trabajo con CLI (`python -m kbertvits.train` y `python -m kbertvits.export`) y validación de manifiestos según `DATA_POLICY.md`.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento: es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Clonación de voz para un hablante concreto: partiendo de una carpeta de wav y transcripciones autorizadas, se prepara un manifiesto validado, se preprocesa a mel de 50 Hz y se ajusta el checkpoint base durante unos 2000 pasos en una sola GPU, obteniendo una voz personalizada sin entrenar desde cero.
- Doblaje y locución bilingüe: al soportar chino e inglés con el mismo modelo, permite generar locuciones en ambos idiomas para vídeo, e-learning o productos con un único pipeline y un único conjunto de pesos.
- Despliegue en dispositivos sin GPU dedicada: el bundle ONNX int8-hybrid asociado se anuncia con aceleraciones de 2,1× a 2,8× en CPU, 4,0× en iGPU Intel y hasta 35× en RTX 5080 con DirectML, lo que lo hace apto para asistentes de voz en portátiles o equipos de gama media.
- Generación de avisos y mensajes pregrabados en aplicaciones: integración en sistemas de notificación (lectura de alertas, confirmaciones, mensajes de estado) donde se necesita baja latencia y un modelo de 133 MB que cabe en memoria sin esfuerzo.
- Investigación en TTS y flow matching: el checkpoint sirve como referencia reproducible para experimentar con OT-CFM, distintos vocoders o estrategias de cuantización, dado que el código fuente y la CLI son públicos en GitHub.
- Creación de contenido accesible: síntesis de voz para lectores de pantalla o audiolibros en chino e inglés, con la ventaja de que el ajuste fino permite adaptar el timbre a un narrador concreto.
- Prototipado de pipelines de voz en producción: la exportación a ONNX con verificación (`--verify`) facilita llevar un modelo ajustado a un entorno de inferencia sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye cifras de rendimiento relativo de la exportación ONNX (2,1×–2,8× en CPU, 4,0× en iGPU Intel, hasta 35× en RTX 5080 con DirectML) y el tamaño del bundle (133,81 MiB), sin métricas de calidad como MOS, WER o similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint base pesa 132,58 MiB en FP16, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo el vocoder HiFT y el codificador ModernBERT).
- GPU recomendadas: cualquier GPU con soporte PyTorch para ajuste fino; para inferencia se menciona explícitamente la RTX 5080 con DirectML (hasta 35× de aceleración) y iGPU Intel (4,0×).
- Cabe en GPU de consumo: sí, por tamaño; el ajuste fino está diseñado para una sola GPU con AMP.
- Opciones de despliegue: PyTorch para entrenamiento y ajuste fino; ONNX Runtime para inferencia (CPU, iGPU Intel, DirectML en Windows); el bundle ONNX se distribuye en `icetomoyo/kbertvits-v3-4spk`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles más allá de los factores de aceleración relativos citados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KBertViTs v3 Base | TTS OT-CFM (checkpoint de ajuste fino) | 132,58 MiB (FP16) | zh, en | MPL-2.0 | Hugging Face y ModelScope (bundle ONNX) |
| Fun-CosyVoice3 | TTS (provee el vocoder HiFT usado aquí) | no disponible | no disponible | Apache-2.0 | Requerido como dependencia externa |
| ModernBERT-CJE-tiny | Codificador de texto (dependencia) | no disponible | zh, en | no disponible | Hugging Face (KdaiP/ModernBERT-CJE-tiny) |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría (por ejemplo, otros modelos TTS bilingües zh/en); la información proporcionada no incluye métricas comparativas.

## Limitaciones y advertencias

- Este repositorio contiene solo el checkpoint de ajuste fino, no un pipeline de inferencia listo para usar; para generar audio hace falta el bundle ONNX separado o montar el pipeline con el vocoder HiFT.
- La exportación requiere un archivo `hift.pt` de Fun-CosyVoice3 con licencia Apache-2.0 que no se incluye en el repositorio.
- El ajuste fino exige audio y transcripciones con derechos autorizados; la propia CLI valida el manifiesto contra `DATA_POLICY.md` y campos como `license` y `provenance`, lo que indica restricciones legales sobre los datos de entrenamiento.
- La licencia MPL-2.0 es copyleft débil: permite uso comercial, pero impone obligaciones de publicación de modificaciones sobre los archivos cubiertos; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Solo se declaran chino e inglés; no hay soporte documentado para otros idiomas.
- No hay métricas de calidad publicadas (MOS, inteligibilidad, similitud de hablante), por lo que el rendimiento real en producción no está verificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un proyecto reciente y poco validado por la comunidad.
- Riesgo de alucinación y sesgos: no hay información disponible sobre sesgos acústicos, artefactos en voces fuera de dominio o comportamiento con texto ambiguo.

## Enlaces

- Hugging Face (checkpoint base): https://huggingface.co/icetomoyo/kbertvits-v3-base
- Hugging Face (bundle ONNX de inferencia): https://huggingface.co/icetomoyo/kbertvits-v3-4spk
- ModelScope (mirror del bundle ONNX): https://modelscope.cn/models/icetomoyo/kbertvits-v3-4spk
- Código fuente, CLI y skill: https://github.com/icetomoyo/KBertViTs
- Codificador de texto ModernBERT-CJE-tiny: https://huggingface.co/KdaiP/ModernBERT-CJE-tiny
