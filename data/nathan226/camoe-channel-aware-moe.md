# Nathan226/camoe-channel-aware-moe

## Resumen

CAMoE (Channel-Aware Mixture-of-Experts) es un conjunto de tres checkpoints de investigación publicados por Nathan226 (Kaboré, W. N.) que implementan un mecanismo de enrutamiento en un modelo de mezcla de expertos condicionado por la calidad del canal inalámbrico. El router lee un escalar de calidad de canal antes de decidir si recurre a un experto remoto (con coste de comunicación) o a un experto local más barato, un planteamiento orientado a escenarios de AI-RAN y computación en el borde. El modelo no es un modelo de lenguaje: es un extractor de características de ~6.000 parámetros entrenado sobre una tarea sintética de cuatro clústeres gaussianos con separación XOR.

La relevancia del repositorio es metodológica más que práctica: los tres brazos del experimento (`channel`, `blind` y `decoy`) comparten arquitectura y capacidad, de modo que la comparación aísla el efecto de la *información* de canal frente al de una entrada adicional cualquiera. El contraste principal, `channel − decoy`, se pre-registró sobre 60 semillas y arroja +3,699 puntos con IC del 95 % [+2,163, +5,210] y p < 0,0001, lo que respalda la superioridad estadística del enrutamiento consciente del canal, aunque el límite inferior del intervalo no alcanza el efecto mínimo de interés fijado de antemano (3,0 puntos).

Los pesos publicados son checkpoints de una sola semilla (seed 0) y demuestran el mecanismo sobre un problema de juguete; no constituyen un modelo preentrenado listo para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con router condicionado por calidad de canal |
| Parámetros totales | 6.031 (`channel` y `decoy`); 5.999 (`blind`) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo de extracción de características, no secuencial) |
| Tipos de cuantización | No disponible (pesos PyTorch en punto flotante estándar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, diccionario con `state_dict` y `arm_kwargs`) |

## Arquitectura y entrenamiento

CAMoE es una mezcla de expertos de pequeña escala en la que el router recibe, además de las características de entrada, un escalar de calidad de canal inalámbrico (`c` en el rango 0 a 1). En función de ese valor, el router decide si activa un experto remoto —con un coste de comunicación asociado— o si recurre a un experto local de menor coste. Los tres checkpoints publicados comparten la misma arquitectura y capacidad: `channel` ve las características más la calidad de canal real; `decoy` ve las características más un escalar de ruido uniforme (control de capacidad equivalente); `blind` ve únicamente las características.

El entrenamiento se realiza sobre un conjunto de datos sintético por construcción: cuatro clústeres gaussianos con una partición XOR, una calidad de canal escalar muestreada de forma uniforme y un modelo de coste analítico. No hay enlace de radio real, ni tráfico real, ni modelo de lenguaje implicado. El protocolo experimental se pre-registró sobre 60 semillas antes de la primera extracción, y el entrenamiento es determinista en la semilla 0: dos ejecuciones producen métricas y pesos idénticos. La reproducibilidad se verifica mediante el hash SHA-256 de los bytes de los tensores del `state_dict` en orden de clave ordenado (`weights_sha256_16`), no mediante el hash del fichero completo, que incrusta una marca temporal.

## Capacidades

- Extracción de características sobre datos tabulares sintéticos de cuatro clústeres gaussianos con partición XOR.
- Enrutamiento condicionado por un escalar de calidad de canal inalámbrico, con decisión entre experto remoto y experto local.
- Cuantificación del coste de comunicación asociado al enrutamiento remoto (salida `comm_cost`).
- Control experimental de capacidad equivalente mediante el brazo `decoy` (escalar de ruido uniforme).
- Modo de evaluación determinista con pesos reproducibles a partir de la semilla 0.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Validación de mecanismos de enrutamiento consciente del canal en investigación de AI-RAN: el modelo permite comprobar, sobre un problema de juguete controlado, si la información de calidad de canal mejora la decisión de enrutamiento frente a un control de capacidad equivalente (`decoy`) y frente a un router ciego (`blind`).
- Reproducción de experimentos pre-registrados: los checkpoints y el código asociado permiten replicar el contraste `channel − decoy` con 60 semillas y verificar los intervalos de confianza publicados.
- Estudio de compromisos entre precisión y coste de comunicación: la salida `comm_cost` permite analizar cómo varía el coste de enrutamiento remoto al variar la calidad de canal, con una tasa de enrutamiento remoto que pasa de 0,0 a 0,716 cuando `c` va de 0 a 1 en el brazo `channel`.
- Docencia y formación en mezclas de expertos: el tamaño reducido (~6.000 parámetros) y la naturaleza sintética del problema facilitan explicar el funcionamiento de un router condicionado por una señal externa sin requerir infraestructura de entrenamiento.
- Diseño de controles experimentales: el brazo `decoy` sirve como plantilla metodológica para separar el efecto de la información de canal del efecto de disponer de una entrada adicional cualquiera.
- Verificación de reproducibilidad de pesos: los hashes `weights_sha256_16` permiten comprobar que una ejecución de entrenamiento produce exactamente los mismos tensores que los checkpoints publicados.
- Prototipado de políticas de descarga en el borde: el mecanismo de decisión remoto/local puede servir como referencia conceptual para diseñar políticas de offloading en escenarios de computación en el borde con conectividad variable.

## Benchmarks y rendimiento

| Checkpoint | Parámetros | Precisión | Coste de comunicación | SHA-256 de pesos (16 hex) |
|---|---:|---:|---:|---|
| `camoe_channel_seed0.pt` | 6.031 | 0,8263 | 0,0574 | `85a871bdbc1ea96f` |
| `camoe_blind_seed0.pt` | 5.999 | 0,7688 | 0,1023 | `900ef4f482a7f781` |
| `camoe_decoy_seed0.pt` | 6.031 | 0,7391 | 0,0047 | `1727d36d652f2185` |

Contrastes pre-registrados sobre 60 semillas (distribución, no propiedad de estos ficheros de una sola semilla):

| Contraste | Puntos | IC del 95 % | p |
|---|---:|---|---:|
| channel − decoy | +3,699 | [+2,163, +5,210] | < 0,0001 |
| channel − const | +2,82 | [+1,38, +4,30] | 0,0004 |
| channel − blind | +2,80 | [+0,46, +5,02] | 0,0194 |
| decoy − blind | −0,90 | [−3,15, +1,17] | 0,42 |

Coste de enrutamiento: −0,0139, IC del 95 % [−0,0289, +0,0003], p = 0,075 (el intervalo contiene cero).

Correlación del enrutamiento con la calidad de canal: +0,872 para `channel` y exactamente 0,000 para `decoy`, `const` y `blind`. En la semilla 0, la tasa de enrutamiento remoto en `channel` pasa de 0,0 a 0,716 al variar `c` de 0 a 1 (correlación +0,978); `blind` se mantiene plana en 0,1975 y `decoy` en 0,0113.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (~6.000 parámetros en punto flotante de 32 bits), más el espacio de activaciones del lote de entrada.
- GPU recomendadas: no se requiere GPU; el modelo funciona en CPU sin problemas. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada y no aporta ventaja apreciable.
- Cabe en cualquier GPU consumer y en CPU; también en entornos sin acelerador.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y el paquete `camoe` instalado desde PyPI (`pip install camoe`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de extracción de características de este tamaño.
- Latencia y throughput estimados: no disponibles; el tamaño del modelo hace que la latencia esté dominada por la sobrecarga de Python y la carga del checkpoint, no por el cómputo.

## Comparativa con modelos similares

No disponible. CAMoE es un artefacto de investigación sobre una tarea sintética de juguete y no tiene equivalentes públicos comparables en la misma categoría (MoE condicionado por calidad de canal inalámbrico sobre datos sintéticos). Los brazos `channel`, `blind` y `decoy` del propio repositorio actúan como controles internos de capacidad equivalente.

## Limitaciones y advertencias

- Los datos son sintéticos por construcción: cuatro clústeres gaussianos con partición XOR, calidad de canal uniforme y modelo de coste analítico. No hay enlace de radio real, ni tráfico real, ni modelo de lenguaje.
- No es un modelo preentrenado para despliegue: demuestra un mecanismo sobre una tarea de juguete.
- Los checkpoints publicados corresponden a una sola semilla (seed 0); las tablas de contrastes describen la distribución sobre 60 semillas, no una propiedad de estos ficheros concretos.
- El contraste principal `channel − decoy` supera el efecto mínimo de interés fijado (3,0 puntos) en la estimación puntual, pero el límite inferior del intervalo (+2,163) no lo alcanza: la relevancia práctica está estimada, no establecida.
- El efecto sobre el coste de enrutamiento (−0,0139) tiene un intervalo de confianza que contiene cero (p = 0,075), por lo que no se puede afirmar una reducción de coste estadísticamente significativa.
- El hash del fichero completo (`sha256_16` en `manifest.json`) incrusta una marca temporal y cambia en cada ejecución; no sirve como comprobación de reproducibilidad. Solo el hash de los tensores (`weights_sha256_16`) es válido para ese fin.
- Licencia MIT: permite uso comercial, pero el modelo no tiene aplicación práctica fuera de la investigación y la validación metodológica.
- No dispone de soporte multilingüe, de generación de texto ni de ninguna capacidad de lenguaje natural; no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Nathan226/camoe-channel-aware-moe
- Repositorio GitHub: https://github.com/kabNath/Camoe
- Paquete PyPI: `camoe` (`pip install camoe`)
- Cita: Kaboré, W. N. *CAMoE — Channel-Aware Mixture-of-Experts.* 2026. https://github.com/kabNath/Camoe
