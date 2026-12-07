# Eurong2/rldx2-openarm-v5sq20

## Resumen

RLDX-2 OpenArm es una política robótica bimano especializada, obtenida mediante fine-tuning de RLDX-2 (release de noviembre de 2026, con backbone Cosmos3-Nano) sobre el robot OpenArm. El modelo no es un LLM de propósito general, sino un modelo de control visomotor que recibe imágenes RGB (y opcionalmente un render del robot) más el estado articular de 28 dimensiones, y emite comandos de 28 dimensiones a 20 Hz en secuencias de 32 pasos. Lo publica el usuario Eurong2 en Hugging Face con el identificador `rldx2-openarm-v5sq20`.

El problema que resuelve es el pick-and-place bimano en un entorno de sobremesa con consigna de destino variable: el objeto puede arrancar en cualquier punto de un área de 0,15-0,55 m en x y ±0,20 m en y, y el contenedor puede estar encima o a la derecha. Para ello se entrenó con 7.412 episodios simulados de aumentación posicional (v5, hasta 20 episodios por cada cuadrado de 5 cm × 5 cm de posición inicial) mezclados con 348 episodios reales de teleoperación (`openarm_teleop_v3`) muestreados al 10 %.

Es relevante ahora porque el repositorio se actualiza de forma incremental con checkpoints cada 10.000 pasos de los runs aún en entrenamiento, e incluye variantes con cabeza auxiliar de objetivo (esquinas o máscara) que permiten servir información adicional del target. El tamaño del repo (1.332,6 GB) refleja que acumula múltiples runs y checkpoints en formato DCP, no un único conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-2 (backbone Cosmos3-Nano) adaptado como política visomotora bimano; salida de 28-D articulares en 32 pasos a 20 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como contexto de texto; ventana de observación por clip) |
| Tipos de cuantizacion | no disponible (pesos en DCP, sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrada de texto limitada a un campo `caption` por item) |
| Licencia | no disponible |
| Formato de pesos | DCP (`.metadata` + `__*_0.distcp`) dentro de `checkpoints/iter_<N>/model/` |

## Arquitectura y entrenamiento

El modelo parte de RLDX-2, un release de noviembre de 2026 construido sobre el backbone Cosmos3-Nano, y se ajusta fino como política de imitación para el robot OpenArm. La interfaz de control es de 28 dimensiones articulares con horizontes de 32 pasos a 20 Hz. Existen dos familias de runs: las que consumen solo RGB y las que consumen RGB más un render del propio robot (`oursie`), además de variantes con cabeza auxiliar de objetivo (`target_aux`) que predicen esquinas (`corners`) o máscara (`mask`) del destino y se sirven con las variables de entorno `OA_TARGET_AUX=1` y `OA_TARGET_MODE=<corners|centre|mask>`.

El entrenamiento se realizó durante 60.000 pasos con batch 32. Los datos combinan 7.412 episodios simulados de pick-and-place generados con aumentación posicional v5 y 348 episodios reales de teleoperación muestreados al 10 %. La aumentación de imagen aplicada en el split de entrenamiento es `OA_RGB_AUG=crop_weak`: un recorte de área 0,9 en posición aleatoria reescalado al tamaño original, con brillo, contraste y saturación escalados cada uno por U(0,8, 1,2), una extracción por clip. El servidor de política aplica por su cuenta el recorte central de 0,9, por lo que debe enviarse la imagen completa de cámara.

## Capacidades

- Control visomotor bimano de pick-and-place con comandos articulares de 28 dimensiones y horizonte de 32 pasos a 20 Hz.
- Generalización posicional sobre un área de sobremesa de 0,15-0,55 m en x y ±0,20 m en y, con destino en dos configuraciones (encima o a la derecha).
- Entrada multimodal: imagen RGB obligatoria, render del robot opcional en los runs `oursie`, estado articular de 28 dimensiones y un campo de texto `caption` por item.
- Cabeza auxiliar de objetivo en las variantes `target_aux`, con modos `corners`, `centre` y `mask`.
- Servido como servidor HTTP con endpoint `POST /act` que acepta lotes de items y devuelve acciones.
- Control de inferencia mediante `num_steps` (por defecto 4) y `guidance` (por defecto 3,0).
- No se documentan capacidades de tool calling, razonamiento multi-paso simbólico, visión general, audio ni otras tareas fuera del pick-and-place.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo recibe la imagen de cámara y el estado articular y emite la trayectoria de 32 pasos directamente, lo que permite montar una celda de manipulación bimano sin diseñar un planificador geométrico a medida.
- Evaluación de aumentación posicional: al haber sido entrenado con hasta 20 episodios por cuadrado de 5 cm, sirve para medir en simulación cuánto mejora la cobertura espacial frente a políticas entrenadas con menos densidad de datos.
- Mezcla sim-a-real: la inclusión del 10 % de teleoperación real (`openarm_teleop_v3`) permite estudiar la transferencia de políticas simuladas al robot físico con un presupuesto reducido de datos reales.
- Servido por red en pipelines de robótica: el endpoint `POST /act` con lotes de items encaja en arquitecturas cliente-servidor donde el bucle de control corre en el robot y la inferencia en una GPU separada.
- Investigación en cabezas auxiliares: las variantes `target_aux` con `corners` o `mask` permiten comparar si la supervisión explícita del objetivo mejora la precisión de colocación en el contenedor.
- Reproducción de experimentos: los `config.yaml` de cada run guardan las rutas al checkpoint base, al VAE y a `OA_INDEX`, lo que facilita reentrenar o auditar la configuración exacta usada.
- Comparación de entradas (RGB solo frente a RGB + render): los runs `norender` y `oursie` permiten aislar el efecto de proporcionar el render del robot en el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (1.332,6 GB) corresponde a la acumulación de runs y checkpoints, no a los pesos de un único modelo, por lo que no permite derivar requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio del repositorio, `rj/policy_server_openarm.py`, invocado como `.venv/bin/python rj/policy_server_openarm.py <run dir> <iter> <port> [num_steps=4] [guidance=3.0]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se conoce la frecuencia de control de la política (20 Hz, 32 pasos por inferencia), pero no el tiempo de cómputo del servidor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política robótica comparables ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo pick-and-place bimano sobre una mesa con un área de arranque y dos posiciones de contenedor definidas. No es un modelo de propósito general.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Los checkpoints se publican de forma incremental cada 10.000 pasos mientras los runs siguen entrenando; los resultados pueden cambiar entre iteraciones y no hay garantía de que un checkpoint concreto sea el mejor.
- El servidor aplica un recorte central de 0,9 sobre la imagen, por lo que enviar una imagen ya recortada degradará la inferencia.
- Las variantes `target_aux` requieren servir desde el directorio `target_aux/` y definir `OA_TARGET_AUX=1` y `OA_TARGET_MODE`; un uso incorrecto de estas variables produce un comportamiento distinto al entrenado.
- Los `config.yaml` contienen rutas de clúster (checkpoint base, VAE, `OA_INDEX`) que deben reajustarse al entorno local.
- No se documentan sesgos, tasas de alucinación ni evaluación en idiomas, al no ser un modelo de lenguaje.
- Sin métricas publicadas de éxito en simulación o en el robot real, no es posible estimar la fiabilidad en producción.
- El tamaño del repositorio exige planificación de almacenamiento y descarga selectiva por run y checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-v5sq20
- Código: https://github.com/EuroMinyoung186/openarm-mine (directorios `base/` y `target_aux/`)
