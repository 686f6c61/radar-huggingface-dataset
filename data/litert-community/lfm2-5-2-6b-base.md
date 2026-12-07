# litert-community/LFM2.5-2.6B-Base

## Resumen

LFM2.5-2.6B-Base es un modelo de lenguaje de tipo base (no ajustado para instrucciones) desarrollado por LiquidAI, empaquetado por la comunidad litert-community en formato LiteRT-LM para ejecución on-device. El checkpoint original cuenta con 2.700 millones de parámetros distribuidos en 30 capas y una ventana de contexto de 2.048 tokens, y está preentrenado en 16 idiomas. Esta ficha describe específicamente la distribución LiteRT-LM, no el modelo original en safetensors.

El empaquetado LiteRT-LM resuelve el problema de desplegar un modelo de 2,7B en dispositivos de borde (móviles y portátiles) con aceleración por hardware. Ofrece tres variantes: una portable para CPU con XNNPACK (Android arm64, Linux, macOS), una optimizada para la NPU Hexagon HTP v81 del Qualcomm Snapdragon SM8850, y otra para la TPU del Google Tensor G6 (familia Pixel 11). Las variantes NPU consiguen un 100% de offload en una única partición.

La relevancia actual radica en que permite inferencia local de un modelo de casi 3B parámetros con cuantización int8 y caché KV preasignada de 2.048 tokens, sin depender de la nube. Al ser un checkpoint base, no incluye plantilla de chat ni ajuste por instrucciones; está pensado para continuación de texto y como punto de partida para fine-tuning.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 22 convoluciones cortas con compuerta (width-3) + 8 capas de atención global con grouped-query attention (model_type "lfm2") |
| Parámetros totales | 2.700 millones (2,70B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | int8 por canal con activaciones fp32 (weight_only_wi8_afp32 en NPU; dynamic_wi8_afp32 en CPU); truncamiento fp16 en variante Tensor G6 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | .litertlm (TFLite empaquetado); pesos externos mmap en la variante CPU |

Otros datos técnicos: tamaño oculto 2.048, tamaño intermedio 10.752, vocabulario 128.000, token EOS entero 124900, token BOS 124894. Tamaños de archivo: 2,80 GB (CPU), 3,05 GB (Qualcomm SM8850), 5,38 GB (Google Tensor G6).

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que combina 22 capas de convolución corta con compuerta (gated short convolutions de anchura 3) y 8 capas de atención global con grouped-query attention. Este diseño reduce el coste computacional frente a un transformer de atención completa, manteniendo capacidad de modelado de contexto. La ventana de contexto es de 2.048 tokens, con caché KV y de convolución preasignada a esa longitud.

El modelo original fue preentrenado por LiquidAI sobre un corpus multilingüe que cubre 16 idiomas. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base, no se aplicó ajuste por instrucciones. La innovación destacable del empaquetado LiteRT-LM es la exportación con cuantización int8 por canal, reescalados exactos de rango en potencias de dos (lm_head ×8, w1/w3 del MLP ×4), normalización PlainRMSNorm, guardas de tokens válidos en la convolución corta durante el prefill y convoluciones de decodificación con taps apilados mediante tfl.sum. La paridad numérica se verificó en dispositivo contra las salidas de referencia en CPU sobre macOS, CPUs arm64 de Android, la TPU Tensor G6 del Pixel 11 Pro y la NPU SM8850 del Galaxy S26 Ultra.

## Capacidades

- Generación de texto y continuación de texto sin formato de chat (modelo base).
- Modelado multilingüe en 16 idiomas, incluido el español.
- Razonamiento y conocimiento general heredados del preentrenamiento base.
- Ejecución on-device con aceleración por CPU (XNNPACK), NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6.
- Inferencia con caché KV de 2.048 tokens y buckets de prefill de 1024, 256, 64, 16, 4 y 1.
- No incluye soporte nativo de tool calling ni de agentes (no es un modelo instruido).
- No dispone de modo thinking, visión ni audio en esta distribución.
- Sirve como base para fine-tuning y ajuste por instrucciones posterior.

## Casos de uso

- Autocompletado y continuación de texto en aplicaciones móviles: el modelo puede ejecutarse en CPU arm64 de Android con el bundle int8 y generar continuaciones de hasta 256 tokens, útil para editores o teclados predictivos.
- Procesamiento local de texto multilingüe en el dispositivo: al cubrir 16 idiomas, permite tareas de normalización, resumen o extracción sin enviar datos a la nube, con la ventana de 2.048 tokens como límite por pasada.
- Punto de partida para fine-tuning: al ser un checkpoint base, es adecuado para ajustar a dominios concretos (legal, médico, técnico) antes de volver a empaquetar en LiteRT-LM.
- Investigación en eficiencia de borde: la variante NPU con 100% de offload en Snapdragon SM8850 permite medir latencia y throughput reales de un modelo de 2,7B en hardware móvil.
- Prototipado en Pixel 11 con TPU Tensor G6: el bundle de 5,38 GB con truncamiento fp16 permite validar flujos de inferencia acelerada por TPU en dispositivos de la familia Pixel 11.
- Generación de texto en entornos sin conectividad: al ejecutarse íntegramente en el dispositivo (2,80 GB en CPU), es viable en escenarios de campo, aviación o zonas sin red.
- Evaluación de paridad numérica: los prompts de prueba deterministas incluidos en recipe/ permiten comparar salidas CPU frente a NPU/TPU en pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,80 GB para la variante CPU int8; 3,05 GB para la variante NPU Qualcomm SM8850; 5,38 GB para la variante TPU Google Tensor G6.
- GPU recomendadas: no aplica; el empaquetado está orientado a CPU, NPU Hexagon y TPU Tensor, no a GPU de escritorio.
- Cabe en hardware de consumo: sí, en móviles Android arm64 (Pixel, Galaxy S26 Ultra, Galaxy S26 Exynos 2600) y en portátiles macOS y Linux para la variante CPU.
- Aceleradores soportados: Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6 (familia Pixel 11), ambos con 100% de offload en una única partición.
- Opciones de despliegue: LiteRT-LM (binario litert_lm_advanced_main para Android arm64 y paquete Python litert-lm para macOS/Linux); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/despliegue | Licencia |
|---|---|---|---|---|
| LFM2.5-2.6B-Base (LiteRT-LM) | 2,70B | 2.048 | .litertlm, on-device CPU/NPU/TPU | lfm1.0 |
| LiquidAI/LFM2.5-2.6B-Base (original) | 2,70B | 2.048 | safetensors, servidor/GPU | lfm1.0 |
| Alternativas de ~2-3B on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos competidores comparables, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint base: no está ajustado por instrucciones ni incluye plantilla de chat; requiere --use_session=true --async=false para continuación de texto sin envoltorio Jinja.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a un modelo base sin alineación por RLHF/DPO.
- Sesgos potenciales derivados del corpus de preentrenamiento multilingüe; no se documentan mitigaciones en la información disponible.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE antes de uso comercial; puede imponer restricciones.
- Las variantes NPU y TPU están atadas a hardware concreto (Snapdragon SM8850 y Tensor G6); no son portables a otros aceleradores.
- El rendimiento numérico depende de la paridad verificada solo en los dispositivos listados; otros dispositivos pueden presentar divergencias.
- El tamaño del repositorio (11,2 GB) incluye las tres variantes; conviene descargar solo el bundle necesario.

## Enlaces

- Hugging Face (esta distribución): https://huggingface.co/litert-community/LFM2.5-2.6B-Base
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia lfm1.0: incluida en el repositorio como LICENSE
