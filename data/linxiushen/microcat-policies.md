# Linxiushen/MicroCat-Policies

## Resumen

MicroCat-Policies es un repositorio de pesos de políticas de control entrenadas mediante aprendizaje por refuerzo (PPO/GAE) para el prototipo de simulación MicroCat, un robot cuadrúpedo de 16 actuadores. Lo desarrolla Linxiushen (Leon S Kennedy) y se publica bajo licencia Apache-2.0 con los pesos en formato ONNX, pensados para ejecutarse con ONNX Runtime. El repositorio contiene dos políticas independientes: `microcat_walk.onnx`, para locomoción comandada por velocidad, y `microcat_recover.onnx`, para recuperación de postura aprendida, junto con manifiestos JSON que documentan el orden de observaciones, articulaciones y escalas de acción.

El modelo no es un modelo de lenguaje ni de visión: es un controlador de robótica que mapea un vector de observación de 66 dimensiones (giroscopio, gravedad proyectada, posiciones y velocidades articulares, acciones previas, comandos de velocidad y un reloj de marcha bidimensional) a 16 offsets de posición articular. La relevancia actual radica en su uso como banco de pruebas reproducible para experimentos de integración de agentes con herramientas y para evaluar fronteras entre control y runtime en simulación MuJoCo, no para despliegue en hardware real.

El repositorio es muy ligero (tamaño de repo 0.0 GB, 0 descargas, 0 likes en el momento de la consulta) y no incluye ningún modelo de lenguaje o visión empaquetado. La revisión posterior de 10 motores Kitbo R1 no es compatible con estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO/GAE (red neuronal compacta exportada a ONNX); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 66 dimensiones float32; salida de 16 dimensiones float32) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX float32; la normalización de observaciones está embebida en el grafo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`microcat_walk.onnx`, `microcat_recover.onnx`) con manifiestos `*.manifest.json` |

## Arquitectura y entrenamiento

Las políticas se entrenaron con PPO/GAE en un entorno MuJoCo personalizado ejecutado en CPU. El entrenamiento incluyó aleatorización de fricción, masa, ganancias, ruido de observación y retardo de acción, lo que busca robustez frente a variaciones del entorno simulado. La normalización de observaciones está integrada en el grafo ONNX y la exportación verifica la concordancia numérica frente a la implementación en PyTorch.

La interfaz es estricta: entrada `obs` de forma `[1, 66]` en float32 y salida `actions` de forma `[1, 16]` en float32. El control opera a 50 Hz como objetivo, mientras que la física de MuJoCo corre a 200 Hz. Las acciones representan offsets de posición articular, no comandos directos de servo: el runtime aplica la pose home documentada, una escala de 0.5, recorte y límites de tasa. El orden exacto de las características debe seguir el manifiesto, que incluye giroscopio, gravedad proyectada, posiciones articulares relativas a home, velocidades articulares, acciones previas, comandos de cuerpo/cabeza/cola/velocidad y un reloj de marcha bidimensional.

## Capacidades

- Locomoción comandada por velocidad mediante `microcat_walk.onnx`, con soporte de marcha, movimiento lateral y giro.
- Recuperación de postura aprendida mediante `microcat_recover.onnx`, validada en simulación con caídas forzadas.
- Ejecución de gestos guionizados: los nueve clips de gestos del repositorio fuente son keyframes autorales, no nueve políticas aprendidas adicionales.
- Integración como herramienta (tool) en experimentos de agentes y evaluación de fronteras control/runtime.
- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- No incluye capacidades de lenguaje, visión, audio, tool calling de LLM ni razonamiento multi-paso.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: usar las dos políticas como línea base reproducible en MuJoCo para comparar algoritmos de control o esquemas de aleatorización, gracias a que el protocolo de evaluación y los resultados legibles por máquina están en el repositorio fuente.
- Evaluación de fronteras control/runtime: integrar los ONNX en un runtime propio y verificar que la construcción de observaciones, la normalización embebida y el escalado de acciones coinciden con el manifiesto, un caso típico de validación de interfaces en pipelines de robótica.
- Experimentos de integración de agentes con herramientas: exponer `microcat_walk.onnx` y `microcat_recover.onnx` como herramientas invocables por un agente que seleccione política según el estado (marcha o recuperación) en un bucle de simulación cerrado.
- Docencia y reproducción de simulación: el repositorio incluye un visor de simulación grabado y código de evaluación, lo que permite reproducir experimentos de locomoción y recuperación con semillas fijas sin infraestructura GPU.
- Benchmark restringido de recuperación: las evaluaciones de recuperación con semilla fija sirven como referencia interna para medir cambios en el entorno o en el runtime, siempre que se respete el protocolo exacto del script de evaluación.
- Prototipado de controladores para cuadrúpedos de 16 actuadores: usar los manifiestos como especificación de interfaz (orden de articulaciones, tasa de control, escala de acción) al diseñar un controlador propio o al portar la política a otro simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comprobaciones de runtime en simulación (marcha, movimiento lateral, giro, gestos guionizados, caída forzada y recuperación) y evaluaciones de recuperación con semilla fija, pero no ofrece cifras numéricas en el texto proporcionado; los resultados legibles por máquina están en el repositorio fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0.0 GB y las políticas son redes compactas que se ejecutan en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; la model card indica ejecución con `CPUExecutionProvider`.
- Cabe en cualquier equipo capaz de ejecutar ONNX Runtime en CPU; no se requieren GPU de consumo.
- Opciones de despliegue: ONNX Runtime (proveedor CPU documentado); el entorno de simulación es MuJoCo a 200 Hz con control a 50 Hz objetivo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida; el autor cita como referencia el ecosistema Microduck de Pollen Robotics, pero sin datos de parámetros, contexto ni rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ningún robot físico ha sido validado para esta versión: no hay certificación de diseño eléctrico, carga de actuadores, protección térmica o de batería, ni percepción en el mundo real.
- No se deben enviar las salidas crudas del modelo a actuadores físicos.
- Las evaluaciones de recuperación con semilla fija son un benchmark restringido de simulación y no establecen fiabilidad en el mundo real ni rendimiento sim-to-real.
- Las acciones son offsets de posición articular, no comandos de servo; requieren aplicar pose home, escala 0.5, recorte y límites de tasa según el manifiesto.
- Una entrada sintética de ceros solo verifica la interfaz de tensores, no constituye una observación de sensor válida.
- Los pesos no son compatibles con la revisión posterior de 10 motores Kitbo R1.
- Los nueve clips de gestos del repositorio fuente son keyframes autorales, no políticas aprendidas adicionales.
- No hay modelo de lenguaje ni de visión incluido en los dos archivos de política.
- Licencia Apache-2.0 para los pesos y el código fuente; la geometría y los medios del robot tienen una licencia separada que debe consultarse en el repositorio fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Linxiushen/MicroCat-Policies
- Código fuente y evaluación: https://github.com/Linxiushen/microcat
- Visor de simulación grabado: https://huggingface.co/spaces/Linxiushen/MicroCat
