# Lucasgitguy-co/Fly-Kev-System-One-GGUF

## Resumen

Fly-Kev-System-One es un modelo de decisión de arquitectura personalizada, no un transformer de lenguaje convencional, desarrollado por el usuario Lucasgitguy-co. Según la model card, su diseño se inspira en un conectoma (connectome), lo que sugiere una estructura de red inspirada en conexiones neuronales biológicas en lugar de un transformer estándar. El repositorio GGUF que nos ocupa es una versión cuantizada/empaquetada del modelo base Fly-Kev-System-One, publicada como contenedores sin pérdida de los tensores entrenados.

El dato más relevante para evaluadores es que la arquitectura es custom: el autor advierte explícitamente que llama.cpp, Ollama y mlx-lm no pueden ejecutar estos pesos directamente. La carga requiere el script `tensor_export.py` incluido y el código del proyecto alojado en GitHub, lo que implica un proceso de integración manual fuera de los ecosistemas de inferencia habituales.

El recuento de parámetros reportado en safetensors es de 15.424, una cifra extremadamente baja que sugiere un modelo de juguete o experimental más que un sistema de producción. No se dispone de información sobre contexto, idiomas soportados ni benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom), inspirada en conectoma (connectome); no transformer estándar |
| Parametros totales | 15.424 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (contenedor sin pérdida de tensores; no implica cuantización con pérdida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (original también disponible; variante MLX en repo separado) |

## Arquitectura y entrenamiento

La arquitectura es descrita por el autor como personalizada y etiquetada como decision-model y connectome. No se trata de un transformer convencional, y la model card insiste en que los pesos GGUF no son ejecutables por llama.cpp, Ollama ni mlx-lm, lo que confirma que el grafo computacional es propio del proyecto. El repositorio GGUF contiene los tensores entrenados con nombres, formas y dtypes originales, y cada tensor incluye su SHA-256 en `parameters.json`, verificado tras la escritura. Esto indica un empaquetado orientado a la trazabilidad e integridad más que a la inferencia estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. La model card remite a la carpeta `training/` del repositorio de GitHub para detalles sobre el entrenamiento y el fine-tuning, y a `calibration/README.md` para la calibración aplicable. La herramienta de calibración referenciada es lvw-calibrate. No se documentan innovaciones como decodificación especulativa ni atención lineal en la información disponible.

## Capacidades

- Modelo de decisión: la etiqueta decision-model sugiere que su propósito es tomar decisiones o clasificar, no generar texto libre.
- Estructura tipo conectoma: el diseño se inspira en redes de conectividad, lo que apunta a un modelo experimental de investigación.
- Carga mediante código propio: requiere `tensor_export.py` y el código del proyecto para obtener arrays MLX o un state dict de PyTorch.
- Exportación a MLX y PyTorch: la función `torch_state` devuelve un state dict para la red original.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre arquitecturas inspiradas en conectomas: el modelo sirve como banco de pruebas para estudiar redes de decisión con topologías no transformer, cargando los pesos con el código del proyecto y comparando frente a baselines.
- Reproducibilidad de experimentos: al incluir SHA-256 por tensor en `parameters.json`, permite verificar la integridad de los pesos en pipelines de investigación y auditoría de resultados.
- Prototipado de modelos de decisión de bajo coste: con 15.424 parámetros, puede ejecutarse en CPU y usarse para validar rápidamente ideas de arquitectura antes de escalar.
- Integración en entornos PyTorch: mediante `torch_state` se puede insertar la red en un pipeline de PyTorch existente para fine-tuning o evaluación con herramientas del ecosistema.
- Exportación a MLX para Apple Silicon: la variante MLX y la carga con `load_weights` permiten experimentar en hardware de Apple sin depender de CUDA.
- Docencia y divulgación: un modelo pequeño y con código abierto (MIT) es adecuado para explicar el empaquetado GGUF, la verificación de tensores y las diferencias entre arquitecturas custom y transformers.
- Fine-tuning experimental: la carpeta `training/` del repositorio documenta cómo reentrenar o ajustar el modelo, útil para explorar variantes del conectoma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 15.424 parámetros el modelo cabe holgadamente en CPU y en cualquier GPU consumer, aunque el requisito real depende del código custom del proyecto.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU (incluidas integradas) sería suficiente para alojar los pesos.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella es el software de carga, no la memoria.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm no son compatibles según el autor; se requiere `tensor_export.py` y el código del repositorio GitHub. La variante MLX permite su uso en Apple Silicon a través de las utilidades del proyecto.
- Latencia y throughput estimados: no disponibles; al no haber soporte en motores de inferencia estándar, no se pueden dar cifras representativas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (decision-model con arquitectura de conectoma y ~15.000 parámetros). Las alternativas convencionales de decisión o clasificación no son equiparables en arquitectura ni en formato de despliegue.

## Limitaciones y advertencias

- Arquitectura no estándar: no es ejecutable con llama.cpp, Ollama ni mlx-lm; requiere código propio, lo que eleva el coste de integración y mantenimiento.
- Tamaño extremadamente reducido: 15.424 parámetros limitan severamente la capacidad expresiva; no es adecuado para tareas de lenguaje general.
- Sin información de contexto ni idiomas: imposible planificar su uso en producción sin conocer la ventana de entrada y el soporte lingüístico.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinación y sesgos: no evaluable con la información disponible; al ser un modelo de decisión, el riesgo relevante es la fiabilidad de sus clasificaciones, no documentada.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; la responsabilidad de validación recae en el integrador.
- Madurez del proyecto: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto incipiente sin validación comunitaria.
- Fechas del repositorio: la fecha de creación indicada (2026-12-06) es posterior a la fecha actual, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-MLX
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/fly-system-one
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
