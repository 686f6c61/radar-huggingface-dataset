# Lucasgitguy-co/forma3d-tiny

## Resumen

Forma3D-Tiny v0.2 es un modelo experimental de imagen a 3D desarrollado por Lucasgitguy-co, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo compacto que genera nubes de Gaussianas 3D (Gaussian splatting) a partir de una imagen ortorráfica de un objeto centrado sobre fondo negro. Con solo 306.321 parámetros y una rejilla de 16³, es un baseline de investigación deliberadamente pequeño, no un modelo de propósito general para foto-a-3D.

El modelo se obtiene mediante post-entrenamiento a partir del checkpoint de demostración sintética de Image3D Student (Lucasgitguy-co/image3d-student). El autor lo describe explícitamente como un prototipo de investigación con reconstrucción proxy gruesa: no emplea destilación de profesores como Idol, Hunyuan, InstantMesh o Hi3D, y no ha sido entrenado con fotografías naturales. Los datos de entrenamiento provienen únicamente de subconjuntos de Objaverse (CC0) y scenario-labs/3d-collection (CC-BY-4.0).

Su relevancia es acotada pero clara: sirve como referencia reproducible para estudiar supervisión mediante mallas proxy y Gaussianas isotrópicas en un régimen de parámetros muy reducido, con scripts de reproducción, calibración y evaluación incluidos en el repositorio. El checkpoint seleccionado corresponde al paso 4800 de una ejecución de 5000 pasos. La fecha de creación del repositorio es noviembre de 2026 y la última actualización, diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de imagen a Gaussianas 3D (image-to-Gaussian); rejilla de 16³; detalles internos de la red no disponibles |
| Parametros totales | 306.321 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (model.pt); salida en PLY de Gaussianas |

## Arquitectura y entrenamiento

La arquitectura interna no está detallada en la información disponible más allá de que se trata de un modelo de imagen a Gaussianas con una rejilla de 16³ y 306.321 parámetros. El pipeline de datos descrito por el autor consiste en centrar y escalar uniformemente los objetos originales a un cubo de anchura 0,9, muestrear su superficie y convertirla en objetivos proxy de Gaussianas isotrópicas. Las imágenes ortorráficas se renderizan a partir de esas mismas nubes proxy, de modo que la supervisión es sintética y coherente con la salida esperada.

El entrenamiento parte del checkpoint de demostración sintética de Image3D Student y se post-entrena durante 5000 pasos, seleccionando el checkpoint del paso 4800. Se emplean únicamente los datasets allenai/objaverse (subconjunto CC0) y scenario-labs/3d-collection (CC-BY-4.0), con procedencia por activo en ATTRIBUTIONS.json. Las entradas fuente y todas las vistas de un mismo objeto permanecen en el mismo grupo, y se reserva una partición de test del 15 % excluida del entrenamiento y de la selección de checkpoint. No hay destilación de profesores ni entrenamiento con fotografías naturales, MultiScan, 3D-Front, Show3D o splats de escena de Voxel51.

## Capacidades

- Generación de nubes de Gaussianas 3D (formato PLY) a partir de una única imagen ortorráfica de un objeto centrado sobre fondo negro.
- Reconstrucción proxy gruesa de ocupación y geometría a resolución de rejilla 16³.
- Inferencia en CPU y en MPS (Apple Silicon); el soporte CUDA está implementado pero no fue probado en el equipo Mac usado para preparar los scripts.
- Comandos de generación (`image3d generate`) y previsualización (`image3d preview`) incluidos en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni procesamiento de lenguaje.

## Casos de uso

- Investigación sobre supervisión con mallas proxy: el modelo permite estudiar cómo la supervisión mediante Gaussianas isotrópicas derivadas de superficie afecta a la reconstrucción, con un coste computacional mínimo y scripts de reproducción incluidos.
- Baseline de referencia en experimentos de imagen a 3D: al tener 306.321 parámetros y una rejilla de 16³, sirve como punto de comparación de bajo coste frente a modelos mayores en estudios de ablación.
- Docencia y formación: su tamaño reducido y la posibilidad de ejecutarlo en CPU o MPS lo hacen adecuado para demostrar el pipeline completo de datos sintéticos, entrenamiento y evaluación en un portátil.
- Pruebas de integración de herramientas: los comandos `image3d generate` y `image3d preview` permiten validar flujos de generación de PLY y renderizado de previsualización en entornos de CI sin GPU dedicada.
- Evaluación de calibración y reproducibilidad: el repositorio incluye `calibration/README.md`, `training/`, `COMMANDS.md` y `evaluation.json`, lo que facilita replicar métricas de pérdida e IoU de ocupación sobre la partición de test.
- Prototipado de visualización de objetos sintéticos: para activos ya centrados y escalados a un cubo de 0,9 sobre fondo negro, el modelo produce una nube de Gaussianas previsualizable, útil en demos internas de investigación.

## Benchmarks y rendimiento

| Metrica | Base | Post-entrenado |
|---|---|---|
| Pérdida de test | 0,842823 | 0,584055 |
| IoU de ocupación | 0,272567 | 0,307005 |

Evaluación sobre 14 objetos de test independientes y 60 vistas. El autor advierte que estas métricas miden reconstrucción proxy gruesa sobre la distribución de datos renderizados y no demuestran fotorrealismo, mallas watertight, calidad de producción ni fidelidad de textura.

## Requisitos de hardware

- VRAM estimada: no disponible; con 306.321 parámetros el modelo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor validó la ejecución en MPS (Apple Silicon) y en CPU.
- Cabe en GPU consumer: sí, por tamaño; no se detallan modelos concretos.
- Opciones de despliegue: scripts propios del repositorio (`setup-mac.sh`, comando `image3d`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forma3D-Tiny v0.2 | 306.321 | No aplica | Pérdida test 0,584055; IoU 0,307005 | Apache-2.0 | Hugging Face |
| Image3D Student (modelo base) | No disponible | No aplica | Pérdida base 0,842823; IoU 0,272567 | No disponible | Hugging Face |
| Idol, Hunyuan, InstantMesh, Hi3D | No disponible | No aplica | No disponible | No disponible | No disponible |

El autor menciona explícitamente Idol, Hunyuan, InstantMesh y Hi3D como modelos de los que no se destiló, pero no proporciona datos comparativos de rendimiento frente a ellos.

## Limitaciones y advertencias

- Modelo de investigación grueso: el propio autor lo califica de baseline coarse, no de modelo general de foto-a-3D.
- Distribución de entrada restringida: solo funciona de forma verificada con objetos centrados sobre fondo negro, con el encuadre del entrenamiento; las fotografías naturales quedan fuera de la distribución validada.
- Salida en PLY de Gaussianas, no malla triangular; no produce mallas watertight ni texturas fieles.
- Métricas limitadas: la evaluación se basa en 14 objetos y 60 vistas de test, insuficiente para conclusiones de calidad general.
- Posibles duplicados cercanos en los datos pese a la agrupación por fuente y la deduplicación exacta por bytes.
- Licencia Apache-2.0 para código y pesos, pero las licencias de datasets y activos individuales son independientes; deben conservarse ATTRIBUTIONS.json y consultarse DATASETS.md. La licencia no concede derechos sobre marcas ni imágenes de terceros.
- Soporte CUDA implementado pero no probado; el autor solo validó MPS y CPU.
- No apto para producción sin validación adicional: no hay datos de latencia, throughput ni robustez fuera de la distribución sintética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny
- Modelo base: https://huggingface.co/Lucasgitguy-co/image3d-student
- Colección de modelos 3D: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset Objaverse: https://huggingface.co/datasets/allenai/objaverse
- Dataset 3d-collection: https://huggingface.co/datasets/scenario-labs/3d-collection
