# IkariShinji/GraspPanda

## Resumen

GraspPanda es un repositorio de pesos entrenados para el toolbox y benchmark de grasping robótico GraspPanda, desarrollado por el usuario IkariShinji (Dr-SCV). No es un modelo de lenguaje, sino una colección de checkpoints de detección de agarre (grasp detection) sobre nubes de puntos 3D, orientados a robótica de manipulación. El repositorio agrupa tanto checkpoints entrenados con el propio pipeline de GraspPanda (`library/`) como reproducciones de métodos publicados por terceros (`reproductions/`), todos evaluados sobre el dataset GraspNet-1Billion.

El modelo resuelve el problema de predecir poses de agarre válidas para pinzas paralelas a partir de observaciones 3D (nubes de puntos de cámaras como RealSense o Kinect). Es relevante porque unifica en un único repositorio y formato de checkpoint múltiples métodos de referencia (GSNet, ZeroGrasp, GIGA, EconomicGrasp, FineGrasp, HGGD, entre otros), facilitando la comparación reproducible con protocolos y configuraciones idénticas.

El repositorio ocupa 3,4 GB y contiene checkpoints en formato PyTorch (`.pth`, `.pt`, `.ckpt`, `.tar`). Cada carpeta tiene su propia licencia; solo los archivos GIGA, EquiGIGA y EquiIGD permiten uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de deteccion de agarre sobre nubes de puntos 3D (PointNet2, SUnet14, ResNet34, transformer, entre otras segun el metodo) |
| Parametros totales | no disponible (varia por checkpoint; el repo completo pesa 3,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | other, per-folder (cada carpeta con su licencia; solo GIGA, EquiGIGA y EquiIGD permiten uso comercial) |
| Formato de pesos | PyTorch (`.pth`, `.pt`, `.ckpt`, `.tar`); los checkpoints de `library/` se cargan con su config sin conversion |

## Arquitectura y entrenamiento

Los checkpoints de `library/` corresponden a métodos de detección de agarre entrenados con el comando `grasppanda train` y la configuración indicada en cada fila de la tabla del model card. Las arquitecturas varían según el método: `graspnet_baseline` usa PointNet2, `gsnet`, `economicgrasp` y `finegrasp` usan SUnet14, `hggd` usa ResNet34 (r34w8), y `scale_balanced_grasp` usa PointNet2 con transformer. Todos se entrenan sobre GraspNet-1Billion con cámaras RealSense o Kinect, con 10 a 18 épocas según el método.

La carpeta `reproductions/` contiene checkpoints reentrenados ejecutando la implementación oficial de cada método (o una implementación de terceros en el caso de GSNet, que no tiene implementación oficial pública). Los datos de entrenamiento incluyen GraspNet-1Billion (RealSense) y, para GIGA, el dataset GIGA-training-data empaquetado y en pila. Los archivos de GSNet, ZeroGrasp, Diffusion-Suction, CROG y GraspSAM no almacenan estado de optimizador, scheduler ni bucle de entrenamiento; sus tensores de parámetros son idénticos a los de los checkpoints evaluados.

## Capacidades

- Detección de poses de agarre (grasp detection) para pinzas paralelas a partir de nubes de puntos 3D.
- Evaluación sobre el protocolo `graspnet1b-sv-v1` de GraspNet-1Billion (90 escenas, 23.040 frames por cámara).
- Soporte de filtro de colisión configurable (off/on) en la evaluación.
- Reproducción de métodos de referencia: GSNet, ZeroGrasp, GIGA, EconomicGrasp, FineGrasp, HGGD, Scale-Balanced Grasp, GraspNet baseline.
- Capacidad de eliminación de clutter (GIGA) y segmentación de instancias (ZeroGrasp con máscaras ground-truth).
- Ejecución de demo sobre escena sintética sin dataset (`grasppanda demo <config> --weights <file> --example`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, tool calling ni multilingüismo.

## Casos de uso

- **Manipulación robótica en almacén**: el modelo predice poses de agarre válidas sobre objetos en nubes de puntos capturadas por cámaras RealSense o Kinect, permitiendo a un brazo robóticoplanificar agarres en tiempo real. Métodos como EconomicGrasp o FineGrasp alcanzan AP de 69-72% en test seen con filtro de colisión activo.
- **Benchmarking reproducible de investigación**: el repositorio unifica checkpoints de múltiples métodos bajo el mismo protocolo (`graspnet1b-sv-v1`) y configuración, permitiendo comparar GSNet, ZeroGrasp, GIGA y otros en condiciones idénticas sin reentrenar.
- **Eliminación de clutter en escenas apiladas**: los checkpoints GIGA (`giga_packed.pt`, `giga_pile.pt`) están entrenados para escenas empaquetadas y en pila, con GSR/DR de 77,3/78,2 en packed y 66,3/49,7 en pile, útiles en tareas de desapilado y bin picking.
- **Integración en pipelines de robótica con PyTorch**: los checkpoints se cargan directamente con `grasppanda test` o `grasppanda demo` y se integran en flujos de control robótico existentes sin conversión de formato.
- **Evaluación de métodos con segmentación de instancias**: el checkpoint ZeroGrasp permite evaluar agarres condicionados a máscaras de instancia ground-truth, útil en investigación de percepción 3D.
- **Prototipado rápido sin dataset**: el comando `grasppanda demo` ejecuta cualquier checkpoint sobre una escena sintética, facilitando pruebas de integración y validación de pesos antes de desplegar en hardware real.
- **Selección de método según cámara y escena**: el repositorio incluye checkpoints para RealSense y Kinect, y los archivos RealSense también cargan en configuraciones GraspClutter6D, permitiendo elegir el método adecuado según el sensor disponible.

## Benchmarks y rendimiento

Resultados medidos en GraspNet-1Billion con protocolo `graspnet1b-sv-v1` (AP en % sobre test seen / test similar / test novel):

| Config | Camara | AP filtro off | AP filtro on |
|---|---|---|---|
| `graspnet_baseline/graspnet-baseline_pointnet2_g1b-realsense_18e` | RealSense | 31,76 / 26,18 / 10,19 | 46,81 / 41,90 / 16,74 |
| `gsnet/gsnet_sunet14_g1b-realsense_10e` | RealSense | 68,83 / 60,35 / 25,20 | 71,23 / 62,29 / 26,42 |
| `scale_balanced_grasp/sbg_pointnet2-transformer_g1b-realsense_18e` | RealSense | 57,23 / 51,13 / 21,98 | 62,00 / 56,28 / 23,74 |
| `economicgrasp/economicgrasp_sunet14_g1b-realsense_10e` | RealSense | 69,34 / 61,41 / 26,21 | 71,05 / 62,54 / 26,81 |
| `finegrasp/finegrasp_sunet14_g1b-realsense_10e` | RealSense | 69,77 / 59,72 / 25,77 | 72,43 / 61,87 / 26,94 |
| `hggd/hggd_r34w8_g1b-realsense_15e` | RealSense | 57,83 / 48,53 / 22,71 | 63,61 / 54,31 / 24,95 |
| `hggd/hggd_r34w8_g1b-kinect_15e` | Kinect | 59,08 / 46,05 / 17,13 | 62,77 / 49,45 / 18,28 |

Reproducciones adicionales:

| Metodo | Implementacion | Datos | Resultado medido |
|---|---|---|---|
| GSNet | `graspnet/graspness_unofficial` b5abf5a | GraspNet-1Billion, RealSense | AP 68,05 / 58,67 / 24,50 (off), 70,45 / 61,33 / 25,97 (on) |
| ZeroGrasp | `sh8/ZeroGrasp` 152f67c | GraspNet-1Billion, RealSense | AP 70,04 / 54,28 / 23,92 (on, máscaras ground-truth) |
| GIGA | `UT-Austin-RPL/GIGA` c7a98b4 | GIGA-training-data, packed y pile | GSR/DR 77,3/78,2 (packed), 66,3/49,7 (pile) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint concreto (las arquitecturas PointNet2, SUnet14 y ResNet34 son ligeras, pero no se especifican requisitos).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (los métodos de detección de agarre sobre nubes de puntos suelen ser ligeros, pero no se confirma en la información).
- Opciones de despliegue: `grasppanda test` y `grasppanda demo` (CLI de GraspPanda); checkpoints en PyTorch cargables con `huggingface_hub` (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión 3D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP test seen (filtro on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraspPanda (EconomicGrasp) | no disponible | no aplica | 71,05 | per-folder (no comercial salvo GIGA/EquiGIGA/EquiIGD) | Hugging Face |
| GraspPanda (FineGrasp) | no disponible | no aplica | 72,43 | per-folder | Hugging Face |
| GraspPanda (GSNet) | no disponible | no aplica | 71,23 | per-folder | Hugging Face |
| GraspPanda (ZeroGrasp) | no disponible | no aplica | 70,04 (máscaras GT) | per-folder | Hugging Face |
| GraspPanda (HGGD) | no disponible | no aplica | 63,61 | per-folder | Hugging Face |

No se dispone de datos de parámetros ni de modelos externos comparables fuera de los propios métodos incluidos en el repositorio.

## Limitaciones y advertencias

- Licencia restrictiva: cada carpeta tiene su propia licencia; solo GIGA, EquiGIGA y EquiIGD permiten uso comercial. El resto requiere revisar `LICENSE.md` antes de uso en producción.
- El repositorio no incluye los pesos oficiales publicados por los autores de cada método; las reproducciones usan implementaciones oficiales o de terceros (GSNet usa `graspnet/graspness_unofficial`, no oficial).
- Los resultados de GSNet, ZeroGrasp, Diffusion-Suction, CROG y GraspSAM no almacenan estado de optimizador, scheduler ni bucle de entrenamiento, por lo que no son reanudables para fine-tuning directo.
- Los checkpoints están entrenados exclusivamente sobre GraspNet-1Billion (y GIGA-training-data para GIGA); el rendimiento en escenas fuera de dominio no está garantizado.
- ZeroGrasp requiere máscaras de instancia ground-truth para su evaluación, lo que limita su uso directo en pipelines sin segmentación previa.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- El tamaño del repo (3,4 GB) y la ausencia de datos de VRAM impiden estimar requisitos de despliegue sin probar cada checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/IkariShinji/GraspPanda
- Repositorio GitHub de GraspPanda: https://github.com/Dr-SCV/GraspPanda
- Carpeta de reproducciones: https://github.com/Dr-SCV/GraspPanda/tree/main/reproductions
- Model zoo: https://dr-scv.github.io/GraspPanda/model_zoo/
- Quick start: https://dr-scv.github.io/GraspPanda/get_started/
- Dataset GIGA-training-data: https://huggingface.co/datasets/IkariShinji/GIGA-training-data
- Implementación GSNet de terceros: https://github.com/graspnet/graspness_unofficial
- ZeroGrasp: https://github.com/sh8/ZeroGrasp
- GIGA: https://github.com/UT-Austin-RPL/GIGA
- Reproducción GSNet: https://github.com/Dr-SCV/GraspPanda/tree/main/reproductions/parallel_jaw/gsnet
- Reproducción ZeroGrasp: https://github.com/Dr-SCV/GraspPanda/tree/main/reproductions/parallel_jaw/zerograsp
- Reproducción GIGA: https://github.com/Dr-SCV/GraspPanda/tree/main/reproductions/clutter_removal/giga-self
