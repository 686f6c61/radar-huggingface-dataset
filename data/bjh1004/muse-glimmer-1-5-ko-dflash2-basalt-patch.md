# bjh1004/Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch

## Resumen

Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch es un parche de pesos (adapter en formato LoRA fusionable y paquete `.df2patch`) que sustituye únicamente el drafter de decodificación especulativa DFlash2 del modelo Muse-Glimmer-1.5-30B, destilado específicamente para prosa en coreano. Lo publica el usuario bjh1004 sobre los pesos del asistente de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`) y no modifica en absoluto los pesos del modelo objetivo de 30B. Su propósito es corregir la baja tasa de aceptación de tokens coreanos del drafter original, que hacía que la generación en coreano fuera notablemente más lenta que en inglés o código.

La relevancia del proyecto está en que, al tratarse de verificación especulativa exacta, la distribución de tokens del modelo objetivo se preserva bajo implementaciones de muestreo compatibles: el parche es "lossless" en calidad y solo altera el rendimiento. Los benchmarks publicados en DGX Spark (GB10) con Basalt v0.11.0 muestran ganancias de entre +16 % y +24 % en `tok/s` para prosa coreana, con una penalización mínima en código en inglés (-4,4 %). Es una pieza especializada para despliegues de Muse-Glimmer-1.5 en coreano, no un modelo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash2 de 5 bloques (LoRA sobre el drafter DFlash2 del asistente); el modelo objetivo es Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible para el parche; el modelo objetivo asociado es de 30B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el vocabulario de draft personalizado KO/EN cubre 131K) |
| Tipos de cuantizacion | Drafter NVFP4 (`NVFP4_PLANES`) en paquetes `.basalt`; adapter en BF16 para fusión experimental; modelos objetivo compatibles con STQ 3.00bpw, NVFP4 Heretic y MXFP8 |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.df2patch` (1,43 GiB) para Basalt; `safetensors` BF16 (155 MB, 122 tensores) para vLLM/SGLang/Strata |
| Libreria | basalt |
| Tamano del repo | 1,7 GB |

## Arquitectura y entrenamiento

El parche afecta exclusivamente al drafter DFlash2 de 5 bloques asociado a Muse-Glimmer-1.5-30B. El drafter original tenía una tasa de aceptación baja en tokens coreanos, lo que penalizaba la velocidad de decodificación especulativa en ese idioma. Se destiló un adapter LoRA contra los pesos dequantizados a NVFP4 del drafter, con un vocabulario de draft personalizado de 131K para coreano e inglés, y se aplica con la fórmula `W_new = W_BF16 + 2.0 * B @ A`. Los pesos del modelo objetivo de 30B permanecen intactos al 100 %, de modo que la verificación especulativa exacta mantiene la distribución de tokens del modelo original.

Según la model card, el adapter se entrenó para preservar el razonamiento en inglés (*thinking*) y el *tool calling*, con el compromiso menor de una ligera pérdida de velocidad en código en inglés. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el objeto del repositorio es un parche de drafter y no un modelo base entrenado desde cero.

## Capacidades

- Aceleración de decodificación especulativa en prosa coreana sobre Muse-Glimmer-1.5-30B, con ganancias de +16,2 % a +24,4 % en `tok/s` según el conjunto de pruebas.
- Generación de texto en coreano e inglés heredada del modelo objetivo.
- Razonamiento en inglés (modo *thinking*, etiquetas think) preservado tras el parche.
- *Tool calling* y *function calling*: en la prueba OpenCode se observaron 16/16 llamadas válidas y 10/16 coincidencias de esquema, igual que con el drafter original.
- Generación de código en inglés, con una pequeña regresión de rendimiento (-4,4 %) respecto al drafter original.
- Verificación especulativa exacta: no se altera la distribución de tokens del modelo objetivo.
- Compatibilidad con paquetes `.basalt` (STQ 3.00bpw, NVFP4 Heretic y MXFP8 con drafter NVFP4) y, de forma experimental, con vLLM, SGLang y Strata mediante fusión BF16.

## Casos de uso

- Chat y asistencia en coreano de baja latencia: desplegar Muse-Glimmer-1.5-30B en Basalt con `--spec 16 --kv int8` y este drafter para reducir el tiempo por token en respuestas conversacionales en coreano, donde el drafter original rendía a 25-28 `tok/s` frente a 31-35 `tok/s`.
- Generación de ensayos y contenido largo en coreano: el parche ofrece +24,4 % en ensayos de 500 y 1500 tokens, útil en pipelines de redacción que producen documentos extensos y sensibles a la latencia percibida.
- Atención al cliente multilingüe KO/EN: el modelo objetivo conserva el *tool calling* (16/16 llamadas válidas en la prueba OpenCode), lo que permite integrar consultas a sistemas externos sin perder el rendimiento en coreano.
- Agentes con razonamiento en inglés y salida en coreano: al preservar el modo *thinking* en inglés y acelerar la emisión de tokens coreanos, es adecuado para flujos de varios pasos donde el razonamiento interno se hace en inglés y la respuesta final se entrega en coreano.
- Generación de código en inglés en IDE o CI/CD: aunque hay una regresión menor del -4,4 %, el drafter mantiene el *tool calling* y es viable para autocompletado y generación de código en entornos donde el coreano también está presente.
- Evaluación de motores DFlash2 en vLLM, SGLang o Strata: el adapter BF16 permite probar la fusión `W_BF16 + 2.0 * B @ A` en otros motores, con la advertencia de que el rendimiento en vivo aún no está medido.
- Despliegue en hardware de borde tipo DGX Spark: la combinación Basalt + drafter coreano está optimizada para el ancho de banda de GB10, siendo una opción práctica para inferencia local de un modelo de 30B en coreano.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre NVIDIA DGX Spark (GB10), build local de Basalt v0.11.0, con `--spec 16 --kv int8` y optimizaciones locales (`BASALT_TSUBAME_REPLAY=1`, `BASALT_TSUBAME_SCALE=2.5`, vocabulario de draft KO/EN de 131K, convolución FP8). Se compara drafter original frente a KO-DFlash2 v1 en ajustes idénticos. Los intervalos son bootstrap pareados al 95 % en `Δ tok/s` absolutos.

| Paquete objetivo | Categoría | N | Drafter original | KO-DFlash2 v1 | Delta (IC 95 %) |
|---|---|---:|---:|---:|---|
| STQ 3.00bpw | Prosa coreana ciega (`test24`, 2× seq) | 10 | 28,46 tok/s | 35,35 tok/s | +6,89 (+24,2 %) [+5,53, +8,36] |
| STQ 3.00bpw | Prosa coreana nueva no vista (2× ABBA) | 12 | 26,43 tok/s | 31,88 tok/s | +5,44 (+20,6 %) [+4,34, +6,49] |
| STQ 3.00bpw | Ensayos coreanos largos (500 y 1500 tok) | 2 | 25,15 tok/s | 31,27 tok/s | +6,12 (+24,4 %) [+5,60, +6,65] |
| STQ 3.00bpw | *Tool calling* OpenCode (2× ABBA) | 8 | 129,16 tok/s | 127,25 tok/s | -1,91 (-1,5 %) [-7,74, +3,51] |
| STQ 3.00bpw | Razonamiento en inglés nuevo (2× ABBA) | 12 | 58,92 tok/s | 58,46 tok/s | -0,45 (-0,8 %) [-2,19, +1,16] |
| STQ 3.00bpw | Código en inglés ciego (`all40`) | 8 | 52,00 tok/s | 49,71 tok/s | -2,29 (-4,4 %) [-4,92, -0,04] |
| NVFP4-Uncensored (Heretic) | Prosa coreana ciega (transferencia 0-retrain) | 10 | 26,82 tok/s | 31,17 tok/s | +4,35 (+16,2 %) [+3,31, +5,59] |
| NVFP4-Uncensored (Heretic) | Código en inglés ciego (transferencia 0-retrain) | 6 | 45,73 tok/s | 48,02 tok/s | +2,28 (+5,0 %) [-0,88, +6,52] |

No se han publicado en la información disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K; los datos anteriores son exclusivamente de velocidad de decodificación especulativa.

## Requisitos de hardware

- El parche en sí es ligero: 1,43 GiB para el `.df2patch` y 155 MB para el adapter BF16 en `safetensors`.
- Para la ruta Basalt el requisito real es el paquete `.basalt` del modelo objetivo de 30B, más el espacio para el drafter; además se necesita Python 3.9+ solo con la biblioteca estándar y unos 30 s de CPU para aplicar el parche (salida atómica a prueba de fallos).
- En la ruta BF16 (vLLM/SGLang/Strata) se requieren al menos 12 GiB de RAM libre, con unos 5,5 GB de tensores BF16 del drafter base.
- GPU recomendadas: los benchmarks se hicieron en NVIDIA DGX Spark (GB10); no se han medido otras GPU. El rendimiento en A100, H100 o RTX 4090 no está disponible.
- No hay datos publicados sobre si cabe en GPU de consumo ni sobre latencia en tarjetas domésticas.
- Opciones de despliegue: Basalt v0.11.0 (Linux y Windows) con `basalt serve --kv int8 --spec 16`; de forma experimental, vLLM, SGLang y Strata con la fusión BF16.
- Throughput observado en el hardware de referencia: 31-35 tok/s en prosa coreana y 49-127 tok/s en tareas de código, razonamiento y *tool calling* según el caso.

## Comparativa con modelos similares

No hay datos de rendimiento de alternativas publicados en la información disponible. La comparativa se limita a diferencias de configuración dentro del propio ecosistema DFlash2.

| Alternativa | Estado | Rendimiento en prosa coreana (GB10) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drafter DFlash2 original de Muse-Glimmer-1.5-30B | Referencia (stock) | 26,43-28,46 tok/s | apache-2.0 | Incluido en paquetes `.basalt` |
| Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch (este repositorio) | Validado en Basalt | 31,27-35,35 tok/s | apache-2.0 | Hugging Face (`bjh1004`), 0 descargas |
| Muse-Glimmer-30B v1 drafters | No compatible | No disponible | No disponible | No usar con este parche |
| `Muse-Glimmer-1.5-30B-NVFP4-assistant` | No compatible | No disponible | No disponible | No usar (drafter cuantizado) |

## Limitaciones y advertencias

- El parche solo modifica el drafter: no mejora la calidad intrínseca del modelo objetivo, solo su velocidad en coreano.
- La ruta BF16 para vLLM, SGLang y Strata es experimental: las orientaciones y formas de tensor están verificadas, pero la velocidad en vivo no se ha medido.
- El adapter se entrenó contra pesos dequantizados a NVFP4 (`W_NVFP4 + 2BA`); el comportamiento tras fusión BF16 debe evaluarse de forma independiente.
- Compatibilidad restringida: solo paquetes `.basalt` con drafter NVFP4 (`NVFP4_PLANES`); los paquetes con drafter `Q8_0` o BF16 no son compatibles. No aplica a cabezas MTP independientes que no sean DFlash2.
- Regresión leve de velocidad en código en inglés: -4,4 % (IC [-4,92, -0,04]), estadísticamente significativa.
- Todos los benchmarks proceden de una única configuración local de Basalt v0.11.0 en DGX Spark GB10; Basalt upstream y otras GPU no se han evaluado, por lo que las cifras fuera de ese entorno son estimaciones no verificadas.
- El vocabulario de draft personalizado cubre 131K entradas KO/EN; el comportamiento fuera de esos idiomas no está documentado.
- Licencia Apache 2.0 para scripts y adapter, sujeta a los términos de los pesos base de Meta; verificar compatibilidad para uso comercial con el modelo objetivo.
- El repositorio tiene 0 descargas y 0 *likes*, por lo que no existe validación comunitaria independiente.
- No se han publicado datos sobre sesgos, riesgos de alucinación o limitaciones de contexto del modelo objetivo en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bjh1004/Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch
- Modelo base del drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Basalt (MIT License): https://github.com/jesdga95/basalt
- Ficheros incluidos en la información disponible: `muse-glimmer-1.5-ko-dflash2-v1.df2patch`, `apply_basalt_ko_dflash2.py`, `muse-glimmer-1.5-ko-dflash2-v1-hf-lora.safetensors`, `apply_hf_dflash2.py`
