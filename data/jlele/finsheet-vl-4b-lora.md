# jlele/FinSheet-VL-4B-LoRA

## Resumen

FinSheet-VL-4B-LoRA es un adaptador LoRA (PEFT) desarrollado por el usuario jlele sobre el modelo vision-language Qwen/Qwen3.5-4B. Su proposito es convertir imagenes de estados financieros (Income Statement, Balance Sheet, Cash Flow) en representaciones JSON declarativas que despues se compilan a libros Excel (.xlsx) con formulas vivas y verificables. El adaptador se entrena con rango 32 y alpha 64, anadiendo unos 74 millones de parametros entrenables (1,61% del modelo base) y un peso en disco de aproximadamente 283 MiB en FP32.

El modelo aborda un problema concreto de automatizacion financiera: extraer tablas contables de documentos escaneados o PDFs con precision de fila y celda, manteniendo la coherencia matematica de los totales. Segun la model card, en un conjunto de evaluacion SEC-70 (70 muestras, 36 emisores no vistos de finales de 2026) el adaptador fusionado en BF16 alcanza un 94,5% de perturbacion estricta y reparada de formulas, un 99,0% de precision de celda y ningun total erroneo sin marcar (0/70). En su version GGUF Q4_K_M los resultados son practicamente identicos (94,7% estricto y reparado).

Su relevancia radica en que mejora de forma sustancial al modelo base en la misma tarea: +24,3 puntos porcentuales frente a Qwen3.5-9B Base BF16 en el conjunto SEC-70, y +49,0 puntos frente a Qwen3.5-4B Base cuantizado en Q4. El modelo esta pensado unicamente para ingles y para estados financieros bajo US GAAP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer vision-language Qwen/Qwen3.5-4B |
| Parametros totales | 74.088.448 parametros entrenables en el adaptador (1,61% del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 para el adaptador PEFT; BF16 para pesos fusionados; GGUF Q4_K_M en la version cuantizada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos fusionados BF16 y GGUF en repositorios derivados |

## Arquitectura y entrenamiento

FinSheet-VL-4B-LoRA es un adaptador LoRA con rango 32 y alpha 64 aplicado sobre el modelo base multimodal Qwen/Qwen3.5-4B en precision BF16. Los modulos objetivo incluyen las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`), las proyecciones de las capas MLP (`gate_proj`, `up_proj`, `down_proj`) y modulos adicionales (`qkv`, `proj`, `linear_fc1`, `linear_fc2`). En total se entrenan 74.088.448 parametros, equivalentes al 1,61% del modelo base. El adaptador ocupa aproximadamente 283 MiB en pesos FP32.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion presentada utiliza un conjunto SEC-70 con 70 muestras procedentes de 36 emisores no vistos de finales de 2026, diferenciando entre PDFs limpios y versiones con aumentos sinteticos de escaneo. El autor indica que la metrica de escaneo degradado se midio sobre aumentos sinteticos, no sobre escaneos fisicos. No se documenta ninguna innovacion tecnica adicional en la model card.

## Capacidades

- Generacion de JSON declarativo a partir de imagenes de estados financieros.
- Extraccion de tablas contables con cobertura de filas y precision de celdas.
- Reconocimiento de encabezados, signos y estructura de filas en estados financieros US GAAP.
- Generacion de formulas coherentes con los totales contables (identificacion de perturbaciones).
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`).
- Inferencia conversacional en ingles mediante `peft` + `transformers` o mediante pesos fusionados en `llama.cpp`.
- Soporte de la libreria PEFT para carga y aplicacion del adaptador sobre el modelo base.

## Casos de uso

- Extraccion de estados financieros desde PDFs: el modelo lee imagenes de Balance Sheet, Income Statement y Cash Flow y devuelve JSON estructurado listo para su compilacion a `.xlsx` con formulas vivas mediante el compilador `finsheet_compiler/` incluido en el repositorio principal.
- Automatizacion de reporting contable: en un pipeline interno, el adaptador procesa lotes de declaraciones presentadas ante la SEC y genera hojas Excel auditables; la model card reporta un 99,0% de precision de celda en la muestra SEC-70, lo que reduce el trabajo de revision manual.
- Conciliacion y comprobacion de totales: el modelo identifica perturbaciones de formulas (94,5% en BF16 y 94,7% en Q4_K_M en el conjunto SEC-70), lo que permite localizar importes manipulados o errores de transcripcion antes de cargar datos en un ERP.
- Despliegue en entornos con recursos limitados: al ser un adaptador pequeno sobre un modelo de 4B y existir una version GGUF Q4_K_M, puede ejecutarse en GPU de consumo o incluso en CPU mediante `llama.cpp`, con resultados similares al BF16 (94,7% frente a 94,5% en el conjunto SEC-70).
- Ingenieria de datos financieros: conversion masiva de documentos contables en lote a un esquema JSON que alimente un data warehouse, aprovechando la precision de cabecera y signo (100,0% segun la model card).
- Auditoria y analisis de riesgo: comparacion entre declaraciones de distintos periodos de un emisor para detectar cambios de estructurales en las cuentas, dado que el modelo trabaja con estados contables y produce formulas verificables.
- Investigacion academica sobre extraccion documental multimodal: el adaptador sirve como referencia de ajuste eficiente con LoRA (1,61% de parametros entrenables) sobre un modelo multimodal de 4B para una tarea financiera especializada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto SEC-70 (n = 70, 36 emisores no vistos de finales de 2026):

| Metrica | Merged BF16 (llama.cpp) | GGUF Q4_K_M | Zero-shot Qwen3.5-9B Base BF16 | Zero-shot Qwen3.5-4B Base Q4 | Zero-shot Qwen3.5-9B Base Q4 |
|---|---|---|---|---|---|
| Perturbacion estricta y reparada | 94,5% (911/964) | 94,7% (913/964) | +24,3 pp por debajo | +49,0 pp por debajo | +30,7 pp por debajo |
| Casos completamente correctos | 60/70 | 61/70 | No disponible | No disponible | No disponible |
| Precision parseo / cabecera / signo | 100,0% | 100,0% | 69/70 parse | No disponible | No disponible |
| Cobertura de filas | 99,9% (1982/1983) | 99,9% (1982/1983) | No disponible | No disponible | No disponible |
| Precision de celda | 99,0% | No disponible | No disponible | No disponible | No disponible |
| Totales erroneos sin marcar | 0/70 | 0/70 | No disponible | No disponible | No disponible |
| PDFs limpios | 99,0% | No disponible | 83,7% | No disponible | No disponible |

Desglose por tipo de estado en BF16: Income Statements 89,6%, Balance Sheets 99,7% y Cash Flows 99,5%.

## Requisitos de hardware

- Adaptador PEFT: unos 283 MiB en FP32, que se suman al modelo base Qwen/Qwen3.5-4B.
- VRAM estimada para inferencia: no disponible de forma explicita en la model card; en BF16 el modelo base de 4B requiere aproximadamente entre 8 y 10 GB de VRAM, y en GGUF Q4_K_M se reduce a unos 3-4 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Cualquier GPU consumer con al menos 8 GB de VRAM deberia poder cargar la version Q4_K_M; la BF16 requiere mayor capacidad.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070 superiores o RTX 4090, aunque no hay valores publicados por el autor.
- Opciones de despliegue: `peft` + `transformers` (version recomendada `transformers>=5.2.0`, `peft>=0.22.0`, `accelerate>=1.0.0`, `torch>=2.4.0`, `torchvision>=0.19.0`, `pillow>=10.0.0`); version GGUF con `llama.cpp` (requiere el proyector multimodal del repositorio `jlele/FinSheet-VL-4B-GGUF`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SEC-70 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinSheet-VL-4B-LoRA (BF16) | Adaptador de 74.088.448 sobre Qwen3.5-4B | No disponible | 94,5% estricto/reparado; 60/70 correctos | Apache-2.0 | Hugging Face (`jlele/FinSheet-VL-4B-LoRA`) |
| FinSheet-VL-4B-LoRA (GGUF Q4_K_M) | Adaptador cuantizado sobre Qwen3.5-4B | No disponible | 94,7% estricto/reparado; 61/70 correctos | Apache-2.0 | Hugging Face (`jlele/FinSheet-VL-4B-GGUF`) |
| Qwen/Qwen3.5-4B Base (Q4) | 4B | No disponible | 49,0 pp por debajo en la metrica principal | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B Base (BF16) | 9B | No disponible | 24,3 pp por debajo en la metrica principal | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Ambito reducido: disenado para estados financieros estructurados bajo US GAAP; los Income Statements (89,6%) son claramente peores que los Balance Sheets (99,7%) y Cash Flows (99,5%).
- Las metricas sobre escaneos degradados se midieron con aumentos sinteticos, no con escaneos fisicos reales; es probable que el rendimiento caiga en documentos escaneados en malas condiciones.
- Solo idioma ingles; no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion: aunque la model card reporta 0/70 totales erroneos sin marcar, el modelo puede producir JSON malformado o formulas incorrectas en documentos fuera de su dominio de entrenamiento; se recomienda validacion automatica antes de uso en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el adaptador deriva de Qwen/Qwen3.5-4B (Copyright Alibaba Cloud / Qwen Team), cuyo aviso debe mantenerse.
- No es asesoramiento financiero, contable ni de inversion; su uso en decisiones economicas requiere supervision humana.
- El codigo de generacion completo con `peft` no se ha ejecutado de extremo a extremo segun el propio autor; las metricas se obtuvieron con los pesos fusionados en `llama.cpp`.
- Creado a finales de diciembre de 2026 y sin descargas ni likes en el momento de consulta: madurez y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: [jlele/FinSheet-VL-4B-LoRA](https://huggingface.co/jlele/FinSheet-VL-4B-LoRA)
- Pesos fusionados BF16 y compilador `.xlsx`: [jlele/FinSheet-VL-4B](https://huggingface.co/jlele/FinSheet-VL-4B)
- Version GGUF cuantizada y proyector multimodal: [jlele/FinSheet-VL-4B-GGUF](https://huggingface.co/jlele/FinSheet-VL-4B-GGUF)
- Modelo base: [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
