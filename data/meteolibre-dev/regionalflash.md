# meteolibre-dev/regionalflash

## Resumen

RegionalFlash es un modelo de predicción meteorológica por difusión desarrollado por meteolibre-dev que pronostica de forma conjunta el estado atmosférico sobre toda Europa a una resolución de 5,5 km. Se trata de un modelo generativo basado en un Diffusion Transformer (DiT) con formulación de Rectified Flow y predicción en espacio x (`RegionalFlashJiT3D`), con 175,78 millones de parámetros. No es un modelo de lenguaje: es un modelo multimodal de predicción numérica del tiempo que combina reanálisis 3D, imágenes de satélite, radar y observaciones de estaciones METAR en una única pasada.

El modelo cubre un dominio paneuropeo de 1069 × 1069 celdas (aproximadamente 5.879 km × 5.879 km) y genera pronósticos cada 3 horas a partir de un estado inicial. Su relevancia radica en que unifica cuatro modalidades meteorológicas heterogéneas (CERRA 3D con 57 canales, 11 bandas de satélite Meteosat, reflectividad de radar OPERA y 1.116 estaciones METAR) en un mismo modelo generativo, algo poco habitual en modelos meteorológicos de IA de código abierto.

La versión publicada incluye checkpoints entrenados en tres fases progresivas de resolución (128×128, 256×256 y 512×512) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer 3D (`RegionalFlashJiT3D`), Rectified Flow con predicción x, 3D Axial RoPE, FiLM + cross-channel attention patch embedding |
| Parametros totales | 175,78 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana temporal de pronóstico cada 3 horas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo meteorológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints con `model`, `ema`, `optimizer` y `args`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura DiT 3D con `embed_dim=1024`, `depth=12`, `num_heads=16` y `patch=(1, 8, 8)`. Incorpora 3D Axial RoPE para codificar posición espacio-temporal, un patch embedding con FiLM y atención cross-channel, y un módulo `LandCoverEmbed` inicializado a cero que inyecta cobertura del suelo de ESA WorldCover 2021 (7 canales) junto con condicionamiento estático de 6 canales (orografía, máscara tierra/mar, latitud y longitud). La formulación de Rectified Flow con predicción x permite muestrear con un número reducido de pasos ODE (el ejemplo de rollout usa 20 pasos).

El entrenamiento es progresivo en tres escalas sobre el dataset `meteolibre-dev/regionalflash` (2018–2022): la etapa 1 entrena 44 épocas a 128×128 (teselas de 704 km) con datos de 2018–2021; la etapa 2 hace fine-tuning 31 épocas a 256×256 (1.408 km) con learning rate de 6e-5 a 5e-6; y la etapa 3 hace fine-tuning 16 épocas a 512×512 (2.816 km, 8.192 tokens) con learning rate de 3e-5 a 3e-6. Con la ventana de 512×512 y un stride de 384, solo 3×3 = 9 teselas solapadas cubren toda Europa (1069×1069). No se indica en la información disponible si se empleó RLHF, DPO ni datos de preferencias (no aplica habitualmente a modelos de difusión meteorológica).

## Capacidades

- Pronóstico meteorológico paneuropeo conjunto cada 3 horas a 5,5 km de resolución sobre un dominio de 1069 × 1069 celdas.
- Predicción de variables atmosféricas 3D de CERRA: 57 canales (10 niveles de presión × 5 variables + 7 variables de superficie).
- Generación de imágenes de satélite: 11 bandas europeas de Meteosat (SatWeave) más máscara de validez, a t+2h.
- Predicción de reflectividad de radar: composite de OPERA en dBZ más máscara de cobertura, a t+2h.
- Predicción de variables de superficie en 1.116 estaciones METAR europeas (6 variables meteorológicas) a t+2h.
- Condicionamiento por cobertura del suelo y orografía (ESA WorldCover 2021, 7 canales + 6 canales estáticos).
- Muestreo generativo con Rectified Flow y ODE de 20 pasos; soporta generación de miembros de ensamble (el ejemplo usa 1 miembro).
- Capacidad de rollout autorregresivo hasta +24h (demostrado en el episodio Cévenol del 12–13 de marzo de 2022).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Pronóstico operativo regional de precipitación convectiva: el modelo predice reflectividad de radar a +18h y +24h con CSI20 de 0,84 y 0,37 respectivamente en el episodio Cévenol, lo que lo hace adecuado para sistemas de alerta temprana de lluvias intensas en el sur de Europa.
- Predicción de fenómenos severos en cuencas mediterráneas: el rollout paneuropeo de 9 teselas con stride 384 cubre toda Europa en una sola pasada, permitiendo monitorizar episodios tipo Cévenol con resolución de 5,5 km.
- Asimilación y downscaling de reanálisis CERRA: al predecir 57 canales 3D de CERRA, puede usarse para generar campos atmosféricos coherentes espacial y temporalmente a partir de estados iniciales.
- Generación sintética de escenas de satélite y radar para entrenamiento de otros modelos: las 11 bandas de Meteosat y la reflectividad OPERA generadas a t+2h sirven como datos aumentados para modelos de nowcasting.
- Verificación y benchmarking de modelos meteorológicos de IA: los checkpoints publicados con métricas de validación (CERRA 3D, SatWeave, OPERA) permiten comparar frente a modelos como Pangu-Weather, GraphCast o FourCastNet en el dominio europeo.
- Integración en pipelines de predicción por conjuntos: el muestreo por Rectified Flow con ODE permite generar múltiples miembros variando la semilla, útil para predicción probabilística de precipitación.
- Investigación en modelos generativos geoespaciales: la combinación de DiT 3D, Axial RoPE y condicionamiento por cobertura del suelo es un caso de estudio para aplicar difusión a datos científicos multimodales.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card para los checkpoints disponibles:

| Checkpoint | Tesela | Época | Val CERRA 3D | Val SatWeave | Val OPERA Radar | +18h Cévenol CSI20 | +24h Cévenol CSI20 |
|---|---|---|---|---|---|---|---|
| `jit3d_W1024_D12_LC_512_ep16_best.pt` | 512×512 | 16 | 0,0132 | 0,0197 | 0,0463 | — | — |
| `jit3d_W1024_D12_LC_512_ep10_best.pt` | 512×512 | 10 | 0,0135 | 0,0192 | 0,0465 | 0,84 (CSI35=0,22) | 0,37 |
| `jit3d_W1024_D12_LC_256_ep31_last.pt` | 256×256 | 31 | 0,0138 | 0,0198 | 0,0459 | 0,77 (CSI35=0,16) | 0,20 |
| `jit3d_W1024_D12_LC_256_ep18_best.pt` | 256×256 | 18 | 0,0140 | 0,0198 | 0,0433 | 0,67 (CSI35=0,16) | 0,18 |

En el rollout paneuropeo completo (2022-03-12 18:00 → 03-13 18:00 UTC, 9 teselas, stride 384, ODE de 20 pasos, 1 miembro, 1069×1069) con el checkpoint `512 ep10_best.pt`:
- Pico a +18h: CSI20 = 0,84, CSI35 = 0,22, 51,9 dBZ predicho frente a 52,4 dBZ observado.
- A +24h: CSI20 = 0,37, 4,1× superior al checkpoint de 128×128 (0,09) y casi 2× superior al de 256×256 (0,20).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 29,5 GB e incluye varios checkpoints con `model`, `ema`, `optimizer` y `args`; el checkpoint individual de 175,78 M de parámetros en fp32 ocupa aproximadamente 0,7 GB, pero el estado de inferencia a 512×512 con 8.192 tokens y atención 3D requiere VRAM adicional no cuantificada en la información disponible.
- GPU recomendadas: no disponible. Dado el tamaño del modelo (175,78 M) y la resolución de tesela 512×512, es plausible que quepa en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB) para inferencia a una tesela, pero no se confirma en la información proporcionada.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: el código de entrenamiento e inferencia está en el repositorio de GitHub `meteolibre-dev/regionalflash`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión meteorológica).
- Latencia y throughput: no disponible. El ejemplo de rollout usa ODE de 20 pasos y 9 teselas para cubrir Europa, pero no se publican tiempos por paso ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / dominio | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegionalFlash | DiT 3D, Rectified Flow | 5,5 km, Europa (1069×1069) | CERRA 3D, satélite, radar, METAR | Apache 2.0 | Pesos y código abiertos |
| Pangu-Weather | Transformer 3D | 0,25°, global | Reanálisis ERA5 | No disponible en la información | Pesos no abiertos (referencia) |
| GraphCast | GNN | 0,25°, global | Reanálisis ERA5 | No disponible en la información | Código y pesos abiertos (referencia) |
| FourCastNet | Fourier Neural Operator | 0,25°, global | Reanálisis ERA5 | No disponible en la información | Pesos abiertos (referencia) |

Nota: la comparativa con Pangu-Weather, GraphCast y FourCastNet se ofrece como referencia de categoría; no se dispone en la información proporcionada de métricas comparativas directas entre RegionalFlash y esos modelos. RegionalFlash se distingue por su dominio regional europeo de alta resolución (5,5 km) y por integrar satélite, radar y METAR junto con reanálisis 3D, mientras que los modelos citados operan a escala global y solo sobre reanálisis.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datos 2018–2022 de Europa, el rendimiento fuera de ese periodo y dominio no está garantizado.
- Riesgo de alucinación: como modelo generativo por difusión, puede producir estructuras meteorológicas plausibles pero no observadas; el CSI20 a +24h cae a 0,37, lo que indica degradación notable más allá de +18h.
- Limitaciones de contexto o idioma: no aplica idioma (modelo meteorológico). La ventana temporal de pronóstico demostrada llega a +24h; no se documenta soporte para horizontes mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el modelo requiere datos de entrada de cuatro fuentes (CERRA, SatWeave, OPERA, METAR) y condicionamiento estático (orografía, cobertura del suelo) para funcionar; el rollout paneuropeo necesita 9 teselas solapadas con stride 384. Los checkpoints incluyen optimizer y args, por lo que el tamaño del repo (29,5 GB) es mayor que el de los pesos de inferencia. No se documentan tiempos de inferencia ni requisitos de VRAM verificados.

## Enlaces

- Hugging Face: https://huggingface.co/meteolibre-dev/regionalflash
- Dataset: https://huggingface.co/datasets/meteolibre-dev/regionalflash
- Código (GitHub): https://github.com/meteolibre-dev/regionalflash
