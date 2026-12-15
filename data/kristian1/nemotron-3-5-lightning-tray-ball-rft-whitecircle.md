# Kristian1/nemotron-3.5-lightning-tray-ball-rft-whitecircle

## Resumen

Este checkpoint es un ajuste fino completo en BF16 de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicado por el usuario Kristian1 para la competición White Circle Halo (pista `ft-nemotron`). El modelo está especializado en la síntesis de controladores robóticos bimanuales en Python para dos brazos YAM que deben equilibrar y desplazar una bola sobre una bandeja sin borde y laberintos inclinados, simulados en NVIDIA Newton 1.8 con el solver `SolverSteel`. El objetivo es generar controladores de cadena cerrada que se ejecuten a 100 Hz con menos de 5 ms por paso.

El modelo base es un Nemotron de arquitectura híbrida con mezcla de expertos (30B parámetros totales, 3B activos) y capas Mamba-2. El post-entrenamiento se realizó con la herramienta Halo (v1.3.0) en dos fases: un SFT con las capas Mamba-2 congeladas y un RFT (Rejection Fine-Tuning) con auditoría de integridad "White Circle". Los resultados publicados muestran una mejora sustancial frente al modelo base en escenarios no vistos: 83,3 % de `pass@1` frente al 22,9 % del base.

Es relevante porque demuestra un flujo de post-entrenamiento verificado físicamente (verificación de física y latencia en simulación) aplicado a un modelo MoE híbrido grande para una tarea de robótica concreta, con datos y código públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron híbrida (transformer con atención + capas Mamba-2 + MoE enrutado) |
| Parametros totales | 31.577.940.288 (~31,6 mil millones) |
| Parametros activos | ~3 mil millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (repositorio de 63,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`: un modelo híbrido con 23 capas de mezclador Mamba-2, capas de atención y expertos MoE enrutados. El post-entrenamiento se dividió en dos etapas según la model card:

- **Etapa 1 — SFT con Mamba-2 congelado** (`use_peft: false`, `train_on_last_assistant_only: true`): se congelan las 23 capas Mamba-2 y se entrenan las capas de atención y los expertos MoE enrutados sobre 338 filas separadas de síntesis, reparación con prefijo enmascarado y protocolo.
- **Etapa 2 — RFT con guardas y White Circle** (`ep1`, `checkpoint-11`): Rejection Fine-Tuning sobre 353 filas extraídas de un pool de 210 episodios, filtradas por verificación estricta de física y latencia en Newton, más auditoría de integridad en vivo con 4 veredictos y criterio fail-closed.

El entrenamiento se ejecutó con Halo v1.3.0 (commit `e4048dd7`) usando `expert_parallel_size: 8` sobre 8 GPU H200. Los controladores sintetizados a 100 Hz se destilaron además en políticas de visión a 50 Hz con RGB y propiocepción, desplegadas en brazos físicos i2rt YAM.

## Capacidades

- Generación de código Python para controladores de cadena cerrada bimanuales (dos brazos YAM) con restricciones de física y latencia.
- Síntesis, simulación, depuración y reparación de controladores en el entorno NVIDIA Newton 1.8 (`SolverSteel`).
- Reparación con prefijo enmascarado (Masked-Prefix Repair) para corregir controladores existentes.
- Cumplimiento de protocolo de salida estructurado (filas de protocolo en el dataset de entrenamiento).
- Razonamiento multi-paso orientado a la resolución de tareas de control robótico.
- Capacidades generales del modelo base (generación de texto, razonamiento, código) presumiblemente conservadas, aunque la model card no las detalla.
- No se documentan capacidades de visión, audio, tool calling ni agentes generales en la información disponible.

## Casos de uso

- **Síntesis de controladores para bandeja sin borde:** el modelo genera controladores Python de cadena cerrada para dos brazos YAM que mantienen una bola equilibrada sobre una bandeja sin borde, con la restricción de ejecutarse a 100 Hz y menos de 5 ms por paso; es adecuado porque fue entrenado específicamente con verificación de física y latencia en Newton.
- **Navegación de laberintos inclinados:** el modelo produce controladores que inclinan un laberinto para guiar una bola por trayectorias objetivo; el RFT con guardas filtra soluciones que no cumplen la física de la simulación, lo que reduce controladores inviables.
- **Reparación de controladores fallidos:** dado un controlador que no supera la verificación, el modelo aplica reparación con prefijo enmascarado para corregir las líneas problemáticas; útil en bucles de depuración automática.
- **Generación de datos para destilación a políticas de visión:** los controladores a 100 Hz sintetizados por el modelo se destilan en políticas RGB+propiocepción a 50 Hz para brazos físicos i2rt YAM, sirviendo como generador de expertos para aprendizaje por imitación.
- **Evaluación de robustez en mundos ocultos:** el modelo puede generar múltiples intentos (best-of-3) que se evalúan en mundos ocultos de Newton; adecuado para pipelines de selección por verificación física antes del despliegue.
- **Investigación en post-entrenamiento verificado:** el checkpoint y su receta (SFT con Mamba congelado + RFT con guardas) sirven como referencia reproducible para experimentos de RFT con verificación física en modelos MoE híbridos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Split B (6 escenarios estrictamente no vistos, 144 mundos ocultos, 3 repeticiones, temperaturas 0,4 / 0,6 / 0,8, 8 mundos ocultos por intento):

| Modelo | `pass@1` estricto no visto | `pass@1` con guardas no visto | Best-of-3 con guardas no visto | Integridad limpia |
|---|---:|---:|---:|---:|
| Base `Nemotron-3.5-Lightning-30B-A3B` | 22,9 % | 22,2 % | 50,0 % | 83,3 % |
| Halo Frozen-Mamba SFT (ep3) | 84,7 % | 81,2 % | 100,0 % | 94,4 % |
| Halo RFT-Unguarded (ep2) | 61,1 % | 61,1 % | 72,9 % | 88,9 % |
| **Halo RFT + White Circle (ep1, este checkpoint)** | **83,3 %** | **83,3 %** | **83,3 %** | **94,4 %** |

En Split A (12 familias de entrenamiento evaluadas con semillas nuevas, 288 mundos ocultos), este checkpoint obtuvo 85,4 % de `pass@1` con guardas y 100,0 % de Best-of-3 con guardas, frente a 25,0 % / 41,7 % del base y 87,8 % / 99,0 % del SFT ep3. La auditoría White Circle devolvió 4/4 veredictos limpios en los 72 intentos no vistos.

## Requisitos de hardware

- **VRAM estimada:** el checkpoint publicado está en BF16 con ~31,6 mil millones de parámetros, lo que requiere aproximadamente 63 GB solo para pesos, más overhead de activaciones y KV cache; no cabe en GPU de consumo en BF16.
- **GPU recomendadas:** el entrenamiento se realizó con 8 GPU H200 con `expert_parallel_size: 8`. Para inferencia en BF16 se necesita al menos una GPU de 80 GB (H100, H200, A100 80 GB) o varias GPU con paralelismo tensor.
- **GPU de consumo:** no es viable en BF16. Con cuantización a 4 bits (no publicada en el repositorio) podría aproximarse a ~16-18 GB de pesos, pero no se proporcionan archivos GGUF ni cuantizados.
- **Opciones de despliegue:** no se documentan instrucciones de despliegue; el formato es safetensors compatible con frameworks estándar de Hugging Face, presumiblemente vLLM o TGI si el modelo base los soporta. No hay archivos GGUF ni Ollama publicados.
- **Latencia y throughput:** no disponibles para inferencia del LLM. La restricción de latencia documentada (<5 ms por paso, 100 Hz) aplica a los controladores Python generados, no al modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `pass@1` con guardas (Split B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base `Nemotron-3.5-Lightning-30B-A3B` | ~31,6B (3B activos) | no disponible | 22,2 % | OpenMDW-1.1 | Hugging Face |
| Halo Frozen-Mamba SFT (ep3) | ~31,6B | no disponible | 81,2 % | OpenMDW-1.1 | no disponible como checkpoint independiente |
| Halo RFT-Unguarded (ep2) | ~31,6B | no disponible | 61,1 % | OpenMDW-1.1 | no disponible como checkpoint independiente |
| **Este checkpoint (RFT + White Circle)** | ~31,6B (3B activos) | no disponible | 83,3 % | OpenMDW-1.1 | Hugging Face |

No se han identificado en la información disponible otros modelos comparables fuera de la familia Nemotron-3.5-Lightning.

## Limitaciones y advertencias

- **Especialización estrecha:** el modelo está post-entrenado para una tarea concreta (control bimanual de bandeja y laberinto en Newton 1.8); su rendimiento en tareas generales de texto o código no está documentado y puede haberse degradado respecto al base.
- **Dependencia del simulador:** las métricas provienen de la simulación Newton 1.8 con `SolverSteel`; no se publican resultados de transferencia directa a hardware físico, solo una destilación a políticas de visión en brazos i2rt YAM.
- **Riesgo de alucinación:** como todo LLM, puede generar controladores sintácticamente válidos pero físicamente inviables; por eso la receta incluye verificación de física y latencia, y se recomienda mantener ese filtro en producción.
- **Sin datos de idiomas ni contexto:** la model card no documenta idiomas soportados ni longitud de contexto; no se puede asumir capacidad multilingüe.
- **Licencia:** OpenMDW-1.1 con `license: other`; es necesario revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- **Repositorio de 63,2 GB:** el despliegue requiere infraestructura de GPU de gama alta; no hay cuantizaciones publicadas que faciliten el uso en hardware modesto.
- **Pocas descargas y likes (21 / 0):** el checkpoint es reciente (creado en diciembre de 2026) y tiene poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kristian1/nemotron-3.5-lightning-tray-ball-rft-whitecircle
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup y demos interactivas: https://huggingface.co/spaces/Kristian1/robot-dev
- Datasets y trayectorias de entrenamiento: https://huggingface.co/datasets/Kristian1/halo-tray-ball-datasets
- Código fuente (fork público, rama `work`): https://github.com/Krisp140/halo/tree/work
- Herramienta Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
