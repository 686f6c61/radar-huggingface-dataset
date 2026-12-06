# Lucasgitguy-co/Kev-Improved-0.8B-GGUF

## Resumen

Kev-Improved-0.8B-GGUF es la distribucion en formato GGUF de Kev-Improved-0.8B, un modelo desarrollado por el usuario Lucasgitguy-co. A pesar de la denominacion "0.8B" en el nombre, los pesos publicados en safetensors suman 10.822.656 parametros reales, lo que situa al modelo en la categoria de modelos muy pequenos. El modelo se presenta con etiquetas que lo identifican como un "decision-model" afinado mediante LoRA y marcado con la etiqueta "failed-gate", lo que sugiere que no supero algun criterio de evaluacion interno del autor.

La caracteristica mas relevante de esta publicacion es que los ficheros GGUF no son contenedores estandar ejecutables por llama.cpp, Ollama o mlx-lm, sino contenedores sin perdida de los tensores entrenados que deben cargarse mediante el script `tensor_export.py` incluido en el repositorio y el codigo del proyecto. La arquitectura es personalizada, no un transformer convencional compatible con los runtimes habituales.

Por tanto, se trata de una publicacion de investigacion o de un experimento personal mas que de un modelo listo para produccion. No hay datos publicados de benchmarks, idiomas soportados ni pipeline de inferencia declarado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom), no compatible con llama.cpp, Ollama ni mlx-lm; requiere `tensor_export.py` |
| Parametros totales | 10.822.656 (segun safetensors); el nombre comercial indica "0.8B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el GGUF es un contenedor sin perdida de tensores, no una cuantizacion funcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor de tensores), safetensors (modelo base), MLX (repositorio separado) |

## Arquitectura y entrenamiento

La model card indica explicitamente que la arquitectura es personalizada y que los GGUF publicados son contenedores sin perdida de los tensores entrenados, conservando nombres, formas y dtypes originales, con verificacion SHA-256 de cada tensor registrada en `parameters.json`. Esto implica que no se trata de un transformer estandar exportado a GGUF, sino de un volcado de pesos de una red propia que debe cargarse con el codigo del proyecto (`tensor_export.py` y el repositorio `kev-improved`).

El modelo base se entreno presumiblemente mediante LoRA, segun las etiquetas del repositorio, y la etiqueta "failed-gate" sugiere que no supero algun umbral de calidad definido por el autor. La model card remite a `calibration/README.md` y a `training/` para los detalles de calibracion y entrenamiento, y menciona la herramienta `lvw-calibrate`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- El modelo se etiqueta como "decision-model", lo que apunta a un uso orientado a tomar decisiones o clasificar, no a generacion abierta de texto.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni idiomas soportados.
- No se documenta modo thinking, vision ni audio.
- La unica via de uso documentada es la carga de tensores mediante `tensor_export.py` y el codigo del proyecto.

## Casos de uso

- Investigacion de arquitecturas personalizadas: el modelo permite estudiar una red no estandar cargando sus tensores con `tensor_export.py`, util para quienes exploran disenos fuera del transformer convencional.
- Reproduccion de experimentos de entrenamiento: el repositorio `kev-improved` incluye scripts de entrenamiento y evaluacion, de modo que el modelo sirve como artefacto reproducible de un pipeline propio.
- Auditoria de integridad de pesos: el `parameters.json` con SHA-256 por tensor permite verificar la cadena de custodia de los pesos en entornos de investigacion.
- Pruebas de calibracion: la referencia a `calibration/README.md` y a `lvw-calibrate` sugiere su uso para validar metodologias de calibracion sobre modelos pequenos.
- Docencia sobre formatos GGUF: el caso ilustra que un fichero GGUF puede ser un contenedor de tensores y no un modelo ejecutable, util como ejemplo didactico.
- Punto de partida para fine-tuning: al ser un modelo de 10,8 millones de parametros, es viable experimentar con ajuste fino en hardware modesto dentro del marco del proyecto.

No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna tarea de inferencia estandar, dado que no existe runtime compatible documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 10,8 millones de parametros en fp32 el peso ronda los 43 MB, pero no hay runtime compatible que permita estimar memoria de activaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: los pesos caben en cualquier GPU, pero la ausencia de runtime compatible impide confirmar que el modelo se ejecute.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm no son compatibles segun la propia model card; la unica via documentada es `tensor_export.py` con el codigo del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (arquitectura personalizada, modelo de decision, etiqueta "failed-gate") en la informacion proporcionada. Como referencia de escala, un modelo de ~11 millones de parametros es orders of magnitude menor que los modelos pequenos habituales (p. ej., 0,5B-1B), por lo que la comparacion directa no resulta significativa.

## Limitaciones y advertencias

- La etiqueta "failed-gate" indica que el autor marco el modelo como no superador de un criterio de evaluacion; no debe tratarse como un modelo validado.
- No es ejecutable con llama.cpp, Ollama ni mlx-lm pese a distribuirse en GGUF; requiere codigo propio.
- No hay datos de benchmarks, idiomas, contexto ni calidad, lo que impide evaluar su idoneidad para cualquier tarea.
- La discrepancia entre el nombre "0.8B" y los 10,8 millones de parametros reales puede inducir a error sobre su escala.
- Riesgo de alucinacion y sesgos: no evaluable por falta de informacion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de runtime y de evaluacion desaconseja cualquier uso en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Version MLX: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/kev-improved
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
