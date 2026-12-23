# Algorineko/ROAR-WAM

## Resumen

ROAR-WAM (Route Once, Act Reactively for Continual World-Action Learning) es un framework de aprendizaje continuo sin repetición de datos (replay-free) y sin identificador de tarea (task-ID-free) para World-Action Models (WAMs) aplicados a robótica. Lo desarrolla el usuario Algorineko y se publica como una colección de bancos de adaptadores LoRA y routers causales que se acoplan sobre modelos base congelados (Fast-WAM y OpenWAM) sin modificar sus pesos.

El repositorio no contiene un modelo de lenguaje generativo, sino artefactos de adaptación por etapas: cada etapa continua añade un par LoRA de rango 16 con doble rama (`q, k, v, o` en los DiT de World y Action, 39,3 MB en BF16 por etapa) junto con estadísticas de momentos causales de anclaje en el frame 0 (`D = 256`). En inferencia, el enrutado Modality-Block MALS filtra las habilidades elegibles, Candidate-LDA agrupa covarianzas solo sobre candidatos aceptados y Episode-Initial Locking (EpInit) fija un único conmutador de peso unitario en `t = 0`, de modo que las observaciones en vivo gobiernan cada chunk de acción reactiva.

Es relevante porque aborda dos problemas clásicos del aprendizaje continuo en robótica: la deriva catastrófica al añadir tareas y la dependencia de etiquetas de tarea en tiempo de ejecución. El repo ocupa 2,1 GB e incluye cinco paquetes de adaptadores con resultados de bucle cerrado sobre LIBERO-90, LIBERO-Plus y RoboTwin 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de rango 16 de doble rama sobre DiT (World y Action) de modelos base WAM congelados; router causal basado en momentos (CausalMomentSupport, routing_version=2) |
| Parametros totales | No disponible (depende del backbone congelado; cada etapa LoRA pesa 39,3 MB en BF16) |
| Parametros activos | No disponible (no es MoE; el enrutado selecciona una etapa LoRA por episodio) |
| Longitud de contexto | No disponible (modelo de robótica basado en chunks de acción, no de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrada multimodal: escena, muñeca, texto y propiocepción; el componente de texto aporta 48 de las 256 dimensiones del anclaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`bank.pt` con diccionario de cinco claves: `adapters`, `cmals_payload`, `anchor_config`, `orthogonal_states`, `report`) y `stage_manifest.json` |

## Arquitectura y entrenamiento

ROAR-WAM se construye sobre backbones World-Action Model congelados: Fast-WAM (`yuanty/fastwam`) y OpenWAM (`OpenWAM/OpenWAM-Alpha-Sim-LIBERO` y `OpenWAM/OpenWAM-Alpha-Sim-RoboTwin-Clean2Random`). Cada etapa de aprendizaje continuo añade un par LoRA independiente de rango 16 con `alpha=16.0` y alcance `joint-qkvo`, es decir, adapta las proyecciones `q`, `k`, `v` y `o` tanto en el DiT del modelo del mundo como en el del modelo de acción. Los pesos base permanecen congelados, lo que evita el olvido catastrófico por sobrescritura de parámetros.

El mecanismo de enrutado se apoya en un anclaje causal de frame 0 con proyección semi-ortogonal libre de datos (`D = 256`, semilla 2027) que descompone la representación en 128 dimensiones de escena, 64 de cámara de muñeca, 48 de texto y 16 de propiocepción. Sobre esas estadísticas se almacenan medias, covarianzas, precisiones y umbrales de Mahalanobis (`tau_k = 563.2`) por etapa. En inferencia, Modality-Block MALS descarta etapas no elegibles, Candidate-LDA recalcula la covarianza únicamente con los candidatos aceptados y EpInit bloquea la selección en `t = 0`; si ninguna etapa cumple el umbral, se devuelve exactamente la ejecución del modelo base congelado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico por chunks de acción reactivos en bucle cerrado, con observaciones en vivo que actualizan cada chunk tras el bloqueo inicial de episodio.
- Aprendizaje continuo sin repetición de datos: incorporación de nuevas tareas o dominios añadiendo etapas LoRA sin almacenar episodios previos.
- Enrutado sin identificador de tarea: selección automática de la habilidad o etapa aplicable a partir de la observación, sin etiqueta explícita de tarea.
- Adaptación multimodal con fusión de escena, cámara de muñeca, instrucción textual y propiocepción en el anclaje causal.
- Generalización fuera de distribución: paquetes específicos para perturbaciones cross-suite (LIBERO-Plus) y para tareas bimanuales de 14 grados de libertad (RoboTwin 2.0).
- Retención de habilidades previas verificada con métricas de clean retention y tasas de falsos aceptados (`0/2.000` FA en LIBERO-40 para Fast-WAM/LIBERO-Stream30).
- No se documentan capacidades de generación de texto libre, visión general, tool calling ni razonamiento multi-paso fuera del bucle de control robótico.

## Casos de uso

- Manipulación robótica en simulación LIBERO: el paquete `Fast-WAM/LIBERO-Stream30/` permite ejecutar 30 etapas continuas sobre LIBERO-90 con un 55,2 % de tasa de éxito agregada y sin deriva entre prefijos (`0,0 pp` de `K=10` a `K=30`), adecuado para evaluar políticas que deben acumular habilidades sin reentrenar el backbone.
- Despliegue en entornos con perturbaciones: `Fast-WAM/LIBERO-Plus/` alcanza un 74,3 % en condiciones perturbadas, 26,7 puntos por encima de Seq-LoRA, lo que lo hace útil para robots que operan con cambios de iluminación, texturas o posiciones de objetos.
- Tareas bimanuales de alta dimensionalidad: `OpenWAM/RoboTwin-2.0/` cubre 8 tareas bimanuales de 14 DoF con un 74,5 % en modo aleatorizado y un 96,3 % de retención en modo limpio, aplicable a escenarios de ensamblaje con dos brazos.
- Actualización incremental de flotas: al añadir una etapa LoRA de 39,3 MB en lugar de reentrenar el modelo completo, se puede distribuir una nueva habilidad a robots ya desplegados manteniendo las anteriores.
- Enrutado automático en producción: el router causal basado en Mahalanobis selecciona la etapa sin que el operador deba indicar la tarea, lo que simplifica la integración en celdas de trabajo con instrucciones en lenguaje natural.
- Evaluación de investigación en aprendizaje continuo: los manifiestos (`stage_manifest.json`, `release_manifest.json`, `SHA256SUMS`) permiten reproducir exactamente el orden de etapas y verificar la integridad de los bancos para experimentos comparativos.
- Control reactivo con retorno seguro al base: cuando ninguna etapa supera el umbral de Mahalanobis, el sistema ejecuta el modelo base congelado, lo que sirve como mecanismo de degradación controlada ante entradas fuera de distribución.

## Benchmarks y rendimiento

| Paquete | Backbone | Benchmark / etapas | Resultado en bucle cerrado |
|---|---|---|---|
| `Fast-WAM/LIBERO-Stream30/` | Fast-WAM | LIBERO-90 Stream-30 (`K=30`, semilla 42; prefijos `K=5/10/20`) + router de paráfrasis `M=5` | 55,2 % SR All-30; 0,0 pp de deriva de prefijo (`K=10->30`); 97,85 % en LIBERO-40 oficial (`0/2.000` FA) |
| `Fast-WAM/LIBERO-Plus/` | Fast-WAM | 5 etapas OOD cross-suite (semilla 42) | 74,3 % perturbado (+26,7 pp frente a Seq-LoRA); 99,4 % Clean-Un (`0` FA) |
| `OpenWAM/LIBERO-Stream5/` | OpenWAM-Alpha-Sim-LIBERO | LIBERO-90 Stream-5 (`K=5`, semilla 42) | 75,3 % Stream-5 (media de 3 semillas); 99,0 % LIBERO-40 (`0/200` FA) |
| `OpenWAM/LIBERO-Plus/` | OpenWAM-Alpha-Sim-LIBERO | 5 etapas OOD cross-suite (semilla 42) | 90,5 % perturbado (+8,6 pp frente a Frozen); 100,0 % de retención limpia |
| `OpenWAM/RoboTwin-2.0/` | OpenWAM-Alpha-Sim-RoboTwin-Clean2Random | 8 tareas bimanuales de 14 DoF (`Clean -> Randomized`, semilla 42) | 74,5 % aleatorizado (+26,0 pp frente a Frozen); 96,3 % de retención Clean-8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del backbone congelado (Fast-WAM u OpenWAM) más 39,3 MB por etapa LoRA en BF16 y el estado del router (`D = 256`). El repo completo ocupa 2,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo se distribuye en PyTorch y no se documentan requisitos de GPU concretos.
- Cabe en GPU de consumo: no disponible; no se especifica si los backbones Fast-WAM u OpenWAM caben en tarjetas como RTX 4090.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y `torch.load` sobre `bank.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de control robótico.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo por chunk de acción ni de frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ROAR-WAM | Adaptadores LoRA + router causal sobre WAM congelado | No disponible (39,3 MB BF16 por etapa) | No disponible | 55,2 % LIBERO-90 Stream-30; 74,3 % LIBERO-Plus perturbado; 74,5 % RoboTwin aleatorizado | Apache-2.0 | Hugging Face (`Algorineko/ROAR-WAM`) |
| Fast-WAM | World-Action Model base | No disponible | No disponible | Usado como backbone congelado | No disponible | Hugging Face (`yuanty/fastwam`) |
| OpenWAM-Alpha-Sim-LIBERO | World-Action Model base | No disponible | No disponible | Usado como backbone congelado | No disponible | Hugging Face (`OpenWAM/OpenWAM-Alpha-Sim-LIBERO`) |
| Seq-LoRA | Estrategia de adaptación secuencial | No disponible | No disponible | Referencia comparativa: 26,7 pp por debajo de ROAR-WAM en LIBERO-Plus perturbado | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio contiene únicamente adaptadores y routers; requiere descargar por separado los backbones congelados (Fast-WAM u OpenWAM) desde sus repositorios oficiales para poder ejecutarse.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de las distribuciones de entrenamiento más allá de los benchmarks OOD reportados.
- El enrutado depende de umbrales de Mahalanobis fijados por etapa (`tau_k = 563.2`) y de una proyección semi-ortogonal con semilla concreta (2027); cambios en la configuración de proyección o en el backbone invalidan el router.
- La licencia Apache-2.0 cubre los artefactos de ROAR-WAM, pero las condiciones de uso comercial de los backbones Fast-WAM y OpenWAM deben verificarse en sus respectivas fichas.
- El número de descargas y de likes es cero y la fecha de creación es 2026-12-23, por lo que no hay evidencia de adopción ni de validación independiente por parte de la comunidad.
- No se publican requisitos de hardware, latencias ni curvas de escalado, lo que dificulta estimar el coste de despliegue en producción.
- Los resultados reportados corresponden a simuladores (LIBERO, RoboTwin); no se proporcionan datos de transferencia a robots físicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Algorineko/ROAR-WAM
- Backbone Fast-WAM: https://huggingface.co/yuanty/fastwam
- Backbone OpenWAM (LIBERO): https://huggingface.co/OpenWAM/OpenWAM-Alpha-Sim-LIBERO
- Backbone OpenWAM (RoboTwin 2.0): https://huggingface.co/OpenWAM/OpenWAM-Alpha-Sim-RoboTwin-Clean2Random
- Inventario de etapas: `INVENTORY.md` (dentro del repositorio)
- Manifiesto de release: `release_manifest.json` (dentro del repositorio)
- Sumas de verificación: `SHA256SUMS` (dentro del repositorio)
