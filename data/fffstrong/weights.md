# fffstrong/weights

## Resumen

Web-VLA es un modelo de vision-lenguaje-accion (VLA) para manipulacion robotica bimanual, publicado por el usuario fffstrong en Hugging Face bajo el identificador `fffstrong/weights`. Combina un backbone vision-lenguaje PaliGemma-2-3B con una politica de accion de difusion DiT-B de 50 pasos, y se ha entrenado y evaluado sobre el benchmark RoboTwin 2.0 (50 tareas, pista estandar, 2.500 trayectorias de demostracion en `demo_clean`, RGB puro sin profundidad). El artefacto publicado son los checkpoints de pesos (pre-SFT y post-SFT) mas la configuracion minima de inferencia y las estadisticas del dataset.

El modelo resuelve el problema de mapear observaciones visuales multi-vista y consignas de tarea a trayectorias de accion continuas de 14 grados de libertad en un robot dual `arx_x5`, con horizonte de accion de 50 pasos y ejecucion cada 16 pasos. Su relevancia radica en que reporta resultados oficiales en RoboTwin 2.0 con una tasa de exito agregada del 80,66% (85,10% en `demo_clean` y 76,22% en `demo_randomized`), lo que lo convierte en una referencia reproducible para investigacion en manipulacion bimanual.

El repositorio ocupa 15,1 GB y se distribuye con licencia Apache 2.0. No incluye informacion sobre idiomas soportados ni sobre el proceso de entrenamiento mas alla de la fase de SFT sobre RoboTwin 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrida: backbone vision-lenguaje PaliGemma-2-3B + politica de accion de difusion DiT-B (50 pasos) |
| Parametros totales | no disponible (el backbone PaliGemma-2-3B aporta ~3B; el total del conjunto no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `bfloat16` para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), configuracion en `config.yaml` y estadisticas en `dataset_statistics.json` |

## Arquitectura y entrenamiento

La arquitectura es una VLA que acopla un backbone vision-lenguaje PaliGemma-2-3B con una politica de accion generativa basada en difusion, concretamente un DiT-B de 50 pasos. El modelo recibe tres vistas RGB (`head`, `left_wrist`, `right_wrist`) y produce posiciones articulares absolutas de 14 grados de libertad para un robot dual `arx_x5`, con normalizacion `mean_std` y umbral binario de pinza de 0,49. La inferencia usa un muestreador DDIM de 20 pasos con `cfg_scale = 1.0` en `bfloat16`, horizonte de accion de 50 y ejecucion cada 16 pasos.

El entrenamiento se realiza en dos fases documentadas en el repositorio: una inicializacion pre-SFT (`sft_before/`) y un ajuste supervisado posterior (`sft_after/`, paso 90.000) sobre el conjunto `demo_clean` de RoboTwin 2.0 (50 tareas x 50 demostraciones = 2.500 trayectorias). No se detallan en la informacion disponible el numero total de tokens, la composicion completa del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es el uso de una politica de difusion para generar acciones continuas en lugar de regresion directa, lo que permite modelar la multimodalidad de las trayectorias de manipulacion.

## Capacidades

- Control de manipulacion bimanual en 14 grados de libertad sobre el robot `arx_x5`.
- Percepcion visual multi-vista a partir de tres camaras RGB (`head`, `left_wrist`, `right_wrist`), sin profundidad.
- Generacion de trayectorias de accion continuas mediante politica de difusion DiT-B de 50 pasos.
- Ejecucion de tareas de manipulacion del benchmark RoboTwin 2.0 (50 tareas en pista estandar).
- Generalizacion a escenas aleatorizadas (`demo_randomized`) con una tasa de exito del 76,22%.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes conversacionales; el modelo esta orientado exclusivamente a robotica.
- No se documentan capacidades multilingues ni de audio.

## Casos de uso

- Investigacion en manipulacion bimanual: el modelo sirve como linea base reproducible sobre RoboTwin 2.0, con checkpoints pre-SFT y post-SFT para comparar el efecto del ajuste supervisado en las mismas condiciones de evaluacion.
- Evaluacion de politicas VLA en entornos simulados: permite lanzar la evaluacion estandar (semilla de escena 0, 100 ensayos x 50 tareas por split) usando el codigo de `XPolicyLab` del repositorio, adecuado por su protocolo cerrado y sus tasas de exito reportadas.
- Desarrollo de politicas de difusion para acciones continuas: el componente DiT-B con DDIM de 20 pasos y horizonte de 50 es reutilizable como referencia para disenar politicas generativas en otros robots de 14 grados de libertad.
- Transferencia a tareas de manipulacion con multiples camaras: la combinacion de vista de cabeza y vistas de muneca es aplicable a montajes reales con tres camaras RGB, gracias a que el modelo no depende de profundidad.
- Reentrenamiento y ajuste fino sobre nuevos conjuntos de demostraciones: el checkpoint `sft_before/` permite repetir el SFT sobre `demo_clean` o sobre datos propios con la misma interfaz de 14 grados de libertad.
- Prototipado de pipelines de robotica en simulacion antes de despliegue fisico: el modelo y sus estadisticas de normalizacion (`dataset_statistics.json`) facilitan integrar la salida de acciones en un bucle de control con ejecucion cada 16 pasos.

## Benchmarks y rendimiento

| Split | Semilla escena / modelo | Exitos / Ensayos | Tasa de exito |
|---|---|---|---|
| Clean (`demo_clean`) | S0 / M45 | 4.255 / 5.000 | 85,10% |
| Randomized (`demo_randomized`) | S0 / M44 | 3.811 / 5.000 | 76,22% |
| Promedio | — | 8.066 / 10.000 | 80,66% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 15,1 GB e incluye dos checkpoints (`sft_before/` y `sft_after/`), por lo que un unico checkpoint en `bfloat16` con backbone de ~3B y politica DiT-B requiere del orden de varios GB de VRAM, aunque no se confirma la cifra exacta.
- GPU recomendadas: no disponible. Por el tamano del backbone (PaliGemma-2-3B) y el uso de `bfloat16`, se necesita una GPU con soporte de `bfloat16` (Ampere o superior), pero no se documentan modelos concretos.
- Cabe en GPU de consumo: no disponible; no se especifica si el checkpoint completo cabe en GPUs como RTX 4090.
- Opciones de despliegue: inferencia mediante el codigo de evaluacion de `fffstrong/webvla-robotwin` (XPolicyLab) y descarga con `scripts/download_weights.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se conoce el muestreador (DDIM de 20 pasos, `bfloat16`) y el horizonte de ejecucion (16 pasos), pero no se reportan tiempos medidos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (VLA para manipulacion bimanual en RoboTwin 2.0), por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se posiciona frente a otras VLA de manipulacion por su combinacion de backbone PaliGemma-2-3B y politica de difusion DiT-B, y por reportar resultados oficiales en los splits Clean y Randomized de RoboTwin 2.0.

## Limitaciones y advertencias

- El modelo esta especializado en manipulacion robotica sobre el robot `arx_x5` y el benchmark RoboTwin 2.0; no es un modelo de proposito general y no se documentan capacidades de texto, codigo o conversacion.
- La evaluacion se realiza en simulacion (RoboTwin 2.0) con RGB puro sin profundidad; no hay evidencia en la informacion disponible de transferencia a robot fisico.
- El rendimiento cae del 85,10% en `demo_clean` al 76,22% en `demo_randomized`, lo que indica sensibilidad a la aleatorizacion de escenas.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma, aunque al no ser un modelo de lenguaje estas categorias no aplican de forma directa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de PaliGemma-2-3B, cuyos terminos de uso deben verificarse por separado.
- El repositorio no incluye informacion sobre cuantizacion ni sobre despliegue en entornos de produccion; el uso previsto es de investigacion y evaluacion.
- La fecha de creacion del repositorio (2026-12-14) y el numero de descargas y likes (0) indican que se trata de un artefacto reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/fffstrong/weights
- Repositorio de codigo (post-entrenamiento y evaluacion XPolicyLab): https://github.com/fffstrong/webvla-robotwin
- Informe tecnico (PDF): https://github.com/fffstrong/webvla-robotwin/blob/main/technical_report/Web_VLA_Technical_Report.pdf
- Informe tecnico (Markdown): https://github.com/fffstrong/webvla-robotwin/blob/main/technical_report/TECHNICAL_REPORT.md
