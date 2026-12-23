# LiquidAI/LFM3-1.7B-NVFP4

## Resumen

LFM3-1.7B-NVFP4 es un checkpoint cuantizado en NVFP4 (formato de punto flotante de 4 bits nativo de las GPU Blackwell de NVIDIA) del modelo base LiquidAI/LFM3-1.7B, desarrollado por LiquidAI. El modelo está pensado para despliegue de alto rendimiento en hardware Ripple B300 mediante la implementación `Liquid4All/lmdeploy` (PR #85), con pesos de decodificación en streaming de 0,9735 GB y un roofline de 134,1 µs en B300.

La cuantización emplea una tubería `all_nvfp4_v2` que combina SmoothQuant, SmoothQuant W3/W2, GPTQ con bloques de 16 y búsqueda `s2`, junto con propagación secuencial de Hessian. El checkpoint mantiene un 94,01 % de acuerdo Top-1 respecto a la versión BF16, lo que lo hace relevante para servir el modelo en producción con requisitos de memoria y ancho de banda muy reducidos.

El modelo tiene 1.234.922.240 parámetros según los metadatos del Hub, se distribuye en formato safetensors con código personalizado (`custom_code`) y requiere la librería `transformers`. Se recomienda emparejarlo con el drafter `LiquidAI/LFM3-1.7B-DFlash2-NVFP4` para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3; familia Liquid Foundation Models) |
| Parametros totales | 1.234.922.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, block-16 GPTQ + SmoothQuant) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base LFM3-1.7B en la información proporcionada; la familia LFM de LiquidAI se caracteriza por arquitecturas híbridas, pero no se confirma en los datos disponibles. El checkpoint aquí descrito es una cuantización NVFP4 del modelo base, no un entrenamiento nuevo.

El proceso de cuantización documentado en la model card es `all_nvfp4_v2`, que aplica SmoothQuant, SmoothQuant W3/W2, GPTQ con bloques de 16 y búsqueda `s2`, más propagación secuencial de Hessian. El script de conversión está en `Liquid4All/liquid_lfm` PR #1246 (`scripts/conversions/quantize_lfm3_nvfp4.py`). El resultado son pesos de decodificación en streaming de 0,9735 GB con un roofline de 134,1 µs en B300 y un 94,01 % de acuerdo Top-1 frente a BF16.

## Capacidades

- Generación de texto (pipeline `text-generation`).
- Decodificación especulativa mediante el drafter `LiquidAI/LFM3-1.7B-DFlash2-NVFP4`.
- Inferencia optimizada para hardware Blackwell (Ripple B300) vía `Liquid4All/lmdeploy`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Servicio de generación de texto de baja latencia en GPU Blackwell: el checkpoint NVFP4 reduce el peso de decodificación a 0,9735 GB y el roofline a 134,1 µs en B300, lo que permite servir el modelo con alto throughput en entornos con ancho de banda limitado.
- Despliegue con decodificación especulativa: emparejado con `LFM3-1.7B-DFlash2-NVFP4`, se puede acelerar la generación en pipelines de producción que requieran menor latencia por token.
- Inferencia en memoria reducida: al ocupar el checkpoint ~3,3 GB en el repo y 0,9735 GB de pesos de decodificación en streaming, es adecuado para entornos donde el presupuesto de VRAM es ajustado.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de calidad (94,01 % de acuerdo Top-1 frente a BF16) en tareas de generación de texto.
- Integración en `lmdeploy`: el modelo está preparado para el PR #85 de `Liquid4All/lmdeploy`, por lo que encaja en stacks de serving basados en esa herramienta.
- Prototipado con `transformers`: al cargarse con `custom_code`, puede usarse en flujos de experimentación con la librería `transformers` para validar el comportamiento del modelo antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Acuerdo Top-1 vs BF16 | 94,01 % |
| Peso de decodificación en streaming | 0,9735 GB |
| Roofline en B300 | 134,1 µs |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 3,3 GB en el repositorio y los pesos de decodificación en streaming 0,9735 GB.
- GPU recomendadas: Ripple B300 (hardware objetivo declarado, con soporte NVFP4 nativo).
- Compatibilidad con GPU consumer: no disponible; NVFP4 requiere GPU Blackwell.
- Opciones de despliegue: `Liquid4All/lmdeploy` (PR #85), `transformers` con `custom_code`.
- Latencia y throughput: roofline de 134,1 µs en B300 para los pesos de decodificación en streaming; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B-NVFP4 | 1.234.922.240 | no disponible | NVFP4 | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (BF16) | no disponible | no disponible | BF16 | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-DFlash2-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una pérdida de calidad del 5,99 % en acuerdo Top-1 frente a BF16, lo que puede afectar a tareas sensibles a la precisión.
- Requiere hardware Blackwell con soporte NVFP4; no es desplegable en GPU anteriores sin conversión.
- La licencia `lfm1.0` puede imponer restricciones para uso comercial; debe revisarse antes de producción.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El modelo depende de `custom_code`, lo que puede complicar la portabilidad entre frameworks.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Drafter recomendado: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-NVFP4
- Organización LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
- Web de Liquid AI: https://liquidai.net/
- Repositorio de cuantización: `Liquid4All/liquid_lfm` PR #1246 (`scripts/conversions/quantize_lfm3_nvfp4.py`)
- Implementación de serving: `Liquid4All/lmdeploy` PR #85
