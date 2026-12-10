# Lucasgitguy-co/Fly-Kev-System-One-MLX

## Resumen

Fly-Kev-System-One-MLX es la conversión al formato MLX del modelo Fly-Kev-System-One, desarrollado por el usuario Lucasgitguy-co. No se trata de un modelo de lenguaje generativo al uso, sino de un "decision-model" con arquitectura personalizada inspirada en un conectoma (según las etiquetas del autor, "connectome" y "kev"). El repositorio contiene contenedores sin pérdida de los tensores entrenados, preservando nombres, formas y dtypes originales, con verificación SHA-256 de cada tensor registrada en `parameters.json`.

La relevancia de esta ficha es limitada y conviene ser explícito: el modelo no es ejecutable con las herramientas estándar del ecosistema. La model card indica que, al ser la arquitectura personalizada, llama.cpp, Ollama y mlx-lm no pueden cargarlo directamente; es necesario emplear el script `tensor_export.py` incluido y el código del proyecto alojado en GitHub. El repositorio ocupa 0,0 GB y contiene 2 archivos con 18 tensores en total.

El modelo acumula 12 descargas y 0 likes en el momento de la consulta, con licencia MIT. No se dispone de información sobre número de parámetros, longitud de contexto, idiomas soportados ni resultados de benchmarks en la información proporcionada, más allá de la verificación de equivalencia con el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (descrita como "decision-model" / "connectome"; no es un transformer estándar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene tensores en dtypes originales sin pérdida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedores MLX propios (18 tensores en 2 archivos), cargables vía `tensor_export.py`; también existe variante GGUF y original |

## Arquitectura y entrenamiento

La arquitectura es personalizada y no corresponde a un transformer convencional; el autor la etiqueta como "decision-model" y "connectome", lo que sugiere una red inspirada en conectividad biológica, aunque no se detalla su topología en la información disponible. El repositorio MLX es una conversión sin pérdida del checkpoint original Fly-Kev-System-One: se preservan nombres, formas y dtypes de los tensores, y cada tensor incluye su SHA-256 en `parameters.json`, verificado tras la escritura.

La verificación realizada el 2026-12-08 confirma que los 18 tensores de este repositorio son idénticos, valor a valor, al checkpoint original en el commit `b768701`. Por tanto, los resultados publicados en la model card del modelo original aplican sin cambios a esta copia MLX. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card remite a `training/` para detalles de entrenamiento y fine-tuning, y a `calibration/README.md` para la calibración aplicable.

## Capacidades

- Modelo de decisión con arquitectura personalizada orientada a tareas de decisión (según la etiqueta "decision-model" del autor); no se documentan capacidades de generación de texto libre.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Carga programática mediante `load_weights` (arrays MLX) y `torch_state` (state dict de PyTorch para la red original), lo que permite integrarlo en pipelines propios.

## Casos de uso

- Investigación sobre arquitecturas no convencionales: el modelo sirve como referencia para estudiar redes de decisión inspiradas en conectomas, cargando los tensores con `tensor_export.py` y el código del proyecto.
- Reproducción de experimentos: al ser contenedores sin pérdida con SHA-256 por tensor, permite verificar la integridad de los pesos antes de cualquier experimento, algo útil en entornos de investigación reproducibles.
- Fine-tuning sobre la red original: la model card remite a `training/` para adaptar el modelo; adecuado para quien quiera partir de un checkpoint verificado y modificarlo con el código del repositorio.
- Integración en pipelines de PyTorch: mediante `torch_state` se obtiene un state dict compatible con la red original, lo que facilita incorporar el modelo a código de entrenamiento o evaluación existente en PyTorch.
- Evaluación comparativa de formatos: la existencia de variantes original, GGUF y MLX permite comparar el comportamiento de carga y exportación entre ecosistemas, siempre con el código del proyecto.
- Docencia y divulgación: como ejemplo práctico de empaquetado de pesos con verificación criptográfica y de conversión entre formatos para arquitecturas no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única comprobación documentada es de integridad: los 18 tensores del repositorio MLX son idénticos, valor a valor, al checkpoint original en el commit `b768701`, por lo que los resultados de la model card del modelo original aplicarían sin cambios, pero dichos resultados no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el número de parámetros ni el tamaño de los tensores).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MLX está orientado al ecosistema Apple Silicon, pero no se detalla el hardware probado.
- Opciones de despliegue: no es compatible con llama.cpp, Ollama ni mlx-lm de forma directa; requiere `tensor_export.py` y el código del proyecto (github.com/Gitguy268/fly-system-one).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (decision-model con arquitectura de conectoma personalizada), ni se dispone de datos de parámetros, contexto o rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No ejecutable con herramientas estándar: llama.cpp, Ollama y mlx-lm no pueden cargar el modelo directamente; se necesita el código del proyecto y `tensor_export.py`.
- Ausencia de datos clave: no se dispone de número de parámetros, contexto, idiomas ni benchmarks, lo que impide evaluar su idoneidad para producción.
- Madurez y adopción muy bajas: 12 descargas, 0 likes y repositorio de 0,0 GB, lo que sugiere un proyecto incipiente o experimental.
- Trazabilidad limitada: la documentación remite a repositorios externos de GitHub para código, entrenamiento y calibración, sin que se detalle su contenido en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero al no conocerse el origen de los datos de entrenamiento no puede descartarse riesgo relacionado con los mismos.
- Riesgo de alucinación y sesgos: no evaluables al no documentarse capacidades generativas ni datos de entrenamiento.
- Fechas del repositorio (creación y actualización en diciembre de 2026) y bajo volumen de descargas aconsejan tratar el modelo como experimental y verificar su comportamiento antes de cualquier uso real.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-GGUF
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/fly-system-one
- Script de verificación de contenedores: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramientas de calibración: https://github.com/Gitguy268/lvw-calibrate
