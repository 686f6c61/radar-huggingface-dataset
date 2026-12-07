# DevMortimer/Warden-S1-752M-ONNX-Int4

## Resumen

Warden-S1-752M-ONNX-Int4 es una compilación cuantizada a INT4 en formato ONNX del modelo Warden-S1-752M, un verificador "system-one" de 752 millones de parámetros desarrollado por DevMortimer (Ryan Joshua Z. Gapac). A diferencia de los modelos generativos convencionales, este modelo no produce texto: evalúa transcripciones largas de agentes de código en un único forward pass (cero tokens generados) y emite probabilidades calibradas Yes/No, selección de categoría y puntuaciones de severidad, con abstención a 0,50 cuando no está seguro. Está diseñado para detectar el turno culpable en trayectorias largas de agentes y decidir qué turnos antiguos pueden descartarse durante la compactación de contexto.

El modelo parte de Qwen/Qwen3.5-0.8B (873M parámetros), al que se le eliminaron la torre de visión y cabezas de predicción no utilizadas hasta dejar 752M parámetros, manteniendo coincidencia exacta de logits. La arquitectura resultante combina 18 capas linear-recurrent con 6 capas de atención, lo que le permite sostener una ventana de contexto de 128K tokens con un consumo de memoria KV muy inferior al de un transformer denso equivalente.

Esta build ONNX-Int4 está pensada para ejecución sin PyTorch en navegador (WebGPU/WASM), Node.js, CPU y CUDA. Ocupa 461,3 MB en disco y permite mantener diez sesiones concurrentes de 64K a 98K tokens en 858 MB sobre Apple Silicon o 461 MB en Chrome WebGPU, lo que la hace relevante para guardrails locales de agentes de código sin enviar código privado a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas linear-recurrent + 6 capas de atención (derivada de Qwen3.5-0.8B, sin torre de visión) |
| Parametros totales | 752M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | INT4 (esta build); existen BF16 y MLX 4-bit en builds hermanas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sharded, INT4) |

## Arquitectura y entrenamiento

Warden-S1 se construye a partir de Qwen/Qwen3.5-0.8B mediante un proceso de poda estructural: se elimina la torre de visión y las cabezas de predicción adicionales, reduciendo el modelo de 873M a 752M parámetros con coincidencia exacta de logits respecto al original. El resultado conserva 18 capas linear-recurrent y 6 capas de atención, una combinación que reduce drásticamente el coste de memoria KV en contextos largos frente a un transformer denso de tamaño similar.

El modelo está especializado como verificador de trayectorias de agentes de código y se evalúa sobre el dataset DevMortimer/WardenS1-Bench. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. La innovación principal es el paradigma de inferencia: un único forward pass sin generación de tokens que produce clasificaciones calibradas (Yes/No, categoría, severidad) y abstención explícita cuando la confianza es baja.

## Capacidades

- Clasificación binaria calibrada Yes/No sobre transcripciones de agentes de código.
- Selección de categoría y puntuación de severidad de errores en trayectorias.
- Localización del turno culpable en trayectorias largas (Top-1 del 91,7% en esta build INT4).
- Puntuación de qué turnos antiguos son seguros de descartar durante compactación de contexto (AUROC 0,9923 en held-out de 4K a 128K).
- Abstención calibrada a 0,50 cuando la incertidumbre es alta.
- Procesamiento de contexto largo de hasta 128K tokens en un solo forward pass.
- Ejecución sin PyTorch en WebGPU, WASM, Node.js, CPU y CUDA.
- Soporte de sesiones concurrentes múltiples (10 sesiones de 64K a 98K en 858 MB sobre Apple Silicon).
- No genera texto, no soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM conversacional.

## Casos de uso

- Guardrail local para agentes de código: integrado como CLI `pi-warden`, evalúa cada trayectoria del agente antes de ejecutar acciones y bloquea las que el modelo clasifica como erróneas, sin enviar código privado a APIs en la nube.
- Verificación de trayectorias largas en pipelines de CI/CD: el modelo puntúa transcripciones de hasta 128K tokens en un forward pass, permitiendo auditar sesiones completas de agentes en entornos de integración continua.
- Compactación de contexto en producción: puntúa qué turnos antiguos son seguros de descartar (AUROC 0,9923), reduciendo el coste de memoria en agentes de larga duración.
- Detección de agentes atascados: con precisión del 85,0% al 87,5% en evaluaciones estáticas out-of-distribution (`judge-bench`), identifica bucles y bloqueos en agentes autónomos.
- Despliegue en navegador para herramientas de desarrollo: la build WebGPU permite ejecutar el verificador dentro de un IDE web o playground sin backend, manteniendo la privacidad del código.
- Ejecución en dispositivos de borde: con 461,3 MB en INT4 y soporte ONNX Runtime, cabe en portátiles y estaciones sin GPU dedicada para validación local de sesiones de agentes.
- Filtrado previo en sistemas multiagente: clasifica turnos sospechosos antes de escalar a un modelo mayor o a revisión humana, reduciendo coste computacional.

## Benchmarks y rendimiento

| Build | Tamano | AUROC held-out (4K-128K) | ECE calibracion | F1 de eleccion | Top-1 turno culpable |
|---|---:|---:|---:|---:|---:|
| Warden-S1-752M (BF16) | 1.458 MB | 0,9964 | 0,0126 | 0,8726 | 92,2% |
| Warden-S1-752M-MLX-4bit | 415,5 MB | 0,9957 | 0,0175 | 0,8726 | 93,0% |
| Warden-S1-752M-ONNX-Int4 | 461,3 MB | 0,9923 | 0,0324 | 0,7846 | 91,7% |

Comparativa adicional frente a Cloud `Jev` (100 peticiones): 100/100 aceptadas hasta 117K tokens (Jev devolvió HTTP 400 en el 34% por encima de 33K), precisión del 96,1% frente al 84,9%, y Brier score de 0,027 frente a 0,100. En evaluaciones out-of-distribution `pi-warden` estáticas: 85,0% a 87,5% de precisión en agentes atascados (`judge-bench`) y 41,9% de recall a 0,5 con 83,8% de precisión (`rules-bench`).

## Requisitos de hardware

- VRAM estimada: 461,3 MB para los pesos en INT4; 858 MB para diez sesiones concurrentes de 64K a 98K en Apple Silicon, 461 MB en Chrome WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para navegador; CUDA para despliegue en servidor; Apple Silicon (M-series) para la build MLX hermana.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 1 GB de memoria libre; también en CPU y en navegador vía WASM.
- Opciones de despliegue: ONNX Runtime (WebGPU, WASM, CPU, CUDA), Node.js, CLI `pi-warden` vía npm.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo reporta el consumo de memoria y la concurrencia de sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden-S1-752M-ONNX-Int4 | 752M | 128K | Verificador system-one, cero generación | Apache 2.0 | Hugging Face, ONNX |
| Warden-S1-752M (BF16) | 752M | 128K | Verificador system-one, cero generación | Apache 2.0 | Hugging Face, PyTorch |
| Warden-S1-752M-MLX-4bit | 752M | 128K | Verificador system-one, cero generación | Apache 2.0 | Hugging Face, MLX |
| Cloud `Jev` (comercial) | no disponible | ~33K práctico | Guardrail en la nube | Propietaria | API comercial |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría (verificadores locales de agentes de código) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No es un modelo generativo: no produce texto, no soporta conversación ni tool calling generativo.
- Especializado exclusivamente en verificación de trayectorias de agentes de código; su rendimiento fuera de ese dominio no está documentado.
- La cuantización INT4 degrada ligeramente la calibración (ECE 0,0324 frente a 0,0126 en BF16) y el F1 de elección (0,7846 frente a 0,8726), por lo que en aplicaciones sensibles a la calibración conviene usar la build BF16.
- Riesgo de alucinación en clasificación: aunque el modelo se abstiene a 0,50, no se documentan tasas de falsos positivos y negativos en producción más allá de los benchmarks reportados.
- Los benchmarks proceden de un único autor independiente y un dataset propio (WardenS1-Bench); no hay validación por terceros en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene revisar.
- El autor reporta DOI de Zenodo y fecha de 2026; la verificación independiente de resultados no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevMortimer/Warden-S1-752M-ONNX-Int4
- Modelo base PyTorch BF16: https://huggingface.co/DevMortimer/Warden-S1-752M
- Build MLX 4-bit: https://huggingface.co/DevMortimer/Warden-S1-752M-MLX-4bit
- Dataset de evaluación: https://huggingface.co/datasets/DevMortimer/WardenS1-Bench
- Write-up y demo en navegador: https://ryanjoshuagapac.com/writing/warden-s1
- Paper (DOI): https://doi.org/10.5281/zenodo.24494405
- CLI `pi-warden`: https://github.com/DevMortimer/pi-warden
