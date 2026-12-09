# BAAI/HAI

## Resumen

HAI (Hierarchical Anchored Inference) es un modelo de generación de vídeo multivista condicionado por acciones, desarrollado por BAAI (Beijing Academy of Artificial Intelligence). Predice vídeos sincronizados de tres vistas (cabeza, muñeca izquierda y muñeca derecha) a partir de historial visual, una instrucción en lenguaje natural, parámetros de cámara y una secuencia de acciones de doble brazo. Es, por tanto, un modelo de world modeling para robótica manipulativa, no un modelo de lenguaje.

La implementación se construye sobre el backbone Cosmos-Predict2.5-2B de NVIDIA (28 bloques, 2048 canales, 16 cabezas de atención) y emplea un VAE causal Wan. La innovación central es una arquitectura jerárquica que combina un router aprendido acción-vista compartido por el condicionamiento grueso y fino, atención cruzada dirigida entre vistas y consultas de escena recurrentes ancladas a la observación inicial.

El modelo es relevante porque aborda la predicción de consecuencias visuales de acciones robóticas con coherencia entre múltiples cámaras, un componente clave para planificación, simulación y entrenamiento de políticas en entornos de manipulación. Se distribuye como repositorio de código e investigación, con pesos base sujetos a los términos de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión sobre backbone Cosmos-Predict2.5-2B con VAE causal Wan; router acción-vista, atención cruzada dirigida entre vistas y consultas de escena recurrentes |
| Parametros totales | no disponible (backbone base de 2B según nomenclatura Cosmos-Predict2.5-2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 61 frames por vista (16 frames latentes por vista en el VAE); ventana autoregresiva con solapamiento de 5 frames |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual vía encoder UMT5-XXL) |
| Licencia | no disponible (los assets base de Cosmos-Predict2.5-2B se rigen por los términos de acceso y licencia de NVIDIA) |
| Formato de pesos | checkpoint PyTorch consolidado (.pt) o directorio de checkpoint distribuido; tokenizer.pth |

## Arquitectura y entrenamiento

HAI parte de Cosmos-Predict2.5-2B, un transformer de difusión de 28 bloques con 2048 canales y 16 cabezas de atención, y le añade un VAE causal Wan para la codificación latente del vídeo. Sobre esa base incorpora tres mecanismos: un router acción-vista aprendido que se comparte entre el condicionamiento de acción grueso y fino; atención cruzada dirigida donde la vista de cabeza aporta contexto a ambas vistas de muñeca y las muñecas intercambian información entre sí; y consultas de escena recurrentes ancladas a la observación inicial. La atención consciente del historial separa la parte observada de la parte predicha en cada ventana de vídeo.

El entrenamiento usa el dataset AgiBot World (agibot_world_beta), con división 90/10 por trayectoria y semilla 42. Cada muestra contiene 61 frames RGB por vista a 240×320 y 5 fps (muestreo cada sexto frame), 16 frames latentes por vista, y secuencias de acción de 60×14 (brazo izquierdo en posiciones 0-6, derecho en 7-13, con traslación, rotación y pinza). Se optimiza con AdamW (lr 2e-5, weight decay 0.001, betas 0.9/0.999), warmup de 500 pasos con decaimiento lineal, 20.000 pasos, micro-batch de 6, acumulación de gradiente de 2, paralelismo de contexto de 4, grupo de sharding FSDP de 8 y precisión BF16. Con 16 GPUs el batch efectivo es de 48 ventanas. El condicionamiento textual se codifica con UMT5-XXL en bf16.

## Capacidades

- Generación de vídeo multivista sincronizado: produce simultáneamente las vistas de cabeza, muñeca izquierda y muñeca derecha.
- World modeling condicionado por acciones: predice las consecuencias visuales de secuencias de acción de doble brazo de 14 dimensiones.
- Condicionamiento por instrucción en lenguaje natural mediante embeddings UMT5-XXL.
- Condicionamiento por parámetros de cámara (extrínsecos en convención world-to-camera).
- Generación autoregresiva de trayectorias completas: ventanas de 61 frames con arrastre de los últimos 5 frames generados a la siguiente ventana.
- Anclaje recurrente de escena: las consultas de escena se actualizan una vez por ventana y se anclan a la primera observación real.
- Coherencia entre vistas mediante atención cruzada dirigida (cabeza hacia muñecas, y entre muñecas).
- Exportación de vídeos por vista y vídeo combinado con la vista de cabeza sobre las dos muñecas, más metadatos.

## Casos de uso

- Simulación de manipulación robótica: generar rollouts visuales de una política de doble brazo antes de ejecutarla en hardware, usando la instrucción y la secuencia de acciones como entrada para anticipar el resultado.
- Entrenamiento de políticas por refuerzo en mundo aprendido: emplear HAI como modelo de dinámica visual para evaluar trayectorias candidatas sin coste de robot real, aprovechando la coherencia multivista.
- Validación de datos de teleoperación: comparar los vídeos predichos con los grabados en AgiBot World para detectar trayectorias anómalas o desalineaciones de cámara.
- Aumento de datos: sintetizar vistas de muñeca plausibles a partir de la vista de cabeza y las acciones para ampliar datasets de entrenamiento.
- Planificación consciente del punto de vista: evaluar cómo se vería una tarea desde cámaras de muñeca antes de montar hardware, gracias al condicionamiento explícito por extrínsecos.
- Investigación en world models: banco de pruebas para estudiar atención cruzada entre vistas y anclaje recurrente en predicción de vídeo condicionada por acción.
- Análisis de instrucciones en robótica: medir la fidelidad de la generación a la instrucción textual en tareas anotadas del dataset AgiBot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno: Linux, GPU NVIDIA con driver compatible con CUDA 12.8, Python 3.10 o 3.12 y FFmpeg.
- Entrenamiento de referencia: 8 GPUs en un nodo por defecto; soporta 2 nodos de 8 GPUs con paralelismo de contexto 4 y FSDP de 8.
- Inferencia: el ejemplo oficial usa `torchrun --nproc_per_node=1`, es decir, una sola GPU para generar una trayectoria completa.
- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone de 2B en BF16 más el VAE y el encoder UMT5-XXL sugiere requisitos de gama alta, pero no se confirma cifra.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: scripts propios (`scripts/infer.py`, `scripts/train.sh`) sobre PyTorch 2.7; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Multivista | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HAI (BAAI) | World model de vídeo acción-condicionado | no disponible (base 2B) | 61 frames/vista | Sí (3 vistas) | no disponible | Repositorio HF |
| Cosmos-Predict2.5-2B (NVIDIA) | Modelo de difusión de vídeo | 2B | no disponible | No nativo | Términos NVIDIA | HF (acceso) |
| no disponible | — | — | — | — | — | — |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el dataset AgiBot World: probable baja generalización a otros robots, cámaras o distribuciones de tareas.
- Resolución limitada a 240×320 y 5 fps, insuficiente para aplicaciones que requieran detalle fino.
- Depende de assets externos (Cosmos-Predict2.5-2B y UMT5-XXL) sujetos a sus propias licencias y condiciones de acceso de NVIDIA; la licencia del propio HAI no está especificada.
- La generación es autoregresiva con ventanas de 61 frames y arrastre de 5 frames, lo que puede acumular deriva en trayectorias largas.
- El padding de la última ventana repite la última acción disponible, lo que puede introducir artefactos al final de la secuencia.
- Riesgo de alucinación visual: las vistas generadas pueden no corresponder físicamente a la acción real, especialmente fuera de la distribución de entrenamiento.
- No se documentan sesgos demográficos ni evaluaciones de robustez; el uso en producción requiere validación específica.
- Requiere configuración de entorno concreta (CUDA 12.8, PyTorch 2.7) y no se ofrecen pesos cuantizados ni formatos ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/BAAI/HAI
- Cosmos-Predict2.5-2B (NVIDIA): https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
